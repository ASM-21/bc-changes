"""Cross-check reports against human-filled lists from the wiki (spec section 9).

Each file in data/crosscheck/ names one published version pair and lists
what a wiki version page says was new in it, one item per unit, form or
enemy, each with the wiki URL it came from. The harness compares that list
with the report's `content` section. Files whose status is `template` are
not filled yet and are skipped; filling them is a human task
(docs/HUMAN_VERIFICATION.md).

A difference that a person has investigated can be listed under
`explained` with its reason. It then no longer fails the check, but it is
still printed. An explanation for an item that is not actually different
fails the check, so explanations cannot go stale silently.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import yaml


@dataclass
class Result:
    path: str
    status: str  # skipped, ok, ok_explained, mismatch, missing_report
    missing: list[str] = field(default_factory=list)  # on the wiki, not in the report
    extra: list[str] = field(default_factory=list)  # in the report, not on the wiki list
    matched: int = 0
    explained: list[str] = field(default_factory=list)
    stale: list[str] = field(default_factory=list)  # explained, but not a difference

    @property
    def failed(self) -> int:
        return 1 if self.status in ("mismatch", "missing_report") else 0


    def line(self) -> str:
        if self.status == "skipped":
            return f"{self.path}: template, not filled yet (skipped)"
        if self.status == "missing_report":
            return f"{self.path}: no published report for this pair"
        text = f"{self.path}: {self.status}, {self.matched} matched"
        if self.missing:
            text += f"; on the wiki list but not in the report: {', '.join(self.missing)}"
        if self.extra:
            text += f"; in the report but not on the wiki list: {', '.join(self.extra)}"
        if self.explained:
            text += f"; explained differences: {', '.join(self.explained)}"
        if self.stale:
            text += f"; explained but not different: {', '.join(self.stale)}"
        return text


def report_items(content: dict) -> set[str]:
    items = {f"unit {u['unit_id']}" for u in content["units_added"]}
    items |= {f"unit {f['unit_id']} form {f['form']}" for f in content["forms_added"]}
    items |= {f"enemy {e['enemy_id']}" for e in content["enemies_added"] if not e["placeholder"]}
    items |= {f"enemy {e['enemy_id']}" for e in content["placeholders_filled"]}
    return items


def expected_items(spec: dict) -> set[str]:
    out = set()
    for item in spec.get("expected") or []:
        if item["type"] == "unit":
            out.add(f"unit {item['unit_id']}")
        elif item["type"] == "form":
            out.add(f"unit {item['unit_id']} form {item['form']}")
        else:
            out.add(f"enemy {item['enemy_id']}")
    return out


def check(root: Path, path: Path) -> Result:
    rel = path.relative_to(root).as_posix()
    spec = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if spec.get("status") != "filled":
        return Result(rel, "skipped")
    stem = f"{spec['from_version']}__{spec['to_version']}"
    report = root / "changes" / spec["region"] / f"{stem}.json"
    if not report.exists():
        return Result(rel, "missing_report")
    content = json.loads(report.read_text(encoding="utf-8"))["content"]
    got, want = report_items(content), expected_items(spec)
    key = lambda s: [int(p) if p.isdigit() else p for p in s.split()]  # noqa: E731
    missing = sorted(want - got, key=key)
    extra = sorted(got - want, key=key)
    notes = {(e["side"], e["item"]) for e in spec.get("explained") or []}
    explained = sorted([i for i in missing if ("missing", i) in notes]
                       + [i for i in extra if ("extra", i) in notes], key=key)
    stale = sorted((f"{side} {item}" for side, item in notes
                    if item not in (missing if side == "missing" else extra)))
    missing = [i for i in missing if ("missing", i) not in notes]
    extra = [i for i in extra if ("extra", i) not in notes]
    passed = "ok_explained" if explained else "ok"
    status = "mismatch" if missing or extra or stale else passed
    return Result(rel, status, missing, extra, len(want & got), explained, stale)


def run_all(root: Path) -> list[Result]:
    folder = root / "data" / "crosscheck"
    return [check(root, p) for p in sorted(folder.glob("*.yml"))] if folder.is_dir() else []
