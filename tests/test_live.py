"""Live source (D67) on SYNTHETIC repositories: a history repo laid out like the
GitHub copy and a live repo laid out like the Forgejo copy
(game_data/<region>/<version>/DataLocal), fetched over file:// with the same
git commands the real fetch uses. Plumbing only (CLAUDE.md A5)."""

import json

import pytest

from bc_changes import fetch, live, pipeline
from tests.synthetic import commit_tree, git, make_root

KEYED = "SYNTHETIC_keyed.csv"


@pytest.fixture
def history(tmp_path):
    r = tmp_path / "SYNTHETIC_history"
    r.mkdir()
    git(r, "init", "-q")
    commit_tree(r, {"1.0.0en/DataLocal/" + KEYED: "0\n0\n1,2\n",
                    "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC en 1.0.0", "2020-01-01T00:00:00Z")
    commit_tree(r, {"1.1.0en/DataLocal/" + KEYED: "0\n0\n1,5\n",
                    "1.0.0jp/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC en 1.1.0", "2020-02-01T00:00:00Z")
    return r


def make_live(tmp_path, en_base="0\n0\n1,5\n", name="SYNTHETIC_live"):
    r = tmp_path / name
    r.mkdir()
    git(r, "init", "-q")
    git(r, "config", "uploadpack.allowFilter", "true")
    git(r, "config", "uploadpack.allowAnySHA1InWant", "true")
    commit_tree(r, {"game_data/en/1.1.0/DataLocal/" + KEYED: en_base,
                    "game_data/en/1.2.0/DataLocal/" + KEYED: "0\n0\n1,6\n7,8\n",
                    "game_data/en/1.2.0/DataLocal/SYNTHETIC_new.txt": "x\n",
                    "game_data/en/1.2.0/resLocal/SYNTHETIC_text.csv": "never read\n",
                    "game_data/jp/1.0.0/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n",
                    "game_data/jp/1.3.0/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n9,9\n",
                    "metadata.json": "{}\n"},
                "SYNTHETIC update metadata", "2020-05-01T00:00:00Z")
    return r


def fetched(tmp_path, upstream):
    dest = tmp_path / "SYNTHETIC_fetch"
    live.fetch_live(dest, f"file://{upstream}")
    return live.LiveRepo(dest)


def test_fetch_lists_versions_from_the_tree_and_fetches_no_contents(tmp_path):
    repo = fetched(tmp_path, make_live(tmp_path))
    assert sorted(repo.folders) == [("en", "1.1.0"), ("en", "1.2.0"), ("jp", "1.0.0"),
                                    ("jp", "1.3.0")]
    f = repo.folders[("en", "1.2.0")]
    assert f.folder == "game_data/en/1.2.0"
    oids = set(repo.tree_files(f.tree).values())
    assert repo.missing(oids) == oids  # trees only
    with pytest.raises(fetch.GitError):  # and no lazy fetch on read
        repo.read_blob(next(iter(oids)))
    assert repo.manifest["user_agent"].startswith("bc-changes (+https://github.com/ASM-21/")


def test_refused_is_detected_and_not_retried(tmp_path, monkeypatch):
    calls = []

    class Proc:
        returncode = 128
        stdout = b""
        stderr = b"fatal: unable to access 'https://x/': The requested URL returned error: 429"

    def fake(cmd, **kw):
        calls.append(cmd)
        return Proc()

    monkeypatch.setattr(live.subprocess, "run", fake)
    with pytest.raises(live.HostRefused):
        live._run(tmp_path, ["fetch", "origin"], network=True)
    assert len(calls) == 1
    with pytest.raises(fetch.GitError):  # 429 only means "refused" on a network call
        live._run(tmp_path, ["log"], network=False)


def test_history_and_live_meet_at_the_history_newest(history, tmp_path):
    root = make_root(tmp_path / "SYNTHETIC_root")
    repo = fetched(tmp_path, make_live(tmp_path))
    res = pipeline.run(root, fetch.GitHistory(history), live=repo, log=lambda _m: None)
    stems = sorted((o.region, o.stem, o.status) for o in res.built)
    assert stems == [("en", "1.0.0__1.1.0", "published"), ("en", "1.1.0__1.2.0", "published"),
                     ("jp", "1.0.0__1.3.0", "published")]
    assert {(o["region"], o["game_version"], o["same_tree"]) for o in res.overlap} == {
        ("en", "1.1.0", True), ("jp", "1.0.0", True)}
    report = json.loads((root / "changes/en/1.1.0__1.2.0.json").read_text())
    assert report["source"]["name"] == live.LIVE_SOURCE_NAME
    assert report["from"]["folder"] == "game_data/en/1.1.0"
    assert report["to"]["date_kind"] == "commit_read"
    assert res.blobs_fetched > 0
    hist = json.loads((root / "changes/en/1.0.0__1.1.0.json").read_text())
    assert hist["to"]["date_kind"] == "first_commit_with_content"
    parity = json.loads((root / "parity/jp_vs_en.json").read_text())
    assert (parity["ahead"]["game_version"], parity["behind"]["game_version"]) == ("1.3.0",
                                                                                   "1.2.0")


def test_new_live_commit_with_same_trees_rebuilds_nothing(history, tmp_path):
    root = make_root(tmp_path / "SYNTHETIC_root")
    up = make_live(tmp_path)
    repo = fetched(tmp_path, up)
    pipeline.run(root, fetch.GitHistory(history), live=repo, log=lambda _m: None)
    commit_tree(up, {**{p: (up / p).read_text() for p in (
        "game_data/en/1.1.0/DataLocal/" + KEYED, "game_data/en/1.2.0/DataLocal/" + KEYED,
        "game_data/en/1.2.0/DataLocal/SYNTHETIC_new.txt",
        "game_data/jp/1.0.0/DataLocal/" + KEYED, "game_data/jp/1.3.0/DataLocal/" + KEYED)},
        "metadata.json": "{\"x\": 1}\n"}, "SYNTHETIC metadata only", "2020-06-01T00:00:00Z")
    live.fetch_live(tmp_path / "SYNTHETIC_fetch", f"file://{up}")
    repo2 = live.LiveRepo(tmp_path / "SYNTHETIC_fetch")
    res = pipeline.run(root, fetch.GitHistory(history), live=repo2, log=lambda _m: None)
    assert res.built == [] and not res.parity_built and res.blobs_fetched == 0


def test_fresh_fetch_with_nothing_new_fetches_no_file_contents(history, tmp_path):
    # The scheduled workflow fetches into an empty temp folder on every run.
    # With nothing new upstream it must not download any file contents again,
    # the parity pair's included, since no report is rebuilt (delta audit 2).
    root = make_root(tmp_path / "SYNTHETIC_root")
    up = make_live(tmp_path)
    pipeline.run(root, fetch.GitHistory(history), live=fetched(tmp_path, up),
                 log=lambda _m: None)
    dest = tmp_path / "SYNTHETIC_fetch_next_run"
    live.fetch_live(dest, f"file://{up}")
    res = pipeline.run(root, fetch.GitHistory(history), live=live.LiveRepo(dest),
                       log=lambda _m: None)
    assert res.built == [] and not res.parity_built
    assert res.blobs_fetched == 0
    # A parity report that must be rebuilt still gets its file contents.
    (root / "parity/jp_vs_en.json").unlink()
    dest2 = tmp_path / "SYNTHETIC_fetch_third_run"
    live.fetch_live(dest2, f"file://{up}")
    res = pipeline.run(root, fetch.GitHistory(history), live=live.LiveRepo(dest2),
                       log=lambda _m: None)
    assert res.built == [] and res.parity_built and res.blobs_fetched > 0


def test_build_without_live_after_a_live_build_fails_closed(history, tmp_path):
    # Outputs built with the live source must not be rebuilt from the history
    # alone: that would put an older parity pair in place of the newer one and
    # drop source.live from the index (delta audit 2).
    root = make_root(tmp_path / "SYNTHETIC_root")
    pipeline.run(root, fetch.GitHistory(history), live=fetched(tmp_path, make_live(tmp_path)),
                 log=lambda _m: None)
    before = {p: p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}
    with pytest.raises(pipeline.SourceError, match="--live"):
        pipeline.run(root, fetch.GitHistory(history), log=lambda _m: None)
    assert {p: p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()} == before


def test_report_wording_follows_each_side_source_and_date_kind(history, tmp_path):
    # Live reports said "Commit dates are when the data was uploaded" next to a
    # date of the commit read, and a pair joining the two sources named only
    # the Forgejo, though its older commit is the GitHub copy's (delta audit 2).
    from bc_changes.report import READ_DATES, UPLOAD_DATES

    up = tmp_path / "SYNTHETIC_live_no_base"
    up.mkdir()
    git(up, "init", "-q")
    git(up, "config", "uploadpack.allowFilter", "true")
    git(up, "config", "uploadpack.allowAnySHA1InWant", "true")
    commit_tree(up, {"game_data/en/1.2.0/DataLocal/" + KEYED: "0\n0\n1,6\n",
                     "game_data/jp/1.3.0/DataLocal/" + KEYED: "0\n0\n1,2\n3,4\n"},
                "SYNTHETIC live without the history's newest", "2020-05-01T00:00:00Z")
    root = make_root(tmp_path / "SYNTHETIC_root")
    pipeline.run(root, fetch.GitHistory(history), live=fetched(tmp_path, up),
                 log=lambda _m: None)
    hist_md = (root / "changes/en/1.0.0__1.1.0.md").read_text()
    mixed = json.loads((root / "changes/en/1.1.0__1.2.0.json").read_text())
    mixed_md = (root / "changes/en/1.1.0__1.2.0.md").read_text()
    assert UPLOAD_DATES in hist_md and READ_DATES not in hist_md
    assert READ_DATES in mixed_md and UPLOAD_DATES not in mixed_md
    assert mixed["from"]["repo_url"] == str(history)
    assert f"the older side from {history}, the newer side from {live.LIVE_SOURCE_NAME}" \
        in mixed_md
    assert "Sources:" not in hist_md
    note = json.loads((root / "parity/jp_vs_en.json").read_text())["staleness_note"]
    assert "or earlier" in note and "uploaded, not release dates" not in note


def test_live_base_that_differs_from_history_fails_closed(history, tmp_path):
    root = make_root(tmp_path / "SYNTHETIC_root")
    repo = fetched(tmp_path, make_live(tmp_path, en_base="0\n0\n1,9\n"))
    res = pipeline.run(root, fetch.GitHistory(history), live=repo, log=lambda _m: None)
    by = {(o.region, o.stem): o for o in res.built}
    bad = by[("en", "1.1.0__1.2.0")]
    assert bad.status == "failed" and bad.failure_key == "source-mismatch/en/1.1.0__1.2.0"
    assert by[("en", "1.0.0__1.1.0")].status == "published"
    assert not (root / "changes/en/1.1.0__1.2.0.json").exists()


def test_formatting_only_difference_at_the_meeting_point_is_accepted(history, tmp_path):
    root = make_root(tmp_path / "SYNTHETIC_root")
    repo = fetched(tmp_path, make_live(tmp_path, en_base="0\r\n0\r\n1,5\r\n"))
    res = pipeline.run(root, fetch.GitHistory(history), live=repo, log=lambda _m: None)
    assert {(o["region"], o["same_tree"]) for o in res.overlap} >= {("en", False)}
    assert all(o.status == "published" for o in res.built)


def test_second_batch_fetches_unit_files_the_form_count_needs(tmp_path):
    # D74: a picture book count can rise while the unit file stays the same. The live
    # batch holds only files that differ (and the rules' context files), so the unit file
    # comes in a second batch; without it the run would fail closed (lazy fetch is off).
    import shutil

    from tests.test_units import BUY, CAT, RULE, book

    three = "300,30,0,0,0,1\n310,31,0,0,0,1\n320,32,0,0,0,1\n"
    base = {"DataLocal/unit001.csv": CAT, "DataLocal/unit002.csv": three,
            "DataLocal/unitbuy.csv": BUY}
    hist = tmp_path / "SYNTHETIC_history_units"
    hist.mkdir()
    git(hist, "init", "-q")
    for version, counts, date in (("1.0.0", (2, 2), "2020-01-01T00:00:00Z"),
                                  ("1.1.0", (2, 2), "2020-02-01T00:00:00Z")):
        tree = {f"{version}en/{k}": v for k, v in base.items()}
        tree[f"{version}en/DataLocal/nyankoPictureBookData.csv"] = book(*counts)
        commit_tree(hist, tree, f"SYNTHETIC en {version}", date)
    up = tmp_path / "SYNTHETIC_live_units"
    up.mkdir()
    git(up, "init", "-q")
    git(up, "config", "uploadpack.allowFilter", "true")
    git(up, "config", "uploadpack.allowAnySHA1InWant", "true")
    tree = {}
    for version, counts in (("1.1.0", (2, 2)), ("1.2.0", (2, 3))):
        tree.update({f"game_data/en/{version}/{k}": v for k, v in base.items()})
        tree[f"game_data/en/{version}/DataLocal/nyankoPictureBookData.csv"] = book(*counts)
    commit_tree(up, tree, "SYNTHETIC live", "2020-05-01T00:00:00Z")
    root = make_root(tmp_path / "SYNTHETIC_root")
    shutil.copy(pipeline.Path(__file__).resolve().parents[1] / "labels" / "file_families.json",
                root / "labels" / "file_families.json")
    (root / "labels" / "unit_rule.json").write_text(json.dumps({
        "abilities": list(RULE.abilities), "provenance": RULE.provenance,
        "schema_version": "1.0.0",
        "stat_columns": [{"name": f"syn_{i}", "raw_index": i, "transform": t}
                         for i, t in RULE.stat_columns]}))
    logs = []
    res = pipeline.run(root, fetch.GitHistory(hist), live=fetched(tmp_path, up),
                       log=logs.append)
    assert [o.status for o in res.built] == ["published", "published"]
    report = json.loads((root / "changes/en/1.1.0__1.2.0.json").read_text())
    assert [(f["unit_id"], f["form"]) for f in report["content"]["forms_added"]] == [(1, 2)]
    [line] = [m for m in logs if m.startswith("live:")]
    import re
    first, second = (int(x) for x in re.search(r"\((\d+) and (\d+)\)$", line).groups())
    assert first > 0
    assert second == 1  # unit002.csv, the same content in both versions
