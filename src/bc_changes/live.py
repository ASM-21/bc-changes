"""Live source: fieryhenry's BCData on his Forgejo, read with git only (D67).

What a run does on the network, and nothing else:

1. `fetch_live`: one `git fetch --depth 1 --filter=blob:none` of one commit
   (HEAD unless a full commit id is given). This brings the commit and its
   trees, no file contents. Version folders are listed from those trees:
   `game_data/<region>/<version>/DataLocal`. No latest.txt or metadata.json
   is read.
2. `LiveRepo.fetch_blobs`: one batched fetch per call of exactly the file
   contents the run needs. The pipeline calls it twice: files that differ
   between the versions it compares plus the form and stand-in rules' context
   files, then the unit files those rules need although they do not differ
   (D74). Every other git call runs with lazy fetching switched off, so
   nothing else is requested.

The User-Agent names this repository. An HTTP 403 or 429 stops the run at
once (HostRefused, exit code 4); nothing is retried. No web path (raw,
archive, API, releases) is used: the host's robots.txt disallows those, and
git's own fetch paths are not listed there (RECON section 11).
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

from bc_changes.fetch import DATA_DIR, GitError, Snapshot, to_utc
from bc_changes.versions import REGIONS, version_key

LIVE_SOURCE_NAME = "BCData (fieryhenry), Forgejo"
USER_AGENT = "bc-changes (+https://github.com/ASM-21/bc-changes)"
NO_LAZY_REMOTE = "bc-changes-no-lazy-fetch"
_VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)+$")
_REFUSED_RE = re.compile(r"\b(403|429)\b")
MANIFEST = "fetch_manifest.json"


class HostRefused(RuntimeError):
    """The host answered HTTP 403 or 429. Stop; do not retry soon."""


def _env(network: bool) -> dict[str, str]:
    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_HTTP_USER_AGENT"] = USER_AGENT
    if not network:
        env["GIT_NO_LAZY_FETCH"] = "1"  # git 2.44 and later
    return env


def _run(repo: Path, args: list[str], *, network: bool, data: bytes | None = None) -> bytes:
    # Without network, point lazy fetching at a remote that does not exist, so
    # an older git that ignores GIT_NO_LAZY_FETCH fails locally instead.
    cfg = [] if network else ["-c", f"extensions.partialClone={NO_LAZY_REMOTE}"]
    proc = subprocess.run(["git", "-C", str(repo), *cfg, *args], input=data,
                          capture_output=True, env=_env(network), check=False)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace").strip()
        if network and _REFUSED_RE.search(err):
            raise HostRefused(f"the host refused the request: {err}")
        raise GitError(f"git {' '.join(args[:2])} failed: {err}")
    return proc.stdout


def fetch_live(dest: Path, url: str, commit: str | None = None) -> dict:
    """Fetch one commit's trees into `dest` and write its manifest."""
    dest.mkdir(parents=True, exist_ok=True)
    if not (dest / ".git").exists():
        _run(dest, ["init", "-q"], network=False)
    have = _run(dest, ["remote"], network=False).decode().split()
    _run(dest, ["remote", "set-url" if "origin" in have else "add", "origin", url],
         network=False)
    for key, value in (("remote.origin.promisor", "true"),
                       ("remote.origin.partialclonefilter", "blob:none"),
                       ("extensions.partialClone", "origin")):
        _run(dest, ["config", key, value], network=False)
    _run(dest, ["fetch", "-q", "--depth", "1", "--filter=blob:none", "--no-tags",
                "--recurse-submodules=no", "origin", commit or "HEAD"], network=True)
    head = _run(dest, ["rev-parse", "FETCH_HEAD^{commit}"], network=False).decode().strip()
    if commit and head != commit:
        raise GitError(f"fetched {head}, not the requested {commit}")
    _run(dest, ["update-ref", "refs/bc-changes/live", head], network=False)
    date = _run(dest, ["log", "-1", "--format=%cI", head], network=False).decode().strip()
    folders = list_folders(dest, head)
    manifest = {"commit": head, "commit_date_utc": to_utc(date),
                "folders": folders, "layout": "game_data/<region>/<version>/DataLocal",
                "repo_url": url,
                "retrieved_utc": dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "schema_version": "1.0.0", "user_agent": USER_AGENT}
    (dest / MANIFEST).write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                                 encoding="utf-8")
    return manifest


