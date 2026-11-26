"""Gates, determinism and idempotence on SYNTHETIC data, end to end through a
SYNTHETIC git repository laid out like the upstream (folders <version><region>
with DataLocal inside, old versions only in history)."""

import json

import pytest

from bc_changes import build, fetch, pipeline, versions
from tests.synthetic import EMPTY_REGISTRY, FAMILIES, commit_tree, git, make_root, snap

KEYED = "SYNTHETIC_keyed.csv"


def ctx(accepted=()):
    return build.Context(FAMILIES, EMPTY_REGISTRY, list(accepted), repo_url="SYNTHETIC")


@pytest.fixture
def repo(tmp_path):
    r = tmp_path / "SYNTHETIC_upstream"
    r.mkdir()
    git(r, "init", "-q")
    # v1.0.0 en, then 1.1.0 en added and 1.0.0 removed (head keeps only the newest).
    commit_tree(r, {"1.0.0en/DataLocal/" + KEYED: "0\n0\n1,2\n",
                    "1.0.0en/resLocal/SYNTHETIC_text.csv": "ignored\n",
                    "en_server/SYNTHETIC_x.txt": "ignored\n",
                    "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC en 1.0.0", "2020-01-01T00:00:00+09:00")
    # Same version, line endings rewritten only (must not be an anomaly).
    commit_tree(r, {"1.0.0en/DataLocal/" + KEYED: "0\r\n0\r\n1,2\r\n",
                    "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC rewrite", "2020-01-02T00:00:00Z")
    commit_tree(r, {"1.1.0en/DataLocal/" + KEYED: "0\n0\n1,5\n6,7\n",
                    "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC wrong message 9.9.9", "2020-02-01T00:00:00Z")
    commit_tree(r, {"1.10.0en/DataLocal/" + KEYED: "0\n0\n1,5\n6,8\n",
                    "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC en 1.10.0", "2020-03-01T00:00:00Z")
    return r


def test_history_finds_versions_by_folder_not_message(repo):
    hist = fetch.GitHistory(repo).versions({})
    assert sorted(hist) == [("en", "1.0.0"), ("en", "1.1.0"), ("en", "1.10.0"), ("jp", "1.0.0")]
    assert [h.name.version for h in fetch.ordered(hist, "en")] == ["1.0.0", "1.1.0", "1.10.0"]
    h = hist[("en", "1.0.0")]
    assert len(h.trees) == 2 and h.last_date_utc == "2020-01-02T00:00:00Z"
    assert hist[("en", "1.0.0")].trees[0].first_date_utc == "2019-12-31T15:00:00Z"


def test_line_ending_rewrite_is_not_a_version_problem(repo):
    git_h = fetch.GitHistory(repo)
    assert build.version_problems(git_h, git_h.versions({}), ctx()) == {}


def test_split_upload_within_one_version_is_not_a_problem(repo):
    commit_tree(repo, {"1.10.0en/DataLocal/" + KEYED: "0\n0\n1,5\n6,8\n",
                       "1.10.0en/DataLocal/SYNTHETIC_unit001.csv": "1\n",
                       "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC second half of the upload", "2020-03-02T00:00:00Z")
    git_h = fetch.GitHistory(repo)
    assert build.version_problems(git_h, git_h.versions({}), ctx()) == {}


def test_content_change_within_one_version_fails_its_pairs(repo):
    commit_tree(repo, {"1.10.0en/DataLocal/" + KEYED: "0\n0\n1,5\n6,9\n",
                       "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC silent change", "2020-03-02T00:00:00Z")
    git_h = fetch.GitHistory(repo)
    hist = git_h.versions({})
    problems = build.version_problems(git_h, hist, ctx())
    assert list(problems) == [("en", "1.10.0")]
    outcomes = build.build_region(git_h, hist, "en", ctx(), problems)
    assert [o.status for o in outcomes] == ["published", "failed"]
    assert outcomes[1].failure_key == "repeat-commit/en/1.1.0__1.10.0"


def test_renamed_folder_and_alias(repo):
    commit_tree(repo, {"1.10.0/DataLocal/" + KEYED: "0\n0\n1,5\n6,8\n",
                       "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC Renamed", "2020-03-03T00:00:00Z")
    alias = {"1.10.0": versions.FolderName("1.10.0", "en", "1.10.0", "single-source")}
    hist = fetch.GitHistory(repo).versions(alias)
    assert hist[("en", "1.10.0")].folders == ["1.10.0en", "1.10.0"]
    assert hist[("en", "1.10.0")].name.folder == "1.10.0"
    assert ("en", "1.10.0") in hist and len(hist[("en", "1.10.0")].trees) == 1
    # Delta audit 2, minor 7: the snapshot is stamped with the commit that first held the
    # content, so its folder must be the name the folder had in that commit.
    snap_ = fetch.GitHistory(repo).snapshot(hist[("en", "1.10.0")])
    assert snap_.folder == "1.10.0en"
    assert git(repo, "ls-tree", "--name-only", snap_.commit, f"{snap_.folder}/DataLocal/")


def test_region_with_one_version_has_no_pairs(repo):
    git_h = fetch.GitHistory(repo)
    assert build.build_region(git_h, git_h.versions({}), "jp", ctx(), {}) == []
    assert build.build_region(git_h, git_h.versions({}), "kr", ctx(), {}) == []


def test_outputs_are_deterministic_and_idempotent(repo, tmp_path):
    def run_once(root):
        return pipeline.run(root, fetch.GitHistory(repo), log=lambda _m: None).changed

    a = make_root(tmp_path / "SYNTHETIC_a")
    b = make_root(tmp_path / "SYNTHETIC_b")
    assert run_once(a) and run_once(b)
    files_a = sorted(p.relative_to(a) for p in a.rglob("*") if p.is_file())
    assert files_a == sorted(p.relative_to(b) for p in b.rglob("*") if p.is_file())
    for rel in files_a:
        assert (a / rel).read_bytes() == (b / rel).read_bytes()
    assert run_once(a) == []  # second run changes nothing and rebuilds nothing
    index = json.loads((a / "changes" / "index.json").read_text())
    assert [(p["from_version"], p["to_version"]) for p in index["pairs"]] == [
        ("1.0.0", "1.1.0"), ("1.1.0", "1.10.0")]
    assert (a / "changes" / "en" / "1.0.0__1.1.0" / f"{KEYED}.jsonl").is_file()
    assert (a / "parity" / "jp_vs_en.json").is_file()


def test_incremental_run_rebuilds_only_new_pairs(repo, tmp_path):
    root = make_root(tmp_path / "SYNTHETIC_root")
    first = pipeline.run(root, fetch.GitHistory(repo), log=lambda _m: None)
    assert len(first.built) == 2 and first.reused == 0
    commit_tree(repo, {"1.11.0en/DataLocal/" + KEYED: "0\n0\n1,5\n6,9\n",
                       "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC en 1.11.0", "2020-04-01T00:00:00Z")
    second = pipeline.run(root, fetch.GitHistory(repo), log=lambda _m: None)
    assert [o.stem for o in second.built] == ["1.10.0__1.11.0"] and second.reused == 2


def test_held_rebuild_keeps_the_last_good_output(repo, tmp_path):
    root = make_root(tmp_path / "SYNTHETIC_root")
    pipeline.run(root, fetch.GitHistory(repo), log=lambda _m: None)
    report = root / "changes" / "en" / "1.1.0__1.10.0.json"
    before = report.read_bytes()
    # Rewrite history so the newest version's content changes inside one version.
    commit_tree(repo, {"1.10.0en/DataLocal/" + KEYED: "0\n0\n1,5\n6,9\n",
                       "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC silent change", "2020-03-02T00:00:00Z")
    result = pipeline.run(root, fetch.GitHistory(repo), log=lambda _m: None)
    assert [o.status for o in result.problems] == ["failed"]
    assert report.read_bytes() == before
    entry = [p for p in json.loads((root / "changes" / "index.json").read_text())["pairs"]
             if p["to_version"] == "1.10.0"][0]
    assert entry["status"] == "published" and entry["failure_key"].startswith("repeat-commit/")


def _mass():
    old = "".join(f"{i},1\n" for i in range(30))
    new = "".join(f"{i},10\n" for i in range(30))
    return snap({KEYED: old}), snap({KEYED: new}, version="1.1.0")


def test_mass_change_holds_until_accepted():
    old, new = _mass()
    held = build.build_pair(old, new, ctx())
    assert held.status == "held" and held.report is None
    assert held.failure_key == "held/en/1.0.0__1.1.0"
    assert "100.0% of rows changed" in held.reasons[0]
    entry = {"region": "en", "from_version": "1.0.0", "to_version": "1.1.0", "file": KEYED,
             "reviewed_by": "SYNTHETIC", "reviewed_on": "2020-01-01",
             "reason": "SYNTHETIC reviewed by hand"}
    ok = build.build_pair(old, new, ctx([entry]))
    assert ok.status == "published"
    assert ok.report["accepted_mass_changes"][0]["changed_rows_pct"] == 100.0


def test_accepted_mass_change_still_lists_ordinary_edits():
    # SYNTHETIC rows shaped like the accepted 14.3 to 14.4 unitbuy.csv pairs (D72): column 14
    # is re-coded on almost every row, one row also has an ordinary edit in another column,
    # and rows are added at the end. Accepting the mass change must not hide the other edit.
    from bc_changes.key import FamilyTable
    fams = FamilyTable.load(build.Path(__file__).resolve().parents[1] / "labels"
                            / "file_families.json")
    def row(i, c14, c3=7):
        cells = ["0"] * 16
        cells[3], cells[14] = str(c3), str(c14)
        return ",".join(cells)
    old = "\n".join(row(i, i % 5 + 1) for i in range(30)) + "\n"
    new_rows = [row(i, (i % 5 + 1) * 10) for i in range(28)]
    new_rows += [row(28, 28 % 5 + 1), row(29, 29 % 5 + 1)]  # unchanged
    new_rows[12] = row(12, (12 % 5 + 1) * 10, c3=9)  # the ordinary edit
    new = "\n".join(new_rows + [row(30, 10), row(31, 20)]) + "\n"
    a, b = snap({"unitbuy.csv": old}), snap({"unitbuy.csv": new}, version="1.1.0")
    c = build.Context(fams, EMPTY_REGISTRY, [], repo_url="SYNTHETIC")
    assert build.build_pair(a, b, c).status == "held"
    entry = {"region": "en", "from_version": "1.0.0", "to_version": "1.1.0",
             "file": "unitbuy.csv", "reviewed_by": "SYNTHETIC", "reviewed_on": "2020-01-01",
             "reason": "SYNTHETIC: column 14 re-coded, one ordinary edit"}
    c = build.Context(fams, EMPTY_REGISTRY, [entry], repo_url="SYNTHETIC")
    ok = build.build_pair(a, b, c)
    assert ok.status == "published"
    [f] = ok.report["files"]
    cells = {(x["row_index"], x["column_index"]): (x["old"], x["new"]) for x in f["cells"]}
    assert cells[(12, 3)] == ("7", "9")
    assert sum(1 for (_, col) in cells if col == 14) == 28
    assert [r["row_index"] for r in f["rows_added"]] == [30, 31]
    md = build.change_markdown(ok.report, "x.json", fams, build.Names("en"))
    assert "## Large changes released by a maintainer" in md
    assert "SYNTHETIC: column 14 re-coded, one ordinary edit" in md
    assert "| `unitbuy.csv` | 12 | unit 12 | col_3 | `7` | `9` |" in md


def test_committed_accepted_entries_release_exactly_the_held_pairs():
    import yaml
    root = build.Path(__file__).resolve().parents[1]
    entries = yaml.safe_load((root / "data" / "accepted_mass_changes.yml").read_text())["entries"]
    keys = {(e["region"], e["from_version"], e["to_version"]) for e in entries}
    assert keys == {("en", "14.3.0", "14.4.0"), ("jp", "14.3.3", "14.4.0"),
                    ("kr", "14.3.0", "14.4.0"), ("tw", "14.3.0", "14.4.0")}
    assert all(e["file"] == "unitbuy.csv" and e["reviewed_by"] == "ASM-21"
               and e["reviewed_on"] == "2026-11-25" for e in entries)
    index = json.loads((root / "changes" / "index.json").read_text())
    for p in index["pairs"]:
        k = (p["region"], p["from_version"], p["to_version"])
        if k in keys:
            assert p["status"] in ("held", "published")  # held until the next rebuild


def test_rows_removed_from_keyed_file_hold_the_pair():
    out = build.build_pair(snap({KEYED: "0\n0\n1\n2\n"}),
                           snap({KEYED: "0\n0\n1\n"}, version="1.1.0"), ctx())
    assert out.status == "held" and "rows removed" in out.reasons[0]


def test_format_change_fails_the_pair():
    out = build.build_pair(snap({KEYED: "0,0\n0,0\n1,2\n"}),
                           snap({KEYED: "0\n0\n1\n"}, version="1.1.0"), ctx())
    assert out.status == "failed" and out.failure_key == "format-change/en/1.0.0__1.1.0"


def test_appended_columns_only_do_not_count_as_mass_change():
    old = "".join(f"{i},1\n" for i in range(30))
    new = "".join(f"{i},1,0\n" for i in range(30))
    out = build.build_pair(snap({KEYED: old}), snap({KEYED: new}, version="1.1.0"), ctx())
    assert out.status == "published" and out.report["events"][0]["type"] == "columns_appended"


def test_snapshot_is_stamped_with_the_commit_that_introduced_its_content(repo):
    # A later commit that only touches another file must not change the stamp (D33).
    commit_tree(repo, {"1.10.0en/DataLocal/" + KEYED: "0\n0\n1,5\n6,8\n",
                       "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n",
                       "README.md": "SYNTHETIC unrelated edit\n"},
                "SYNTHETIC readme", "2021-01-01T00:00:00Z")
    git_h = fetch.GitHistory(repo)
    hist = git_h.versions({})
    assert git_h.snapshot(hist[("en", "1.10.0")]).commit_date_utc == "2020-03-01T00:00:00Z"
    assert hist[("en", "1.10.0")].last_date_utc == "2021-01-01T00:00:00Z"
    # For 1.0.0 the CRLF rewrite is the final tree, so it carries the stamp.
    assert git_h.snapshot(hist[("en", "1.0.0")]).commit_date_utc == "2020-01-02T00:00:00Z"


@pytest.fixture
def no_data_repo(tmp_path):
    """A git repository that is not the data repository: no <version><region> folder."""
    r = tmp_path / "SYNTHETIC_not_data"
    r.mkdir()
    git(r, "init", "-q")
    commit_tree(r, {"README.md": "SYNTHETIC\n"}, "SYNTHETIC readme", "2020-01-01T00:00:00Z")
    return r


def test_source_without_data_versions_fails_and_writes_nothing(no_data_repo, tmp_path):
    root = make_root(tmp_path / "SYNTHETIC_root")
    before = sorted(p.relative_to(root) for p in root.rglob("*"))
    with pytest.raises(pipeline.SourceError, match="no data version"):
        pipeline.run(root, fetch.GitHistory(no_data_repo), log=lambda _m: None)
    assert sorted(p.relative_to(root) for p in root.rglob("*")) == before


def test_cli_build_on_a_source_without_data_versions_is_an_error(no_data_repo, tmp_path,
                                                                  capsys):
    from bc_changes import cli

    root = make_root(tmp_path / "SYNTHETIC_root")
    (root / "tools").mkdir()
    index = root / "changes" / "index.json"
    index.parent.mkdir()
    index.write_text('{"pairs": [], "source": {"head_commit": "SYNTHETIC"}}\n')
    code = cli.main(["build", "--source", str(no_data_repo), "--root", str(root)])
    err = capsys.readouterr().err
    assert code == 1
    assert err.startswith("error: ") and "Nothing was written" in err and "Traceback" not in err
    assert index.read_text() == '{"pairs": [], "source": {"head_commit": "SYNTHETIC"}}\n'
