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


def test_notice_names_the_vendored_bc_dataset_commit():
    # NOTICE pinned bc-dataset at b584f08 after the slices were re-vendored
    # from f48d1eb (delta audit 2). Its bc-dataset row must name the commit
    # every vendored slice records.
    import json

    commits = {json.loads((ROOT / "labels" / "columns.json").read_text(
        encoding="utf-8"))["provenance"]["source_commit"]}
    for p in sorted((ROOT / "labels" / "names").glob("*.json")):
        commits.add(json.loads(p.read_text(encoding="utf-8"))["provenance"]["source_commit"])
    assert len(commits) == 1, commits
    row = [ln for ln in (ROOT / "NOTICE").read_text(encoding="utf-8").splitlines()
           if ln.startswith("| bc-dataset")]
    assert len(row) == 1 and commits.pop() in row[0], row
