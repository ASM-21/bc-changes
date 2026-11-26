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


def upload_wording(side: dict) -> str:
    """Upload wording that matches a snapshot's `date_kind` (report format 8).
    first_commit_with_content (GitHub copy, D33): the commit that first held the
    files, so its date is the upload date. commit_read (Forgejo, D67): the commit
    a shallow live fetch read, which held the folder, so the upload was on that
    date or earlier. Any other kind is an error, never a guess."""
    date = (side.get("commit_date_utc") or "")[:10]
    kind = side.get("date_kind")
    if kind == "first_commit_with_content":
        return f"uploaded {date}" if date else "upload date unknown"
    if kind == "commit_read":
        return f"uploaded {date} or earlier" if date else "upload date unknown"
    raise ValueError(f"unknown date_kind {kind!r}")


def parity_versions() -> str:
    p = _parity()
    a, b = p["ahead"], p["behind"]
    return (f"{a['region'].upper()} {a['game_version']} ({upload_wording(a)}) "
            f"versus {b['region'].upper()} {b['game_version']} ({upload_wording(b)})")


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


def _starred() -> list[dict]:
    """Vendored columns bc-dataset labels cross-checked with independence not
    shown, read as cross-checked* (DECISIONS D59, D70)."""
    return [c for c in _json("labels/columns.json")["columns"]
            if c["verification"] == "cross-checked" and c.get("independence_unproven")]


def starred_label_count() -> str:
    return str(len(_starred()))


def _file_name(regex: str) -> str:
    """`^unit[0-9]{3,}\\.csv$` -> `unitNNN.csv`."""
    return regex.strip("^$").replace("[0-9]{3,}", "NNN").replace("\\.", ".")


def starred_label_columns() -> str:
    by_file: dict[str, list[int]] = {}
    for c in _starred():
        by_file.setdefault(_file_name(c["file_regex"]), []).append(c["column_index"])
    parts = []
    for name, idx in sorted(by_file.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        nums = [str(i) for i in sorted(idx)]
        listed = nums[0] if len(nums) == 1 else ", ".join(nums[:-1]) + " and " + nums[-1]
        parts.append(f"`{name}` column{'s' if len(nums) > 1 else ''} {listed}")
    return "; ".join(parts) if parts else "none"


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
    """The newest published EN pair that changed at least one file. A pair of two
    folders with the same files has an all-zero summary and shows nothing of what
    a report holds (DECISIONS D69)."""
    from bc_changes.versions import version_key

    pub = [p for p in _pairs() if p["region"] == "en" and p["status"] == "published"
           and p["files_changed"]]
    return max(pub, key=lambda p: version_key(p["to_version"]))


# Sections of a change report that the README example shows: the summary and the
# new and removed content (src/bc_changes/report.py writes them in this block).
EXAMPLE_SECTIONS = ("Summary", "New units", "New forms of existing units", "New enemies",
                    "Placeholder enemy rows filled", "Removed units", "Removed forms",
                    "Removed enemies")


def summary_and_content(md: str) -> str:
    """From `## Summary` to the first other section or the footer rule (a line
    that is only `---`), with headings demoted to `####`. Read line by line, so a
    table's `|---|` row is never taken for the footer rule (DECISIONS D69)."""
    lines = md.splitlines()
    out = []
    for line in lines[lines.index("## Summary"):]:
        if line.strip() == "---":
            break
        if line.startswith("## "):
            if line[3:] not in EXAMPLE_SECTIONS:
                break
            line = "##" + line
        out.append(line)
    body = "\n".join(out).strip()
    if "| Files compared |" not in body:
        raise ValueError("the report's summary table was not found")
    return body


def readme_example() -> str:
    """The summary and content tables of the newest EN report with a change."""
    p = _newest_en()
    md = (ROOT / p["md_path"]).read_text(encoding="utf-8")
    body = summary_and_content(md)
    return f"\n\nFrom [{p['md_path']}]({p['md_path']}):\n\n{body}\n\n"


def crosscheck_results() -> str:
    """One short result per filled wiki cross-check list (bc_changes.crosscheck)."""
    from bc_changes.crosscheck import run_all

    parts = []
    for r in run_all(ROOT):
        if r.status == "skipped":
            continue
        region, version = Path(r.path).stem.split("_", 1)
        label = f"{region.upper()} {version}"
        if r.status == "pending":
            parts.append(f"{label} pending (its report predates the current inputs)")
            continue
        text = f"{label} {r.status}, {r.matched} matched"
        if r.explained:
            text += f", {len(r.explained)} explained"
        parts.append(text)
    return "; ".join(parts) if parts else "no filled list"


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
    "coverage": coverage,
    "parity-versions": parity_versions,
    "parity-units": parity_units,
    "parity-forms": parity_forms,
    "parity-enemies": parity_enemies,
    "parity-cells": parity_cells,
    "parity-cells-one-side": parity_cells_one_side,
    "vendored-label-count": vendored_label_count,
    "starred-label-count": starred_label_count,
    "starred-label-columns": starred_label_columns,
    "names-versions": names_versions,
    "upstream-head": upstream_head,
    "readme-example": readme_example,
    "accuracy-counts": accuracy_counts,
    "crosscheck-results": crosscheck_results,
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


def release_date_regions() -> str:
    """The version range with a release date, per region (jp, en, kr, tw order),
    so one region's range is never stated for another."""
    from bc_changes.versions import version_key

    entries = _yaml("data/release_dates.yml").get("entries") or []
    parts = []
    for region in ("jp", "en", "kr", "tw"):
        vs = sorted({e["game_version"] for e in entries if e["region"] == region},
                    key=version_key)
        if vs:
            parts.append(f"{region.upper()} {vs[0]} to {vs[-1]}")
    return ", ".join(parts) if parts else "none"


CLAIMS.update({
    "release-date-regions": release_date_regions,
    "lag-summary": lag_summary,
    "lag-forecast": lag_forecast,
    "release-date-range": release_date_range,
})
