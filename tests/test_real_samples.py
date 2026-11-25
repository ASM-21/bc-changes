"""Small real excerpts of upstream files (fixtures/real/, provenance in each
PROVENANCE.json). These check that behaviours seen in real history (RECON 3.7,
3.8) come out of the engine as designed, with the real family table."""

import hashlib
import json
from pathlib import Path

import pytest

from bc_changes import build, fetch

ROOT = Path(__file__).resolve().parent.parent
REAL = ROOT / "fixtures" / "real"


def ctx():
    return build.Context.load(ROOT, repo_url="fixtures/real")


def pair(name):
    prov = json.loads((REAL / name / "PROVENANCE.json").read_text(encoding="utf-8"))
    snaps = [fetch.dir_snapshot(REAL / name / f["folder"], f["region"], f["version"])
             for f in prov["files"]]
    return prov, snaps


@pytest.mark.parametrize("name", ["unitbuy_mass_change", "t_unit_appended_column"])
def test_provenance_matches_samples(name):
    prov, _ = pair(name)
    for f in prov["files"]:
        data = (REAL / name / f["folder"] / Path(f["path"]).name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == f["sha256_sample"]
        assert len(f["commit"]) == 40 and f["lines_taken"] <= 25


def test_real_mass_change_is_held_then_released_by_acceptance():
    _, (old, new) = pair("unitbuy_mass_change")
    c = ctx()
    c.accepted = []  # without data/accepted_mass_changes.yml's real entry (D72)
    out = build.build_pair(old, new, c)
    assert out.status == "held" and out.reasons[0].startswith("unitbuy.csv:")
    c.accepted = [{"region": "en", "from_version": "14.3.0", "to_version": "14.4.0",
                   "file": "unitbuy.csv", "reviewed_by": "test", "reviewed_on": "2026-10-22",
                   "reason": "test acceptance of the real sample"}]
    out = build.build_pair(old, new, c)
    assert out.status == "published"
    cells = out.report["files"][0]["cells"]
    col14 = [c for c in cells if c["column_index"] == 14]
    assert col14 and all(c["label_status"] == "not_confirmed" for c in cells)
    # RECON 3.8 said every value was multiplied by 10. The sample shows that
    # holds only for small values (1 to 10); 1009 became 1000090 (DECISIONS D27).
    assert col14 == cells and [c["row_index"] for c in col14] == list(range(1, 25))
    assert (col14[0]["old"], col14[0]["new"]) == ("1", "10")
    assert (col14[8]["old"], col14[8]["new"]) == ("1009", "1000090")


def test_real_appended_column_is_an_event():
    _, (old, new) = pair("t_unit_appended_column")
    out = build.build_pair(old, new, ctx())
    assert out.status == "published"
    assert out.report["events"] == [{"file": "t_unit.csv", "new_max_columns": 103,
                                     "old_max_columns": 102, "type": "columns_appended"}]
    f = out.report["files"][0]
    # Every row gained column 102 with value 0: summarized, no single cells (D50).
    assert f["cells"] == []
    assert [(a["column_index"], a["common_value"], a["rows_with_column"],
             a["rows_with_common_value"]) for a in f["appended_columns"]] == [(102, "0", 5, 5)]