def list_folders(repo: Path, commit: str) -> list[dict]:
    """Every game_data/<region>/<version>/DataLocal tree at `commit`."""
    out = _run(repo, ["-c", "core.quotePath=false", "ls-tree", "-r", "-d", commit, "game_data/"],
               network=False).decode("utf-8")
    found = []
    for line in out.splitlines():
        meta, path = line.split("\t", 1)
        parts = path.split("/")
        if (len(parts) == 4 and parts[0] == "game_data" and parts[1] in REGIONS
                and _VERSION_RE.match(parts[2]) and parts[3] == DATA_DIR):
            found.append({"datalocal_tree": meta.split()[2], "folder": "/".join(parts[:3]),
                          "game_version": parts[2], "region": parts[1]})
    found.sort(key=lambda f: (f["region"], version_key(f["game_version"])))
    return found


@dataclass(frozen=True)
class LiveFolder:
    region: str
    version: str
    folder: str
    tree: str


class LiveRepo:
    """A repository made by fetch_live. Reads never touch the network."""

    def __init__(self, repo: Path) -> None:
        path = repo / MANIFEST
        if not path.exists():
            raise GitError(f"{path} not found: run `bc-changes fetch --live` first")
        self.repo = repo
        self.manifest = json.loads(path.read_text(encoding="utf-8"))
        self.url = self.manifest["repo_url"]
        self.commit = self.manifest["commit"]
        self.commit_date_utc = self.manifest["commit_date_utc"]
        self.folders = {(f["region"], f["game_version"]): LiveFolder(
            f["region"], f["game_version"], f["folder"], f["datalocal_tree"])
            for f in self.manifest["folders"]}
        self._files: dict[str, dict[str, str]] = {}

    def ordered(self, region: str) -> list[LiveFolder]:
        rows = [f for (r, _), f in self.folders.items() if r == region]
        return sorted(rows, key=lambda f: version_key(f.version))

    def tree_files(self, tree: str) -> dict[str, str]:
        if tree not in self._files:
            out = _run(self.repo, ["ls-tree", tree], network=False).decode("utf-8")
            files = {}
            for line in out.splitlines():
                meta, name = line.split("\t", 1)
                kind, oid = meta.split()[1:3]
                if kind == "blob":
                    files[name] = oid
            self._files[tree] = files
        return self._files[tree]

    def missing(self, oids: set[str]) -> set[str]:
        """Which of `oids` are not in the local object store, without fetching."""
        if not oids:
            return set()
        trees = sorted({f.tree for f in self.folders.values()})
        out = _run(self.repo, ["rev-list", "--objects", "--missing=print", "--no-walk",
                               *trees], network=False).decode()
        absent = {line[1:].split()[0] for line in out.splitlines() if line.startswith("?")}
        return oids & absent

    def fetch_blobs(self, oids: set[str]) -> int:
        """One batched fetch of the blobs in `oids` that are not here yet.
        Returns how many were requested. Fails closed if any is still missing."""
        need = self.missing(oids)
        if need:
            _run(self.repo, ["-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "origin",
                             "--no-tags", "--no-write-fetch-head", "--recurse-submodules=no",
                             "--filter=blob:none", "--stdin"], network=True,
                 data="\n".join(sorted(need)).encode() + b"\n")
            still = self.missing(need)
            if still:
                raise GitError(f"{len(still)} file contents are still missing after the "
                               "batched fetch")
        return len(need)

    def read_blob(self, oid: str) -> bytes:
        return _run(self.repo, ["cat-file", "blob", oid], network=False)

    def snapshot(self, folder: LiveFolder) -> Snapshot:
        files = self.tree_files(folder.tree)
        return Snapshot(folder.region, folder.version, folder.folder, self.commit,
                        self.commit_date_utc, files, lambda name: self.read_blob(files[name]),
                        None, tree=folder.tree, repo_url=self.url,
                        source_name=LIVE_SOURCE_NAME, date_kind="commit_read")


def needed_oids(old: Snapshot, new: Snapshot) -> set[str]:
    """Blob ids a diff of two snapshots reads: files whose content id differs."""
    out = set()
    for name in set(old.files) | set(new.files):
        a, b = old.files.get(name), new.files.get(name)
        if a != b:
            out |= {x for x in (a, b) if x}
    return out
