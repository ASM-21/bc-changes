"""Build version pairs with sanity gates, and write outputs (CLAUDE.md A7).

Gates, per pair:
- failed (not built): a version has commits whose DataLocal content differs
  after normalization (D3); a format change in any file (D4, D25).
- held (built, not published): a keyed file changed in more than the allowed
  share of its rows, or lost rows (D6, D25), unless every such file has an
  entry in data/accepted_mass_changes.yml.
- published: written to changes/<region>/<from>__<to>.json, .md and the
  detail folder (bc_changes.output).

Held and failed pairs carry a stable failure key for tools/gh_issue.py.
Writing never deletes an earlier report, so a failed rebuild keeps the last
good output.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from bc_changes import __version__
from bc_changes import normalize as nz
from bc_changes.diff import diff_snapshots
from bc_changes.entity import Names, entity_for
from bc_changes.fetch import GitHistory, Snapshot, VersionHistory
from bc_changes.key import FamilyTable
from bc_changes.label import Registry
from bc_changes.output import content_of, split, write_details
from bc_changes.report import change_markdown
from bc_changes.units import RuleError, UnitRule, UnitView, picture_book_changed_units

SCHEMA_VERSION = "1.0.0"
# Bump when the meaning or shape of written outputs changes, so every pair
# is rebuilt on the next run.
REPORT_FORMAT = "10"
DEFAULT_MASS_SHARE_PCT = 50.0
DEFAULT_MASS_MIN_ROWS = 20
# A report file above this size fails its pair instead of being written: the
# size limit for data files is 256 KB (tools/ship_check.toml, DECISIONS D49).
REPORT_MAX_BYTES = 248 * 1024
INPUT_FILES = ("labels/file_families.json", "labels/columns.json", "labels/unit_rule.json",
               "data/accepted_mass_changes.yml", "data/folder_aliases.yml")


class ReportTooLarge(RuntimeError):
    """A report would pass the size limit for one data file."""


@dataclass
class Context:
    families: FamilyTable
    registry: Registry
    accepted: list[dict[str, Any]]
    source_name: str = "BCData"
    repo_url: str = ""
    mass_share_pct: float = DEFAULT_MASS_SHARE_PCT
    mass_min_rows: int = DEFAULT_MASS_MIN_ROWS
    root: Path | None = None
    unit_rule: UnitRule = field(default_factory=UnitRule)
    _names: dict[str, Names] = field(default_factory=dict, repr=False)

    @classmethod
    def load(cls, root: Path, repo_url: str = "") -> Context:
        accepted = yaml.safe_load((root / "data" / "accepted_mass_changes.yml")
                                  .read_text(encoding="utf-8")) or {}
        return cls(FamilyTable.load(root / "labels" / "file_families.json"),
                   Registry.load(root / "labels" / "columns.json"),
                   accepted.get("entries") or [], repo_url=repo_url, root=root,
                   unit_rule=UnitRule.load(root / "labels" / "unit_rule.json"))

    def names(self, region: str) -> Names:
        if region not in self._names:
            self._names[region] = (Names.load(self.root / "labels" / "names", region)
                                   if self.root else Names(region))
        return self._names[region]

    def fingerprint(self, region: str, *extra_regions: str) -> str:
        """sha256 over every input that shapes a region's outputs, so a pair
        is rebuilt when any of them changes."""
        h = hashlib.sha256(f"format {REPORT_FORMAT} code {__version__}\n".encode())
        paths = [*INPUT_FILES, *(f"labels/names/{r}.json" for r in (region, *extra_regions))]
        for rel in paths if self.root else ():
            path = self.root / rel
            h.update(rel.encode() + b"\n")
            h.update(path.read_bytes() if path.exists() else b"(missing)")
        return h.hexdigest()

    def unit_view(self, snap: Snapshot) -> UnitView:
        """Form counts and stand-ins of one snapshot (D73, D74). The names half of the
        stand-in rule uses the region's names, which apply to its newest version only."""
        return UnitView(snap, self.unit_rule, self.names(snap.region))

    def source(self, snap: Snapshot | None = None) -> dict:
        """Source block for a report; the snapshot's own source when it has one."""
        name = (snap.source_name if snap else None) or self.source_name
        url = (snap.repo_url if snap else None) or self.repo_url
        return {"name": name, "repo_url": url, "scope": "DataLocal"}

    def labels_block(self) -> dict:
        prov = self.registry.provenance
        return {"confirmed_columns": self.registry.confirmed_count,
                "registry_note": self.registry.note,
                "registry_source_commit": prov.get("source_commit"),
                "vendored_columns": self.registry.vendored_count}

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
    report: dict | None = None  # full report, with row-level values
    from_commit: str | None = None
    to_commit: str | None = None
    inputs_sha256: str | None = None
    from_tree: str | None = None
    to_tree: str | None = None
    views: tuple | None = field(default=None, repr=False)  # (older, newer) UnitView

    @property
    def stem(self) -> str:
        return f"{self.from_version}__{self.to_version}"


