"""Layer 2: column labels and change direction.

Only registry entries with status `confirmed` are applied (spec section 5,
acceptance criterion 2). Every other column is `col_<index>` with
label_status `not_confirmed`, and its direction is `unknown`.

labels/columns.json is a vendored slice of bc-dataset's registry
(bc_changes.vendor, DECISIONS D35). On 2026-10-23 it holds no confirmed
entry, so no label is applied. Direction follows the registry's
`higher_is_better`: "true" or "false" give buff or nerf, "neutral" gives
neutral, anything else gives unknown (D36). Two confirmed entries that claim
the same file and column with different labels cancel each other: neither is
applied.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from bc_changes.normalize import as_number

CONFIRMED = "confirmed"
NOT_CONFIRMED = "not_confirmed"


@dataclass(frozen=True)
class Label:
    name: str
    status: str  # "confirmed" or "not_confirmed"
    higher_is_better: str | None  # "true", "false", "neutral" or None


def _hib(value) -> str | None:
    """Registry values are strings; older slices used booleans."""
    if value is True or value == "true":
        return "true"
    if value is False or value == "false":
        return "false"
    if value == "neutral":
        return "neutral"
    return None


class Registry:
    def __init__(self, entries: list[dict], note: str = "", provenance: dict | None = None
                 ) -> None:
        self.note = note
        self.provenance = provenance or {}
        self.vendored_count = len(entries)
        found: dict[tuple[str, int], tuple[re.Pattern[str], str, str | None]] = {}
        clash: set[tuple[str, int]] = set()
        for e in entries:
            if e["status"] != CONFIRMED:
                continue
            key = (e["file_regex"], e["column_index"])
            item = (re.compile(e["file_regex"]), e["label"], _hib(e["higher_is_better"]))
            if key in found and found[key][1:] != item[1:]:
                clash.add(key)
            found[key] = item
        self.conflicts = sorted(clash)
        self._entries = [(regex, index, name, hib) for (_, index), (regex, name, hib)
                         in sorted(found.items()) if (regex.pattern, index) not in clash]

    @classmethod
    def load(cls, path: Path) -> Registry:
        data = json.loads(path.read_text(encoding="utf-8"))
        return cls(data["columns"], data["provenance"]["note"], data["provenance"])

    @property
    def confirmed_count(self) -> int:
        return len(self._entries)

    def label(self, file: str, column_index: int) -> Label:
        for regex, index, name, hib in self._entries:
            if index == column_index and regex.fullmatch(file):
                return Label(name, CONFIRMED, hib)
        return Label(f"col_{column_index}", NOT_CONFIRMED, None)


def direction(label: Label, old: str | None, new: str | None) -> str:
    """buff or nerf only for a confirmed column with a known better direction
    and two numeric values; neutral for a confirmed column the registry calls
    neutral; unknown otherwise. Unknown stays unknown."""
    if label.status != CONFIRMED or label.higher_is_better is None:
        return "unknown"
    if label.higher_is_better == "neutral":
        return "neutral"
    a, b = as_number(old), as_number(new)
    if a is None or b is None:
        return "unknown"
    if a == b:
        return "neutral"
    went_up = b > a
    return "buff" if went_up == (label.higher_is_better == "true") else "nerf"
