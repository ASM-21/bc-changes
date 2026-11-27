"""Form counts and stand-in units (DECISIONS D73, D74) on SYNTHETIC unit files. The rules are
bc-dataset's; tests/test_units.py checks the plumbing with made-up values only (CLAUDE.md A5).
The real rule slice is labels/unit_rule.json; here a two-column SYNTHETIC rule is used."""

from pathlib import Path

import pytest

from bc_changes import build, parity
from bc_changes.entity import Names, entity_for
from bc_changes.key import FamilyTable
from bc_changes.output import detail_records
from bc_changes.report import change_markdown, parity_markdown
from bc_changes.units import RuleError, UnitRule, UnitView, picture_book_changed_units
from tests.synthetic import EMPTY_REGISTRY, snap

ROOT = Path(__file__).resolve().parent.parent
FAMS = FamilyTable.load(ROOT / "labels" / "file_families.json")
RULE = UnitRule(
    ((0, "raw"), (1, "x2")),
    ({"ability": "syn_flag", "kind": "flag", "params": {},
      "present": {"raw_index": 2, "rule": "eq1"}, "when": None},
     {"ability": "syn_chance", "kind": "chance",
      "params": {"chance_pct": {"raw_index": 4, "transform": "raw"}},
      "present": {"raw_index": 3, "rule": "gt0"}, "when": None}),
    {"note": "SYNTHETIC"})
CAT = "100,10,0,0,0,7\n101,11,0,0,0,7\n"  # SYNTHETIC unit 0, two forms
BUY = "".join(",".join(["0"] * 20 + ["-1", "0", "0", "0", "0", "-1", "-1"]) + "\n"
              for _ in range(6))  # no evolution evidence in any row


def book(*counts):
    return "".join(f"1,1,{c}\n" for c in counts)


def files(**units):
    out = {"unit001.csv": CAT, "unitbuy.csv": BUY}
    out.update({f"unit{k[1:]}.csv": v for k, v in units.items()})
    return out


def view(data, names=None, version="1.0.0"):
    return UnitView(snap(data, version=version), RULE, names)


def ctx():
    return build.Context(FAMS, EMPTY_REGISTRY, [], repo_url="SYNTHETIC", unit_rule=RULE)


def test_form_count_is_the_picture_book_count_bounded_by_the_file_rows():
    three = "1,1,1,0,0\n2,2,0,0,0\n3,3,0,0,0\n"
    v = view({**files(u002=three), "nyankoPictureBookData.csv": book(2, 3)})
    assert v.form_count(1) == 3
    v = view({**files(u002=three), "nyankoPictureBookData.csv": book(2, 4)})
    assert v.form_count(1) == 3  # bounded by the rows (bc-dataset D-66)
    v = view({**files(u002=three), "nyankoPictureBookData.csv": book(2, 2)})
    assert v.form_count(1) == 2 and v.is_form(1, 1) and not v.is_form(1, 2)


def test_form_count_falls_back_to_unitbuy_without_a_picture_book_row():
    three = "1,1\n2,2\n3,3\n"
    buy = BUY.splitlines()
    cells = buy[1].split(",")
    cells[23] = "1"  # true form evidence
    buy[1] = ",".join(cells)
    data = {**files(u002=three), "unitbuy.csv": "\n".join(buy) + "\n",
            "nyankoPictureBookData.csv": book(2)}  # no row for unit 1
    assert view(data).form_count(1) == 3
    data["unitbuy.csv"] = BUY
    assert view(data).form_count(1) == 2


@pytest.mark.parametrize("cell", ["0", "5", "x"])
def test_a_picture_book_count_it_cannot_read_is_a_rule_error(cell):
    data = {**files(u002="1,1\n2,2\n"), "nyankoPictureBookData.csv": f"1,1,2\n1,1,{cell}\n"}
    with pytest.raises(RuleError):
        view(data).form_count(1)


def test_without_picture_book_and_unitbuy_the_count_is_unknown():
    v = view({"unit001.csv": CAT, "unit002.csv": "1\n2\n3\n"})
    assert v.form_count(1) is None and v.is_form(1, 2) and not v.stand_in(1)


