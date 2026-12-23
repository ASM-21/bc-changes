"""M3 delivery: entity rules, vendoring, cross-check harness and the CLI.
SYNTHETIC data only, except where a test reads the committed real slices."""

import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

from bc_changes import cli, crosscheck, entity, vendor

ROOT = Path(__file__).resolve().parent.parent


def test_entity_rules_follow_the_id_scheme():
    assert entity.entity_for("unit_form_by_file", "unit001.csv", 2) == {
        "enemy_id": None, "form": 2, "stand_in": None, "type": "unit_form", "unit_id": 0}
    assert entity.entity_for("unit_form_by_file", "unit000.csv", 0) is None
    assert entity.entity_for("unit_by_row", "unitbuy.csv", 5)["unit_id"] == 5
    assert entity.entity_for("enemy_by_row", "t_unit.csv", 1) is None  # header line
    assert entity.entity_for("enemy_by_row", "t_unit.csv", 2)["enemy_id"] == 0
    assert entity.entity_for(None, "stage00.csv", 3) is None


def test_names_lookup_and_description():
    names = entity.Names("en", "1.0.0", "en", {3: ["SYNTHETIC A", None]}, {0: "SYNTHETIC E"})
    ent = entity.entity_for("unit_form_by_file", "unit004.csv", 0)
    assert entity.describe(entity.named(ent, names)) == "unit 3 form 0 (SYNTHETIC A)"
    assert names.unit_form(3, 1) is None and names.unit_form(3, 7) is None
    assert entity.describe(entity.named({"enemy_id": 0, "form": None, "type": "enemy",
                                         "unit_id": None}, names)) == "enemy 0 (SYNTHETIC E)"


def test_registry_file_regex_mapping():
    assert vendor.file_regex("DataLocal/unitNNN.csv") == "^unit[0-9]{3,}\\.csv$"
    assert vendor.file_regex("DataLocal/t_unit.csv") == "^t_unit\\.csv$"
    assert vendor.file_regex("resLocal/x.csv") is None
    assert vendor.file_regex("DataLocal/a.csv | DataLocal/b.csv") is None


def test_columns_slice_keeps_status_and_never_confirms(tmp_path):
    reg = tmp_path / "SYNTHETIC_columns.yml"
    reg.write_text(
        "columns:\n"
        "- {table: t, name: syn_a, raw_file: DataLocal/unitNNN.csv, raw_index: 4,"
        " transform: x2, higher_is_better: 'false', status: confirmed,"
        " verification: cross-checked, sources: []}\n"
        "- {table: t, name: syn_b, raw_file: null, raw_index: null, transform: derived,"
        " higher_is_better: neutral, status: single-source, sources: []}\n")
    data = vendor.columns_slice(reg, source_commit="0" * 40, expected_sha256=None,
                                vendored_on="2020-01-01")
    [col] = data["columns"]
    assert (col["label"], col["status"], col["higher_is_better"]) == ("syn_a_raw", "confirmed",
                                                                       "false")
    with pytest.raises(vendor.VendorError):
        vendor.columns_slice(reg, source_commit="0" * 40, expected_sha256="f" * 64,
                             vendored_on="2020-01-01")


def test_columns_slice_keeps_verification_and_independence_flag(tmp_path):
    # bc-dataset D-54 to D-56: a column backed by BCU and the wiki sample is
    # verification cross-checked with independence_unproven true (cross-checked*),
    # while its registry status stays single-source, so it is never applied.
    reg = tmp_path / "SYNTHETIC_columns.yml"
    reg.write_text(
        "columns:\n"
        "- {table: t, name: syn_star, raw_file: DataLocal/t_unit.csv, raw_index: 0,"
        " transform: raw, higher_is_better: 'true', status: single-source,"
        " verification: cross-checked, independence_unproven: true, sources: []}\n"
        "- {table: t, name: syn_one, raw_file: DataLocal/t_unit.csv, raw_index: 1,"
        " transform: raw, higher_is_better: 'true', status: single-source,"
        " verification: single-source, independence_unproven: false, sources: []}\n")
    data = vendor.columns_slice(reg, source_commit="0" * 40, expected_sha256=None,
                                vendored_on="2020-01-01")
    got = {c["registry_name"]: (c["status"], c["verification"], c["independence_unproven"])
           for c in data["columns"]}
    assert got == {"syn_star": ("single-source", "cross-checked", True),
                   "syn_one": ("single-source", "single-source", False)}
    from bc_changes.label import Registry
    assert Registry(data["columns"]).confirmed_count == 0


