"""Row-key rules per file family, from the reviewed table labels/file_families.json
(DECISIONS D5). The first family whose regex matches the whole file name wins.
A file that matches no family is compared as a whole file only."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Family:
    family: str
    regex: re.Pattern[str]
    diff_mode: str  # "keyed" or "positional"
    key_status: str
    placeholder_template_row: int | None
    placeholder_status: str | None
    entity_kind: str | None = None  # rule name for bc_changes.entity, or None
    key_independence_unproven: bool = False  # shown as cross-checked* (D59)


class FamilyTable:
    def __init__(self, families: list[Family]) -> None:
        self.families = families

    @classmethod
    def load(cls, path: Path) -> FamilyTable:
        data = json.loads(path.read_text(encoding="utf-8"))
        return cls([Family(f["family"], re.compile(f["file_regex"]), f["diff_mode"],
                           f["key_status"], f["placeholder_template_row"],
                           f["placeholder_status"],
                           (f.get("entity") or {}).get("kind"),
                           bool(f.get("key_independence_unproven")))
                    for f in data["families"]])

    def match(self, name: str) -> Family | None:
        for fam in self.families:
            if fam.regex.fullmatch(name):
                return fam
        return None
