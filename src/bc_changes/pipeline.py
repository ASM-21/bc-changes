"""The update pipeline: find version pairs, build the ones that need it,
write outputs, and report what needs an issue (spec section 4 item 6).

Two sources (D67): the history (BCData's GitHub copy, every version up to
its newest per region) and, when given, the live source (BCData on
fieryhenry's Forgejo, read by bc_changes.live) for every newer version.

Incremental: a pair is rebuilt only when it is new, when either side's
content (its DataLocal tree id) changed, or when an input that shapes it
changed (the fingerprint in bc_changes.build.Context). A pair already published is never
deleted or overwritten by a held or failed rebuild; the last good output
stays (CLAUDE.md A7). Nothing raw is written: only derived reports.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from bc_changes import lag as lagmod
from bc_changes import parity
from bc_changes.build import (
    SCHEMA_VERSION,
    Context,
    Outcome,
    ReportTooLarge,
    build_pair,
    index_entry,
    version_problems,
    write_pair,
)
from bc_changes.diff import diff_snapshots
from bc_changes.fetch import GitHistory, ordered
from bc_changes.live import LIVE_SOURCE_NAME, LiveRepo, needed_oids
from bc_changes.units import (
    context_oids,
    picture_book_changed_units,
    unit_file,
    unit_row_changed_units,
)
from bc_changes.versions import REGIONS, load_aliases, version_key


class SourceError(RuntimeError):
    """The upstream clone holds no data version for the requested regions, so it
    is not the data repository (or not one this code can read). Nothing is
    written, so the last good outputs stay (CLAUDE.md A7)."""


class LiveRequired(SourceError):
    """The outputs hold live versions, but no live source was given. Nothing is
    written (CLAUDE.md A7)."""


@dataclass
class RunResult:
    built: list[Outcome] = field(default_factory=list)
    reused: int = 0
    changed: list[Path] = field(default_factory=list)
    parity_built: bool = False
    known: list[Outcome] = field(default_factory=list)  # held or failed, inputs unchanged
    overlap: list[dict] = field(default_factory=list)  # versions in both sources
    blobs_fetched: int = 0

    @property
    def problems(self) -> list[Outcome]:
        return [o for o in self.built if o.status != "published"] + self.known


def load_source(root: Path) -> dict:
    return yaml.safe_load((root / "data" / "source.yml").read_text(encoding="utf-8"))


def load_index(root: Path) -> dict:
    path = root / "changes" / "index.json"
    if not path.exists():
        return {"pairs": []}
    return json.loads(path.read_text(encoding="utf-8"))


def _key(e: dict) -> tuple[str, str, str]:
    return (e["region"], e["from_version"], e["to_version"])


@dataclass(frozen=True)
class Side:
    """One data version in the merged chain: from the history (GitHub copy)
    or from the live source (Forgejo)."""

    kind: str  # "history" or "live"
    version: str
    tree: str
    obj: Any


def chain(histories, live: LiveRepo | None, region: str) -> tuple[list[tuple[Side, Side]], dict]:
    """Consecutive pairs for one region, and what the overlap check needs.

    History pairs cover every version of the GitHub copy. Live pairs start at
    the history's newest version H and go on through every newer live version.
    The live chain starts from the live copy of H when the live source has it
    (its content is checked against the history's H), else from the history's
    H. Live versions at or below H are not used for pairs (D67)."""
    hist = [Side("history", h.name.version, h.final_tree, h) for h in ordered(histories, region)]
    pairs = list(zip(hist, hist[1:], strict=False))
    overlap = {}
    if live is None:
        return pairs, overlap
    lv = [Side("live", f.version, f.tree, f) for f in live.ordered(region)]
    top = hist[-1] if hist else None
    newer = [s for s in lv if top is None or version_key(s.version) > version_key(top.version)]
    by_version = {s.version: s for s in lv}
    for h in hist:
        if h.version in by_version:
            overlap[h.version] = (h, by_version[h.version])
    if newer:
        base = by_version.get(top.version, top) if top else None
        seq = ([base] if base else []) + newer
        pairs += list(zip(seq, seq[1:], strict=False))
    return pairs, overlap


def run(root: Path, git: GitHistory, *, live: LiveRepo | None = None,
        regions: tuple[str, ...] = REGIONS, rebuild: bool = False, rev: str = "HEAD",
        with_parity: bool = True, log=print) -> RunResult:
    from tools.stable_json import write_if_changed

    ctx = Context.load(root, repo_url=git.url)
    source = load_source(root)
    head = git.rev_parse(rev)
    histories = git.versions(load_aliases(root / "data" / "folder_aliases.yml"), rev)
    if not any(region in regions for region, _ in histories):
        raise SourceError(f"no data version for {', '.join(regions)} in {git.url} at "
                          f"{head[:7]}: no top-level folder like 14.7.0en with a DataLocal "
                          "folder inside was found in its history")
    if live is not None and not any(r in regions for r, _ in live.folders):
        raise SourceError(f"no data version for {', '.join(regions)} in {live.url} at "
                          f"{live.commit[:7]}: no game_data/<region>/<version>/DataLocal "
                          "folder was found")
    loaded = load_index(root)
    prev_live = (loaded.get("source") or {}).get("live")
    if live is None and prev_live:
        # Fail closed: without the live source the newest versions are not seen,
        # so parity would be rebuilt from older data and source.live dropped.
        raise LiveRequired(f"the outputs include versions from the live source "
                          f"({prev_live['repo_url']} at {prev_live['commit'][:7]}), so a build "
                          "from the history alone would replace the parity report with older "
                          "data. Run `bc-changes fetch --live --dest DIR` and build with "
                          "`--live DIR` (docs/LIVE_DATA.md)")
    old_index = {_key(e): e for e in loaded["pairs"]}
    entries = dict(old_index)
    result = RunResult()

    def snap(side: Side):
        return git.snapshot(side.obj) if side.kind == "history" else live.snapshot(side.obj)

    plans = {}
    for region in regions:
        pairs, overlap = chain(histories, live, region)
        todo = []
        for older, newer in pairs:
            k = (region, older.version, newer.version)
            prev = old_index.get(k)
            if (not rebuild and prev and prev.get("from_tree") == older.tree
                    and prev.get("to_tree") == newer.tree
                    and prev.get("inputs_sha256") == ctx.fingerprint(region)):
                result.reused += 1
                if prev["status"] != "published":
                    # Same inputs give the same verdict; keep its issue current.
                    result.known.append(Outcome(region, k[1], k[2], prev["status"],
                                                list(prev["reasons"]), prev["failure_key"]))
                continue
            todo.append((older, newer))
        plans[region] = (todo, overlap)
        for version, (h, lv) in sorted(overlap.items(), key=lambda kv: version_key(kv[0])):
            result.overlap.append({"game_version": version, "region": region,
                                   "same_tree": h.tree == lv.tree})

    # Live side: two batched fetches of exactly the file contents this run reads. The
    # first: files that differ, plus the files the form and stand-in rules read on both
    # sides (D73, D74). The second: unit files those rules need although they do not
    # differ (a picture book row changed; for parity, a unitbuy or unitlevel row).
    parity_sides = _parity_sides(histories, live, source) if with_parity else None
    parity_due = bool(parity_sides) and _parity_due(root, ctx, source, parity_sides, rebuild)
    if live is not None:
        need: set[str] = set()

        def add(x: Side, y: Side) -> None:
            sx, sy = snap(x), snap(y)
            ids = needed_oids(sx, sy) | context_oids(sx) | context_oids(sy)
            for side in (x, y):
                if side.kind == "live":
                    need.update(ids & set(live.tree_files(side.tree).values()))

        for todo, overlap in plans.values():
            for older, newer in todo:
                add(older, newer)
            for h, lv in overlap.values():
                if h.tree != lv.tree and any(o is lv for o, _ in todo):
                    add(h, lv)
        # Only when parity is rebuilt: a fresh runner holds no file contents, so
        # adding the parity pair unconditionally re-downloaded it on every run.
        if parity_due:
            add(*parity_sides)
        first = live.fetch_blobs(need)
        more: set[str] = set()

        def add_more(x: Side, y: Side, for_parity: bool = False) -> None:
            if x.kind != "live" and y.kind != "live":
                return
            vx, vy = ctx.unit_view(snap(x)), ctx.unit_view(snap(y))
            units = picture_book_changed_units(vx, vy)
            if for_parity:
                units |= unit_row_changed_units(vx, vy)
            for side, view in ((x, vx), (y, vy)):
                if side.kind == "live":
                    more.update(view.snap.files[unit_file(u)] for u in units
                                if unit_file(u) in view.snap.files)

        for todo, _overlap in plans.values():
            for older, newer in todo:
                add_more(older, newer)
        if parity_due:
            add_more(*parity_sides, for_parity=True)
        second = live.fetch_blobs(more)
        result.blobs_fetched = first + second
        log(f"live: {result.blobs_fetched} file content(s) fetched in two batches "
            f"({first} and {second})")

    for region in regions:
        todo, overlap = plans[region]
        if not todo:
            continue
        touched = {(region, s.version) for pair in todo for s in pair if s.kind == "history"}
        problems = version_problems(git, histories, ctx, region, only=touched)
        live_problems = {}
        for version, (h, lv) in overlap.items():
            if h.tree == lv.tree or not any(o is lv for o, _ in todo):
                continue
            d = diff_snapshots(snap(h), snap(lv), ctx.families, ctx.registry)
            if d.files:
                live_problems[(region, version)] = (
                    f"{region} {version}: the live copy (commit {live.commit[:7]}) and the "
                    f"GitHub copy hold different content in {len(d.files)} files after "
                    "normalization.")
        for older, newer in todo:
            bad = live_problems if newer.kind == "live" else problems
            o = build_pair(snap(older), snap(newer), ctx, bad)
            if o.failure_key and o.failure_key.startswith("repeat-commit/") and bad is \
                    live_problems:
                o.failure_key = o.failure_key.replace("repeat-commit/", "source-mismatch/", 1)
            result.built.append(o)
            log(f"{o.region} {o.stem}: {o.status}")
            k = (region, o.from_version, o.to_version)
            prev = old_index.get(k)
            if o.status == "published":
                try:
                    result.changed += write_pair(root, o, ctx)
                except ReportTooLarge as exc:
                    o.status, o.reasons = "failed", [str(exc)]
                    o.failure_key, o.report = f"too-large/{region}/{o.stem}", None
            if o.status == "published":
                entries[k] = index_entry(o)
            elif prev and prev["status"] == "published":
                # Keep the last good output; record the problem next to it.
                entries[k] = {**prev, "failure_key": o.failure_key, "reasons": o.reasons}
            else:
                entries[k] = index_entry(o)

    pairs = sorted(entries.values(), key=lambda e: (e["region"], version_key(e["from_version"]),
                                                     version_key(e["to_version"])))
    index = {"pairs": pairs, "schema_version": SCHEMA_VERSION,
             "source": {"head_commit": head, "name": source["name"],
                        "repo_url": source["repo_url"],
                        "live": None if live is None else {
                            "commit": live.commit, "name": LIVE_SOURCE_NAME,
                            "overlap": result.overlap, "repo_url": live.url}}}
    if write_if_changed(root / "changes" / "index.json", index):
        result.changed.append(root / "changes" / "index.json")
    result.changed += write_entity_index(root, pairs)

    if with_parity:
        sides = _parity_sides(histories, live, source)
        if sides:
            a, b = sides
            ahead, behind = source["parity"]["ahead"], source["parity"]["behind"]
            fp = ctx.fingerprint(ahead, behind)
            if _parity_due(root, ctx, source, sides, rebuild):
                sa, sb = snap(a), snap(b)
                views = (ctx.unit_view(sa), ctx.unit_view(sb))
                full = parity.compare(sa, sb, ctx.families, ctx.registry, ctx.source(sa),
                                      ctx.names(ahead), views=views,
                                      extra_units=picture_book_changed_units(*views))
                full["inputs_sha256"] = fp
                result.changed += parity.write(root, full, ctx.families, ctx.names(ahead),
                                               views=views)
                result.parity_built = True
                log(f"parity {ahead} vs {behind}: built")
    result.changed += write_lag(root, source)
    return result


def _parity_due(root: Path, ctx: Context, source: dict, sides: tuple[Side, Side],
                rebuild: bool) -> bool:
    """Whether the parity report must be rebuilt: asked to, never built, its
    inputs changed, or either side's content (DataLocal tree id) changed."""
    a, b = sides
    ahead, behind = source["parity"]["ahead"], source["parity"]["behind"]
    path = root / "parity" / f"{ahead}_vs_{behind}.json"
    prev = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
    return (rebuild or prev is None or prev.get("inputs_sha256") != ctx.fingerprint(ahead, behind)
            or prev["ahead"].get("datalocal_tree") != a.tree
            or prev["behind"].get("datalocal_tree") != b.tree)


def _parity_sides(histories, live: LiveRepo | None, source: dict) -> tuple[Side, Side] | None:
    """Newest version of the ahead and the behind region in the merged chain."""
    out = []
    for region in (source["parity"]["ahead"], source["parity"]["behind"]):
        pairs, _ = chain(histories, live, region)
        if pairs:
            out.append(pairs[-1][1])
        else:
            hist = ordered(histories, region)
            if not hist:
                return None
            out.append(Side("history", hist[-1].name.version, hist[-1].final_tree, hist[-1]))
    return out[0], out[1]


def write_lag(root: Path, source: dict) -> list[Path]:
    from tools.stable_json import write_if_changed

    entries = lagmod.load_ledger(root / "data" / "release_dates.yml")
    out = lagmod.compute(entries, ahead=source["parity"]["ahead"],
                         behind=source["parity"]["behind"])
    path = root / "lag" / "lag.json"
    return [path] if write_if_changed(path, out) else []


def write_entity_index(root: Path, pairs: list[dict]) -> list[Path]:
    """changes/<region>/entities.json: which published pairs touch each unit
    and enemy, for search in the site."""
    from tools.stable_json import write_if_changed

    changed = []
    by_region: dict[str, dict[str, dict[str, list[str]]]] = {}
    for e in pairs:
        if e["status"] != "published" or not e["json_path"]:
            continue
        report = json.loads((root / e["json_path"]).read_text(encoding="utf-8"))
        stem = f"{e['from_version']}__{e['to_version']}"
        slot = by_region.setdefault(e["region"], {"enemies": {}, "units": {}})
        for uid in report["entities_touched"]["unit_ids"]:
            slot["units"].setdefault(str(uid), []).append(stem)
        for eid in report["entities_touched"]["enemy_ids"]:
            slot["enemies"].setdefault(str(eid), []).append(stem)
    for region, slot in sorted(by_region.items()):
        data = {"enemies": slot["enemies"], "region": region,
                "schema_version": SCHEMA_VERSION, "units": slot["units"]}
        path = root / "changes" / region / "entities.json"
        if write_if_changed(path, data):
            changed.append(path)
    return changed
