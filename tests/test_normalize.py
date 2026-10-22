"""Normalization: formatting differences must never register as changes (spec section 8).
All data here is SYNTHETIC."""

import pytest

from bc_changes import normalize as nz

BASE = b"1,2,3,\n4,5,6,\n"


@pytest.mark.parametrize("variant", [
    b"\xef\xbb\xbf" + BASE,                       # byte order mark
    b"1,2,3,\r\n4,5,6,\r\n",                      # CRLF
    b"1,2,3,\r4,5,6,\r",                          # lone CR
    b"1,2,3\n4,5,6\n",                            # no trailing separator
    b"1, 2 ,3,\t\n4,5,6,   \n",                   # spaces and tabs around fields
    b"1,2,3, // SYNTHETIC comment\n4,5,6,//x\n",  # comments
    b"1,2,3,\n4,5,6,\n\n\n",                      # trailing blank lines
    BASE + b"\x0f\x0f\x0f",                       # trailing padding bytes
    b"1,2,3, // \x83l\x83R\n4,5,6,\n",            # non-UTF-8 (Shift_JIS) comment
])
def test_formatting_variants_normalize_to_the_same_table(variant):
    assert nz.table(variant) == nz.table(BASE) == [["1", "2", "3"], ["4", "5", "6"]]
    assert nz.file_digest("SYNTHETIC_a.csv", variant) == nz.file_digest("SYNTHETIC_a.csv", BASE)


def test_interior_lines_are_kept_so_row_indexes_match_line_numbers():
    rows = nz.table(b"1\n// only a comment\n\n2\n")
    assert rows == [["1"], [], [], ["2"]]


def test_non_utf8_value_is_not_text():
    with pytest.raises(nz.NotText):
        nz.table(b"1,\x83l\n")


@pytest.mark.parametrize("a,b,equal", [
    ("10", "010", True), ("1.0", "1", True), ("-0", "0", True), ("+5", "5", True),
    ("10", "11", False), ("1.5", "1.50", True), ("abc", "abc", True), ("abc", "abd", False),
    ("1e3", "1000", False),  # not a plain number: compared as text
])
def test_values_equal(a, b, equal):
    assert nz.values_equal(a, b) is equal


def test_non_csv_text_keeps_double_slash():
    a = b'{"u": "https://example.invalid/a"}\n'
    b = b'{"u": "https://example.invalid/b"}\n'
    assert nz.file_digest("SYNTHETIC_x.json", a) != nz.file_digest("SYNTHETIC_x.json", b)


def test_steps_are_named_functions():
    for step in nz.STEPS:
        assert callable(getattr(nz, step))
