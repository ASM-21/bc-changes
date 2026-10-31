"""Turn a full in-memory diff into the committed outputs (DECISIONS D49, D50).

A pair's report is written as:
- `changes/<region>/<from>__<to>.json`: header, summary, new and removed
  content by ID and name, and one entry per changed file with counts and
  hashes. No row-level values.
- `changes/<region>/<from>__<to>/<file>.jsonl`: the row-level records of
  one file (changed values, added and removed rows, changed runs), one JSON
  object per line. A file's records are split into numbered parts
  (`<file>.part1.jsonl`, ...) when they would pass DETAIL_MAX_BYTES, so no
  committed data file passes ship-check's size limit. The first line of
  every detail file is a header record with the schema_version.
- `changes/<region>/<from>__<to>.md`: the Markdown report (bc_changes.report).

Parity is written the same way under `parity/`.
"""

from __future__ import annotations

from pathlib import Path

from bc_changes.entity import Names, entity_for, named, unit_id_of_file
from bc_changes.key import FamilyTable

DETAIL_MAX_BYTES = 192 * 1024
SCHEMA_VERSION = "1.0.0"


def _kind(families: FamilyTable, file: str) -> str | None:
    fam = families.match(file)
    return fam.entity_kind if fam else None


def detail_records(entry: dict, families: FamilyTable, names: Names) -> list[dict]:
    """Row-level records of one file entry, in a fixed order."""
    file = entry["file"]
    kind = _kind(families, file)
    out = []
    for r in entry["rows_removed"]:
        out.append({"entity": named(entity_for(kind, file, r["row_index"]), names),
                    "file": file, "placeholder": r["placeholder"], "record": "row_removed",
                    "row_index": r["row_index"], "values": r["values"]})
    for r in entry["rows_added"]:
        out.append({"entity": named(entity_for(kind, file, r["row_index"]), names),
                    "file": file, "placeholder": r["placeholder"], "record": "row_added",
                    "row_index": r["row_index"], "values": r["values"]})
    for c in entry["cells"]:
        out.append({**c, "entity": named(entity_for(kind, file, c["row_index"]), names),
                    "file": file, "record": "cell"})
    for h in entry["hunks"]:
        out.append({**h, "file": file, "record": "hunk"})
    return out


def _split_parts(records: list[dict], max_bytes: int) -> list[list[dict]]:
    from tools.stable_json import dumps_line

    parts: list[list[dict]] = [[]]
    size = 0
    for rec in records:
        n = len(dumps_line(rec).encode("utf-8"))
        if parts[-1] and size + n > max_bytes:
            parts.append([])
            size = 0
        parts[-1].append(rec)
        size += n
    return parts


def detail_files(base: str, file: str, records: list[dict],
                 max_bytes: int = DETAIL_MAX_BYTES) -> dict[str, list[dict]]:
    """Repo-relative path -> records, for one file's detail."""
    if not records:
        return {}
    parts = _split_parts(records, max_bytes)
    n = len(parts)

    def header(i: int) -> dict:
        return {"file": file, "part": i, "parts": n, "record": "header",
                "schema_version": SCHEMA_VERSION}

    if n == 1:
        return {f"{base}/{file}.jsonl": [header(1), *parts[0]]}
    return {f"{base}/{file}.part{i}.jsonl": [header(i), *p]
            for i, p in enumerate(parts, start=1)}


def file_summary(entry: dict, paths: list[str]) -> dict:
    keep = ("change", "diff_mode", "family", "file", "key_independence_unproven", "key_status",
            "new_max_columns", "new_rows", "new_sha256", "old_max_columns", "old_rows",
            "old_sha256",
            "placeholder_status", "values_withheld", "appended_columns")
    out = {k: entry[k] for k in keep}
    out["counts"] = {"cells": len(entry["cells"]), "hunks": len(entry["hunks"]),
                     "rows_added": len(entry["rows_added"]),
                     "rows_removed": len(entry["rows_removed"])}
    out["detail_paths"] = paths
    return out


def _unit_row(uid: int, names: Names) -> dict:
    return {"name": names.unit_form(uid, 0), "unit_id": uid}


