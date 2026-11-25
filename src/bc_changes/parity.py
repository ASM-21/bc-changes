"""Parity: what is in the ahead region's data but not in the behind region's.

Scope (spec section 6, DECISIONS D7, D12, D37):
- A gap can mean the behind region has not shipped the content, or that the
  behind region's source data is stale. The report cannot tell which, so
  every report carries both data versions, both commits and both commit
  dates, and the fixed staleness note below.
- Grouped by entity for units, forms and enemies (bc-dataset's ID scheme);
  stage and map files stay by file, since bc-dataset defines no stage_id.
- Row-level comparison only for keyed files. Positional and file_only files
  are compared as whole files.
- Placeholder rows (family rule, single-source) are not counted as present.
- A cell where only one region's row has the column (its file is wider) is
  counted apart from a cell where both regions have a value and the values
  differ, because a missing column is a format difference, not a regional
  value (docs/AUDIT.md).
- Names for content only in the ahead region come from the ahead region's
  names file, in that region's language.
"""

from __future__ import annotations

from pathlib import Path

from bc_changes import normalize as nz
from bc_changes.diff import shown
from bc_changes.entity import Names, entity_for, named, unit_id_of_file
from bc_changes.fetch import Snapshot
from bc_changes.key import FamilyTable
from bc_changes.label import Registry
from bc_changes.output import detail_files

SCHEMA_VERSION = "1.0.0"

STALENESS_NOTE = (
    "Rows and files listed here are in {a_region} data {a_version} (folder {a_folder}, "
    "upstream commit {a_commit}, committed {a_date}) but not in {b_region} data {b_version} "
    "(folder {b_folder}, upstream commit {b_commit}, committed {b_date}). A gap means one of "
    "two things, and this report cannot tell which: the {b_region} game has not received it "
    "yet, or the {b_region} data in the source repository is older than the {b_region} game. "
    "{date_note} Rows that are exact "
    "copies of a family's placeholder row are left out; that rule rests on one source."
)


def _rows_of(name: str, data: bytes) -> int:
    try:
        if name.lower().endswith(".csv"):
            return len(nz.table(data))
        return len(nz.text_lines(data))
    except nz.NotText:
        return 0


def staleness_note(ahead: Snapshot, behind: Snapshot) -> str:
    def c(s: Snapshot) -> str:
        return s.commit[:7] if s.commit else "none (local folder)"

    def d(s: Snapshot) -> str:
        if not s.commit_date_utc:
            return "unknown"
        if s.date_kind == "commit_read":  # live source: the date of the commit read (D67)
            return f"{s.commit_date_utc[:10]} or earlier"
        return s.commit_date_utc[:10]

    if "commit_read" in (ahead.date_kind, behind.date_kind):
        note = ("A date marked \"or earlier\" is the date of the commit read from the live "
                "source: the data was uploaded then or earlier. No date here is a release date.")
    else:
        note = "Commit dates are when the data was uploaded, not release dates."
    return STALENESS_NOTE.format(
        date_note=note, a_region=ahead.region, a_version=ahead.version, a_folder=ahead.folder,
        a_commit=c(ahead),
        a_date=d(ahead), b_region=behind.region, b_version=behind.version,
        b_folder=behind.folder, b_commit=c(behind), b_date=d(behind))


def _both(cell: dict) -> bool:
    """True when both regions have a value in this cell (they differ)."""
    return cell["ahead_value"] is not None and cell["behind_value"] is not None


def _same_text(name: str, a: bytes, b: bytes) -> bool:
    if nz.file_digest(name, a) == nz.file_digest(name, b):
        return True
    if name.lower().endswith(".csv"):
        try:
            ta, tb = nz.table(a), nz.table(b)
            return len(ta) == len(tb) and all(nz.rows_equal(x, y)
                                              for x, y in zip(ta, tb, strict=True))
        except nz.NotText:
            return False
    return False


