"""Forms and stand-in units of the unit stats files (DECISIONS D73, D74).

Both rules are bc-dataset's (docs/inputs/bc-dataset/ID_SCHEME.md, its D-60, D-61 and D-66),
taken over so the suite agrees. Both rest on one source each (single-source).

Form count (D74, bc-dataset D-60 and D-66). A unit's number of forms is cell 2 of its row in
`nyankoPictureBookData.csv` (row k is unit_id k), but never more than its `unitNNN.csv` has
rows (at most 4). A unit without a picture book row falls back to `unitbuy.csv`'s evolution
fields: 2 forms, 3 when index 23 is not 0 or index 25 or 20 is not -1, 4 when also index 24 is
not 0 or index 26 is not -1, never more than the file's rows. A count below 1 or above 4 is a
format problem and fails the pair, as it stops bc-dataset's build. Rows of a unit file at or
above the count are rows, not forms. When a snapshot has neither the picture book nor
`unitbuy.csv` (only small test folders), the count is unknown and every row is taken as a
form, as before format 10.

Stand-in unit (D73, bc-dataset D-61 and D-66; bc-dataset calls it a placeholder unit). A unit
other than unit 0 is a stand-in in a version when each of its listed forms gives the same
published values as unit 0's form in the same position, it has no more listed forms than
unit 0, and the region's names table gives it no name. "Published values" are the values
bc-dataset publishes for a form: its stat columns with their transforms and its abilities,
both read from bc-dataset's registry (labels/unit_rule.json); cells it does not publish may
differ. The name half needs that version's names. This repository keeps only the newest
version's names (D39), so the name half is applied at the region's newest version only, where
the names are the same as bc-dataset's; at an older version a name in the newest names table
may belong to the real unit that later replaced the stand-in, so it is not used.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from bc_changes import normalize as nz
from bc_changes.entity import Names
from bc_changes.fetch import Snapshot

PICTURE_BOOK_FILE = "nyankoPictureBookData.csv"
PICTURE_BOOK_FORMS = 2
UNITBUY_FILE = "unitbuy.csv"
CAT_FILE = "unit001.csv"
MAX_FORMS = 4
BUY_TRUE_FORM_ID = 23
BUY_ULTRA_FORM_ID = 24
BUY_TRUE_FORM_LEVEL = 25
BUY_ULTRA_FORM_LEVEL = 26
BUY_TRUE_FORM_OBTAIN_LEVEL = 20
# Files every pair reads on both sides for these rules, besides the files that differ.
CONTEXT_FILES = (PICTURE_BOOK_FILE, UNITBUY_FILE, CAT_FILE)


class RuleError(ValueError):
    """A value the form count rule cannot read: the pair fails closed (D74)."""


def unit_file(unit_id: int) -> str:
    return f"unit{unit_id + 1:03d}.csv"


def _cell(row: list[str], index: int) -> int | str:
    """Integer at index; 0 when the row is shorter or the cell is empty (bc-dataset's
    rawio.cell). Text that is not an integer is kept as text."""
    if index >= len(row) or row[index] == "":
        return 0
    try:
        return int(row[index])
    except ValueError:
        return row[index]


def _int(row: list[str], index: int, what: str) -> int:
    value = _cell(row, index)
    if not isinstance(value, int):
        raise RuleError(f"{what}: cell {index} is not an integer: {value!r}")
    return value


def _transform(value: int | str, transform: str) -> Any:
    if not isinstance(value, int):
        return ("text", value)
    if transform == "raw":
        return value
    if transform == "x2":
        return value * 2
    if transform == "div4":
        return -((-value) // 4) if value < 0 else value // 4
    if transform == "flag":
        return value == 1 if value in (0, 1) else ("flag", value)
    return ("unknown transform", transform, value)


def _rule(rule: str, value: int | str) -> bool | tuple:
    if not isinstance(value, int):
        return ("text", value)
    return {"eq1": value == 1, "eq2": value == 2, "ne1": value != 1, "ne0": value != 0,
            "gt0": value > 0}.get(rule, ("unknown rule", rule, value))


@dataclass(frozen=True)
class UnitRule:
    """bc-dataset's published unit values: stat columns and abilities (labels/unit_rule.json)."""

    stat_columns: tuple[tuple[int, str], ...] = ()
    abilities: tuple[dict, ...] = ()
    provenance: dict = field(default_factory=dict)

    @classmethod
    def load(cls, path: Path) -> UnitRule:
        if not path.exists():
            return cls()
        data = json.loads(path.read_text(encoding="utf-8"))
        return cls(tuple((c["raw_index"], c["transform"]) for c in data["stat_columns"]),
                   tuple(data["abilities"]), data["provenance"])

    @property
    def available(self) -> bool:
        return bool(self.stat_columns)

    def published(self, row: list[str]) -> tuple:
        """The values bc-dataset would publish for one form row, in a fixed order."""
        stats = tuple(_transform(_cell(row, i), t) for i, t in self.stat_columns)
        found = []
        for ab in self.abilities:
            present = _rule(ab["present"]["rule"], _cell(row, ab["present"]["raw_index"]))
            if present is False:
                continue
            when = ab.get("when")
            if when:
                ok = _rule(when["rule"], _cell(row, when["raw_index"]))
                if ok is False:
                    continue
                present = (present, ok)
            params = tuple((name, _transform(_cell(row, spec["raw_index"]),
                                             spec.get("transform", "raw")))
                           for name, spec in sorted(ab["params"].items()))
            found.append((ab["ability"], present, params))
        return stats, tuple(found)


