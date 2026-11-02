"""Layer 1 diff (spec section 5), with layer 2 labels applied to each value.

Scope and rules:
- Only files inside DataLocal are compared (DECISIONS D16).
- keyed files: row index is identity. Reports added rows, removed rows and
  changed, added or removed values in rows on both sides.
- positional files: rows have no identity. Reports runs of inserted, removed
  or replaced rows (difflib opcodes, autojunk off), never "row A became B".
- any other file: file_only. Changed or not, counts and hashes, no values.
- Values that are not plain numbers are never printed (D17).
- Format checks (D4, D25): a keyed file whose widest row shrinks, or whose
  wider rows do not keep the old values at the old indexes, is a format
  change. Appended columns are an event, not a format change.

Nothing here interprets a value. Gates that hold or fail a pair live in
build.py; this module only reports what it measured.
"""

from __future__ import annotations

import difflib
from dataclasses import dataclass, field

from bc_changes import normalize as nz
from bc_changes.fetch import Snapshot
from bc_changes.key import Family, FamilyTable
from bc_changes.label import Registry, direction

TEXT_MASK = "[text]"
# A wider keyed file is a format change ("columns shifted") when more than
# this share of its wider rows equal the old row with columns inserted
# somewhere other than the end (D4, D25).
SHIFT_MAX_SHARE = 0.5


def shown(value: str | None) -> str | None:
    """Value as printed in outputs: plain numbers and empty strings as is, any
    other text replaced by a fixed mask (D17)."""
    if value is None or value == "" or nz.as_number(value) is not None:
        return value
    return TEXT_MASK


def _canon(value: str) -> str:
    number = nz.as_number(value)
    if number is None:
        return value
    if number == 0:
        return "0"
    return format(number.normalize(), "f")


@dataclass
class FileResult:
    entry: dict
    changed_rows: int = 0          # keyed: rows on both sides with any value change
    format_problem: str | None = None
    rows_removed: int = 0
    event: dict | None = None


@dataclass
class PairDiff:
    files: list[dict] = field(default_factory=list)
    events: list[dict] = field(default_factory=list)
    summary: dict = field(default_factory=dict)
    format_problems: list[str] = field(default_factory=list)
    keyed_rows_removed: list[tuple[str, int]] = field(default_factory=list)
    mass_changes: list[tuple[str, float, int, int]] = field(default_factory=list)


def _entry(name: str, change: str, mode: str, fam: Family | None) -> dict:
    return {
        "appended_columns": [],
        "cells": [], "change": change, "diff_mode": mode,
        "family": fam.family if fam else None,
        "file": name, "hunks": [],
        "key_independence_unproven": fam.key_independence_unproven if fam else False,
        "key_status": fam.key_status if fam else None,
        "new_max_columns": None, "new_rows": None, "new_sha256": None,
        "old_max_columns": None, "old_rows": None, "old_sha256": None,
        "placeholder_status": fam.placeholder_status if fam else None,
        "rows_added": [], "rows_removed": [],
        "values_withheld": None,
    }


def inserted_inside(old: list[str], new: list[str]) -> bool:
    """True when `new` equals `old` with columns inserted before its last
    column, that is, old values moved to higher indexes."""
    d = len(new) - len(old)
    if d <= 0:
        return False
    return any(nz.rows_equal(new[:p] + new[p + d:], old) for p in range(len(old)))


def _width(rows: nz.Table) -> int:
    return max((len(r) for r in rows), default=0)


def _placeholders(rows: nz.Table, fam: Family) -> set[int]:
    t = fam.placeholder_template_row
    if t is None or t >= len(rows) or not rows[t]:
        return set()
    template = rows[t]
    return {i for i, r in enumerate(rows) if i != t and nz.rows_equal(r, template)}


def _file_only(name: str, old: bytes | None, new: bytes | None) -> FileResult | None:
    def count(data: bytes) -> int | None:
        try:
            if name.lower().endswith(".csv"):
                return len(nz.table(data))
            return len(nz.text_lines(data))
        except nz.NotText:
            return None

    if old is not None and new is not None:
        if nz.file_digest(name, old) == nz.file_digest(name, new):
            return None
        if name.lower().endswith(".csv"):
            try:
                a, b = nz.table(old), nz.table(new)
                if len(a) == len(b) and all(nz.rows_equal(x, y) for x, y in zip(a, b,
                                                                                strict=True)):
                    return None
            except nz.NotText:
                pass
    change = "added" if old is None else "removed" if new is None else "changed"
    e = _entry(name, change, "file_only", None)
    if old is not None:
        e["old_rows"], e["old_sha256"] = count(old), nz.file_digest(name, old)
    if new is not None:
        e["new_rows"], e["new_sha256"] = count(new), nz.file_digest(name, new)
    return FileResult(e)