def test_committed_columns_slice_carries_each_registry_label():
    import yaml
    reg = yaml.safe_load((ROOT / "docs/inputs/bc-dataset/columns.yml").read_text("utf-8"))
    by_key = {(c["table"], c["name"]): c for c in reg["columns"]}
    cols = json.loads((ROOT / "labels" / "columns.json").read_text(encoding="utf-8"))
    for c in cols["columns"]:
        src = by_key[(c["registry_table"], c["registry_name"])]
        assert (c["status"], c["verification"], c["independence_unproven"]) == (
            src["status"], src.get("verification"), bool(src.get("independence_unproven")))


def test_names_slice_from_a_zip(tmp_path):
    z = tmp_path / "SYNTHETIC_release.zip"
    rows = ("region,game_version,lang,entity_type,unit_id,form,enemy_id,name\n"
            "en,1.0.0,en,enemy,,,0,SYNTHETIC E\n"
            "en,1.0.0,en,unit_form,2,1,,SYNTHETIC U\n"
            "en,1.0.0,en,stage,,,,SYNTHETIC S\n")  # stage names are skipped (D62)
    with zipfile.ZipFile(z, "w") as zf:
        zf.writestr("csv/names.csv", rows)
    data = vendor.names_slice(z, "en", source_commit="0" * 40, asset_name=z.name,
                              expected_sha256=None, vendored_on="2020-01-01", published=False,
                              audited=False, registry_status="single-source",
                              verification="cross-checked")
    assert data["units"] == {"2": [None, "SYNTHETIC U"]} and data["enemies"] == {"0": "SYNTHETIC E"}
    with pytest.raises(vendor.VendorError):
        vendor.names_slice(z, "jp", source_commit="0" * 40, asset_name=z.name,
                           expected_sha256=None, vendored_on="2020-01-01", published=False,
                           audited=False, registry_status="x", verification="x")


def test_committed_slices_match_their_provenance():
    cols = json.loads((ROOT / "labels" / "columns.json").read_text(encoding="utf-8"))
    prov = json.loads((ROOT / "docs/inputs/bc-dataset/PROVENANCE.json").read_text())
    assert cols["provenance"]["sha256"] == prov["files_sha256"]["columns.yml"]
    assert cols["provenance"]["source_commit"] == prov["source_commit"]
    for path in sorted((ROOT / "labels" / "names").glob("*.json")):
        names = json.loads(path.read_text(encoding="utf-8"))
        assert names["provenance"]["source_commit"] == prov["source_commit"]
        assert names["region"] == path.stem


def test_names_come_from_published_bc_dataset_releases():
    # D87: names were vendored from dry-run zips of bc-dataset 15.6.1 and 15.7.2 that were never
    # published, so they could not be checked against a release, and units new in 16.0 showed
    # "(no name)" after bc-dataset published 16.0.0 and 16.1.0.
    prov = json.loads((ROOT / "docs/inputs/bc-dataset/PROVENANCE.json").read_text())
    assert prov["published"] is True and "release_assets_dev_only" not in prov
    latest = json.loads((ROOT / "docs/inputs/bc-dataset/LATEST.json").read_text())
    for path in sorted((ROOT / "labels" / "names").glob("*.json")):
        names = json.loads(path.read_text(encoding="utf-8"))
        entry = latest["regions"][names["region"]]
        assert names["provenance"]["published"] is True, path.name
        assert names["game_version"] == entry["game_version"], path.name
        assert names["provenance"]["asset_sha256"] == entry["asset_sha256"], path.name
        assert prov["release_assets"][entry["tag"]]["sha256"] == entry["asset_sha256"], path.name


def _crosscheck_root(tmp_path, expected, status="filled"):
    (tmp_path / "data" / "crosscheck").mkdir(parents=True)
    (tmp_path / "changes" / "en").mkdir(parents=True)
    content = {"enemies_added": [{"enemy_id": 5, "name": None, "placeholder": False},
                                 {"enemy_id": 6, "name": None, "placeholder": True}],
               "enemies_removed": [], "forms_added": [{"form": 3, "name": None, "unit_id": 1}],
               "forms_removed": [], "placeholders_filled": [],
               "units_added": [{"evidence": [], "name": None, "unit_id": 9}],
               "units_removed": []}
    (tmp_path / "changes/en/1.0.0__1.1.0.json").write_text(json.dumps({"content": content}))
    spec = {"region": "en", "from_version": "1.0.0", "to_version": "1.1.0", "status": status,
            "expected": expected}
    (tmp_path / "data/crosscheck/SYNTHETIC_en_1.1.0.yml").write_text(json.dumps(spec))
    return tmp_path


