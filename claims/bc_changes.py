"""Claim producers for bc-changes. Every number in README.md and docs/ that
comes from an output is produced here from the committed files."""

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def _json(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def _yaml(rel: str):
    return yaml.safe_load((ROOT / rel).read_text(encoding="utf-8")) or {}


def family_count() -> str:
    return str(len(_json("labels/file_families.json")["families"]))


def keyed_family_count() -> str:
    fams = _json("labels/file_families.json")["families"]
    return str(sum(1 for f in fams if f["diff_mode"] == "keyed"))


def positional_family_count() -> str:
    fams = _json("labels/file_families.json")["families"]
    return str(sum(1 for f in fams if f["diff_mode"] == "positional"))


def confirmed_label_count() -> str:
    cols = _json("labels/columns.json")["columns"]
    return str(sum(1 for c in cols if c["status"] == "confirmed"))


def release_date_entries() -> str:
    return str(len(_yaml("data/release_dates.yml").get("entries") or []))


def lag_n() -> str:
    return str(_json("lag/lag.json")["stats"]["n"])


def lag_min_n() -> str:
    return str(_json("lag/lag.json")["min_n_for_forecast"])


def published_pairs() -> str:
    pairs = _json("changes/index.json")["pairs"]
    return str(sum(1 for p in pairs if p["status"] == "published"))


def folder_alias_count() -> str:
    return str(len(_yaml("data/folder_aliases.yml").get("aliases") or []))


CLAIMS = {
    "family-count": family_count,
    "keyed-family-count": keyed_family_count,
    "positional-family-count": positional_family_count,
    "confirmed-label-count": confirmed_label_count,
    "release-date-entries": release_date_entries,
    "lag-n": lag_n,
    "lag-min-n": lag_min_n,
    "published-pairs": published_pairs,
    "folder-alias-count": folder_alias_count,
}