def _cells(name: str, i: int, a: list[str], b: list[str], registry: Registry,
           filled: bool) -> list[dict]:
    out = []
    for c in range(max(len(a), len(b))):
        old = a[c] if c < len(a) else None
        new = b[c] if c < len(b) else None
        if old is not None and new is not None and nz.values_equal(old, new):
            continue
        kind = "changed" if old is not None and new is not None else (
            "added" if old is None else "removed")
        label = registry.label(name, c)
        out.append({"column": label.name, "column_index": c,
                    "direction": direction(label, old, new), "filled_placeholder": filled,
                    "kind": kind, "label_status": label.status, "new": shown(new),
                    "old": shown(old), "row_index": i})
    return out


def _keyed(name: str, old: bytes | None, new: bytes | None, fam: Family,
           registry: Registry) -> FileResult | None:
    try:
        a = nz.table(old) if old is not None else None
        b = nz.table(new) if new is not None else None
    except nz.NotText:
        e = _entry(name, "changed", "keyed", fam)
        return FileResult(e, format_problem=f"{name}: not UTF-8 text, cannot be compared by row")
    change = "added" if a is None else "removed" if b is None else "changed"
    e = _entry(name, change, "keyed", fam)
    res = FileResult(e)
    if a is not None:
        e["old_rows"], e["old_max_columns"] = len(a), _width(a)
        e["old_sha256"] = nz.sha256_text(nz.table_text(a))
    if b is not None:
        e["new_rows"], e["new_max_columns"] = len(b), _width(b)
        e["new_sha256"] = nz.sha256_text(nz.table_text(b))
    # A whole keyed file added or removed (a new unitNNN.csv) lists every row
    # with its values, like any added or removed row (DECISIONS D63, which
    # supersedes D60). Only whole list files keep counts only (D49).
    if b is None:
        e["rows_removed"] = [{"placeholder": i in _placeholders(a, fam), "row_index": i,
                              "values": [shown(v) for v in r]} for i, r in enumerate(a)]
        return res
    new_ph = _placeholders(b, fam)
    if a is None:
        e["rows_added"] = [{"placeholder": i in new_ph, "row_index": i,
                            "values": [shown(v) for v in r]} for i, r in enumerate(b)]
        return res
    old_ph = _placeholders(a, fam)
    widened = shifted = 0
    for i in range(min(len(a), len(b))):
        if nz.rows_equal(a[i], b[i]):
            continue
        cells = _cells(name, i, a[i], b[i], registry, i in old_ph)
        if not cells:
            continue
        e["cells"].extend(cells)
        res.changed_rows += 1
        if len(b[i]) > len(a[i]):
            widened += 1
            if nz.rows_equal(a[i], b[i][:len(a[i])]):
                res.changed_rows -= 1  # only appended values: explained by the event
            elif inserted_inside(a[i], b[i]):
                shifted += 1
    for i in range(len(a), len(b)):
        e["rows_added"].append({"placeholder": i in new_ph, "row_index": i,
                                "values": [shown(v) for v in b[i]]})
    for i in range(len(b), len(a)):
        e["rows_removed"].append({"placeholder": i in old_ph, "row_index": i,
                                  "values": [shown(v) for v in a[i]]})
    res.rows_removed = len(e["rows_removed"])
    if not (e["cells"] or e["rows_added"] or e["rows_removed"]):
        return None
    old_w, new_w = e["old_max_columns"], e["new_max_columns"]
    if new_w < old_w:
        res.format_problem = (f"{name}: widest row went from {old_w} to {new_w} columns "
                              "(columns removed)")
    elif new_w > old_w:
        if widened and shifted / widened > SHIFT_MAX_SHARE:
            res.format_problem = (f"{name}: {shifted} of {widened} wider rows equal the old "
                                  "row with columns inserted before the end (columns shifted)")
        else:
            res.event = {"file": name, "new_max_columns": new_w, "old_max_columns": old_w,
                         "type": "columns_appended"}
            _compact_appended(e, old_w)
    return res


def _compact_appended(e: dict, old_w: int) -> None:
    """Values of appended columns (index at or past the old widest row) are
    summarized per column as their most common value and how many rows have
    it; only rows with another value stay listed as cells (DECISIONS D50).
    Lossless: every row that gained the column either has the common value
    or is listed."""
    groups: dict[int, list[dict]] = {}
    for c in e["cells"]:
        if c["column_index"] >= old_w and c["kind"] == "added":
            groups.setdefault(c["column_index"], []).append(c)
    if not groups:
        return
    drop = set()
    for index, cells in sorted(groups.items()):
        counts: dict[str, int] = {}
        for c in cells:
            counts[_canon(c["new"] or "")] = counts.get(_canon(c["new"] or ""), 0) + 1
        common = min(counts, key=lambda v: (-counts[v], v))
        e["appended_columns"].append({
            "column": cells[0]["column"], "column_index": index,
            "common_value": shown(common), "label_status": cells[0]["label_status"],
            "rows_with_column": len(cells), "rows_with_common_value": counts[common]})
        drop.update(id(c) for c in cells if _canon(c["new"] or "") == common)
    e["cells"] = [c for c in e["cells"] if id(c) not in drop]