def content_of(files: list[dict], families: FamilyTable, names: Names) -> dict:
    """New and removed content by ID and name (spec section 5, layer 3).

    Units: a unit stats file added or removed, or a row added to or removed
    from a file keyed by unit_id. Forms: rows added to or removed from a unit
    stats file that exists on both sides. Enemies: rows added to or removed
    from the enemy table. Filled placeholders: enemy rows that were a
    placeholder copy and now hold other values. Placeholder rows are listed
    with placeholder true and are not counted as new content.
    """
    units_added: dict[int, list[str]] = {}
    units_removed: dict[int, list[str]] = {}
    forms_added, forms_removed, enemies_added, enemies_removed, filled = [], [], [], [], []
    for f in files:
        kind = _kind(families, f["file"])
        if kind == "unit_form_by_file":
            uid = unit_id_of_file(f["file"])
            if uid is None:
                continue
            if f["change"] == "added":
                units_added.setdefault(uid, []).append(f"{f['file']} added")
            elif f["change"] == "removed":
                units_removed.setdefault(uid, []).append(f"{f['file']} removed")
            else:
                for r in f["rows_added"]:
                    forms_added.append({"form": r["row_index"], "name":
                                        names.unit_form(uid, r["row_index"]), "unit_id": uid})
                for r in f["rows_removed"]:
                    forms_removed.append({"form": r["row_index"], "name":
                                          names.unit_form(uid, r["row_index"]), "unit_id": uid})
        elif kind == "unit_by_row":
            for r in f["rows_added"]:
                units_added.setdefault(r["row_index"], []).append(
                    f"{f['file']} row {r['row_index']} added")
            for r in f["rows_removed"]:
                units_removed.setdefault(r["row_index"], []).append(
                    f"{f['file']} row {r['row_index']} removed")
        elif kind == "enemy_by_row":
            for src, dest in ((f["rows_added"], enemies_added),
                              (f["rows_removed"], enemies_removed)):
                for r in src:
                    ent = entity_for(kind, f["file"], r["row_index"])
                    if ent is None:
                        continue
                    dest.append({"enemy_id": ent["enemy_id"], "name": names.name(ent),
                                 "placeholder": r["placeholder"]})
            rows = sorted({c["row_index"] for c in f["cells"] if c["filled_placeholder"]})
            for i in rows:
                ent = entity_for(kind, f["file"], i)
                if ent is not None:
                    filled.append({"enemy_id": ent["enemy_id"], "name": names.name(ent)})

    def units(found: dict[int, list[str]]) -> list[dict]:
        return [{**_unit_row(uid, names), "evidence": sorted(ev)}
                for uid, ev in sorted(found.items())]

    key_form = lambda r: (r["unit_id"], r["form"])  # noqa: E731
    key_enemy = lambda r: r["enemy_id"]  # noqa: E731
    return {
        "enemies_added": sorted(enemies_added, key=key_enemy),
        "enemies_removed": sorted(enemies_removed, key=key_enemy),
        "forms_added": sorted(forms_added, key=key_form),
        "forms_removed": sorted(forms_removed, key=key_form),
        "placeholders_filled": sorted(filled, key=key_enemy),
        "units_added": units(units_added),
        "units_removed": units(units_removed),
    }


def split(full: dict, base: str, families: FamilyTable, names: Names
          ) -> tuple[dict, dict[str, list[dict]]]:
    """(report without row values, {detail path: records}) for a full report."""
    details: dict[str, list[dict]] = {}
    entries = []
    for entry in full["files"]:
        paths = detail_files(base, entry["file"], detail_records(entry, families, names))
        details.update(paths)
        entries.append(file_summary(entry, sorted(paths, key=_part_order)))
    report = {k: v for k, v in full.items() if k != "files"}
    report["files"] = entries
    return report, details


def _part_order(path: str) -> tuple:
    stem = path.rsplit(".part", 1)
    if len(stem) == 2 and stem[1].removesuffix(".jsonl").isdigit():
        return (stem[0], int(stem[1].removesuffix(".jsonl")))
    return (path, 0)


def write_details(root: Path, base: str, details: dict[str, list[dict]]) -> list[Path]:
    """Write a pair's detail files and remove stale ones in its folder.
    Returns the paths that changed."""
    from tools.stable_json import write_jsonl_if_changed

    changed = []
    folder = root / base
    for rel, records in sorted(details.items()):
        if write_jsonl_if_changed(root / rel, records):
            changed.append(root / rel)
    if folder.is_dir():
        keep = {root / rel for rel in details}
        for path in sorted(folder.glob("*.jsonl")):
            if path not in keep:
                path.unlink()
                changed.append(path)
    return changed
