"""docs/ACCURACY.md must not rate names higher than their source rates them
(docs/AUDIT.md: the names row said cross-checked while every vendored names
slice has registry status single-source)."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORDER = ["unverified", "single-source", "cross-checked", "verified-in-game"]


def _row(label: str) -> list[str]:
    for line in (ROOT / "docs" / "ACCURACY.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] == label:
            return cells
    raise AssertionError(f"no row {label!r} in docs/ACCURACY.md")


def test_names_status_is_not_above_the_registry_status_of_any_region():
    status = _row("Unit and enemy names")[1]
    for path in sorted((ROOT / "labels" / "names").glob("*.json")):
        registry = json.loads(path.read_text(encoding="utf-8"))["status"]["registry_status"]
        assert ORDER.index(status) <= ORDER.index(registry), (path.name, status, registry)