def test_crosscheck_matches_and_reports_differences(tmp_path):
    def item(t, **kw):
        return {"type": t, "unit_id": kw.get("u"), "form": kw.get("f"),
                "enemy_id": kw.get("e"), "name": "SYNTHETIC", "wiki_url": "https://example.org"}

    ok = crosscheck.run_all(_crosscheck_root(tmp_path / "a", [
        item("unit", u=9), item("form", u=1, f=3), item("enemy", e=5)]))
    assert [r.status for r in ok] == ["ok"] and ok[0].matched == 3
    bad = crosscheck.run_all(_crosscheck_root(tmp_path / "b", [item("unit", u=9),
                                                               item("enemy", e=7)]))
    assert bad[0].status == "mismatch" and bad[0].missing == ["enemy 7"]
    assert bad[0].extra == ["enemy 5", "unit 1 form 3"]
    skipped = crosscheck.run_all(_crosscheck_root(tmp_path / "c", [], status="template"))
    assert skipped[0].status == "skipped" and skipped[0].failed == 0


def test_crosscheck_explained_differences(tmp_path):
    def item(t, **kw):
        return {"type": t, "unit_id": kw.get("u"), "form": kw.get("f"),
                "enemy_id": kw.get("e"), "name": "SYNTHETIC", "wiki_url": "https://example.org"}

    root = _crosscheck_root(tmp_path / "a", [item("unit", u=9), item("form", u=1, f=3),
                                             item("enemy", e=5), item("form", u=4, f=2)])
    spec_path = root / "data/crosscheck/SYNTHETIC_en_1.1.0.yml"
    spec = json.loads(spec_path.read_text())
    spec["explained"] = [{"side": "missing", "item": "unit 4 form 2", "reason": "SYNTHETIC"}]
    spec_path.write_text(json.dumps(spec))
    [r] = crosscheck.run_all(root)
    assert r.status == "ok_explained" and r.failed == 0 and r.explained == ["unit 4 form 2"]
    spec["explained"].append({"side": "extra", "item": "enemy 99", "reason": "SYNTHETIC"})
    spec_path.write_text(json.dumps(spec))
    [r] = crosscheck.run_all(root)
    assert r.status == "mismatch" and r.stale == ["extra enemy 99"]


def test_committed_crosscheck_templates_are_valid():
    # Pending lists (their report predates the current inputs) do not fail (D77).
    assert all(r.failed == 0 for r in crosscheck.run_all(ROOT))


def test_new_in_files_example_matches_the_committed_report():
    # D84: README and HOW_TO_READ_A_DIFF use EN unit 810 to show that "new" means new in the
    # game files. The example holds only while the EN 14.3.0 to 14.4.0 report lists 810 under
    # "New units" (its own values, not a stand-in) and no later EN report lists it as new again.
    def content(pair):
        path = ROOT / "changes" / "en" / f"{pair}.json"
        return json.loads(path.read_text(encoding="utf-8"))["content"]

    for doc in ("README.md", "docs/HOW_TO_READ_A_DIFF.md"):
        text = (ROOT / doc).read_text(encoding="utf-8")
        assert "unit 810 (Agent Staal)" in text and "EN 14.3.0 to 14.4.0" in text, doc
    added = content("14.3.0__14.4.0")
    assert 810 in {u["unit_id"] for u in added["units_added"]}
    assert 810 not in {u["unit_id"] for u in added["stand_ins"] + added["stand_ins_filled"]}
    for later in ("14.4.0__14.5.0", "14.5.0__14.6.0"):
        assert 810 not in {u["unit_id"] for u in content(later)["units_added"]}


