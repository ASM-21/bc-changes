"""Parity and Markdown reports on SYNTHETIC data, plus schema validity of what
the code produces."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from bc_changes import build, parity, report
from tests.synthetic import EMPTY_REGISTRY, FAMILIES, snap

ROOT = Path(__file__).resolve().parent.parent
KEYED = "SYNTHETIC_keyed.csv"
SOURCE = {"name": "SYNTHETIC", "repo_url": "SYNTHETIC", "scope": "DataLocal"}


def validator(name):
    schemas = [json.loads(p.read_text(encoding="utf-8"))
               for p in (ROOT / "schemas").glob("*.schema.json")]
    reg = Registry().with_resources([(s["$id"], Resource.from_contents(s)) for s in schemas])
    schema = json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))
    return Draft202012Validator(schema, registry=reg)


def _parity():
    ahead = snap({KEYED: "0,0\n0,0\n7,7\n1,60\n7,7\n9,9\n", "SYNTHETIC_unit900.csv": "1\n",
                  "SYNTHETIC_stage_1.csv": "1\n2\n"},
                 region="jp", version="1.2.0", commit="a" * 40, date="2020-03-01T00:00:00Z")
    behind = snap({KEYED: "0,0\n0,0\n7,7\n1,50\n", "SYNTHETIC_lang.tsv": "x\n",
                   "SYNTHETIC_stage_1.csv": "1\n3\n"},
                  region="en", version="1.0.0", commit="b" * 40, date="2020-01-01T00:00:00Z")
    return parity.compare(ahead, behind, FAMILIES, EMPTY_REGISTRY, SOURCE)


def test_parity_contents():
    p = _parity()
    assert [f["file"] for f in p["files_only_in_ahead"]] == ["SYNTHETIC_unit900.csv"]
    assert [f["file"] for f in p["files_only_in_behind"]] == ["SYNTHETIC_lang.tsv"]
    assert p["rows_only_in_ahead"] == [{"file": KEYED, "row_index": 5, "values": ["9", "9"]}]
    assert p["summary"]["placeholder_rows_excluded"] == 1  # row 4 copies template row 2
    assert p["regional_differences"] == [{
        "ahead_value": "60", "behind_value": "50", "column": "col_1", "column_index": 1,
        "file": KEYED, "row_index": 3}]
    assert p["files_content_differs"] == [{"diff_mode": "positional",
                                           "file": "SYNTHETIC_stage_1.csv"}]


def test_parity_always_carries_both_versions_and_the_staleness_note():
    p = _parity()
    note = p["staleness_note"]
    for text in ("jp data 1.2.0", "en data 1.0.0", "aaaaaaa", "bbbbbbb", "2020-03-01",
                 "2020-01-01", "cannot tell which", "not release dates"):
        assert text in note
    md = report.parity_markdown(p, "jp_vs_en.json")
    assert note in md and "1.2.0" in md and "1.0.0" in md
    assert not list(validator("parity_report.schema.json").iter_errors(p))


def _published():
    old = snap({KEYED: "0\n0\n1,2\n3,4\n", "SYNTHETIC_stage_1.csv": "1\n2\n"},
               commit="c" * 40, date="2020-01-01T00:00:00Z")
    new = snap({KEYED: "0\n0\n1,5\n3,4\n6,7\n", "SYNTHETIC_stage_1.csv": "1\n9\n2\n",
                "SYNTHETIC_other.json": "{}\n"},
               version="1.1.0", commit="d" * 40, date="2020-02-01T00:00:00Z")
    ctx = build.Context(FAMILIES, EMPTY_REGISTRY, [], repo_url="SYNTHETIC")
    return build.build_pair(old, new, ctx)


def test_change_report_is_schema_valid_and_markdown_is_fixed_text():
    out = _published()
    assert out.status == "published"
    assert not list(validator("change_report.schema.json").iter_errors(out.report))
    md = report.change_markdown(out.report, "1.0.0__1.1.0.json")
    assert md == report.change_markdown(out.report, "1.0.0__1.1.0.json")
    assert md.startswith("# Battle Cats data changes: EN 1.0.0 to 1.1.0")
    assert "| `SYNTHETIC_keyed.csv` | 2 | col_1 | `2` | `5` | unknown | |" in md
    assert "| `SYNTHETIC_keyed.csv` | 4 | no | `6,7` |" in md
    assert "`ccccccc`" in md and "2020-02-01" in md and "not when the update was released" in md
    assert "Not affiliated with or endorsed by PONOS Corp." in md


def test_markdown_sections_are_capped_with_a_pointer_to_the_json():
    old = snap({KEYED: "".join(f"{i},1\n" for i in range(10))})
    new = snap({KEYED: "".join(f"{i},2\n" for i in range(10))}, version="1.1.0")
    ctx = build.Context(FAMILIES, EMPTY_REGISTRY, [], repo_url="SYNTHETIC")
    out = build.build_pair(old, new, ctx)
    md = report.change_markdown(out.report, "x.json", cap=3)
    assert "7 more entries are in `x.json`." in md
