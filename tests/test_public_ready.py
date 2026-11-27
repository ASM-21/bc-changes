"""The repo is to be published: no tracked file may say where things sat on the build machine.

D79 (after bc-calc delta audit 3, 45479ec). docs/inputs/bc-dataset/PROVENANCE.json named the
dev-only release zips by absolute paths under the sandbox's scratch folder. Now each zip is
named by its file name only and `bc-changes vendor --releases DIR` finds it. These tests fail
if a build-machine path or a session link comes back in any tracked text file (session links
belong in commit trailers only), or if a dev-only zip is named by more than its file name.
"""

import json
import subprocess
from pathlib import Path, PurePosixPath, PureWindowsPath

ROOT = Path(__file__).resolve().parents[1]

# Built from parts so that this file does not match itself.
SANDBOX_MARKERS = ("/home/" + "claude", "/tmp/" + "claude", "/root/" + ".",
                   "claude.ai/code/" + "session_")


def _tracked_text_files():
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True,
                         capture_output=True).stdout
    for name in out.decode("utf-8").split("\0"):
        path = ROOT / name
        if not name or not path.is_file():
            continue
        try:
            yield name, path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # binary


def test_no_tracked_file_names_a_path_or_session_of_the_build_machine():
    found = [f"{name}: {marker}" for name, text in _tracked_text_files()
             for marker in SANDBOX_MARKERS if marker in text]
    assert not found, found


def test_dev_only_zips_are_named_by_file_name_only():
    prov = json.loads((ROOT / "docs" / "inputs" / "bc-dataset" / "PROVENANCE.json")
                      .read_text(encoding="utf-8"))
    assets = {**prov.get("release_assets", {}), **prov.get("release_assets_dev_only", {})}
    assert assets
    for key, asset in assets.items():
        name = asset["path"]
        assert name.endswith(".zip"), key
        assert PurePosixPath(name).name == name and PureWindowsPath(name).name == name, key