def test_crosscheck_is_pending_while_the_report_predates_the_inputs(tmp_path):
    root = _crosscheck_root(tmp_path, [{"type": "unit", "unit_id": 9, "name": "SYNTHETIC",
                                         "wiki_url": "https://example.invalid/SYNTHETIC"}])
    entry = {"region": "en", "from_version": "1.0.0", "to_version": "1.1.0",
             "inputs_sha256": "0" * 64}
    (root / "changes" / "index.json").write_text(json.dumps({"pairs": [entry]}))
    [r] = crosscheck.run_all(root)
    assert r.status == "pending" and r.failed == 0 and "after the rebuild" in r.line()
    from bc_changes import build
    from bc_changes.key import FamilyTable
    from bc_changes.label import Registry
    entry["inputs_sha256"] = build.Context(FamilyTable([]), Registry([]), [],
                                           root=root).fingerprint("en")
    (root / "changes" / "index.json").write_text(json.dumps({"pairs": [entry]}))
    [r] = crosscheck.run_all(root)
    assert r.status in ("ok", "mismatch")  # compared again


def test_cli_help_has_examples_and_errors_are_messages(capsys):
    for command in ("fetch", "build", "diff", "lag", "vendor", "crosscheck", "issues", "site"):
        with pytest.raises(SystemExit) as exc:
            cli.main([command, "--help"])
        assert exc.value.code == 0
        out = capsys.readouterr().out
        assert out.count("bc-changes " + command) >= 2
    assert cli.main(["build", "--source", "/nonexistent/SYNTHETIC", "--root", str(ROOT)]) == 1
    err = capsys.readouterr().err
    assert err.startswith("error: ") and "bc-changes fetch" in err and "Traceback" not in err


def test_cli_diff_on_local_folders(tmp_path, capsys):
    old, new = tmp_path / "SYNTHETIC_old", tmp_path / "SYNTHETIC_new"
    old.mkdir()
    new.mkdir()
    (old / "unitbuy.csv").write_text("1,2\n3,4\n")
    (new / "unitbuy.csv").write_text("1,2\n3,5\n6,7\n")
    assert cli.main(["diff", str(old), str(new), "--region", "en", "--root", str(ROOT)]) == 0
    out = capsys.readouterr().out
    assert "| `unitbuy.csv` | 1 | unit 1 | col_1 | `4` | `5` | unknown | |" in out


def test_cli_issues_dry_run(tmp_path):
    problems = tmp_path / "SYNTHETIC_problems.json"
    problems.write_text(json.dumps({"issues": [{"key": "held/en/1.0.0__1.1.0",
                                                "title": "SYNTHETIC", "body": "SYNTHETIC"}]}))
    proc = subprocess.run([sys.executable, "-m", "bc_changes", "issues", "--problems",
                           str(problems), "--dry-run", "--root", str(ROOT)],
                          capture_output=True, text=True, cwd=ROOT, check=False)
    assert proc.returncode == 0, proc.stderr
    assert "1 problem(s), 0 failed" in proc.stdout


def test_cli_diff_rejects_a_version_that_is_not_a_version(tmp_path, capsys):
    # Found by the Stage 3 audit: "--old-version abc" was printed as a version.
    old, new = tmp_path / "SYNTHETIC_old", tmp_path / "SYNTHETIC_new"
    old.mkdir()
    new.mkdir()
    (old / "unitbuy.csv").write_text("1,2\n")
    (new / "unitbuy.csv").write_text("1,3\n")
    code = cli.main(["diff", str(old), str(new), "--region", "en", "--old-version", "abc",
                     "--root", str(ROOT)])
    err = capsys.readouterr().err
    assert code == 1 and err.startswith("error: --old-version 'abc'") and "Traceback" not in err
    assert cli.main(["diff", str(old), str(new), "--region", "en", "--old-version", "12.2.0",
                     "--new-version", "12.3.0", "--root", str(ROOT)]) == 0


def test_vendor_noop_keeps_date(tmp_path):
    """D61: re-vendoring unchanged content keeps vendored_on; a real change updates it."""
    path = tmp_path / "SYNTHETIC_slice.json"
    old = {"columns": [1], "provenance": {"vendored_on": "2020-01-01", "sha256": "a"}}
    path.write_text(json.dumps(old))
    same = {"columns": [1], "provenance": {"vendored_on": "2020-02-02", "sha256": "a"}}
    assert vendor.keep_date_if_unchanged(path, same)["provenance"]["vendored_on"] == "2020-01-01"
    new = {"columns": [2], "provenance": {"vendored_on": "2020-02-02", "sha256": "b"}}
    assert vendor.keep_date_if_unchanged(path, new)["provenance"]["vendored_on"] == "2020-02-02"
    assert vendor.keep_date_if_unchanged(tmp_path / "SYNTHETIC_missing.json", new) == new


