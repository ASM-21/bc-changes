"""NOTICE and README must say where raw upstream bytes are kept (docs/AUDIT.md).

Both said nothing raw was copied while fixtures/real/ holds short, unmodified
excerpts of BCData tables. Any folder there must be named in both files."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_raw_fixture_excerpts_are_declared():
    folders = [p for p in (ROOT / "fixtures" / "real").glob("*") if p.is_dir()]
    if not folders:
        return
    for name in ("NOTICE", "README.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "fixtures/real/" in text, name
        assert "Nothing from it is copied in raw form" not in text, name
    for folder in folders:
        assert (folder / "PROVENANCE.json").is_file(), folder
