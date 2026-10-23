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


def make_root(path: Path) -> Path:
    """A SYNTHETIC repository root for pipeline tests: the SYNTHETIC family
    table, an empty registry slice, no names, and the real data/ ledgers."""
    import json

    repo = Path(__file__).resolve().parent.parent
    (path / "labels").mkdir(parents=True)
    fams = [{"diff_mode": f.diff_mode, "entity": None, "family": f.family,
             "file_regex": f.regex.pattern, "key_status": f.key_status, "note": "SYNTHETIC",
             "placeholder_status": f.placeholder_status,
             "placeholder_template_row": f.placeholder_template_row, "sources": []}
            for f in FAMILIES.families]
    (path / "labels" / "file_families.json").write_text(json.dumps(
        {"families": fams, "note": "SYNTHETIC", "schema_version": "1.0.0"}))
    (path / "labels" / "columns.json").write_text(json.dumps(
        {"columns": [], "provenance": {"note": "SYNTHETIC empty registry", "sha256": None,
                                       "source_commit": None, "source_repo": None,
                                       "source_tag": None, "vendored_on": None},
         "schema_version": "1.0.0"}))
    (path / "data").mkdir()
    for name in ("accepted_mass_changes.yml", "release_dates.yml", "source.yml"):
        shutil.copy(repo / "data" / name, path / "data" / name)
    (path / "data" / "folder_aliases.yml").write_text("schema_version: '1.0.0'\naliases: []\n")
    return path
