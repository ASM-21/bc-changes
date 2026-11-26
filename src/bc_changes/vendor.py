"""Vendor slices of bc-dataset's outputs (CLAUDE.md section 8, DECISIONS D35, D39).

Two slices, each with its own provenance:

- labels/columns.json from bc-dataset's registry/columns.yml: every registry
  column that names one DataLocal file and one raw index, with its registry
  status. Only `confirmed` entries are ever applied (bc_changes.label).
- labels/names/<region>.json from bc-dataset's `names` table in a release zip
  (or an unpacked release folder): unit form names and enemy names, names
  only.

Inputs are read as data only. Checksums are compared with the values the
caller passes (from docs/inputs/bc-dataset/PROVENANCE.json or a release's
SHA256SUMS), and a mismatch stops the vendoring.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path

import yaml

SCHEMA_VERSION = "1.0.0"
DATASET_REPO = "https://github.com/ASM-21/bc-dataset"
REGION_LANG = {"en": "en", "jp": "ja", "kr": "ko", "tw": "tw"}


class VendorError(RuntimeError):
    """The input does not match what the vendoring expects."""


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def file_regex(raw_file: str) -> str | None:
    """`DataLocal/unitNNN.csv` -> `^unit[0-9]{3,}\\.csv$`; None for files
    outside DataLocal or entries naming several files."""
    if not raw_file or not raw_file.startswith("DataLocal/") or "|" in raw_file:
        return None
    name = raw_file.removeprefix("DataLocal/")
    if "/" in name or "<" in name:
        return None
    parts = [re.escape(p) for p in name.split("NNN")]
    return "^" + "[0-9]{3,}".join(parts) + "$"


def _source_text(src: dict) -> str:
    return f"{src.get('source')}: {src.get('path')}"


def columns_slice(registry_path: Path, *, source_commit: str, expected_sha256: str | None,
                  vendored_on: str, source_tag: str | None = None) -> dict:
    digest = sha256_file(registry_path)
    if expected_sha256 and digest != expected_sha256:
        raise VendorError(f"{registry_path}: sha256 {digest} does not match the expected "
                          f"{expected_sha256}")
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8")) or {}
    entries = []
    for col in data.get("columns") or []:
        regex = file_regex(col.get("raw_file") or "")
        index = col.get("raw_index")
        if regex is None or not isinstance(index, int) or isinstance(index, bool):
            continue
        transform = col.get("transform") or "raw"
        label = col["name"] if transform == "raw" else f"{col['name']}_raw"
        hib = col.get("higher_is_better")
        entries.append({
            "column_index": index,
            "file_regex": regex,
            "higher_is_better": str(hib).lower() if hib is not None else None,
            "label": label,
            "registry_name": col["name"],
            "registry_table": col.get("table"),
            "sources": [_source_text(s) for s in col.get("sources") or []],
            "status": col["status"],
            "transform": transform,
            "verification": col.get("verification"),
            "independence_unproven": bool(col.get("independence_unproven")),
        })
    entries.sort(key=lambda e: (e["file_regex"], e["column_index"], e["label"]))
    confirmed = sum(1 for e in entries if e["status"] == "confirmed")
    note = (f"Vendored from bc-dataset registry/columns.yml at commit {source_commit[:7]}. "
            f"{len(entries)} registry columns name one DataLocal file and one raw index; "
            f"{confirmed} have status confirmed. Only confirmed entries are applied as labels; "
            "every other column is shown as col_<index>, meaning not confirmed (DECISIONS D35).")
    return {
        "columns": entries,
        "provenance": {"note": note, "sha256": digest, "source_commit": source_commit,
                       "source_repo": DATASET_REPO, "source_tag": source_tag,
                       "vendored_on": vendored_on},
        "schema_version": SCHEMA_VERSION,
    }


UNIT_FILE = "DataLocal/unitNNN.csv"
UNIT_STATS_TABLE = "unit_form_stats"


def unit_rule_slice(registry_path: Path, *, source_commit: str, expected_sha256: str | None,
                    vendored_on: str, source_tag: str | None = None) -> dict:
    """labels/unit_rule.json: the values bc-dataset publishes for a unit form, which its
    placeholder rule compares with unit 0's (bc-dataset D-61, D-66; DECISIONS D73): the
    stat columns of `unit_form_stats` read from one raw index of `unitNNN.csv`, with their
    transforms, and the unit abilities with their rules and parameters."""
    digest = sha256_file(registry_path)
    if expected_sha256 and digest != expected_sha256:
        raise VendorError(f"{registry_path}: sha256 {digest} does not match the expected "
                          f"{expected_sha256}")
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8")) or {}
    stats = [{"name": c["name"], "raw_index": c["raw_index"],
              "transform": c.get("transform") or "raw"}
             for c in data.get("columns") or []
             if c.get("table") == UNIT_STATS_TABLE and c.get("raw_file") == UNIT_FILE
             and isinstance(c.get("raw_index"), int) and not isinstance(c["raw_index"], bool)]
    allowed = {"raw", "x2", "flag"}
    if not stats or any(c["transform"] not in allowed for c in stats):
        raise VendorError(f"{registry_path}: unit stat columns missing or with a transform "
                          f"other than {sorted(allowed)}")
    abilities = []
    for ab in data.get("abilities") or []:
        params = {}
        for name, spec in (ab.get("params") or {}).items():
            if spec.get("transform", "raw") not in ("raw", "div4"):
                raise VendorError(f"ability {ab['ability']}: parameter transform "
                                  f"{spec.get('transform')!r} is not raw or div4")
            params[name] = {"raw_index": spec["raw_index"],
                            "transform": spec.get("transform", "raw")}
        when = ab.get("when")
        abilities.append({
            "ability": ab["ability"], "kind": ab["kind"], "params": params,
            "present": {"raw_index": ab["present"]["raw_index"], "rule": ab["present"]["rule"]},
            "when": ({"raw_index": when["raw_index"], "rule": when["rule"]} if when else None),
        })
    note = (f"Vendored from bc-dataset registry/columns.yml at commit {source_commit[:7]}: "
            f"{len(stats)} stat columns of unitNNN.csv and {len(abilities)} unit abilities, "
            "the values bc-dataset publishes for a form. Used only to tell stand-in units "
            "(DECISIONS D73); no value is relabeled with them.")
    return {
        "abilities": abilities,
        "provenance": {"note": note, "sha256": digest, "source_commit": source_commit,
                       "source_repo": DATASET_REPO, "source_tag": source_tag,
                       "vendored_on": vendored_on},
        "schema_version": SCHEMA_VERSION,
        "stat_columns": stats,
    }


def _read_names_rows(release: Path) -> list[dict]:
    """Rows of the names table from a release zip or an unpacked release folder."""
    if release.is_file():
        with zipfile.ZipFile(release) as zf:
            members = {Path(n).as_posix(): n for n in zf.namelist()}
            for want in ("csv/names.csv",):
                hit = next((m for k, m in members.items() if k.endswith(want)), None)
                if hit:
                    text = zf.read(hit).decode("utf-8")
                    return list(csv.DictReader(io.StringIO(text)))
        raise VendorError(f"{release}: no csv/names.csv in the zip")
    path = release / "csv" / "names.csv"
    if not path.exists():
        raise VendorError(f"{release}: no csv/names.csv")
    return list(csv.DictReader(io.StringIO(path.read_text(encoding="utf-8"))))


def _opt_int(text: str) -> int | None:
    text = (text or "").strip()
    return int(text) if text else None


def names_slice(release: Path, region: str, *, source_commit: str, asset_name: str,
                expected_sha256: str | None, vendored_on: str, published: bool,
                audited: bool, registry_status: str, verification: str) -> dict:
    digest = sha256_file(release) if release.is_file() else None
    if expected_sha256 and digest != expected_sha256:
        raise VendorError(f"{release}: sha256 {digest} does not match the expected "
                          f"{expected_sha256}")
    rows = _read_names_rows(release)
    units: dict[int, dict[int, str]] = {}
    enemies: dict[int, str] = {}
    versions, langs = set(), set()
    for row in rows:
        if row.get("region") != region:
            raise VendorError(f"names row for region {row.get('region')!r} in the {region} file")
        versions.add(row["game_version"])
        langs.add(row["lang"])
        name = row["name"]
        if row["entity_type"] == "unit_form":
            units.setdefault(int(row["unit_id"]), {})[int(row["form"])] = name
        elif row["entity_type"] == "enemy":
            enemies[int(row["enemy_id"])] = name
        elif row["entity_type"] == "stage":
            continue  # stage names are not used: stage files are not grouped by stage_id yet
        else:
            raise VendorError(f"unknown entity_type {row['entity_type']!r}")
        if row["entity_type"] == "unit_form" and _opt_int(row.get("enemy_id")) is not None:
            raise VendorError("unit_form row with an enemy_id")
    if len(versions) != 1 or len(langs) != 1:
        raise VendorError(f"expected one game_version and one lang, got {versions} {langs}")
    unit_lists = {}
    for uid, forms in sorted(units.items()):
        width = max(forms) + 1
        unit_lists[str(uid)] = [forms.get(i) for i in range(width)]
    return {
        "enemies": {str(k): v for k, v in sorted(enemies.items())},
        "game_version": versions.pop(),
        "lang": langs.pop(),
        "provenance": {
            "asset_name": asset_name, "asset_sha256": digest, "audited": audited,
            "note": ("Names only, from bc-dataset's names table (DECISIONS D39). "
                     + ("" if published else "Read from a dry-run release that is not "
                        "published. ")
                     + ("" if audited else "bc-dataset's Stage 3 audit had not finished.")
                     ).strip(),
            "published": published, "source_commit": source_commit,
            "source_repo": DATASET_REPO, "vendored_on": vendored_on,
        },
        "region": region,
        "schema_version": SCHEMA_VERSION,
        "status": {"registry_status": registry_status, "verification": verification},
        "units": unit_lists,
    }


def name_status(registry_path: Path) -> tuple[str, str]:
    """Registry status and suite label of the names column."""
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8")) or {}
    for col in data.get("columns") or []:
        if col.get("table") == "names" and col.get("name") == "name":
            return col["status"], col.get("verification") or "unverified"
    return "unverified", "unverified"


def keep_date_if_unchanged(path: Path, data: dict) -> dict:
    """Keep the existing file's provenance.vendored_on when nothing else would
    change, so a no-op vendor run changes no bytes and rebuilds nothing
    (DECISIONS D61)."""
    if not path.exists():
        return data
    try:
        old = json.loads(path.read_text(encoding="utf-8"))
        old_date = old["provenance"]["vendored_on"]
    except (ValueError, KeyError, TypeError):
        return data
    candidate = {**data, "provenance": {**data["provenance"], "vendored_on": old_date}}
    return candidate if candidate == old else data


def load_provenance(inputs: Path) -> dict:
    return json.loads((inputs / "PROVENANCE.json").read_text(encoding="utf-8"))