@dataclass
class UnitView:
    """Form counts and stand-in status of the units of one snapshot."""

    snap: Snapshot
    rule: UnitRule
    names: Names | None = None
    _tables: dict[str, nz.Table | None] = field(default_factory=dict, repr=False)
    _counts: dict[int, int | None] = field(default_factory=dict, repr=False)
    _stand_in: dict[int, bool] = field(default_factory=dict, repr=False)

    def __post_init__(self) -> None:
        if self.snap.prefetch:
            self.snap.prefetch({self.snap.files[n] for n in CONTEXT_FILES
                                if n in self.snap.files})

    @property
    def checks_names(self) -> bool:
        """The name half of the stand-in rule applies (the region's newest version)."""
        n = self.names
        return bool(n and n.available and n.region == self.snap.region
                    and n.game_version == self.snap.version)

    def table(self, name: str) -> nz.Table | None:
        if name not in self._tables:
            if name not in self.snap.files:
                self._tables[name] = None
            else:
                try:
                    self._tables[name] = nz.table(self.snap.read(name))
                except nz.NotText as exc:
                    raise RuleError(f"{name}: not UTF-8 text") from exc
        return self._tables[name]

    def rows(self, unit_id: int) -> nz.Table | None:
        return self.table(unit_file(unit_id))

    @property
    def counts_known(self) -> bool:
        return PICTURE_BOOK_FILE in self.snap.files or UNITBUY_FILE in self.snap.files

    def form_count(self, unit_id: int) -> int | None:
        """Listed forms of a unit, or None when the unit has no file or the count is
        unknown (no picture book and no unitbuy.csv)."""
        if unit_id in self._counts:
            return self._counts[unit_id]
        rows = self.rows(unit_id)
        count = None
        if rows is not None and self.counts_known:
            count = self._count(unit_id, min(len(rows), MAX_FORMS))
        self._counts[unit_id] = count
        return count

    def _count(self, unit_id: int, n_rows: int) -> int:
        if n_rows <= 0:
            return 0
        book = self.table(PICTURE_BOOK_FILE)
        if book is not None and unit_id < len(book):
            what = f"{PICTURE_BOOK_FILE} row {unit_id} (unit_id {unit_id})"
            count = _int(book[unit_id], PICTURE_BOOK_FORMS, what)
            if not 1 <= count <= MAX_FORMS:
                raise RuleError(f"{what} gives {count} forms; expected 1 to {MAX_FORMS}")
            return min(count, n_rows)
        if n_rows == 1:
            return 1
        buy = self.table(UNITBUY_FILE)
        if buy is None or unit_id >= len(buy):
            raise RuleError(f"unit_id {unit_id} has no row in {PICTURE_BOOK_FILE} or "
                            f"{UNITBUY_FILE}, so its forms cannot be counted")
        row, what = buy[unit_id], f"{UNITBUY_FILE} row {unit_id}"
        true_form = (_int(row, BUY_TRUE_FORM_ID, what) != 0
                     or _int(row, BUY_TRUE_FORM_LEVEL, what) != -1
                     or _int(row, BUY_TRUE_FORM_OBTAIN_LEVEL, what) != -1)
        ultra_form = (_int(row, BUY_ULTRA_FORM_ID, what) != 0
                      or _int(row, BUY_ULTRA_FORM_LEVEL, what) != -1)
        count = 2
        if n_rows >= 3 and true_form:
            count = 3
            if n_rows >= 4 and ultra_form:
                count = 4
        return count

    def is_form(self, unit_id: int, row: int) -> bool:
        """Whether a row of the unit's file is a listed form (unknown count: yes)."""
        count = self.form_count(unit_id)
        return count is None or row < count

    def stand_in(self, unit_id: int) -> bool:
        if unit_id not in self._stand_in:
            self._stand_in[unit_id] = self._is_stand_in(unit_id)
        return self._stand_in[unit_id]

    def _is_stand_in(self, unit_id: int) -> bool:
        if unit_id == 0 or not self.rule.available:
            return False
        rows, cat = self.rows(unit_id), self.rows(0)
        n, cat_n = self.form_count(unit_id), self.form_count(0)
        if rows is None or cat is None or not n or cat_n is None or n > cat_n:
            return False
        if any(self.rule.published(rows[k]) != self.rule.published(cat[k]) for k in range(n)):
            return False
        # The name half: at the newest version only (see the module docstring).
        return not (self.checks_names and any(self.names.units.get(unit_id) or []))


