"""Command line for bc-changes.

Every command runs from a checkout of the repository, because they use the
repository's tables in labels/ and data/ and its writer in tools/
(DECISIONS D24). `diff` finds the checkout it was installed from, or takes
--root.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

from bc_changes import __version__

EXIT_OK, EXIT_ERROR, EXIT_USAGE, EXIT_PROBLEMS, EXIT_REFUSED = 0, 1, 2, 3, 4

EPILOG = """examples:
  bc-changes fetch --dest /tmp/bcdata
  bc-changes build --source /tmp/bcdata
  bc-changes build --source /tmp/bcdata --live .cache/forgejo
  bc-changes diff old/DataLocal new/DataLocal --region en
  bc-changes lag
  bc-changes crosscheck
  bc-changes issues --problems problems.json --dry-run

exit codes:
  0  done
  1  expected error (message says what happened and what to do)
  2  usage error
  3  build finished, but some version pairs were held or failed (see --problems-out)
  4  the live host answered HTTP 403 or 429; stopped without retrying
"""


class CliError(Exception):
    """An expected error: printed as a message, never as a stack trace."""


def _root(path: str | None) -> Path:
    root = Path(path or ".").resolve()
    if not (root / "labels" / "file_families.json").exists() or not (root / "tools").is_dir():
        raise CliError(f"{root} is not a bc-changes checkout (labels/file_families.json or "
                       "tools/ is missing). Run this command from the repository folder, or "
                       "pass --root.")
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    return root


def _source(root: Path) -> dict:
    from bc_changes.pipeline import load_source

    return load_source(root)


class Refused(Exception):
    """The live host answered 403 or 429."""


def cmd_fetch(args: argparse.Namespace) -> int:
    root = _root(args.root)
    src = _source(root)
    dest = Path(args.dest)
    if args.live:
        from bc_changes.fetch import GitError
        from bc_changes.live import HostRefused, fetch_live

        lu = src.get("live_upstream") or {}
        if not lu.get("enabled"):
            raise CliError("data/source.yml has live_upstream.enabled false, so the live "
                           "source is not read. Set it to true only with the maintainer's "
                           "agreement (DECISIONS D67).")
        try:
            m = fetch_live(dest, lu["url"], args.commit)
        except HostRefused as exc:
            raise Refused(f"{exc}. Stopped without retrying. Wait at least a day before "
                          "the next run (docs/LIVE_DATA.md).") from exc
        except GitError as exc:
            raise CliError(f"git could not fetch {lu['url']}: {exc}. Check the network, "
                           "then retry later; nothing was written.") from exc
        regions = sorted({f["region"] for f in m["folders"]})
        print(f"fetched {lu['url']} at {m['commit'][:7]} into {dest}: "
              f"{len(m['folders'])} version folder(s) ({', '.join(regions)}); trees only, "
              "file contents are fetched in two batches by build")
        return EXIT_OK
    if (dest / ".git").exists() or (dest / "HEAD").exists():
        cmd = ["git", "-C", str(dest), "fetch", "--quiet", "--filter=blob:none", "origin",
               src["branch"]]
        then = ["git", "-C", str(dest), "update-ref", "HEAD", "FETCH_HEAD"]
    else:
        cmd = ["git", "clone", "--quiet", "--filter=blob:none", "--no-checkout", "--single-branch",
               "--branch", src["branch"], src["repo_url"], str(dest)]
        then = None
    for step in (cmd, then):
        if step is None:
            continue
        proc = subprocess.run(step, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            raise CliError(f"git could not fetch {src['repo_url']}: {proc.stderr.strip()}. "
                           "Check the network and the URL in data/source.yml, then retry.")
    print(f"fetched {src['repo_url']} into {dest} (blobless: file contents are fetched when "
          "read)")
    return EXIT_OK


def _problem_issues(result) -> list[dict]:
    issues = []
    for o in result.problems:
        what = "held for review" if o.status == "held" else "not built"
        body = [f"bc-changes could not publish {o.region} {o.from_version} to {o.to_version}: "
                f"the pair was {what}.", "", "Reasons:", ""]
        body += [f"- {r}" for r in o.reasons]
        body += ["", "What to do: docs/MAINTAINING.md, section \"When a pair is held or "
                 "failed\". The last good output is unchanged."]
        issues.append({"body": "\n".join(body), "key": o.failure_key,
                       "title": f"Version pair {what}: {o.region} {o.from_version} to "
                                f"{o.to_version}"})
    return issues


def cmd_build(args: argparse.Namespace) -> int:
    from bc_changes.fetch import GitError, GitHistory
    from bc_changes.live import HostRefused
    from bc_changes.pipeline import LiveRequired, SourceError, run
    from bc_changes.site import write_site
    from bc_changes.units import RuleError
    from bc_changes.versions import REGIONS

    root = _root(args.root)
    _source(root)
    source = Path(args.source)
    if not source.exists():
        raise CliError(f"{source} does not exist. Run `bc-changes fetch --dest {source}` "
                       "first.")
    regions = tuple(args.region) if args.region else REGIONS
    live = None
    if args.live:
        from bc_changes.live import LiveRepo

        if not (_source(root).get("live_upstream") or {}).get("enabled"):
            raise CliError("data/source.yml has live_upstream.enabled false; build without "
                           "--live, or switch it on (DECISIONS D67).")
        try:
            live = LiveRepo(Path(args.live))
        except GitError as exc:
            raise CliError(f"{exc}. Run `bc-changes fetch --live --dest {args.live}` "
                           "first.") from exc
    try:
        result = run(root, GitHistory(source), live=live, regions=regions,
                     rebuild=args.rebuild, with_parity=not args.no_parity,
                     log=(lambda _m: None) if args.quiet else print)
    except HostRefused as exc:
        raise Refused(f"{exc}. Stopped without retrying; nothing was written. Wait at "
                      "least a day before the next run (docs/LIVE_DATA.md).") from exc
    except GitError as exc:
        raise CliError(f"reading the upstream clone failed: {exc}. Check that {source} is a "
                       "git clone made by `bc-changes fetch`.") from exc
    except LiveRequired as exc:
        raise CliError(f"{exc}. Nothing was written.") from exc
    except SourceError as exc:
        raise CliError(f"{exc}. Nothing was written. Check that {source} is a clone of the "
                       "repository in data/source.yml, made by `bc-changes fetch`.") from exc
    except RuleError as exc:
        raise CliError(f"the form count or stand-in rule could not read the parity pair: "
                       f"{exc}. The run stopped; do not commit its outputs. See "
                       "docs/MAINTAINING.md, format-change (DECISIONS D74).") from exc
    result.changed += write_site(root)
    issues = _problem_issues(result)
    if args.problems_out:
        from tools.stable_json import write_if_changed

        write_if_changed(args.problems_out, {"issues": issues})
    published = sum(1 for o in result.built if o.status == "published")
    print(f"build: {len(result.built)} pair(s) built ({published} published, "
          f"{len(issues)} held or failed), {result.reused} unchanged, "
          f"{len(result.changed)} output file(s) changed")
    for issue in issues:
        print(f"  {issue['key']}: {issue['title']}")
    return EXIT_PROBLEMS if issues else EXIT_OK


def cmd_diff(args: argparse.Namespace) -> int:
    from bc_changes.build import Context, build_pair
    from bc_changes.entity import Names
    from bc_changes.fetch import dir_snapshot
    from bc_changes.report import change_markdown

    here = Path(__file__).resolve().parents[2]
    root = Path(args.root).resolve() if args.root else here
    if not (root / "labels" / "file_families.json").exists():
        raise CliError("labels/file_families.json not found. Pass --root with a bc-changes "
                       "checkout.")
    for p in (args.old, args.new):
        if not Path(p).is_dir():
            raise CliError(f"{p} is not a folder. Pass two folders that each hold the "
                           "DataLocal files of one version.")
    from bc_changes.versions import version_key

    for flag, value in (("--old-version", args.old_version), ("--new-version", args.new_version)):
        if value is None:
            continue
        try:
            version_key(value)
        except ValueError as exc:
            raise CliError(f"{flag} {value!r} is not a version such as 14.7.0. Use the "
                           "version as the game shows it, or leave the option out.") from exc
    ctx = Context.load(root, repo_url="(local folders)")
    old = dir_snapshot(Path(args.old), args.region, args.old_version or "old")
    new = dir_snapshot(Path(args.new), args.region, args.new_version or "new")
    o = build_pair(old, new, ctx)
    if o.status != "published":
        print(f"{o.status}: " + "; ".join(o.reasons))
        return EXIT_PROBLEMS
    if args.format == "json":
        print(json.dumps(o.report, sort_keys=True, ensure_ascii=False, indent=2))
    else:
        names = Names.load(root / "labels" / "names", args.region) if args.names else \
            Names(args.region)
        print(change_markdown(o.report, "(stdout)", ctx.families, names), end="")
    return EXIT_OK


def cmd_lag(args: argparse.Namespace) -> int:
    from bc_changes.lag import LedgerError
    from bc_changes.pipeline import load_source, write_lag

    root = _root(args.root)
    try:
        changed = write_lag(root, load_source(root))
    except (LedgerError, KeyError, ValueError) as exc:
        raise CliError(f"data/release_dates.yml is not valid: {exc}. Fix the entry; every "
                       "entry needs region, game_version, release_date, citation_url and "
                       "citation_accessed.") from exc
    data = json.loads((root / "lag" / "lag.json").read_text(encoding="utf-8"))
    s, f = data["stats"], data["forecast"]
    print(f"lag: n={s['n']}, median={s['median_days']} days; forecast "
          f"{'shown' if f['shown'] else 'hidden'}: {f['reason']} "
          f"({'updated' if changed else 'unchanged'})")
    return EXIT_OK


def _release_asset(tag: str, asset: dict, releases: Path) -> Path:
    """The release zip that PROVENANCE.json lists for `tag` (D79).

    The copy in this repo names each zip by its file name only, so the repo does not say
    where the zips sit on a build machine. A file name is looked for in `releases` and in
    `releases/<tag>/` (the layout of bc-dataset's dist folder); an absolute path is used as
    it is. names_slice then checks the zip's sha256 against the listed one.
    """
    from bc_changes.vendor import VendorError

    named = Path(asset["path"])
    tries = [named] if named.is_absolute() else [releases / named, releases / tag / named]
    for path in tries:
        if path.is_file():
            return path
    raise VendorError(f"release asset {named.name} not found (looked in "
                      f"{', '.join(str(p.parent) for p in tries)}); pass --releases with the "
                      "folder that holds bc-dataset's release zips")


def cmd_vendor(args: argparse.Namespace) -> int:
    from bc_changes.vendor import (
        VendorError,
        columns_slice,
        keep_date_if_unchanged,
        load_provenance,
        name_status,
        names_slice,
        unit_rule_slice,
    )

    root = _root(args.root)
    from tools.stable_json import write_if_changed

    inputs = Path(args.inputs)
    try:
        prov = load_provenance(inputs)
        today = args.date or dt.datetime.now(dt.UTC).date().isoformat()
        commit = prov["source_commit"]
        cols = columns_slice(inputs / "columns.yml", source_commit=commit,
                             expected_sha256=prov["files_sha256"].get("columns.yml"),
                             vendored_on=today, source_tag=prov.get("tag"))
        cols = keep_date_if_unchanged(root / "labels" / "columns.json", cols)
        write_if_changed(root / "labels" / "columns.json", cols)
        print(f"labels/columns.json: {len(cols['columns'])} registry columns vendored")
        rule = unit_rule_slice(inputs / "columns.yml", source_commit=commit,
                               expected_sha256=prov["files_sha256"].get("columns.yml"),
                               vendored_on=today, source_tag=prov.get("tag"))
        rule = keep_date_if_unchanged(root / "labels" / "unit_rule.json", rule)
        write_if_changed(root / "labels" / "unit_rule.json", rule)
        print(f"labels/unit_rule.json: {len(rule['stat_columns'])} stat columns, "
              f"{len(rule['abilities'])} abilities")
        status, verification = name_status(inputs / "columns.yml")
        assets = prov.get("release_assets") or prov.get("release_assets_dev_only") or {}
        releases = Path(args.releases) if args.releases else inputs
        for tag, asset in sorted(assets.items()):
            region = tag.split("-", 1)[0]
            path = _release_asset(tag, asset, releases)
            data = names_slice(path, region, source_commit=commit, asset_name=path.name,
                               expected_sha256=asset.get("sha256"), vendored_on=today,
                               published=bool(prov.get("published")),
                               audited=bool(prov.get("audited", "STAGE 3 COMPLETE"
                                                     in str(prov.get("source_status", "")))),
                               registry_status=status, verification=verification)
            target = root / "labels" / "names" / f"{region}.json"
            data = keep_date_if_unchanged(target, data)
            write_if_changed(target, data)
            print(f"labels/names/{region}.json: {len(data['units'])} units, "
                  f"{len(data['enemies'])} enemies ({data['game_version']})")
    except (VendorError, KeyError, FileNotFoundError) as exc:
        raise CliError(f"vendoring stopped: {exc}. Check {inputs}/PROVENANCE.json and the "
                       "release assets it lists.") from exc
    return EXIT_OK


def cmd_crosscheck(args: argparse.Namespace) -> int:
    from bc_changes.crosscheck import run_all

    root = _root(args.root)
    results = run_all(root)
    bad = 0
    for r in results:
        print(r.line())
        bad += r.failed
    return EXIT_ERROR if bad else EXIT_OK


def cmd_issues(args: argparse.Namespace) -> int:
    root = _root(args.root)
    path = Path(args.problems)
    if not path.exists():
        raise CliError(f"{path} not found. It is written by `bc-changes build "
                       "--problems-out FILE`.")
    issues = json.loads(path.read_text(encoding="utf-8")).get("issues") or []
    bad = 0
    for issue in issues:
        cmd = [sys.executable, str(root / "tools" / "gh_issue.py"), "--key", issue["key"],
               "--title", issue["title"], "--body", issue["body"], "--label", "pipeline-failure"]
        if args.dry_run:
            cmd.append("--dry-run")
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        print((proc.stdout + proc.stderr).strip())
        bad += proc.returncode != 0
    print(f"issues: {len(issues)} problem(s), {bad} failed to file")
    return EXIT_ERROR if bad else EXIT_OK


def cmd_site(args: argparse.Namespace) -> int:
    from bc_changes.site import write_site

    root = _root(args.root)
    changed = write_site(root)
    print(f"site: {len(changed)} file(s) changed")
    return EXIT_OK


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="bc-changes", formatter_class=argparse.RawDescriptionHelpFormatter,
        description="What changed between Battle Cats game data versions, per region, as "
                    "structured diffs; plus a JP versus EN parity report. Unofficial fan "
                    "project, not affiliated with PONOS.", epilog=EPILOG)
    p.add_argument("--version", action="version", version=f"bc-changes {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    def add(name: str, help_text: str, examples: str) -> argparse.ArgumentParser:
        sp = sub.add_parser(name, help=help_text, description=help_text,
                            formatter_class=argparse.RawDescriptionHelpFormatter,
                            epilog="examples:\n" + examples)
        sp.add_argument("--root", help="repository checkout (default: current folder)")
        return sp

    sp = add("fetch", "Clone or update the history source (blobless git clone), or with "
             "--live fetch the live source's newest commit (trees only).",
             "  bc-changes fetch --dest /tmp/bcdata\n"
             "  bc-changes fetch --live --dest .cache/forgejo\n")
    sp.add_argument("--dest", required=True, help="folder for the clone (outside the repo)")
    sp.add_argument("--live", action="store_true",
                    help="fetch the live source in data/source.yml (one shallow git fetch)")
    sp.add_argument("--commit", help="with --live: a full commit id instead of HEAD")
    sp.set_defaults(func=cmd_fetch)

    sp = add("build", "Build every version pair that is new or whose inputs changed, then "
             "parity, lag, entity index and site files.",
             "  bc-changes build --source /tmp/bcdata\n"
             "  bc-changes build --source /tmp/bcdata --region en --no-parity\n"
             "  bc-changes build --source /tmp/bcdata --live .cache/forgejo\n")
    sp.add_argument("--source", required=True, help="history clone made by `fetch`")
    sp.add_argument("--live", help="live repository made by `fetch --live` (newer versions)")
    sp.add_argument("--region", action="append", choices=["en", "jp", "kr", "tw"],
                    help="only these regions (repeatable; default all)")
    sp.add_argument("--rebuild", action="store_true", help="rebuild every pair")
    sp.add_argument("--no-parity", action="store_true", help="skip the parity report")
    sp.add_argument("--problems-out", help="write held and failed pairs as issues (JSON)")
    sp.add_argument("--quiet", action="store_true", help="print only the summary")
    sp.set_defaults(func=cmd_build)

    sp = add("diff", "Diff two local folders of DataLocal files and print the report.",
             "  bc-changes diff old/DataLocal new/DataLocal --region en\n"
             "  bc-changes diff a b --region jp --format json\n")
    sp.add_argument("old")
    sp.add_argument("new")
    sp.add_argument("--region", required=True, choices=["en", "jp", "kr", "tw"])
    sp.add_argument("--old-version", help="version label for the older folder")
    sp.add_argument("--new-version", help="version label for the newer folder")
    sp.add_argument("--format", choices=["md", "json"], default="md")
    sp.add_argument("--names", action="store_true",
                    help="show names from labels/names/<region>.json")
    sp.set_defaults(func=cmd_diff)

    sp = add("lag", "Validate data/release_dates.yml and recompute lag/lag.json.",
             "  bc-changes lag\n  bc-changes lag --root path/to/bc-changes\n")
    sp.set_defaults(func=cmd_lag)

    sp = add("vendor", "Vendor bc-dataset's column registry and names (maintainers).",
             "  bc-changes vendor --inputs docs/inputs/bc-dataset --releases path/to/dist\n"
             "  bc-changes vendor --inputs docs/inputs/bc-dataset --releases path/to/dist"
             " --date 2026-10-23\n")
    sp.add_argument("--inputs", required=True,
                    help="folder with columns.yml and PROVENANCE.json")
    sp.add_argument("--releases",
                    help="folder with the release zips PROVENANCE.json names, directly or in "
                         "one subfolder per tag (default: the --inputs folder)")
    sp.add_argument("--date", help="vendored_on date, YYYY-MM-DD (default today, UTC)")
    sp.set_defaults(func=cmd_vendor)

    sp = add("crosscheck", "Compare reports with the human-filled lists in data/crosscheck/.",
             "  bc-changes crosscheck\n  bc-changes crosscheck --root path/to/bc-changes\n")
    sp.set_defaults(func=cmd_crosscheck)

    sp = add("issues", "Open or update one GitHub issue per held or failed pair (workflow).",
             "  bc-changes issues --problems problems.json --dry-run\n"
             "  bc-changes issues --problems problems.json\n")
    sp.add_argument("--problems", required=True, help="file written by build --problems-out")
    sp.add_argument("--dry-run", action="store_true", help="print the plan, no network")
    sp.set_defaults(func=cmd_issues)

    sp = add("site", "Regenerate the static site's generated files from the outputs.",
             "  bc-changes site\n  bc-changes site --root path/to/bc-changes\n")
    sp.set_defaults(func=cmd_site)
    return p


def main(argv: list[str] | None = None) -> int:
    p = parser()
    args = p.parse_args(argv)
    try:
        return args.func(args)
    except Refused as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_REFUSED
    except CliError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_ERROR


if __name__ == "__main__":
    raise SystemExit(main())
