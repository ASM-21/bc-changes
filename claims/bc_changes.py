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


# ---- M4: README and docs numbers -------------------------------------------

def _pairs() -> list[dict]:
    return _json("changes/index.json")["pairs"]


def held_pairs() -> str:
    return str(sum(1 for p in _pairs() if p["status"] == "held"))


def failed_pairs() -> str:
    return str(sum(1 for p in _pairs() if p["status"] == "failed"))


def pairs_total() -> str:
    return str(len(_pairs()))


def coverage() -> str:
    from bc_changes.versions import version_key

    parts = []
    for region in ("en", "jp", "kr", "tw"):
        vs = sorted({v for p in _pairs() if p["region"] == region
                     for v in (p["from_version"], p["to_version"])}, key=version_key)
        if vs:
            parts.append(f"{region.upper()} {vs[0]} to {vs[-1]}")
    return ", ".join(parts)


def _parity() -> dict:
    return _json("parity/jp_vs_en.json")


def parity_versions() -> str:
    p = _parity()
    return (f"JP {p['ahead']['game_version']} (uploaded {p['ahead']['commit_date_utc'][:10]}) "
            f"versus EN {p['behind']['game_version']} (uploaded "
            f"{p['behind']['commit_date_utc'][:10]})")


def parity_units() -> str:
    return str(len(_parity()["entities_only_in_ahead"]["units"]))


def parity_forms() -> str:
    return str(len(_parity()["entities_only_in_ahead"]["forms"]))


def parity_enemies() -> str:
    return str(len(_parity()["entities_only_in_ahead"]["enemies"]))


def parity_cells() -> str:
    return str(_parity()["summary"]["cells_different"])


def parity_cells_one_side() -> str:
    return str(_parity()["summary"]["cells_one_side_only"])


def vendored_label_count() -> str:
    return str(len(_json("labels/columns.json")["columns"]))


def names_versions() -> str:
    parts = []
    for region in ("en", "jp", "kr", "tw"):
        path = ROOT / "labels" / "names" / f"{region}.json"
        if path.exists():
            parts.append(f"{region.upper()} {json.loads(path.read_text())['game_version']}")
    return ", ".join(parts)


def upstream_head() -> str:
    head = _json("changes/index.json")["source"]["head_commit"]
    return head[:7] if head else "(none)"


def _newest_en() -> dict:
    from bc_changes.versions import version_key

    pub = [p for p in _pairs() if p["region"] == "en" and p["status"] == "published"]
    return max(pub, key=lambda p: version_key(p["to_version"]))


def readme_example() -> str:
    """The summary and new-content tables of the newest EN report, as written."""
    p = _newest_en()
    md = (ROOT / p["md_path"]).read_text(encoding="utf-8")
    start = md.index("## Summary")
    end = md.index("## Format events") if "## Format events" in md else md.index("---")
    body = md[start:end].strip().replace("## ", "#### ")
    return f"\n\nFrom [{p['md_path']}]({p['md_path']}):\n\n{body}\n\n"


def accuracy_counts() -> str:
    text = (ROOT / "docs" / "ACCURACY.md").read_text(encoding="utf-8")
    table = text.split("## Status table", 1)[1].split("\n## ", 1)[0]
    counts = {"verified-in-game": 0, "cross-checked": 0, "cross-checked*": 0, "single-source": 0,
              "unverified": 0}
    for line in table.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) > 2 and cells[1] in counts:
            counts[cells[1]] += 1
    return ", ".join(f"{k} {v}" for k, v in counts.items())


CLAIMS.update({
    "held-pairs": held_pairs,
    "failed-pairs": failed_pairs,
    "pairs-total": pairs_total,
    "coverage": coverage,
    "parity-versions": parity_versions,
    "parity-units": parity_units,
    "parity-forms": parity_forms,
    "parity-enemies": parity_enemies,
    "parity-cells": parity_cells,
    "parity-cells-one-side": parity_cells_one_side,
    "vendored-label-count": vendored_label_count,
    "names-versions": names_versions,
    "upstream-head": upstream_head,
    "readme-example": readme_example,
    "accuracy-counts": accuracy_counts,
})


# ---- release dates and lag ---------------------------------------------------

def lag_summary() -> str:
    lag = _json("lag/lag.json")
    s = lag["stats"]
    if not s["n"]:
        return "no lag statistics (n is 0)"
    return (f"median {s['median_days']} days, shortest {s['min_days']}, longest "
            f"{s['max_days']}, n = {s['n']}")


def lag_forecast() -> str:
    f = _json("lag/lag.json")["forecast"]
    if f["shown"]:
        return f"EN {f['game_version']} around {f['predicted_behind_date']} (modeled)"
    return f"hidden: {f['reason']}"


def release_date_range() -> str:
    from bc_changes.versions import version_key

    entries = _yaml("data/release_dates.yml").get("entries") or []
    vs = sorted({e["game_version"] for e in entries}, key=version_key)
    return f"{vs[0]} to {vs[-1]}" if vs else "none"


CLAIMS.update({
    "lag-summary": lag_summary,
    "lag-forecast": lag_forecast,
    "release-date-range": release_date_range,
})