def context_oids(snap: Snapshot) -> set[str]:
    """Content ids a pair reads from one side for these rules, whether or not they differ."""
    return {snap.files[n] for n in CONTEXT_FILES if n in snap.files}


def picture_book_changed_units(old: UnitView, new: UnitView,
                               same_file_only: bool = True) -> set[int]:
    """Units whose picture book row differs between two snapshots and whose unit file is on
    both sides: their form count can change without the file changing.

    With `same_file_only` (the default), only units whose unit file is the same content on
    both sides: the first live batch did not fetch those files, so the second must (D74).
    A pair's content needs every such unit (same_file_only=False): a file whose content id
    differs but whose text is equal after normalization (only line endings or comments
    changed) is not a changed file either, so its count would not be read otherwise (delta
    audit 3: 15 forms in EN 12.0.0 to 12.1.0 and EN, KR and TW 12.6.1 to 12.7.0)."""
    a, b = old.table(PICTURE_BOOK_FILE) or [], new.table(PICTURE_BOOK_FILE) or []
    out = set()
    for uid in range(max(len(a), len(b))):
        ra = a[uid] if uid < len(a) else None
        rb = b[uid] if uid < len(b) else None
        if ra is not None and rb is not None and nz.rows_equal(ra, rb):
            continue
        name = unit_file(uid)
        if name not in old.snap.files or name not in new.snap.files:
            continue
        if same_file_only and old.snap.files[name] != new.snap.files[name]:
            continue
        out.add(uid)
    return out


UNIT_ROW_FILES = ("unitbuy.csv", "unitlevel.csv")


def unit_row_changed_units(a: UnitView, b: UnitView) -> set[int]:
    """Units whose row of unitbuy.csv or unitlevel.csv differs between two snapshots and
    whose unit file is the same content on both sides. Parity leaves a stand-in's rows out
    (D73), so it must read those unit files too (the second live batch)."""
    out = set()
    for name in UNIT_ROW_FILES:
        oa, ob = a.snap.files.get(name), b.snap.files.get(name)
        if oa is None or ob is None or oa == ob:
            continue
        ta, tb = a.table(name) or [], b.table(name) or []
        out |= {i for i in range(min(len(ta), len(tb))) if not nz.rows_equal(ta[i], tb[i])}
        out |= set(range(len(tb), len(ta)))
    return {u for u in out
            if unit_file(u) in a.snap.files
            and a.snap.files[unit_file(u)] == b.snap.files.get(unit_file(u))}