def touched(files: list[dict], families: FamilyTable) -> dict:
    """Unit and enemy IDs with a listed change in this pair, for the site's
    search. Rows whose only change is an appended column holding that
    column's common value are not counted (see output.content_of)."""
    units, enemies = set(), set()
    for f in files:
        fam = families.match(f["file"])
        kind = fam.entity_kind if fam else None
        if kind is None:
            continue
        rows = ([r["row_index"] for r in f["rows_added"] + f["rows_removed"]]
                + [c["row_index"] for c in f["cells"]])
        if kind == "unit_form_by_file":
            ent = entity_for(kind, f["file"], 0)
            if ent is not None:
                units.add(ent["unit_id"])
            continue
        for i in rows:
            ent = entity_for(kind, f["file"], i)
            if ent is None:
                continue
            if ent["type"] == "enemy":
                enemies.add(ent["enemy_id"])
            else:
                units.add(ent["unit_id"])
    return {"enemy_ids": sorted(enemies), "unit_ids": sorted(units)}


def build_pair(old: Snapshot, new: Snapshot, ctx: Context,
               version_problems: dict[tuple[str, str], str] | None = None) -> Outcome:
    region = new.region
    out = Outcome(region, old.version, new.version, "published", from_commit=old.commit,
                  to_commit=new.commit, inputs_sha256=ctx.fingerprint(region),
                  from_tree=old.tree, to_tree=new.tree)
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
    names = ctx.names(region)
    views = (ctx.unit_view(old), ctx.unit_view(new))
    try:
        content = content_of(d.files, ctx.families, names, views,
                             picture_book_changed_units(*views, same_file_only=False))
        _label_units(d.files, ctx.families, views)
    except RuleError as exc:
        out.status, out.reasons = "failed", [str(exc)]
        out.failure_key = f"format-change/{pair}"
        return out
    out.views = views
    out.report = {
        "accepted_mass_changes": accepted,
        "basis": "derived",
        "content": content,
        "entities_touched": touched(d.files, ctx.families),
        "events": d.events,
        "files": d.files,
        "from": old.ref(),
        "labels": ctx.labels_block(),
        "names": names.meta(),
        "normalization": list(nz.STEPS),
        "region": region,
        "report_type": "version_change",
        "schema_version": SCHEMA_VERSION,
        "source": ctx.source(new),
        "summary": d.summary,
        "to": new.ref(),
    }
    return out


def _label_units(files: list[dict], families: FamilyTable, views: tuple) -> None:
    """Read every form count and stand-in status the written records will show, so a
    value the rules cannot read fails the pair here, not while writing (D74)."""
    for f in files:
        fam = families.match(f["file"])
        if not fam or fam.entity_kind != "unit_form_by_file":
            continue
        for side, rows in ((views[0], f["rows_removed"]),
                           (views[1], f["rows_added"] + f["cells"])):
            for r in rows:
                entity_for(fam.entity_kind, f["file"], r["row_index"], side)


def version_problems(git: GitHistory, histories: dict[tuple[str, str], VersionHistory],
                     ctx: Context, region: str | None = None,
                     only: set[tuple[str, str]] | None = None) -> dict[tuple[str, str], str]:
    """D3, D32: a version with several DataLocal trees must have the same
    content after normalization in every file the trees share, and no file
    may disappear from it."""
    found = {}
    for key, hist in sorted(histories.items()):
        if region and key[0] != region or len(hist.trees) < 2:
            continue
        if only is not None and key not in only:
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
    """Build every consecutive pair of one region (no incremental logic)."""
    from bc_changes.fetch import ordered

    versions = ordered(histories, region)
    return [build_pair(git.snapshot(a), git.snapshot(b), ctx, problems)
            for a, b in zip(versions, versions[1:], strict=False)]


def index_entry(o: Outcome) -> dict:
    published = o.status == "published"
    summary = o.report["summary"] if published else None
    content = o.report["content"] if published else None
    return {
        "cells_changed": summary["cells_changed"] if summary else None,
        "enemies_added": len(content["enemies_added"]) if content else None,
        "failure_key": o.failure_key,
        "files_changed": (summary["files_added"] + summary["files_removed"]
                          + summary["files_changed"]) if summary else None,
        "from_commit": o.from_commit,
        "from_tree": o.from_tree,
        "from_version": o.from_version,
        "inputs_sha256": o.inputs_sha256,
        "json_path": f"changes/{o.region}/{o.stem}.json" if published else None,
        "md_path": f"changes/{o.region}/{o.stem}.md" if published else None,
        "reasons": o.reasons,
        "region": o.region,
        "status": o.status,
        "to_commit": o.to_commit,
        "to_tree": o.to_tree,
        "to_version": o.to_version,
        "units_added": len(content["units_added"]) if content else None,
    }


def write_pair(root: Path, o: Outcome, ctx: Context) -> list[Path]:
    """Write one published pair: report JSON, detail files, Markdown."""
    from tools.stable_json import dumps, write_if_changed, write_text_if_changed

    if o.status != "published":
        return []
    base = f"changes/{o.region}/{o.stem}"
    names = ctx.names(o.region)
    report, details = split(o.report, base, ctx.families, names, o.views)
    size = len(dumps(report).encode("utf-8"))
    if size > REPORT_MAX_BYTES:
        raise ReportTooLarge(f"{base}.json would be {size // 1024} KB, above the "
                             f"{REPORT_MAX_BYTES // 1024} KB limit for one report file.")
    changed = write_details(root, base, details)
    if write_if_changed(root / f"{base}.json", report):
        changed.append(root / f"{base}.json")
    md = change_markdown(o.report, f"{o.stem}.json", ctx.families, names, views=o.views)
    if write_text_if_changed(root / f"{base}.md", md):
        changed.append(root / f"{base}.md")
    return changed