def test_stand_in_compares_the_published_values_of_listed_forms():
    pb = {"nyankoPictureBookData.csv": book(2, 2, 2)}
    # Cell 5 is not published, and cell 4 is read only while the ability at cell 3 is
    # present: neither may stop a copy of the Cat from being a stand-in.
    copy = "100,10,0,0,9,1\n101,11,0,0,8,2\n"
    assert view({**files(u002=copy), **pb}).stand_in(1)
    assert not view({**files(u002="100,10,0,0,0,7\n102,11,0,0,0,7\n"), **pb}).stand_in(1)
    present = "100,10,0,1,4,7\n101,11,0,0,0,7\n"
    other = "100,10,0,1,5,7\n101,11,0,0,0,7\n"
    cat_with = files(u002=other)
    cat_with["unit001.csv"] = present
    assert not view({**cat_with, **pb}).stand_in(1)
    assert not view({**files(u002=CAT), **pb}).stand_in(0)  # unit 0 is never a stand-in


def test_a_unit_with_more_listed_forms_than_the_cat_is_not_a_stand_in():
    data = {**files(u002=CAT + "101,11,0,0,0,7\n"), "nyankoPictureBookData.csv": book(2, 3)}
    assert not view(data).stand_in(1)


def test_the_name_half_applies_at_the_newest_version_only():
    names = Names("en", "1.0.0", "en", {1: [None, "SYNTHETIC name"]}, {})
    data = {**files(u002=CAT), "nyankoPictureBookData.csv": book(2, 2)}
    assert not view(data, names, version="1.0.0").stand_in(1)  # named in its version
    assert view(data, names, version="0.9.0").stand_in(1)  # a later name is not used


def _pair(old, new, c=None):
    return build.build_pair(snap(old), snap(new, version="1.1.0"), c or ctx())


def test_a_new_stand_in_is_not_a_new_unit():
    pb_old, pb_new = book(2), book(2, 2)
    old = {"unit001.csv": CAT, "unitbuy.csv": BUY.split("\n", 1)[0] + "\n",
           "nyankoPictureBookData.csv": pb_old}
    new = {**files(u002=CAT), "unitbuy.csv": "".join(BUY.splitlines(True)[:2]),
           "nyankoPictureBookData.csv": pb_new}
    out = _pair(old, new)
    c = out.report["content"]
    assert c["units_added"] == []
    [s] = c["stand_ins"]
    assert (s["unit_id"], s["change"]) == (1, "added")
    assert s["evidence"] == ["unit002.csv added", "unitbuy.csv row 1 added"]
    md = change_markdown(out.report, "x.json", FAMS, Names("en"), views=out.views)
    assert "## Stand-in units (not counted as new)" in md
    assert "| Stand-in units (not counted as new) | 1 |" in md
    [entry] = [f for f in out.report["files"] if f["file"] == "unit002.csv"]
    recs = detail_records(entry, FAMS, Names("en"), out.views)
    assert [(r["entity"]["form"], r["entity"]["stand_in"]) for r in recs] == [(0, True), (1, True)]


def test_a_filled_stand_in_is_a_new_unit():
    pb = {"nyankoPictureBookData.csv": book(2, 2)}
    out = _pair({**files(u002=CAT), **pb}, {**files(u002="250,20,1,0,0,7\n260,21,0,0,0,7\n"),
                                           **pb})
    c = out.report["content"]
    assert [u["unit_id"] for u in c["units_added"]] == [1]
    assert [u["unit_id"] for u in c["stand_ins_filled"]] == [1]
    assert c["forms_added"] == [] and c["stand_ins"] == []
    md = change_markdown(out.report, "x.json", FAMS, Names("en"), views=out.views)
    assert "## Stand-in units filled" in md


def test_a_rising_form_count_lists_a_form_and_rows_above_are_rows():
    three = "300,30,0,0,0,1\n310,31,0,0,0,1\n320,32,0,0,0,1\n"
    # The file does not change; only the picture book count rises (a True Form that
    # fills a row the file already had, D66).
    out = _pair({**files(u002=three), "nyankoPictureBookData.csv": book(2, 2)},
                {**files(u002=three), "nyankoPictureBookData.csv": book(2, 3)})
    assert [(f["unit_id"], f["form"]) for f in out.report["content"]["forms_added"]] == [(1, 2)]
    # The file's third row changes, but the count stays 2: not a form, a row.
    changed = three.replace("320,32", "330,33")
    out = _pair({**files(u002=three), "nyankoPictureBookData.csv": book(2, 2)},
                {**files(u002=changed), "nyankoPictureBookData.csv": book(2, 2)})
    assert out.report["content"]["forms_added"] == []
    ent = entity_for("unit_form_by_file", "unit002.csv", 2, out.views[1])
    assert ent["type"] == "unit_row" and ent["form"] is None and ent["stand_in"] is False
    md = change_markdown(out.report, "x.json", FAMS, Names("en"), views=out.views)
    assert "unit 1, not a listed form" in md


