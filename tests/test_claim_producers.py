"""Tests for claim producers in claims/bc_changes.py (DECISIONS D69).

All inputs here are SYNTHETIC: minimal index, report and parity files in the
shape the pipeline writes, used only to test the producers' plumbing.
"""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def load_producers(root: Path):
    spec = importlib.util.spec_from_file_location("_claims_test_bc_changes",
                                                  ROOT / "claims" / "bc_changes.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ROOT = root
    return module


# A report in the shape src/bc_changes/report.py writes: a header table (its
# `|---|---|---|` row comes before `## Summary`), the summary, content sections,
# then the footer rule. SYNTHETIC values.
def report_md(format_events: bool, new_units: bool = True) -> str:
    parts = [
        "# Battle Cats data changes: EN 1.0.0 to 1.1.0",
        "",
        "| | Older | Newer |",
        "|---|---|---|",
        "| Data version | 1.0.0 | 1.1.0 |",
        "",
        "## Summary",
        "",
        "| Count | Value |",
        "|---|---|",
        "| Files compared | 3 |",
        "| New units | 1 |",
        "",
    ]
    if new_units:
        parts += ["## New units", "", "| unit_id | Name (form 0) | Evidence |",
                  "|---|---|---|", "| 9 | SYNTHETIC_name | unit010.csv added |", ""]
    if format_events:
        parts += ["## Format events", "", "- `t_unit.csv`: widest row went from 2 to 3.", "",
                  "## Appended columns", "", "| File | Column |", "|---|---|", ""]
    parts += ["## Values changed", "", "| File | Row |", "|---|---|", "| t_unit.csv | 4 |", "",
              "---", "", "Unofficial fan project.", ""]
    return "\n".join(parts)


def write_repo(tmp_path: Path, pairs: list[dict], reports: dict[str, str]) -> Path:
    (tmp_path / "changes" / "en").mkdir(parents=True)
    (tmp_path / "changes" / "index.json").write_text(
        json.dumps({"pairs": pairs, "schema_version": "1.0.0", "source": {}}), encoding="utf-8")
    for rel, text in reports.items():
        (tmp_path / rel).write_text(text, encoding="utf-8")
    return tmp_path


def pair(frm: str, to: str, files_changed: int, status: str = "published") -> dict:
    return {"region": "en", "from_version": frm, "to_version": to, "status": status,
            "files_changed": files_changed, "md_path": f"changes/en/{frm}__{to}.md"}


@pytest.mark.parametrize("format_events", [False, True])
def test_summary_and_content_stops_at_footer_not_table_rule(format_events):
    # Regression: with no "Format events" section the excerpt ended at the first
    # `---`, which is inside the header table, so the README example was empty.
    p = load_producers(ROOT)
    body = p.summary_and_content(report_md(format_events))
    assert body.startswith("#### Summary")
    assert "| Files compared | 3 |" in body
    assert "#### New units" in body and "| 9 | SYNTHETIC_name |" in body
    assert "Format events" not in body and "Values changed" not in body
    assert "Unofficial fan project." not in body and "| Data version |" not in body


def test_summary_and_content_without_content_sections_keeps_summary():
    p = load_producers(ROOT)
    body = p.summary_and_content(report_md(format_events=False, new_units=False))
    assert "| Files compared | 3 |" in body
    assert "Values changed" not in body


def test_summary_and_content_refuses_a_report_without_summary_table():
    p = load_producers(ROOT)
    with pytest.raises(ValueError):
        p.summary_and_content("# x\n\n## Summary\n\n---\n")


def test_readme_example_takes_newest_en_pair_with_a_change(tmp_path):
    repo = write_repo(tmp_path, [
        pair("1.0.0", "1.1.0", files_changed=4),
        pair("1.1.0", "1.1.1", files_changed=0),  # same files on both sides
        pair("1.1.1", "1.2.0", files_changed=9, status="held"),
    ], {"changes/en/1.0.0__1.1.0.md": report_md(format_events=False),
        "changes/en/1.1.0__1.1.1.md": report_md(format_events=False, new_units=False)})
    text = load_producers(repo).readme_example()
    assert "From [changes/en/1.0.0__1.1.0.md](changes/en/1.0.0__1.1.0.md):" in text
    assert "#### New units" in text


def parity(ahead_kind: str, behind_kind: str, behind_date: str | None) -> dict:
    return {"ahead": {"region": "jp", "game_version": "15.7.2", "date_kind": ahead_kind,
                      "commit_date_utc": "2026-10-24T09:49:37Z"},
            "behind": {"region": "en", "game_version": "14.7.0", "date_kind": behind_kind,
                       "commit_date_utc": behind_date}}


def write_parity(tmp_path: Path, data: dict) -> Path:
    (tmp_path / "parity").mkdir()
    (tmp_path / "parity" / "jp_vs_en.json").write_text(json.dumps(data), encoding="utf-8")
    return tmp_path


def test_parity_versions_wording_follows_date_kind(tmp_path):
    # Forgejo (commit_read): the date of the commit read, so the upload was on
    # that date or earlier. GitHub copy (first_commit_with_content): the upload date.
    repo = write_parity(tmp_path, parity("commit_read", "first_commit_with_content",
                                         "2025-10-21T08:00:00Z"))
    assert load_producers(repo).parity_versions() == (
        "JP 15.7.2 (uploaded 2026-10-24 or earlier) versus EN 14.7.0 (uploaded 2025-10-21)")


def test_parity_versions_both_github_copy(tmp_path):
    repo = write_parity(tmp_path, parity("first_commit_with_content",
                                         "first_commit_with_content", None))
    assert load_producers(repo).parity_versions() == (
        "JP 15.7.2 (uploaded 2026-10-24) versus EN 14.7.0 (upload date unknown)")


def test_parity_versions_unknown_date_kind_fails(tmp_path):
    repo = write_parity(tmp_path, parity("something_else", "commit_read",
                                         "2026-10-24T09:49:37Z"))
    with pytest.raises(ValueError, match="unknown date_kind"):
        load_producers(repo).parity_versions()


def test_starred_label_producers(tmp_path):
    (tmp_path / "labels").mkdir()
    cols = [
        {"file_regex": "^unit[0-9]{3,}\\.csv$", "column_index": 4,
         "verification": "cross-checked", "independence_unproven": True},
        {"file_regex": "^unit[0-9]{3,}\\.csv$", "column_index": 0,
         "verification": "cross-checked", "independence_unproven": True},
        {"file_regex": "^t_unit\\.csv$", "column_index": 3,
         "verification": "cross-checked", "independence_unproven": True},
        {"file_regex": "^t_unit\\.csv$", "column_index": 9,
         "verification": "single-source", "independence_unproven": False},
    ]
    (tmp_path / "labels" / "columns.json").write_text(json.dumps({"columns": cols}))
    p = load_producers(tmp_path)
    assert p.starred_label_count() == "3"
    assert p.starred_label_columns() == "`unitNNN.csv` columns 0 and 4; `t_unit.csv` column 3"


def test_release_date_regions_names_each_region_range(tmp_path):
    # The README said "JP and EN dates for versions 12.0.0 to 16.0.0" when EN
    # had no 16.0.0 date (delta audit 2). Each region gets its own range.
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "release_dates.yml").write_text(
        "entries:\n"
        "  - {region: jp, game_version: '1.0.0', release_date: '2020-01-01'}\n"
        "  - {region: en, game_version: '1.0.0', release_date: '2020-02-01'}\n"
        "  - {region: jp, game_version: '1.10.0', release_date: '2020-03-01'}\n"
        "  - {region: jp, game_version: '1.2.0', release_date: '2020-02-15'}\n"
        "  - {region: en, game_version: '1.2.0', release_date: '2020-03-15'}\n",
        encoding="utf-8")
    m = load_producers(tmp_path)
    assert m.release_date_regions() == "JP 1.0.0 to 1.10.0, EN 1.0.0 to 1.2.0"
    assert m.release_date_range() == "1.0.0 to 1.10.0"
    (tmp_path / "data" / "release_dates.yml").write_text("entries: []\n", encoding="utf-8")
    assert m.release_date_regions() == "none"