def compare(ahead: Snapshot, behind: Snapshot, families: FamilyTable, registry: Registry,
            source: dict, names: Names | None = None) -> dict:
    """Full parity report, with row-level lists inside `files_rows_differ`."""
    names = names or Names(ahead.region)
    only_a, only_b, content, rows_files = [], [], [], []
    units: dict[int, list[str]] = {}
    forms, enemies = [], []
    rows_b = placeholders = 0
    for snapshot, other in ((ahead, behind), (behind, ahead)):
        if snapshot.prefetch:
            snapshot.prefetch({oid for n, oid in snapshot.files.items()
                               if other.files.get(n) != oid})
    for name in sorted(set(ahead.files) | set(behind.files)):
        fam = families.match(name)
        mode = fam.diff_mode if fam else "file_only"
        kind = fam.entity_kind if fam else None
        in_a, in_b = name in ahead.files, name in behind.files
        if in_a and not in_b:
            only_a.append({"diff_mode": mode, "file": name,
                           "rows": _rows_of(name, ahead.read(name))})
            uid = unit_id_of_file(name) if kind == "unit_form_by_file" else None
            if uid is not None:
                units.setdefault(uid, []).append(f"{name} only in {ahead.region}")
            continue
        if in_b and not in_a:
            only_b.append({"diff_mode": mode, "file": name,
                           "rows": _rows_of(name, behind.read(name))})
            continue
        if ahead.files[name] == behind.files[name]:
            continue
        data_a, data_b = ahead.read(name), behind.read(name)
        if mode != "keyed":
            if not _same_text(name, data_a, data_b):
                content.append({"diff_mode": mode, "file": name})
            continue
        try:
            ta, tb = nz.table(data_a), nz.table(data_b)
        except nz.NotText:
            content.append({"diff_mode": "file_only", "file": name})
            continue
        ph = set()
        t = fam.placeholder_template_row
        if t is not None and t < len(ta) and ta[t]:
            ph = {i for i, r in enumerate(ta) if i != t and nz.rows_equal(r, ta[t])}
        extra, cells = [], []
        for i in range(len(tb), len(ta)):
            if i in ph:
                placeholders += 1
                continue
            extra.append({"row_index": i, "values": [shown(v) for v in ta[i]]})
            ent = entity_for(kind, name, i)
            if ent is None:
                continue
            if ent["type"] == "enemy":
                enemies.append({"enemy_id": ent["enemy_id"], "name": names.name(ent)})
            elif ent["type"] == "unit_form":
                forms.append({"form": ent["form"], "name": names.name(ent),
                              "unit_id": ent["unit_id"]})
            else:
                units.setdefault(ent["unit_id"], []).append(
                    f"{name} row {i} only in {ahead.region}")
        rows_b += max(0, len(tb) - len(ta))
        for i in range(min(len(ta), len(tb))):
            if nz.rows_equal(ta[i], tb[i]):
                continue
            for col in range(max(len(ta[i]), len(tb[i]))):
                va = ta[i][col] if col < len(ta[i]) else None
                vb = tb[i][col] if col < len(tb[i]) else None
                if va is not None and vb is not None and nz.values_equal(va, vb):
                    continue
                cells.append({"ahead_value": shown(va), "behind_value": shown(vb),
                              "column": registry.label(name, col).name, "column_index": col,
                              "row_index": i})
        if extra or cells:
            rows_files.append({"cells": cells, "diff_mode": mode, "file": name,
                               "rows_only_in_ahead": extra})
    return {
        "ahead": ahead.ref(),
        "basis": "derived",
        "behind": behind.ref(),
        "entities_only_in_ahead": {
            "enemies": sorted(enemies, key=lambda e: e["enemy_id"]),
            "forms": sorted(forms, key=lambda f: (f["unit_id"], f["form"])),
            "units": [{"evidence": sorted(ev), "name": names.unit_form(uid, 0),
                       "unit_id": uid} for uid, ev in sorted(units.items())],
        },
        "files_content_differs": content,
        "files_only_in_ahead": only_a,
        "files_only_in_behind": only_b,
        "files_rows_differ": rows_files,
        "names": names.meta(),
        "report_type": "parity",
        "schema_version": SCHEMA_VERSION,
        "source": source,
        "staleness_note": staleness_note(ahead, behind),
        "summary": {
            "cells_different": sum(_both(c) for f in rows_files for c in f["cells"]),
            "cells_one_side_only": sum(not _both(c) for f in rows_files for c in f["cells"]),
            "files_content_differs": len(content),
            "files_only_in_ahead": len(only_a),
            "files_only_in_behind": len(only_b),
            "placeholder_rows_excluded": placeholders,
            "rows_only_in_ahead": sum(len(f["rows_only_in_ahead"]) for f in rows_files),
            "rows_only_in_behind": rows_b,
        },
    }


def split(full: dict, base: str, families: FamilyTable, names: Names
          ) -> tuple[dict, dict[str, list[dict]]]:
    """(parity report without row values, {detail path: records})."""
    details: dict[str, list[dict]] = {}
    entries = []
    for f in full["files_rows_differ"]:
        fam = families.match(f["file"])
        kind = fam.entity_kind if fam else None
        records = [{"entity": named(entity_for(kind, f["file"], r["row_index"]), names),
                    "file": f["file"], "record": "row_only_in_ahead",
                    "row_index": r["row_index"], "values": r["values"]}
                   for r in f["rows_only_in_ahead"]]
        records += [{**c, "entity": named(entity_for(kind, f["file"], c["row_index"]), names),
                     "file": f["file"], "record": "value_differs"} for c in f["cells"]]
        paths = detail_files(base, f["file"], records)
        details.update(paths)
        entries.append({"counts": {"cells_different": sum(_both(c) for c in f["cells"]),
                                   "cells_one_side_only": sum(not _both(c) for c in f["cells"]),
                                   "rows_only_in_ahead": len(f["rows_only_in_ahead"])},
                        "detail_paths": sorted(paths), "diff_mode": f["diff_mode"],
                        "file": f["file"]})
    report = {k: v for k, v in full.items() if k != "files_rows_differ"}
    report["files_rows_differ"] = entries
    return report, details


def write(root: Path, full: dict, families: FamilyTable, names: Names) -> list[Path]:
    from bc_changes.output import write_details
    from bc_changes.report import parity_markdown
    from tools.stable_json import write_if_changed, write_text_if_changed

    stem = f"{full['ahead']['region']}_vs_{full['behind']['region']}"
    base = f"parity/{stem}"
    report, details = split(full, base, families, names)
    changed = write_details(root, base, details)
    if write_if_changed(root / f"{base}.json", report):
        changed.append(root / f"{base}.json")
    if write_text_if_changed(root / f"{base}.md", parity_markdown(full, f"{stem}.json",
                                                                  families, names)):
        changed.append(root / f"{base}.md")
    return changed
