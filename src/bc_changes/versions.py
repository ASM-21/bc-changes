"""Region codes, version strings and upstream folder names.

A data version is (region, folder version), named by the upstream folder,
never by the commit message (DECISIONS D2). Folders are named
`<version><region>`, for example `14.7.0en`. A few early EN folders have no
suffix; they are listed with evidence in data/folder_aliases.yml rather than
guessed in code.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

REGIONS = ("en", "jp", "kr", "tw")
_FOLDER_RE = re.compile(r"^(?P<version>[0-9]+(?:\.[0-9]+)+)(?P<region>en|jp|kr|tw)$")
_VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")


def version_key(version: str) -> tuple[int, ...]:
    """Compare versions as integer tuples (CLAUDE.md section 8)."""
    if not _VERSION_RE.match(version):
        raise ValueError(f"not a version string: {version!r}")
    return tuple(int(part) for part in version.split("."))


@dataclass(frozen=True)
class FolderName:
    folder: str
    region: str
    version: str
    status: str  # how the region was established: "suffix" or the alias status


def load_aliases(path: Path) -> dict[str, FolderName]:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    out = {}
    for entry in data.get("aliases") or []:
        out[entry["folder"]] = FolderName(entry["folder"], entry["region"], entry["version"],
                                          entry["status"])
    return out


def parse_folder(name: str, aliases: dict[str, FolderName]) -> FolderName | None:
    """Return the parsed folder, or None for names that are not data versions
    (for example `en_server`, `latest.txt` or an old `.zip`)."""
    if name in aliases:
        return aliases[name]
    match = _FOLDER_RE.match(name)
    if not match:
        return None
    return FolderName(name, match["region"], match["version"], "suffix")
