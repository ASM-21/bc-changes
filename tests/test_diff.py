"""Layer 1 and layer 2 on SYNTHETIC data: every change type, format checks,
direction logic, and the rule that unconfirmed columns are never labeled."""

from bc_changes import diff
from bc_changes.label import Label, Registry, direction
from tests.synthetic import EMPTY_REGISTRY, FAMILIES, snap

KEYED = "SYNTHETIC_keyed.csv"


def run(old: dict, new: dict, registry=EMPTY_REGISTRY, **kw):
    return diff.diff_snapshots(snap(old), snap(new, version="1.1.0"), FAMILIES, registry, **kw)


def one(d):
    assert len(d.files) == 1
    return d.files[0]


def test_identical_and_formatting_only_changes_are_not_changes():
    d = run({KEYED: "0,0\n0,0\n1,2,\n3,4\n"}, {KEYED: "0,0\r\n0,0\r\n1, 2 // c\r\n03,4\r\n"})
    assert d.files == [] and d.summary["files_compared"] == 1


def test_added_removed_and_modified_rows():
    d = run({KEYED: "0\n0\n1,2\n3,4\n5,6\n"}, {KEYED: "0\n0\n1,2\n3,9\n5,6\n7,8\n"})
    f = one(d)
    assert f["change"] == "changed" and f["diff_mode"] == "keyed"
    assert f["rows_added"] == [{"placeholder": False, "row_index": 5, "values": ["7", "8"]}]
    assert [(c["row_index"], c["column_index"], c["old"], c["new"], c["kind"])
            for c in f["cells"]] == [(3, 1, "4", "9", "changed")]
    d = run({KEYED: "0\n0\n1,2\n3,4\n"}, {KEYED: "0\n0\n1,2\n"})
    assert one(d)["rows_removed"][0]["row_index"] == 3
    assert d.keyed_rows_removed == [(KEYED, 1)]


def test_reordered_rows_in_a_keyed_file_are_changes():
    # Row index is the identity for keyed families (RECON 3.6), so swapping two
    # rows changes what each index holds. This is reported, never hidden.
    d = run({KEYED: "0\n0\n1,2\n3,4\n"}, {KEYED: "0\n0\n3,4\n1,2\n"})
    assert {c["row_index"] for c in one(d)["cells"]} == {2, 3}


def test_reordered_rows_in_a_positional_file_are_hunks_not_value_changes():
    name = "SYNTHETIC_stage_1.csv"
    d = run({name: "1,1\n2,2\n3,3\n"}, {name: "2,2\n3,3\n1,1\n"})
    f = one(d)
    assert f["diff_mode"] == "positional" and f["cells"] == []
    assert [(h["old_start"], h["old_count"], h["new_start"], h["new_count"])
            for h in f["hunks"]] == [(0, 1, 0, 0), (3, 0, 2, 1)]


def test_positional_insert_does_not_claim_every_later_row_changed():
    name = "SYNTHETIC_stage_1.csv"
    d = run({name: "1\n2\n3\n4\n"}, {name: "1\n9\n2\n3\n4\n"})
    assert [(h["old_start"], h["old_count"], h["new_rows"]) for h in one(d)["hunks"]] == [
        (1, 0, [["9"]])]


def test_appended_columns_are_an_event_not_a_failure():
    d = run({KEYED: "0,0\n0,0\n1,2\n3,4\n"}, {KEYED: "0,0,0\n0,0,0\n1,2,0\n3,4,0\n"})
    assert d.format_problems == []
    assert d.events == [{"file": KEYED, "new_max_columns": 3, "old_max_columns": 2,
                         "type": "columns_appended"}]
    assert one(d)["cells"] == []  # every new value is the common value 0
    assert one(d)["appended_columns"][0]["rows_with_common_value"] == 4


def test_removed_columns_are_a_format_change():
    d = run({KEYED: "0,0,0\n0,0,0\n1,2,3\n"}, {KEYED: "0,0\n0,0\n1,2\n"})
    assert d.format_problems and "columns removed" in d.format_problems[0]


def test_inserted_columns_are_a_format_change():
    d = run({KEYED: "0,0\n0,0\n1,2\n3,4\n"}, {KEYED: "0,9,0\n0,9,0\n1,9,2\n3,9,4\n"})
    assert d.format_problems and "columns shifted" in d.format_problems[0]


def test_widened_row_with_real_changes_is_not_called_a_shift():
    d = run({KEYED: "0,0\n0,0\n1,2\n"}, {KEYED: "0,0\n0,0\n5,6,7\n"})
    assert d.format_problems == [] and d.events[0]["type"] == "columns_appended"


def test_file_added_and_file_removed():
    d = run({"SYNTHETIC_unit001.csv": "1,2\n"}, {"SYNTHETIC_unit002.csv": "3,4\n5,6\n"})
    by = {f["file"]: f for f in d.files}
    assert by["SYNTHETIC_unit001.csv"]["change"] == "removed"
    assert by["SYNTHETIC_unit001.csv"]["old_rows"] == 1  # values withheld (D60)
    assert by["SYNTHETIC_unit002.csv"]["change"] == "added"
    assert by["SYNTHETIC_unit002.csv"]["new_rows"] == 2
    assert d.summary["files_added"] == 1 and d.summary["files_removed"] == 1


