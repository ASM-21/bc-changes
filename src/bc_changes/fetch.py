"""Read upstream data versions as snapshots.

Two sources:
- GitHistory: a local git clone of BCData (a blobless partial clone is
  enough; git fetches only the blobs that are read). Older versions live only
  in history (docs/RECON.md section 3.2), so the whole first-parent history
  is walked once to find every version folder and its DataLocal trees.
- dir_snapshot: a plain folder, used by fixtures and tests.

A data version is (region, folder version), identified by the folder name,
never by the commit message (DECISIONS D2). Its content is read from the last
commit in which the folder exists (D3). When a folder had more than one
distinct DataLocal tree over its life, the earlier trees are reported so the
caller can check that they differ only in formatting.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import subprocess
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from bc_changes.versions import FolderName, parse_folder, version_key

DATA_DIR = "DataLocal"
HISTORY_SOURCE_NAME = "BCData (fieryhenry), GitHub copy"


def git_blob_id(data: bytes) -> str:
    """The object id git gives these bytes, so folders and git trees agree."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data, usedforsecurity=False).hexdigest()


@dataclass
class Snapshot:
    region: str
    version: str
    folder: str
    commit: str | None
    commit_date_utc: str | None
    files: dict[str, str]  # file name inside DataLocal -> content id (git blob id)
    reader: Callable[[str], bytes] = field(repr=False)
    prefetch: Callable[[set[str]], None] | None = field(default=None, repr=False)
    tree: str | None = None  # DataLocal tree id, the content identity (D67)
    repo_url: str | None = None
    source_name: str | None = None
    # first_commit_with_content: the commit that first held this exact
    # DataLocal tree (history, D33). commit_read: the commit a shallow live
    # fetch read; the folder may be older (D67).
    date_kind: str = "first_commit_with_content"
    _cache: dict[str, bytes] = field(default_factory=dict, repr=False)

    def read(self, name: str) -> bytes:
        if name not in self._cache:
            self._cache[name] = self.reader(name)
        return self._cache[name]

    def ref(self) -> dict:
        return {"commit": self.commit, "commit_date_utc": self.commit_date_utc,
                "datalocal_tree": self.tree, "date_kind": self.date_kind,
                "folder": self.folder,
                "game_version": self.version, "region": self.region,
                "repo_url": self.repo_url}


def dir_snapshot(path: Path, region: str, version: str, folder: str | None = None) -> Snapshot:
    """Snapshot of `<path>/DataLocal`, or of `path` itself when it has no DataLocal."""
    base = path / DATA_DIR if (path / DATA_DIR).is_dir() else path
    files = {p.name: git_blob_id(p.read_bytes()) for p in sorted(base.iterdir()) if p.is_file()}
    return Snapshot(region, version, folder or path.name, None, None, files,
                    lambda name: (base / name).read_bytes())


def to_utc(iso: str) -> str:
    stamp = dt.datetime.fromisoformat(iso).astimezone(dt.UTC)
    return stamp.strftime("%Y-%m-%dT%H:%M:%SZ")


@dataclass
class TreeSeen:
    tree: str          # DataLocal tree id
    first_commit: str  # first commit where this tree appeared
    first_date_utc: str
    folder: str = ""   # the folder's name in that commit (it can be renamed later)


@dataclass
class VersionHistory:
    name: FolderName
    last_commit: str
    last_date_utc: str
    trees: list[TreeSeen]  # distinct DataLocal trees in order of appearance
    folders: list[str]  # every folder name the version had, oldest first

    @property
    def final_tree(self) -> str:
        return self.trees[-1].tree


class GitError(RuntimeError):
    pass


