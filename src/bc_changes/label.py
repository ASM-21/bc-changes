"""Layer 2: column labels and change direction.

Only registry entries with status `confirmed` are applied (spec section 5,
acceptance criterion 2). Every other column is `col_<index>` with
label_status `not_confirmed`, and its direction is `unknown`. The registry in
labels/columns.json is empty until bc-dataset publishes one (DECISIONS D9).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from bc_changes.normalize import as_number

CONFIRMED = "confirmed"


@dataclass(frozen=True)
class Label:
    name: str
    status: str  # "confirmed" or "not_confirmed"
    higher_is_better: bool | None


class Registry:
    def __init__(self, entries: list[dict], note: str = "") -> None:
        self.note = note
        self._entries = [(re.compile(e["file_regex"]), e["column_index"], e["label"],
                          e["higher_is_better"]) for e in entries if e["status"] == CONFIRMED]

    @classmethod
    def load(cls, path: Path) -> Registry:
        data = json.loads(path.read_text(encoding="utf-8"))
        return cls(data["columns"], data["provenance"]["note"])

    @property
    def confirmed_count(self) -> int:
        return len(self._entries)

    def label(self, file: str, column_index: int) -> Label:
        for regex, index, name, hib in self._entries:
            if index == column_index and regex.fullmatch(file):
                return Label(name, CONFIRMED, hib)
        return Label(f"col_{column_index}", "not_confirmed", None)


def direction(label: Label, old: str | None, new: str | None) -> str:
    """buff or nerf only for a confirmed column with a known better direction
    and two numeric values; unknown otherwise. Unknown stays unknown."""
    if label.status != CONFIRMED or label.higher_is_better is None:
        return "unknown"
    a, b = as_number(old), as_number(new)
    if a is None or b is None:
        return "unknown"
    if a == b:
        return "neutral"
    went_up = b > a
    return "buff" if went_up == label.higher_is_better else "nerf"
