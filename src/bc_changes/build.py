"""Build version pairs with sanity gates, and write outputs (CLAUDE.md A7).

Gates, per pair:
- failed (not built): a version has commits whose DataLocal content differs
  after normalization (D3); a format change in any file (D4, D25).
- held (built, not published): a keyed file changed in more than the allowed
  share of its rows, or lost rows (D6, D25), unless every such file has an
  entry in data/accepted_mass_changes.yml.
- published: written to changes/<region>/<from>__<to>.json and .md.

Held and failed pairs carry a stable failure key for tools/gh_issue.py. The
workflow that opens issues is M3. Writing never deletes an earlier report, so
a failed rebuild keeps the last good output.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from bc_changes import normalize as nz
from bc_changes.diff import diff_snapshots
from bc_changes.fetch import GitHistory, Snapshot, VersionHistory, ordered
from bc_changes.key import FamilyTable
from bc_changes.label import Registry
from bc_changes.report import change_markdown
from bc_changes.versions import version_key

SCHEMA_VERSION = "1.0.0"
DEFAULT_MASS_SHARE_PCT = 50.0
DEFAULT_MASS_MIN_ROWS = 20


@dataclass
class Context:
    families: FamilyTable
    registry: Registry
    accepted: list[dict[str, Any]]
    source_name: str = "BCData"
    repo_url: str = ""
    mass_share_pct: float = DEFAULT_MASS_SHARE_PCT
    mass_min_rows: int = DEFAULT_MASS_MIN_ROWS

    @classmethod
    def load(cls, root: Path, repo_url: str = "") -> Context:
        accepted = yaml.safe_load((root / "data" / "accepted_mass_changes.yml")
                                  .read_text(encoding="utf-8")) or {}
        return cls(FamilyTable.load(root / "labels" / "file_families.json"),
                   Registry.load(root / "labels" / "columns.json"),
                   accepted.get("entries") or [], repo_url=repo_url)

    def source(self) -> dict:
        return {"name": self.source_name, "repo_url": self.repo_url, "scope": "DataLocal"}

    def accepted_for(self, region: str, old: str, new: str, file: str) -> dict | None:
        for entry in self.accepted:
            if (entry["region"], entry["from_version"], entry["to_version"],
                    entry["file"]) == (region, old, new, file):
                return entry
        return None


@dataclass
class Outcome:
    region: str
    from_version: str
    to_version: str
    status: str  # published, held or failed
    reasons: list[str] = field(default_factory=list)
    failure_key: str | None = None
    report: dict | None = None

    @property
    def stem(self) -> str:
        return f"{self.from_version}__{self.to_version}"


def build_pair(old: Snapshot, new: Snapshot, ctx: Context,
               version_problems: dict[tuple[str, str], str] | None = None) -> Outcome:
    region = new.region
    out = Outcome(region, old.version, new.version, "published")
    pair = f"{region}/{out.stem}"
    problems = version_problems or {}
    bad = [problems[k] for k in ((region, old.version), (region, new.version)) if k in problems]
    if bad:
        out.status, out.reasons = "failed", bad
        out.failure_key = f"repeat-commit/{pair}"
        return out
    d = diff_snapshots(old, new, ctx.families, ctx.registry, mass_share_pct=ctx.mass_share_pct,
                       mass_min_rows=ctx.mass_min_rows)
    if d.format_problems:
        out.status, out.reasons = "failed", sorted(d.format_problems)
        out.failure_key = f"format-change/{pair}"
        return out
    accepted, held = [], []
    for name, pct, _changed, _rows in d.mass_changes:
        entry = ctx.accepted_for(region, old.version, new.version, name)
        if entry is None:
            held.append(f"{name}: {pct}% of rows changed, above the {ctx.mass_share_pct}% "
                        "limit.")
        else:
            accepted.append({"changed_rows_pct": pct, "file": name, "reason": entry["reason"],
                             "reviewed_by": entry["reviewed_by"]})
    for name, count in d.keyed_rows_removed:
        if ctx.accepted_for(region, old.version, new.version, name) is None:
            held.append(f"{name}: {count} rows removed from a row-keyed file.")
    if held:
        out.status, out.reasons = "held", sorted(held)
        out.failure_key = f"held/{pair}"
        return out
    out.report = {
        "accepted_mass_changes": accepted,
        "basis": "derived",
        "events": d.events,
        "files": d.files,
        "from": old.ref(),
        "labels": {"confirmed_columns": ctx.registry.confirmed_count,
                   "registry_note": ctx.registry.note},
        "normalization": list(nz.STEPS),
        "region": region,
        "report_type": "version_change",
        "schema_version": SCHEMA_VERSION,
        "source": ctx.source(),
        "summary": d.summary,
        "to": new.ref(),
    }
    return out


def version_problems(git: GitHistory, histories: dict[tuple[str, str], VersionHistory],
                     ctx: Context, region: str | None = None) -> dict[tuple[str, str], str]:
    """D3, D32: a version with several DataLocal trees must have the same
    content after normalization in every file the trees share, and no file
    may disappear from it."""
    found = {}
    for key, hist in sorted(histories.items()):
        if region and key[0] != region or len(hist.trees) < 2:
            continue
        final = git.snapshot(hist)
        for seen in hist.trees[:-1]:
            d = diff_snapshots(git.snapshot(hist, seen.tree), final, ctx.families, ctx.registry)
            # Files only in the later tree are a split upload finishing (D32);
            # anything else means the same version changed content.
            conflicts = [f for f in d.files if f["change"] != "added"]
            if conflicts:
                found[key] = (f"{key[0]} {key[1]}: commit {seen.first_commit[:7]} and commit "
                              f"{hist.last_commit[:7]} hold different content in "
                              f"{len(conflicts)} files after normalization.")
                break
    return found


def build_region(git: GitHistory, histories: dict[tuple[str, str], VersionHistory],
                 region: str, ctx: Context, problems: dict[tuple[str, str], str]
                 ) -> list[Outcome]:
    versions = ordered(histories, region)
    outcomes = []
    for older, newer in zip(versions, versions[1:], strict=False):
        outcomes.append(build_pair(git.snapshot(older), git.snapshot(newer), ctx, problems))
    return outcomes


def index_entry(o: Outcome) -> dict:
    published = o.status == "published"
    summary = o.report["summary"] if published else None
    return {
        "cells_changed": summary["cells_changed"] if summary else None,
        "failure_key": o.failure_key,
        "files_changed": (summary["files_added"] + summary["files_removed"]
                          + summary["files_changed"]) if summary else None,
        "from_version": o.from_version,
        "json_path": f"changes/{o.region}/{o.stem}.json" if published else None,
        "md_path": f"changes/{o.region}/{o.stem}.md" if published else None,
        "reasons": o.reasons,
        "region": o.region,
        "status": o.status,
        "to_version": o.to_version,
    }


def write_outputs(root: Path, outcomes: list[Outcome], repo_url: str) -> list[Path]:
    """Write published reports and changes/index.json. Returns changed paths."""
    from tools.stable_json import write_if_changed, write_text_if_changed

    changed = []
    for o in outcomes:
        if o.status != "published":
            continue
        base = root / "changes" / o.region
        if write_if_changed(base / f"{o.stem}.json", o.report):
            changed.append(base / f"{o.stem}.json")
        md = change_markdown(o.report, f"{o.stem}.json")
        if write_text_if_changed(base / f"{o.stem}.md", md):
            changed.append(base / f"{o.stem}.md")
    entries = sorted((index_entry(o) for o in outcomes),
                     key=lambda e: (e["region"], version_key(e["from_version"]),
                                    version_key(e["to_version"])))
    index = {"pairs": entries, "schema_version": SCHEMA_VERSION, "source_repo_url": repo_url}
    if write_if_changed(root / "changes" / "index.json", index):
        changed.append(root / "changes" / "index.json")
    return changed