def test_a_rising_form_count_is_listed_when_the_file_changes_only_in_line_endings():
    # Delta audit 3: in EN 12.0.0 to 12.1.0, EN, KR and TW 12.6.1 to 12.7.0 the picture book
    # count rose while the unit file changed only from CRLF to LF (EN 12.7.0 unit 67). The
    # file's content id differed, so it was not a same-content extra unit, and its text was
    # equal, so it was not a changed file: 15 forms were not listed. SYNTHETIC values.
    three = "300,30,0,0,0,1\n310,31,0,0,0,1\n320,32,0,0,0,1\n"
    crlf = three.replace("\n", "\r\n")
    out = _pair({**files(u002=crlf), "nyankoPictureBookData.csv": book(2, 2)},
                {**files(u002=three), "nyankoPictureBookData.csv": book(2, 3)})
    assert "unit002.csv" not in {f["file"] for f in out.report["files"]}
    assert [(f["unit_id"], f["form"]) for f in out.report["content"]["forms_added"]] == [(1, 2)]
    out = _pair({**files(u002=three), "nyankoPictureBookData.csv": book(2, 3)},
                {**files(u002=crlf), "nyankoPictureBookData.csv": book(2, 2)})
    assert [(f["unit_id"], f["form"]) for f in out.report["content"]["forms_removed"]] == [(1, 2)]
    # The second live batch still asks only for unit files the first batch did not fetch.
    views = out.views
    assert picture_book_changed_units(*views) == set()
    assert picture_book_changed_units(*views, same_file_only=False) == {1}


def test_a_count_the_rule_cannot_read_fails_the_pair():
    three = "300,30\n310,31\n320,32\n"
    out = _pair({**files(u002=three), "nyankoPictureBookData.csv": book(2, 2)},
                {**files(u002=three.replace("320", "321")),
                 "nyankoPictureBookData.csv": book(2, 9)})
    assert out.status == "failed" and out.failure_key == "format-change/en/1.0.0__1.1.0"
    assert "expected 1 to 4" in out.reasons[0]


def test_parity_leaves_stand_ins_out_and_counts_forms():
    real = "250,20,1,0,0,7\n260,21,0,0,0,7\n270,22,0,0,0,7\n"
    buy_a = BUY.splitlines(True)
    buy_b = list(buy_a)
    buy_b[1] = buy_b[1].replace("0,0,0", "0,9,0", 1)  # unit 1's unitbuy row differs
    # A real unit's row differs too, so the value loop runs before the form counts are read
    # (a full history build caught a name clash there).
    buy_b[2] = buy_b[2].replace("0,0,0", "0,8,0", 1)
    ahead = snap({**files(u002=CAT, u003=real, u004=CAT), "unitbuy.csv": "".join(buy_a),
                  "nyankoPictureBookData.csv": book(2, 2, 3, 2)}, region="jp")
    behind = snap({**files(u002="250,20,1,0,0,7\n260,21,0,0,0,7\n", u003=real),
                   "unitbuy.csv": "".join(buy_b),
                   "nyankoPictureBookData.csv": book(2, 2, 2)}, region="en")
    views = (UnitView(ahead, RULE), UnitView(behind, RULE))
    full = parity.compare(ahead, behind, FAMS, EMPTY_REGISTRY, {"name": "SYNTHETIC"},
                          views=views, extra_units=picture_book_changed_units(*views))
    ent = full["entities_only_in_ahead"]
    assert ent["units"] == []  # unit004.csv only in jp, but a stand-in
    assert [(f["unit_id"], f["form"]) for f in ent["forms"]] == [(2, 2)]  # count 3 versus 2
    left = {u["unit_id"]: (u["ahead"], u["behind"]) for u in full["stand_in_units"]}
    assert left == {1: (True, False), 3: (True, False)}
    assert full["summary"]["stand_in_units_excluded"] == 2
    differ = {f["file"]: f for f in full["files_rows_differ"]}
    assert "unit002.csv" not in differ
    assert {c["row_index"] for c in differ["unitbuy.csv"]["cells"]} == {2}  # unit 1 left out
    md = parity_markdown(full, "x.json", FAMS, Names("jp"), views=views)
    assert "## Stand-in units left out" in md
