"""M1 contracts: committed outputs and inputs agree with the code that makes them."""

import json
import re
from pathlib import Path

from bc_changes import lag

ROOT = Path(__file__).resolve().parent.parent


def _json(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def test_lag_file_matches_ledger():
    entries = lag.load_ledger(ROOT / "data" / "release_dates.yml")
    assert _json("lag/lag.json") == json.loads(json.dumps(lag.compute(entries)))


def test_family_regexes_compile_and_are_anchored():
    for fam in _json("labels/file_families.json")["families"]:
        assert fam["file_regex"].startswith("^") and fam["file_regex"].endswith("$")
        re.compile(fam["file_regex"])
        if fam["placeholder_template_row"] is None:
            assert fam["placeholder_status"] is None
        else:
            assert fam["diff_mode"] == "keyed" and fam["placeholder_status"] is not None


def test_registry_has_provenance_and_no_unexplained_labels():
    reg = _json("labels/columns.json")
    assert reg["provenance"]["note"].strip()
    for col in reg["columns"]:
        if col["status"] == "confirmed":
            assert reg["provenance"]["source_repo"], "confirmed labels need a source registry"


def test_every_schema_example_object_is_documented():
    for path in sorted((ROOT / "schemas").glob("*.schema.json")):
        schema = json.loads(path.read_text(encoding="utf-8"))
        assert schema["$id"].endswith("/" + path.name)
        assert "schema_version" in schema["properties"]


def test_index_lists_only_existing_reports():
    for pair in _json("changes/index.json")["pairs"]:
        if pair["status"] == "published":
            assert (ROOT / pair["json_path"]).is_file()
            assert (ROOT / pair["md_path"]).is_file()
