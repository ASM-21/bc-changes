"""Golden-test loader: human-checked cases in tests/golden/*.yml (CLAUDE.md A1, S4).

Each case is validated against schemas/golden_case.schema.json, then checked
against the published reports in changes/. A case whose report is not
published fails, so a golden case cannot silently stop being tested.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
GOLDEN_DIR = ROOT / "tests" / "golden"
SCHEMA = ROOT / "schemas" / "golden_case.schema.json"


@dataclass
class Case:
    path: Path
    data: dict[str, Any]

    @property
    def id(self) -> str:
        return self.data["id"]


def load_cases(directory: Path = GOLDEN_DIR) -> list[Case]:
    validator = Draft202012Validator(json.loads(SCHEMA.read_text(encoding="utf-8")))
    cases = []
    seen = set()
    for path in sorted(directory.glob("*.yml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
        if errors:
            raise ValueError(f"{path.name}: {errors[0].message}")
        if data["id"] in seen:
            raise ValueError(f"{path.name}: duplicate case id {data['id']}")
        seen.add(data["id"])
        cases.append(Case(path, data))
    return cases


def check_case(case: Case, root: Path = ROOT) -> str | None:
    """Return None when the case holds, else a plain reason."""
    d = case.data
    report_path = root / "changes" / d["region"] / f"{d['from_version']}__{d['to_version']}.json"
    if not report_path.is_file():
        return f"report {report_path.relative_to(root)} is not published"
    report = json.loads(report_path.read_text(encoding="utf-8"))
    files = {f["file"]: f for f in report["files"]}
    entry = files.get(d["file"])
    if entry is None:
        return f"{d['file']} is not listed as changed"
    records = [json.loads(line) for rel in entry["detail_paths"]
               for line in (root / rel).read_text(encoding="utf-8").splitlines()]
    if d["column_index"] is None:
        for rec in records:
            if rec["record"] == "row_added" and rec["row_index"] == d["row_index"]:
                return None
        return f"row {d['row_index']} is not listed as added"
    for cell in records:
        if (cell["record"] == "cell" and cell["row_index"] == d["row_index"]
                and cell["column_index"] == d["column_index"]):
            if cell["old"] == d["expected_old"] and cell["new"] == d["expected_new"]:
                return None
            return (f"row {d['row_index']} column {d['column_index']}: report says "
                    f"{cell['old']!r} -> {cell['new']!r}, case expects "
                    f"{d['expected_old']!r} -> {d['expected_new']!r}")
    for col in entry["appended_columns"]:
        if (col["column_index"] == d["column_index"] and d["expected_old"] is None
                and d["expected_new"] == col["common_value"]):
            return None  # an appended column holding its common value (D50)
    return f"row {d['row_index']} column {d['column_index']} is not listed as changed"