def test_unreviewed_files_show_no_values():
    d = run({"SYNTHETIC_other.csv": "1,secret words\n"}, {"SYNTHETIC_other.csv": "2,more\n"})
    f = one(d)
    assert f["diff_mode"] == "file_only" and f["cells"] == [] and f["hunks"] == []
    assert f["old_sha256"] != f["new_sha256"]


def test_text_values_are_masked():
    name = "SYNTHETIC_stage_1.csv"
    d = run({name: "1\n"}, {name: "1\nSYNTHETIC text,2\n"})
    assert one(d)["hunks"][0]["new_rows"] == [[diff.TEXT_MASK, "2"]]


def test_placeholder_rows_are_tagged_and_fills_flagged():
    old = "0,0\n0,0\n7,7\n1,1\n7,7\n"  # row 4 copies template row 2
    new = "0,0\n0,0\n7,7\n1,1\n5,5\n7,7\n"
    f = one(run({KEYED: old}, {KEYED: new}))
    assert f["rows_added"] == [{"placeholder": True, "row_index": 5, "values": ["7", "7"]}]
    assert all(c["filled_placeholder"] for c in f["cells"] if c["row_index"] == 4)
    assert f["placeholder_status"] == "unverified"


def test_mass_change_is_measured():
    old = "".join(f"{i},1\n" for i in range(30))
    new = "".join(f"{i},10\n" for i in range(30))
    d = run({KEYED: old}, {KEYED: new})
    assert d.mass_changes == [(KEYED, 100.0, 30, 30)]
    assert run({KEYED: old}, {KEYED: new}, mass_share_pct=100.0).mass_changes == []
    assert run({KEYED: old}, {KEYED: new}, mass_min_rows=31).mass_changes == []


def test_unconfirmed_columns_are_never_labeled():
    reg = Registry([
        {"file_regex": "^SYNTHETIC_keyed\\.csv$", "column_index": 1, "label": "SYNTHETIC_a",
         "status": "single-source", "higher_is_better": True, "sources": []},
        {"file_regex": "^SYNTHETIC_keyed\\.csv$", "column_index": 0, "label": "SYNTHETIC_b",
         "status": "confirmed", "higher_is_better": False, "sources": []},
    ])
    cells = one(run({KEYED: "0\n0\n1,2\n"}, {KEYED: "0\n0\n3,4\n"}, reg))["cells"]
    assert [(c["column"], c["label_status"], c["direction"]) for c in cells] == [
        ("SYNTHETIC_b", "confirmed", "nerf"), ("col_1", "not_confirmed", "unknown")]


def test_direction_logic():
    up = Label("x", "confirmed", "true")
    down = Label("x", "confirmed", "false")
    assert direction(up, "1", "2") == "buff" and direction(up, "2", "1") == "nerf"
    assert direction(down, "1", "2") == "nerf" and direction(down, "2", "1") == "buff"
    assert direction(Label("x", "confirmed", "neutral"), "1", "2") == "neutral"
    assert direction(Label("x", "confirmed", None), "1", "2") == "unknown"
    assert direction(Label("col_1", "not_confirmed", "true"), "1", "2") == "unknown"
    assert direction(up, None, "2") == "unknown" and direction(up, "a", "b") == "unknown"


def test_conflicting_confirmed_labels_cancel():
    entry = {"file_regex": "^SYNTHETIC_keyed\\.csv$", "column_index": 0, "status": "confirmed",
             "higher_is_better": "true", "sources": []}
    reg = Registry([{**entry, "label": "SYNTHETIC_a"}, {**entry, "label": "SYNTHETIC_b"}])
    assert reg.confirmed_count == 0 and reg.label("SYNTHETIC_keyed.csv", 0).name == "col_0"


def test_appended_columns_are_summarized_losslessly():
    old = "".join(f"{i},1\n" for i in range(5))
    new = "".join(f"{i},1,{9 if i == 3 else 0}\n" for i in range(5))
    f = one(run({KEYED: old}, {KEYED: new}))
    assert f["appended_columns"] == [{"column": "col_2", "column_index": 2, "common_value": "0",
                                      "label_status": "not_confirmed", "rows_with_column": 5,
                                      "rows_with_common_value": 4}]
    assert [(c["row_index"], c["new"]) for c in f["cells"]] == [(3, "9")]


def test_whole_list_file_added_keeps_counts_not_values():
    name = "SYNTHETIC_stage_2.csv"
    f = one(run({}, {name: "1,2\n3,4\n"}))
    assert f["values_withheld"] == "whole_file_added" and f["hunks"] == []
    assert f["new_rows"] == 2 and f["new_sha256"]


def test_whole_keyed_file_added_keeps_counts_not_values():
    """D60: a whole keyed file added or removed keeps counts and hashes only;
    rows added inside a file present in both versions keep their values."""
    name = "SYNTHETIC_unit900.csv"
    added = one(run({}, {name: "1,2\n3,4\n"}))
    assert added["values_withheld"] == "whole_file_added" and added["rows_added"] == []
    assert added["new_rows"] == 2 and added["new_sha256"]
    removed = one(run({name: "1,2\n"}, {}))
    assert removed["values_withheld"] == "whole_file_removed" and removed["rows_removed"] == []
    grown = one(run({name: "1,2\n"}, {name: "1,2\n3,4\n"}))
    assert grown["values_withheld"] is None
    assert grown["rows_added"] == [{"placeholder": False, "row_index": 1, "values": ["3", "4"]}]
