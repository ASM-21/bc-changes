import json

import pytest

from tests import golden

CASES = golden.load_cases()


def test_golden_cases_load():
    # Loading validates every case; an empty folder is allowed until humans add cases.
    assert isinstance(CASES, list)


@pytest.mark.parametrize("case", CASES, ids=[c.id for c in CASES])
def test_golden_case(case):
    assert golden.check_case(case) is None


def _write_report(root, cells, rows_added=(), appended=()):
    path = root / "changes" / "en" / "1.0.0__1.1.0.json"
    path.parent.mkdir(parents=True)
    detail = "changes/en/1.0.0__1.1.0/SYNTHETIC_a.csv.jsonl"
    records = [{"record": "header"}]
    records += [{"record": "row_added", "row_index": r, "values": [], "placeholder": False}
                for r in rows_added]
    records += [{"record": "cell", **c} for c in cells]
    (root / detail).parent.mkdir(parents=True)
    (root / detail).write_text("".join(json.dumps(r) + "\n" for r in records))
    path.write_text(json.dumps({"files": [{
        "file": "SYNTHETIC_a.csv", "detail_paths": [detail],
        "appended_columns": list(appended)}]}), encoding="utf-8")


def _case(**over):
    data = {"id": "x", "region": "en", "from_version": "1.0.0", "to_version": "1.1.0",
            "file": "SYNTHETIC_a.csv", "row_index": 1, "column_index": 2,
            "expected_old": "5", "expected_new": "6"}
    data.update(over)
    return golden.Case(path=None, data=data)


def test_check_case_matches_and_mismatches(tmp_path):
    _write_report(tmp_path, [{"row_index": 1, "column_index": 2, "old": "5", "new": "6"}], [4])
    assert golden.check_case(_case(), tmp_path) is None
    assert "case expects" in golden.check_case(_case(expected_new="7"), tmp_path)
    assert "not listed as changed" in golden.check_case(_case(column_index=3), tmp_path)
    assert golden.check_case(_case(row_index=4, column_index=None), tmp_path) is None
    assert "not published" in golden.check_case(_case(to_version="9.9.9"), tmp_path)


def test_check_case_accepts_an_appended_common_value(tmp_path):
    _write_report(tmp_path, [], appended=[{"column_index": 9, "common_value": "0"}])
    assert golden.check_case(_case(column_index=9, expected_old=None, expected_new="0"),
                             tmp_path) is None


def test_loader_rejects_bad_case(tmp_path):
    (tmp_path / "SYNTHETIC_bad.yml").write_text("schema_version: '1.0.0'\nid: x\n",
                                                encoding="utf-8")
    with pytest.raises(ValueError):
        golden.load_cases(tmp_path)
