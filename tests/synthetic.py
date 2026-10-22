"""SYNTHETIC test data helpers. Everything made here tests plumbing only and
is not game data (CLAUDE.md A5). File names start with SYNTHETIC_."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

from bc_changes.fetch import Snapshot, git_blob_id
from bc_changes.key import Family, FamilyTable
from bc_changes.label import Registry

FAMILIES = FamilyTable([
    Family("synthetic_keyed", re.compile(r"^SYNTHETIC_keyed\.csv$"), "keyed", "unverified", 2,
           "unverified"),
    Family("synthetic_unit", re.compile(r"^SYNTHETIC_unit[0-9]{3}\.csv$"), "keyed",
           "unverified", None, None),
    Family("synthetic_stage", re.compile(r"^SYNTHETIC_stage_[0-9]+\.csv$"), "positional",
           "unverified", None, None),
])

EMPTY_REGISTRY = Registry([], "SYNTHETIC empty registry")


def snap(files: dict[str, bytes | str], region: str = "en", version: str = "1.0.0",
         commit: str | None = None, date: str | None = None) -> Snapshot:
    data = {k: v.encode("utf-8") if isinstance(v, str) else v for k, v in files.items()}
    return Snapshot(region, version, f"{version}{region}", commit, date,
                    {k: git_blob_id(v) for k, v in data.items()}, lambda name: data[name])


def git(repo: Path, *args: str) -> str:
    env_args = ["-c", "user.name=SYNTHETIC", "-c", "user.email=synthetic@example.invalid",
                "-c", "commit.gpgsign=false"]
    return subprocess.run(["git", "-C", str(repo), *env_args, *args], check=True,
                          capture_output=True, text=True).stdout


def commit_tree(repo: Path, tree: dict[str, bytes | str], message: str, date: str) -> None:
    """Replace the working tree with `tree` (paths relative to repo) and commit."""
    for path in list(repo.iterdir()):
        if path.name != ".git":
            shutil.rmtree(path) if path.is_dir() else path.unlink()
    for rel, content in tree.items():
        target = repo / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content.encode("utf-8") if isinstance(content, str) else content)
    git(repo, "add", "-A")
    subprocess.run(["git", "-C", str(repo), "-c", "user.name=SYNTHETIC", "-c",
                    "user.email=synthetic@example.invalid", "-c", "commit.gpgsign=false",
                    "commit", "-q", "--allow-empty", "-m", message],
                   check=True, env={**os.environ, "GIT_COMMITTER_DATE": date,
                                    "GIT_AUTHOR_DATE": date})