def _vendor_inputs(tmp_path, prov_extra):
    """A SYNTHETIC bc-dataset input folder and a minimal checkout for `vendor`."""
    root = tmp_path / "root"
    (root / "labels").mkdir(parents=True)
    (root / "labels" / "file_families.json").write_text("{}", "utf-8")
    (root / "tools").symlink_to(ROOT / "tools")
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    (inputs / "columns.yml").write_text(
        "columns:\n- {table: names, name: name, status: single-source,"
        " verification: single-source}\n"
        "- {table: unit_form_stats, name: syn_hp, raw_file: DataLocal/unitNNN.csv, raw_index: 0,"
        " transform: raw, status: single-source}\n", "utf-8")
    z = tmp_path / "SYNTHETIC_bc-dataset-en-1.0.0.zip"
    with zipfile.ZipFile(z, "w") as zf:
        zf.writestr("csv/names.csv", "region,game_version,lang,entity_type,unit_id,form,"
                    "enemy_id,name\nen,1.0.0,en,enemy,,,0,SYNTHETIC E\n")
    prov = {"source_commit": "0" * 40, "files_sha256": {}, "published": False,
            "release_assets_dev_only": {"en-1.0.0": {"path": str(z)}}, **prov_extra}
    (inputs / "PROVENANCE.json").write_text(json.dumps(prov), "utf-8")
    return root, inputs


@pytest.mark.parametrize("extra, audited", [
    ({"source_status": "Status: STAGE 3 COMPLETE"}, True),
    ({"source_status": "Status: STAGE 2 COMPLETE"}, False),
    ({}, False),
    ({"source_status": "Status: STAGE 3 COMPLETE", "audited": False}, False),
])
def test_cli_vendor_reads_audited_from_source_status(tmp_path, extra, audited):
    """D62: with no explicit `audited` key, the names slice is marked audited only
    when the input's source_status says Stage 3 is complete."""
    root, inputs = _vendor_inputs(tmp_path, extra)
    assert cli.main(["vendor", "--inputs", str(inputs), "--root", str(root),
                     "--date", "2020-01-01"]) == 0
    data = json.loads((root / "labels" / "names" / "en.json").read_text(encoding="utf-8"))
    assert data["provenance"]["audited"] is audited


@pytest.mark.parametrize("layout", ["flat", "per_tag"])
def test_cli_vendor_finds_zips_named_by_file_name_in_releases(tmp_path, layout):
    """D79: PROVENANCE.json names each release zip by file name only; `--releases DIR`
    finds it in DIR or in DIR/<tag>/ (bc-dataset's dist layout), and the sha256 is checked."""
    root, inputs = _vendor_inputs(tmp_path, {})
    prov = json.loads((inputs / "PROVENANCE.json").read_text(encoding="utf-8"))
    built = Path(prov["release_assets_dev_only"]["en-1.0.0"]["path"])
    releases = tmp_path / "dist"
    folder = releases / "en-1.0.0" if layout == "per_tag" else releases
    folder.mkdir(parents=True)
    built.rename(folder / built.name)
    digest = hashlib.sha256((folder / built.name).read_bytes()).hexdigest()
    prov["release_assets_dev_only"]["en-1.0.0"] = {"path": built.name, "sha256": digest}
    (inputs / "PROVENANCE.json").write_text(json.dumps(prov), "utf-8")
    assert cli.main(["vendor", "--inputs", str(inputs), "--root", str(root),
                     "--releases", str(releases), "--date", "2020-01-01"]) == 0
    data = json.loads((root / "labels" / "names" / "en.json").read_text(encoding="utf-8"))
    assert data["provenance"]["asset_name"] == built.name


def test_cli_vendor_without_releases_says_where_it_looked(tmp_path, capsys):
    root, inputs = _vendor_inputs(tmp_path, {})
    prov = json.loads((inputs / "PROVENANCE.json").read_text(encoding="utf-8"))
    prov["release_assets_dev_only"]["en-1.0.0"]["path"] = "SYNTHETIC_missing.zip"
    (inputs / "PROVENANCE.json").write_text(json.dumps(prov), "utf-8")
    assert cli.main(["vendor", "--inputs", str(inputs), "--root", str(root)]) == cli.EXIT_ERROR
    err = capsys.readouterr().err
    assert "SYNTHETIC_missing.zip not found" in err and "--releases" in err
    assert not (root / "labels" / "names" / "en.json").exists()
