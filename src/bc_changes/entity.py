"""Which unit, form or enemy a row belongs to, and its name.

IDs follow bc-dataset's docs/ID_SCHEME.md (DECISIONS D37). Each file family in
labels/file_families.json names one of three fixed rules:

- unit_form_by_file: `unitNNN.csv`; unit_id = NNN - 1, form = row index.
- unit_by_row: `unitbuy.csv`, `unitlevel.csv`; unit_id = row index.
- enemy_by_row: `t_unit.csv`; enemy_id = row index - 2. Rows 0 and 1 are
  header lines and belong to no enemy.

Every other file has no entity: stages have no `stage_id` in bc-dataset.

Names come only from bc-dataset's names table, vendored per region in
labels/names/<region>.json (D39). They are the newest version's names and are
shown for an ID in every pair, since IDs never change across versions.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

_UNIT_FILE = re.compile(r"^unit([0-9]{3,})\.csv$")
ENEMY_HEADER_ROWS = 2


def entity_for(kind: str | None, file: str, row_index: int) -> dict | None:
    """The entity a row belongs to under the family's rule, or None."""
    if kind == "unit_form_by_file":
        m = _UNIT_FILE.match(file)
        if not m or int(m[1]) < 1:
            return None
        return {"enemy_id": None, "form": row_index, "type": "unit_form",
                "unit_id": int(m[1]) - 1}
    if kind == "unit_by_row":
        return {"enemy_id": None, "form": None, "type": "unit", "unit_id": row_index}
    if kind == "enemy_by_row":
        if row_index < ENEMY_HEADER_ROWS:
            return None
        return {"enemy_id": row_index - ENEMY_HEADER_ROWS, "form": None, "type": "enemy",
                "unit_id": None}
    return None


def unit_id_of_file(file: str) -> int | None:
    m = _UNIT_FILE.match(file)
    return int(m[1]) - 1 if m and int(m[1]) >= 1 else None


@dataclass
class Names:
    """One region's names slice. Empty when the slice is missing."""

    region: str
    game_version: str | None = None
    lang: str | None = None
    units: dict[int, list[str | None]] = field(default_factory=dict)
    enemies: dict[int, str] = field(default_factory=dict)
    provenance: dict = field(default_factory=dict)
    status: dict = field(default_factory=dict)

    @classmethod
    def load(cls, folder: Path, region: str) -> Names:
        path = folder / f"{region}.json"
        if not path.exists():
            return cls(region)
        data = json.loads(path.read_text(encoding="utf-8"))
        return cls(region, data["game_version"], data["lang"],
                   {int(k): v for k, v in data["units"].items()},
                   {int(k): v for k, v in data["enemies"].items()},
                   data["provenance"], data["status"])

    @property
    def available(self) -> bool:
        return self.game_version is not None

    def unit_form(self, unit_id: int, form: int) -> str | None:
        forms = self.units.get(unit_id) or []
        return forms[form] if 0 <= form < len(forms) else None

    def name(self, ent: dict | None) -> str | None:
        if ent is None:
            return None
        if ent["type"] == "enemy":
            return self.enemies.get(ent["enemy_id"])
        form = ent["form"] if ent["type"] == "unit_form" else 0
        return self.unit_form(ent["unit_id"], form)

    def meta(self) -> dict | None:
        """What a report says about its names."""
        if not self.available:
            return None
        return {
            "game_version": self.game_version,
            "lang": self.lang,
            "region": self.region,
            "registry_status": self.status.get("registry_status"),
            "source_commit": self.provenance.get("source_commit"),
            "source_repo": self.provenance.get("source_repo"),
            "verification": self.status.get("verification"),
        }


def named(ent: dict | None, names: Names) -> dict | None:
    """The entity with its name filled in (None when there is no entity)."""
    if ent is None:
        return None
    return {**ent, "name": names.name(ent)}


def describe(ent: dict | None) -> str:
    """Short fixed text for an entity, for Markdown tables."""
    if ent is None:
        return ""
    if ent["type"] == "enemy":
        text = f"enemy {ent['enemy_id']}"
    elif ent["type"] == "unit_form":
        text = f"unit {ent['unit_id']} form {ent['form']}"
    else:
        text = f"unit {ent['unit_id']}"
    name = ent.get("name")
    return f"{text} ({name})" if name else text
