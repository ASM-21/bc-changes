"""The update pipeline: find version pairs, build the ones that need it,
write outputs, and report what needs an issue (spec section 4 item 6).

Incremental: a pair is rebuilt only when it is new, when either side's
upstream commit changed, or when an input that shapes it changed (the
fingerprint in bc_changes.build.Context). A pair already published is never
deleted or overwritten by a held or failed rebuild; the last good output
stays (CLAUDE.md A7). Nothing raw is written: only derived reports.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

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
from bc_changes.fetch import GitHistory, ordered
from bc_changes.versions import REGIONS, load_aliases, version_key


class SourceError(RuntimeError):
    """The upstream clone holds no data version for the requested regions, so it
    is not the data repository (or not one this code can read). Nothing is
    written, so the last good outputs stay (CLAUDE.md A7)."""


@dataclass
class RunResult:
    built: list[Outcome] = field(default_factory=list)
    reused: int = 0
    changed: list[Path] = field(default_factory=list)
    parity_built: bool = False
    known: list[Outcome] = field(default_factory=list)  # held or failed, inputs unchanged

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


def run(root: Path, git: GitHistory, *, regions: tuple[str, ...] = REGIONS,
        rebuild: bool = False, rev: str = "HEAD", with_parity: bool = True,
        log=print) -> RunResult:
    from tools.stable_json import write_if_changed

    ctx = Context.load(root, repo_url=git.url)
    source = load_source(root)
    head = git.rev_parse(rev)
    histories = git.versions(load_aliases(root / "data" / "folder_aliases.yml"), rev)
    if not any(region in regions for region, _ in histories):
        raise SourceError(f"no data version for {', '.join(regions)} in {git.url} at "
                          f"{head[:7]}: no top-level folder like 14.7.0en with a DataLocal "
                          "folder inside was found in its history")
    old_index = {_key(e): e for e in load_index(root)["pairs"]}
    entries = dict(old_index)
    result = RunResult()

    for region in regions:
        versions = ordered(histories, region)
        todo = []
        for older, newer in zip(versions, versions[1:], strict=False):
            k = (region, older.name.version, newer.name.version)
            prev = old_index.get(k)
            a, b = git.snapshot_commit(older), git.snapshot_commit(newer)
            if (not rebuild and prev and prev.get("from_commit") == a
                    and prev.get("to_commit") == b
                    and prev.get("inputs_sha256") == ctx.fingerprint(region)):
                result.reused += 1
                if prev["status"] != "published":
                    # Same inputs give the same verdict; keep its issue current.
                    result.known.append(Outcome(region, k[1], k[2], prev["status"],
                                                list(prev["reasons"]), prev["failure_key"]))
                continue
            todo.append((older, newer))
        if not todo:
            continue
        touched = {(region, h.name.version) for pair in todo for h in pair}
        problems = version_problems(git, histories, ctx, region, only=touched)
        for older, newer in todo:
            o = build_pair(git.snapshot(older), git.snapshot(newer), ctx, problems)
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
                        "repo_url": source["repo_url"]}}
    if write_if_changed(root / "changes" / "index.json", index):
        result.changed.append(root / "changes" / "index.json")
    result.changed += write_entity_index(root, pairs)

    if with_parity:
        ahead, behind = source["parity"]["ahead"], source["parity"]["behind"]
        a_list, b_list = ordered(histories, ahead), ordered(histories, behind)
        if a_list and b_list:
            fp = ctx.fingerprint(ahead, behind)
            path = root / "parity" / f"{ahead}_vs_{behind}.json"
            prev = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
            a_commit = git.snapshot_commit(a_list[-1])
            b_commit = git.snapshot_commit(b_list[-1])
            if (rebuild or prev is None or prev.get("inputs_sha256") != fp
                    or prev["ahead"]["commit"] != a_commit
                    or prev["behind"]["commit"] != b_commit):
                full = parity.compare(git.snapshot(a_list[-1]), git.snapshot(b_list[-1]),
                                      ctx.families, ctx.registry, ctx.source(),
                                      ctx.names(ahead))
                full["inputs_sha256"] = fp
                result.changed += parity.write(root, full, ctx.families, ctx.names(ahead))
                result.parity_built = True
                log(f"parity {ahead} vs {behind}: built")
    result.changed += write_lag(root, source)
    return result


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