def _positional(name: str, old: bytes | None, new: bytes | None, fam: Family
                ) -> FileResult | None:
    try:
        a = nz.table(old) if old is not None else []
        b = nz.table(new) if new is not None else []
    except nz.NotText:
        e = _entry(name, "changed", "positional", fam)
        return FileResult(e, format_problem=f"{name}: not UTF-8 text, cannot be compared by row")
    ka = [tuple(_canon(v) for v in r) for r in a]
    kb = [tuple(_canon(v) for v in r) for r in b]
    change = "added" if old is None else "removed" if new is None else "changed"
    e = _entry(name, change, "positional", fam)
    if old is not None:
        e["old_rows"], e["old_max_columns"] = len(a), _width(a)
        e["old_sha256"] = nz.sha256_text(nz.table_text(a))
    if new is not None:
        e["new_rows"], e["new_max_columns"] = len(b), _width(b)
        e["new_sha256"] = nz.sha256_text(nz.table_text(b))
    if old is None or new is None:
        # A whole list file added or removed: its rows would be a copy of the
        # upstream file, not a diff (CLAUDE.md section 3), so only counts and
        # hashes are kept (DECISIONS D49).
        e["values_withheld"] = "whole_file_added" if old is None else "whole_file_removed"
        return FileResult(e)
    matcher = difflib.SequenceMatcher(None, ka, kb, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        e["hunks"].append({
            "new_count": j2 - j1, "new_rows": [[shown(v) for v in r] for r in b[j1:j2]],
            "new_start": j1, "old_count": i2 - i1,
            "old_rows": [[shown(v) for v in r] for r in a[i1:i2]], "old_start": i1})
    if not e["hunks"]:
        return None
    return FileResult(e)


def diff_file(name: str, old: bytes | None, new: bytes | None, families: FamilyTable,
              registry: Registry) -> FileResult | None:
    fam = families.match(name)
    if fam is None:
        return _file_only(name, old, new)
    if fam.diff_mode == "keyed":
        return _keyed(name, old, new, fam, registry)
    return _positional(name, old, new, fam)


def diff_snapshots(old: Snapshot, new: Snapshot, families: FamilyTable, registry: Registry,
                   *, mass_share_pct: float = 50.0, mass_min_rows: int = 20) -> PairDiff:
    out = PairDiff()
    names = sorted(set(old.files) | set(new.files))
    for snapshot in (old, new):
        if snapshot.prefetch:
            other = new if snapshot is old else old
            snapshot.prefetch({oid for n, oid in snapshot.files.items()
                               if other.files.get(n) != oid})
    for name in names:
        oid_a, oid_b = old.files.get(name), new.files.get(name)
        if oid_a is not None and oid_a == oid_b:
            continue
        res = diff_file(name, old.read(name) if oid_a else None,
                        new.read(name) if oid_b else None, families, registry)
        if res is None:
            continue
        out.files.append(res.entry)
        if res.format_problem:
            out.format_problems.append(res.format_problem)
        if res.event:
            out.events.append(res.event)
        if res.entry["diff_mode"] == "keyed" and res.entry["change"] == "changed":
            if res.rows_removed:
                out.keyed_rows_removed.append((name, res.rows_removed))
            old_rows = res.entry["old_rows"] or 0
            if old_rows >= mass_min_rows:
                pct = round(100.0 * res.changed_rows / old_rows, 1)
                if pct > mass_share_pct:
                    out.mass_changes.append((name, pct, res.changed_rows, old_rows))
    files = out.files
    keyed = [f for f in files if f["diff_mode"] == "keyed"]
    out.summary = {
        "appended_values": sum(a["rows_with_column"] for f in files
                               for a in f["appended_columns"]),
        "cells_changed": sum(len(f["cells"]) for f in files),
        "files_added": sum(1 for f in files if f["change"] == "added"),
        "files_changed": sum(1 for f in files if f["change"] == "changed"),
        "files_compared": len(names),
        "files_removed": sum(1 for f in files if f["change"] == "removed"),
        "hunks": sum(len(f["hunks"]) for f in files),
        "rows_added": sum(len(f["rows_added"]) for f in keyed),
        "rows_removed": sum(len(f["rows_removed"]) for f in keyed),
    }
    return out