class GitHistory:
    def __init__(self, repo: Path, url: str | None = None) -> None:
        self.repo = repo
        self.url = url or self._origin() or str(repo)

    def _git(self, *args: str, data: bytes | None = None) -> bytes:
        proc = subprocess.run(["git", "-C", str(self.repo), *args], input=data,
                              capture_output=True, check=False)
        if proc.returncode != 0:
            raise GitError(f"git {' '.join(args[:3])} failed: "
                           f"{proc.stderr.decode('utf-8', 'replace').strip()}")
        return proc.stdout

    def _origin(self) -> str | None:
        try:
            return self._git("config", "--get", "remote.origin.url").decode().strip() or None
        except GitError:
            return None

    def commits(self, rev: str = "HEAD") -> list[tuple[str, str]]:
        out = self._git("log", "--first-parent", "--reverse", "--format=%H %cI", rev)
        return [tuple(line.split(" ", 1)) for line in out.decode().splitlines() if line]

    def datalocal_trees(self, commit: str) -> dict[str, str]:
        """Top-level folder name -> its DataLocal tree id, for one commit."""
        out = self._git("-c", "core.quotePath=false", "ls-tree", "-r", "-d", commit)
        found = {}
        for line in out.decode("utf-8").splitlines():
            meta, path = line.split("\t", 1)
            parts = path.split("/")
            if len(parts) == 2 and parts[1] == DATA_DIR:
                found[parts[0]] = meta.split()[2]
        return found

    def versions(self, aliases: dict[str, FolderName], rev: str = "HEAD"
                 ) -> dict[tuple[str, str], VersionHistory]:
        """Every data version in first-parent history, keyed by (region, version)."""
        seen: dict[tuple[str, str], VersionHistory] = {}
        for commit, date in self.commits(rev):
            date_utc = to_utc(date)
            for folder, tree in sorted(self.datalocal_trees(commit).items()):
                parsed = parse_folder(folder, aliases)
                if parsed is None:
                    continue
                key = (parsed.region, parsed.version)
                hist = seen.get(key)
                if hist is None:
                    seen[key] = VersionHistory(parsed, commit, date_utc,
                                               [TreeSeen(tree, commit, date_utc, folder)],
                                               [folder])
                    continue
                if hist.last_commit == commit and hist.name.folder != folder:
                    raise GitError(f"commit {commit[:7]} has two folders for {key[0]} "
                                   f"{key[1]}: {hist.name.folder} and {folder}")
                if folder not in hist.folders:
                    hist.folders.append(folder)  # renamed, for example 12.0.0en to 12.0.0
                hist.name = parsed
                hist.last_commit, hist.last_date_utc = commit, date_utc
                if hist.trees[-1].tree != tree:
                    hist.trees.append(TreeSeen(tree, commit, date_utc, folder))
        return seen

    def tree_files(self, tree: str) -> dict[str, str]:
        out = self._git("ls-tree", tree).decode("utf-8")
        files = {}
        for line in out.splitlines():
            meta, name = line.split("\t", 1)
            kind, oid = meta.split()[1:3]
            if kind == "blob":
                files[name] = oid
        return files

    def prefetch(self, tree: str, oids: set[str]) -> None:
        """Fetch, in one request, the blobs a partial clone does not have yet.
        Without this, git fetches each missing blob in its own request."""
        listing = self._git("rev-list", "--objects", "--missing=print", tree).decode()
        missing = sorted({line[1:].split()[0] for line in listing.splitlines()
                          if line.startswith("?")} & oids)
        if missing:
            self._git("-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "origin",
                      "--no-tags", "--no-write-fetch-head", "--recurse-submodules=no",
                      "--filter=blob:none", "--stdin", data="\n".join(missing).encode() + b"\n")

    def read_blob(self, oid: str) -> bytes:
        return self._git("cat-file", "blob", oid)

    def rev_parse(self, rev: str = "HEAD") -> str:
        return self._git("rev-parse", "--verify", f"{rev}^{{commit}}").decode().strip()

    @staticmethod
    def snapshot_commit(hist: VersionHistory) -> str:
        """The commit a snapshot of the final tree is stamped with (D33)."""
        tree = hist.final_tree
        return next(t for t in reversed(hist.trees) if t.tree == tree).first_commit

    def snapshot(self, hist: VersionHistory, tree: str | None = None) -> Snapshot:
        tree = tree or hist.final_tree
        files = self.tree_files(tree)
        # Stamp the commit that introduced this exact content (D33), not a
        # later commit that only touched other folders.
        seen = next(t for t in reversed(hist.trees) if t.tree == tree)
        commit, date = seen.first_commit, seen.first_date_utc
        # The folder as it was named in that commit, so commit and folder name a real
        # path (delta audit 2, minor 7: EN 12.0.0 was 12.0.0en at 58ed07a, renamed later).
        folder = seen.folder or hist.name.folder
        return Snapshot(hist.name.region, hist.name.version, folder, commit, date,
                        files, lambda name: self.read_blob(files[name]),
                        lambda oids: self.prefetch(tree, oids), tree=tree,
                        repo_url=self.url, source_name=HISTORY_SOURCE_NAME)


def ordered(histories: dict[tuple[str, str], VersionHistory], region: str
            ) -> list[VersionHistory]:
    """The region's versions, oldest first, compared as integer tuples."""
    rows = [h for (r, _), h in histories.items() if r == region]
    return sorted(rows, key=lambda h: version_key(h.name.version))
