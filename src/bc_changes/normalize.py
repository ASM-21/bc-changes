"""Normalization applied to both sides before any comparison (DECISIONS D8).

Upstream files mix CRLF and LF line endings, a few carry a UTF-8 byte order
mark, early history had trailing padding bytes, and DataLocal CSV lines end
with `//` comments (docs/RECON.md section 3.3). None of that is a game data
change, so it is removed first. Each step is a named function, listed in
STEPS, so an audit can switch one off and see what changes.

Row indexes are physical line indexes after newline unification. Lines are
never dropped from the middle of a file, so a row index always points at the
same line a person sees in a text editor (line number minus 1). Only blank
lines at the very end of a file are dropped.
"""

from __future__ import annotations

import hashlib
import re
from decimal import Decimal, InvalidOperation

BOM = b"\xef\xbb\xbf"
# Trailing control characters other than tab, LF and CR (padding seen in
# early BCData history, RECON 3.3: trailing 0x0F bytes).
_PADDING_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]+\Z")
_PADDING_B_RE = re.compile(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]+\Z")
_NUMBER_RE = re.compile(r"^[+-]?[0-9]+(\.[0-9]+)?$")

Table = list[list[str]]


class NotText(Exception):
    """The file is not valid UTF-8, so it can only be compared as bytes."""


def strip_bom(data: bytes) -> bytes:
    return data[len(BOM):] if data.startswith(BOM) else data


def decode_utf8(data: bytes) -> str:
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise NotText(str(exc)) from exc


def strip_padding(text: str) -> str:
    return _PADDING_RE.sub("", text)


def strip_padding_bytes(data: bytes) -> bytes:
    return _PADDING_B_RE.sub(b"", data)


def unify_newlines(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def unify_newlines_bytes(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def strip_trailing_blank_lines(lines: list[str]) -> list[str]:
    end = len(lines)
    while end and not lines[end - 1].strip():
        end -= 1
    return lines[:end]


def strip_comment(line: bytes) -> bytes:
    """Cut a line at the first `//`. Done on bytes, before decoding, because
    some comments are not UTF-8 (a Shift_JIS comment was found in JP 11.9.0
    data). `/` is never part of a multi-byte character in UTF-8 or Shift_JIS."""
    cut = line.find(b"//")
    return line if cut < 0 else line[:cut]


def split_fields(line: str, sep: str = ",") -> list[str]:
    if not line.strip():
        return []
    return [field.strip() for field in line.split(sep)]


def drop_trailing_empty_fields(fields: list[str]) -> list[str]:
    end = len(fields)
    while end and fields[end - 1] == "":
        end -= 1
    return fields[:end]


# Steps in the order they run on DataLocal CSV files, as recorded in every
# report. Other text files skip strip_comment, split_fields and
# drop_trailing_empty_fields.
STEPS = ["strip_bom", "strip_padding", "unify_newlines", "strip_comment", "decode_utf8",
         "split_fields", "drop_trailing_empty_fields", "strip_trailing_blank_lines"]


def text_lines(data: bytes) -> list[str]:
    """Bytes to lines, for any text file. Raises NotText for non-UTF-8 data."""
    text = unify_newlines(strip_padding(decode_utf8(strip_bom(data))))
    lines = text.split("\n")
    return [line.rstrip() for line in strip_trailing_blank_lines(lines)]


def table(data: bytes) -> Table:
    """Bytes of a DataLocal CSV to rows of trimmed fields."""
    raw = unify_newlines_bytes(strip_padding_bytes(strip_bom(data)))
    rows = [drop_trailing_empty_fields(split_fields(decode_utf8(strip_comment(line))))
            for line in raw.split(b"\n")]
    end = len(rows)
    while end and not rows[end - 1]:
        end -= 1
    return rows[:end]


def table_text(rows: Table) -> str:
    return "".join(",".join(row) + "\n" for row in rows)


def normalized_text(name: str, data: bytes) -> str:
    """Canonical text used for hashing a file. CSV comments are removed;
    other text files keep their content but lose BOM, padding, CR and
    trailing blank lines and trailing spaces."""
    if name.lower().endswith(".csv"):
        return table_text(table(data))
    return "".join(line + "\n" for line in text_lines(data))


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def file_digest(name: str, data: bytes) -> str:
    """sha256 of the normalized text, or of the raw bytes for non-UTF-8 files."""
    try:
        return sha256_text(normalized_text(name, data))
    except NotText:
        return hashlib.sha256(data).hexdigest()


def values_equal(old: str, new: str) -> bool:
    """Equal as text, or equal as decimal numbers when both sides are plain
    numbers, so "010" and "10", or "1.0" and "1", are not a change."""
    if old == new:
        return True
    if _NUMBER_RE.match(old) and _NUMBER_RE.match(new):
        try:
            return Decimal(old) == Decimal(new)
        except InvalidOperation:  # pragma: no cover - the regex rules this out
            return False
    return False


def rows_equal(old: list[str], new: list[str]) -> bool:
    return len(old) == len(new) and all(values_equal(a, b) for a, b in zip(old, new, strict=True))


def as_number(value: str) -> Decimal | None:
    if value is not None and _NUMBER_RE.match(value):
        return Decimal(value)
    return None
