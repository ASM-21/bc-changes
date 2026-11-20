# Delta audit: post-audit changes

Independent delta audit of the changes made after the Stage 3 audit, by a fresh session that did not build or audit this repo, run 2026-11-05 and 2026-11-06 (UTC) in a cloud sandbox. Scope: `faf3e80..41e1353` (16 commits: D59 to D65, their rebuilt outputs and the input snapshots). Every claim about these changes was treated as unverified. docs/DECISIONS.md and docs/PROGRESS.md were read only after the checks below. Fixes are listed with their commits; the repo after this audit is at the commit that adds this section.

## Summary

**Verdict: ship.** The changes do what they say, nothing they touched broke, and every finding is minor. Five of the seven findings are fixed; what is left is two small open items, below.

| Severity | Found | Fixed | Open |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Major | 0 | 0 | 0 |
| Minor | 7 | 5 | 2 (partly fixed) |

What the changes did to the outputs: no diff record changed. Over all `changes/` and `parity/` JSONL files, the non-header records at `41e1353` are exactly those at `faf3e80`. In the report JSON, only labels and provenance changed: 1,115 keyed file entries went from `key_status` cross-checked to single-source, every file entry gained `key_independence_unproven: false`, the names and registry commit moved from `17e5326` to `b584f08`, the vendored column count went from 79 to 97, names verification went from cross-checked to single-source, and `inputs_sha256` changed. D60 withheld values and D63 restored them, so the two cancel out.

Top risks:

1. **Every row key and ID rests on Battle Cats Ultimate alone** (now labeled so: 20 single-source, 0 cross-checked). This is honest, not a defect. One golden case per key (HUMAN_VERIFICATION step 7) is the way to raise it.
2. **ID statuses are copied by hand.** `bc-changes vendor` copies bc-dataset's column registry and names but not its ID labels; D62 and D64 updated `labels/file_families.json` and ACCURACY.md by hand. MAINTAINING.md now says so (minor 6); no test ties the two together.
3. **The ship-check size exemption is by folder name** (`inputs` anywhere), wider than the one place it is meant for (minor 4, open).

Needs a human: nothing new blocks shipping. The existing human tasks in HUMAN_VERIFICATION.md and LAUNCH_CHECKLIST.md stand. Optional: battlecatsinfo's reply on issue 50 also says they "ensured the reliability of our data through in-game verification" and that "not all of our data are 100% verified". D64 takes the conservative reading (one source). Asking which values they checked in game could later support a status above single-source; it is not needed to ship.

## Fixes made

| Commit | Severity | Fix | Test |
|---|---|---|---|
| `34b5bf2` | minor 5 | No test covered `vendor` setting `audited` from the input's `source_status` (D62). Added. | `tests/test_m3.py::test_cli_vendor_reads_audited_from_source_status` (4 cases) |
| `477c6b0` | minor 4 | No test covered the `inputs` size exemption (D65). Added: a large file under `docs/inputs/<sibling>/` passes, the same file under `changes/` fails. | `tests/tools/test_ship_check.py::test_large_sibling_input_copy_is_allowed` |
| `3b1d06b` | minor 3 | ACCURACY.md and the `key_independence_unproven` schema description (so DATA_DICTIONARY.md) named who decided; they now point to DECISIONS D59. | covered by `make verify` (dictionary check) |
| `997588f` | minors 1, 6, 7 | LAUNCH_CHECKLIST.md and OPEN_QUESTIONS Q16 named the old snapshot `04eb5bc`; MAINTAINING.md did not say the ID labels must be updated by hand; CHANGELOG.md listed none of the post-audit changes. | docs only |
| this commit | minor 2 | PROGRESS.md listed as open, needing Andrew, the two questions D59, D62, D63 and D64 already settled. | docs only |

Each new test was run against the code with the change it covers taken out, and failed (the `audited` inference replaced by `False`; `inputs` removed from tools/ship_check.toml). Both pass with the code as committed.

## Findings: blocker

None.

## Findings: major

None.

## Findings: minor

1. **Docs named the old bc-dataset snapshot (fixed, `997588f`).** docs/LAUNCH_CHECKLIST.md "Before announcing" said snapshot `04eb5bc` is vendored, and docs/OPEN_QUESTIONS.md Q16 said the same, after `b584f08` was vendored. Reproduce: `git grep -n 04eb5bc 41e1353 -- docs/LAUNCH_CHECKLIST.md docs/OPEN_QUESTIONS.md`. Dated records in DECISIONS, RECON, STAGE1_REPORT, PROGRESS and the older AUDIT text keep their commit ids on purpose and were not changed. JSON Schema examples still show `17e5326`; they are examples, not claims.
2. **PROGRESS.md listed settled questions as open (fixed, this commit).** "Open, needs Andrew" still listed whether the cross-checked statuses stand and whether new keyed rows carry values; D59, D62 and D64 settled the first, D63 the second.
3. **Player-facing text named who decided (partly fixed, `3b1d06b`).** docs/ACCURACY.md "What the statuses mean" and the `families[].key_independence_unproven` description in docs/DATA_DICTIONARY.md said "Andrew's decision of 2026-10-31". Both now cite DECISIONS D59. Open: the `note` fields of four families in `labels/file_families.json` say the same. That file is reviewed configuration, not shown in reports or on the site, and it is part of the build fingerprint, so editing it would rewrite `inputs_sha256` in all 112 pairs for no change a player sees. Change it with the next real edit of that file.
4. **The D65 exemption had no test and is wider than needed (test added `477c6b0`; width open).** `allowed_data_dirs` matches any folder named `inputs` at any depth, so a future `site/inputs/` or `changes/<region>/inputs/` would also skip the size check. Today the only tracked file over 256 KB in such a folder is `docs/inputs/bc-dataset/columns.yml` (321,587 bytes). Left open because the template's rule is by folder name for all three existing entries; a path rule would change the template's interface. Suggested: match `docs/inputs/` only, as bc-dataset did by exact path (its D-52).
5. **`audited` from `source_status` had no test (fixed, `34b5bf2`).** `cmd_vendor` reads `audited` from PROVENANCE.json or, if missing, from "STAGE 3 COMPLETE" in `source_status`. The committed slices say `audited: true`, which is correct for `b584f08` (its PROVENANCE `source_status` is "Status: STAGE 3 COMPLETE").
6. **MAINTAINING.md did not say ID labels are copied by hand (fixed, `997588f`).** The re-vendor steps implied `vendor` refreshes everything from bc-dataset. It does not refresh the `entity` statuses in `labels/file_families.json` or the ID rows in ACCURACY.md.
7. **CHANGELOG.md had no post-audit entries (fixed, `997588f`).** New output fields (`key_independence_unproven`, `independence_unproven`), report format 7, the status changes and the re-vendor were missing from "Unreleased".

Carried over from the first audit, still open and still cosmetic: minor 5 (loose numbers in dated records), minor 7 (Node module-type warning) and minor 8 (four unused claim producers warn on every `make verify`).

## Step 1: fresh clone, `make verify`, `make ship-check`

| Commit | Command | Result |
|---|---|---|
| `41e1353` | `make verify` | pass: ruff clean, 259 passed and 3 skipped, 5 node tests, 16 schemas over 2,394 data files, dictionary current, 31 claims and 12 caveats, 3 console examples, site offline, social preview |
| `41e1353` | `make ship-check` | pass |
| `faabc48` (scope before D64) | both | pass (first run of this audit, stopped by a usage limit and restarted from a fresh clone of `41e1353`) |
| final | both | pass (see PROGRESS.md) |

Clones were made with `git clone` of the local repo into the audit's scratch folder.

## Step 2: each post-audit change

| Change | Does what it says | Test | Other effects |
|---|---|---|---|
| D59 row keys single-source (`f161a39`) | yes: all 4 keyed families `single-source`, flag false; 1,115 report entries relabeled | schema requires the flag; outputs validated | none on values |
| D60 then D63, whole keyed files (`f161a39`, `3664c94`) | yes: all 503 keyed files added whole list every row (1,377 rows; row indexes 0 to n-1, count = `new_rows` = `rows_added`), `values_withheld` null; all 6,313 whole list files added or removed keep counts only. No keyed file was removed whole in history. | `test_whole_keyed_file_added_lists_its_values` (added and removed), `test_whole_list_file_added_keeps_counts_not_values` | summary rows renamed "including whole new files" in every report |
| D61 no-op vendor (`f161a39`) | yes: `bc-changes vendor --inputs docs/inputs/bc-dataset` in a fresh clone of `41e1353` changed no file | `test_vendor_noop_keeps_date` | none |
| D62 ID rows, stage names skipped (`3078ccb`) | yes, then superseded by D64 | `test_names_slice_from_a_zip` (stage row), new `audited` test | names unchanged |
| D64 battlecatsinfo not a second source (`7edcf04`, outputs `87fc892`) | yes: ID_SCHEME.md at `b584f08` labels `unit_id`, `form`, `enemy_id` single-source; all 3 `unitbuy.csv` and 20 `unitlevel.csv` registry entries have verification single-source and `independence_unproven` false; `labels/file_families.json` and ACCURACY.md match; counts 0, 0, 0, 20, 3 | `claims` check of the counts; `test_committed_slices_match_their_provenance` | `labels/columns.json` 79 to 97 entries (new Stage_option, Map_option and Charagroup entries), 0 confirmed, so no label applied |
| D65 ship-check `inputs` (`19bbeef`) | yes | new test (minor 4) | wider than needed (minor 4) |

Inputs: all 141 files in docs/inputs/bc-dataset/ match the sha256 in its PROVENANCE.json, and `columns.yml` and `ID_SCHEME.md` match `git show b584f08:...` in the bc-dataset repo, which is still at `b584f08`. The four names slices equal the `names` tables in the dev-only release zips for `b584f08` (zip sha256 as recorded; units and enemies identical in EN, JP, KR, TW).

Full rebuild: `bc-changes build --source <BCData blobless clone at ce139aa> --rebuild` in a fresh clone of `41e1353` took 3 min 26 s, exited 3 (the 4 held 14.4.0 pairs, as documented) and changed 0 files. The same rebuild at `faabc48` also changed 0 files.

D64's basis: the issue page https://github.com/battlecatsinfo/battlecatsinfo.github.io/issues/50 was read on 2026-11-06. The battlecatsinfo account, signed by its developer, wrote on 2026-11-05 that "most of the formulas were indeed referenced from the Battle Cats Ulimate project" (sic). That supports treating the two as one source.

## Step 3: records re-derived from raw BCData

Method: `rederive.py` (below) lists every non-header record of keyed files in `changes/*/*/*.jsonl` and splits them into records of keyed files added or removed whole (1,377) and all other keyed records (7,524), whose `key_status` was relabeled. With `random.Random(20261105)` it draws 8 from the first group, 4 from the second, then 2 parity records that carry a name (from 1,035). It reads both files with `git show <stamped commit>:<folder>/DataLocal/<file>` from a fresh blobless clone of https://github.com/fieryhenry/BCData.git at `ce139aa`, parses them with its own code, and checks the values, the ID rule (unit file number minus 1 and row as form; unitbuy row as unit_id; t_unit row minus 2), the name against the raw `resLocal` name file of the region's newest version, and that the file entry is `single-source` with the flag false and nothing withheld.

| # | Record | Raw upstream | Output | Result |
|---|---|---|---|---|
| 1 | EN 13.5.0 to 13.6.0, `unit768.csv` (new file) row 0 | 113 values; name "Squid" | same; unit 767 form 0 | match |
| 2 | EN 14.1.1 to 14.2.0, `unit785.csv` (new) row 1 | 117 values; name field empty | same; unit 784 form 1, no name | match |
| 3 | TW 13.5.0 to 13.6.0, `unit767.csv` (new) row 0 | 113 values; 沙丁魚 | same; unit 766 form 0 | match |
| 4 | EN 13.2.0 to 13.3.0, `unit745.csv` (new) row 1 | 113 values; Mercenary Leader Felix Cat | same; unit 744 form 1 | match |
| 5 | KR 12.6.1 to 12.7.0, `unit722.csv` (new) row 0 | 109 values; 화원고교 번장 리키 | same; unit 721 form 0 | match |
| 6 | TW 13.6.0 to 13.7.0, `unit774.csv` (new) row 2 | 113 values; name repeats form 1's | same; unit 773 form 2, no name (repeated-name rule) | match |
| 7 | TW 14.2.0 to 14.3.0, `unit788.csv` (new) row 1 | 117 values; 寂滅天女黑露娜夏 | same; unit 787 form 1 | match |
| 8 | EN 14.2.0 to 14.3.0, `unit798.csv` (new) row 0 | 117 values; Kaioh Cat | same; unit 797 form 0 | match |
| 9 | JP 12.4.0 to 12.5.1, `unitbuy.csv` row 337 col 52 | 0 to 80 | 0 to 80; unit 337 プリンセスケリ姫号 | match |
| 10 | TW 13.7.0 to 14.0.0, `unitbuy.csv` row 668 col 28 | 0 to 36 | 0 to 36; unit 668 天狗貓 | match |
| 11 | JP 11.10.0 to 12.0.1, `unitbuy.csv` row 366 col 50 | 50 to 60 | 50 to 60; unit 366 ランサー | match |
| 12 | EN 13.1.1 to 13.2.0, `unitbuy.csv` row 696 col 19 | 30 to 35 | 30 to 35; unit 696 Class Rep Cat | match |
| 13 | Parity JP 15.0.0 vs EN 14.7.0, `unitbuy.csv` row 517 | JP name ケン | unit 517 ケン | match |
| 14 | Parity, `unit138.csv` row 1 | JP name 地蔵要塞カムイ | unit 137 form 1 地蔵要塞カムイ | match |

14 of 14 match. Records 1 to 8 are rows of whole keyed files, which D63 lists again.

Relabeled accuracy rows: the 5 ID rows and 4 row-key rows of ACCURACY.md were compared with ID_SCHEME.md and `columns.yml` at `b584f08` and with `labels/file_families.json` (above). All agree; the README and ACCURACY counts (verified-in-game 0, cross-checked 0, cross-checked* 0, single-source 20, unverified 3) come from the table through `make claims`.

## Step 4: site at phone width

Chromium (Playwright, 360 by 740, light and dark, a fresh clone of `41e1353` served over a local port). `scrollWidth` equals the client width (360) on load, after choosing EN 14.6.0 to 14.7.0, and after opening the values of `unit824.csv` (a whole new keyed file, "3 rows added"). Tab reaches the link, region, pair, Markdown report, file, Show values, search region, query, Search and each report list's `<summary>` in order, each with a 3 px solid outline. No console errors. 15 requests, all to the page's own origin. With JavaScript off the page shows the report lists, the parity summary and the lag section, also without horizontal scroll.

## Step 5: docs

- Stale statements: minors 1, 2, 6 and 7. HOW_TO_READ_A_DIFF.md, ACCURACY.md "Known limits", the schema descriptions and the report summary rows already describe D63 correctly.
- `tools/claims.py --lint-numbers`: the README hits are the same non-output numbers as in the first audit ("30 seconds", exit codes, "2.0", a version in a link path). Every README output number is in a claim marker.
- LAUNCH_CHECKLIST.md against the repo today: `.nojekyll`, `.github/social-preview.png`, the three labels used by the issue forms and workflow, the description (153 characters) and the topics are all present as described; the snapshot line was stale (minor 1).
- Who decided: minor 3.

## Step 6: DECISIONS, PROGRESS and the status table

Read after steps 1 to 5. Every post-audit change has a decision with its basis: D59 (rule for the suite, with tbcml's README credit as evidence), D60 and D63 (D63 supersedes D60, with the reason), D61, D62 (bc-dataset `04eb5bc` labels), D64 (issue 50 and bc-dataset D-53), D65 (file size, CLAUDE.md section 8). The removal of the stale MAINTAINING section (old minor 6) has no D number; it is in the post-audit table and needs none. Every row of ACCURACY.md cites its evidence; `verified-in-game` has 0 rows and `tests/golden/` holds no case file. PROGRESS: minor 2.

## Appendix: delta re-derivation script

Run with `python -I rederive.py <bc-changes checkout> <BCData blobless clone> 20261105 8 4 2`. It reads only and imports nothing from the repo. The parser (`rows`, `mask`) is the one in the first audit's appendix. The rest:

```python
NAMES = {"en": ("14.7.0en", "en"), "jp": ("15.0.0jp", "ja"), "kr": ("14.7.0kr", "ko"), "tw": ("14.7.0tw", "tw")}
def raw_name(region, ent):  # first field of row `form` of Unit_Explanation<id+1>_<lang>.csv, or Enemyname.tsv line enemy_id
    ...
def expect_entity(file, row):
    m = re.fullmatch(r"unit(\d{3,})\.csv", file)
    if m: return {"type": "unit_form", "unit_id": int(m.group(1)) - 1, "form": row}
    if file in ("unitbuy.csv", "unitlevel.csv"): return {"type": "unit", "unit_id": row}
    if file == "t_unit.csv": return {"type": "enemy", "enemy_id": row - 2}
# population: keyed-file records split by whether the file entry's change is added/removed (whole file)
# rng = random.Random(seed); pick = rng.sample(whole, 8) + rng.sample(other, 4); then rng.sample(parity_with_name, 2)
# checks: values (row_added: absent before, values equal; cell: old, new, changed), ID rule, name,
#         key_status == "single-source" and key_independence_unproven is False, values_withheld is None
```

# Audit (Stage 3)

Independent audit of bc-changes by a fresh session that did not build the repo, run 2026-10-30 and 2026-10-31 (UTC) in a cloud sandbox. Audited commit: `1b187d9` (end of Stage 2). Fixes made during the audit are listed with their commits; the repo after the audit is at the commit that adds this file.

Every "done", "verified" or "passes" claim in the repo was treated as unverified. docs/DECISIONS.md and docs/PROGRESS.md were read only after steps 1 to 5.

## Summary

**Verdict: ship after the listed fixes.** All six fixes are already committed (table below). What is left needs a person: two decisions and the human tasks already in HUMAN_VERIFICATION.md. None of it blocks publishing the repo as an honestly labeled raw-diff tool.

| Severity | Found | Fixed | Open |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Major | 5 | 4 | 1 |
| Minor | 8 | 2 | 6 |

The core is sound. A full rebuild from upstream reproduced every committed output byte for byte. 20 randomly chosen output records (seed `20261030`) all matched the raw upstream files, re-read with an independent parser. 14 names matched the raw name files. Every one of 16,975 value records is unlabeled (`col_<index>`, direction `unknown`), as the spec requires.

Top risks:

1. **"cross-checked" row keys and IDs depend on independence that nobody has checked (major, open).** tbcml credits Battle Cats Ultimate for its CSV meanings. The third source, the nyanko crate, ships code for Battle Cats Ultimate's own pack format, and nobody has checked whether it learned row layouts from Battle Cats Ultimate. Under a strict reading of A3, 8 of the 8 remaining `cross-checked` rows would become `single-source`. The diff values do not depend on this; the unit and enemy IDs and names attached to them do.
2. **The parity count mixed two different things (fixed).** 1,265 of the 1,929 "same row, different value" cells were really a column that one region's file lacks. Only 664 cells were values that differ.
3. **The data is old.** The source stopped in November 2025 (EN 14.7.0, JP 15.0.0). The README says so at the top. The live source stays off until fieryhenry is asked. This is a product risk, not a defect.

Needs a human: the independence question in risk 1; whether new rows of row-keyed files may carry all their values (M-open below and minor 3); the human tasks in HUMAN_VERIFICATION.md (wiki cross-check, release dates, the four held 14.4.0 pairs); asking fieryhenry before launch.

## Fixes made

| Commit | Severity | Fix | Test |
|---|---|---|---|
| `85b07ff` | major | Site scrolled sideways at phone width; form controls are now limited to the page width | tests/test_site_layout.py |
| `0ba81af` | major | `build` on a git repo with no data versions exited 0 and rewrote `changes/index.json`; now exit 1, nothing written | tests/test_build.py (2 tests) |
| `90a17e2` | major | Parity: "column in one region only" counted apart from "different value"; outputs rebuilt; PARITY.md reworded | tests/test_parity_report.py |
| `2315d81` | major | ACCURACY: names row lowered from cross-checked to single-source; README counts follow; README and ACCURACY point here | tests/test_accuracy_status.py |
| `6e351ee` | minor | NOTICE and README said nothing raw was copied; they now name `fixtures/real/` | tests/test_notice.py |
| `af4be9b` | minor | `diff --old-version abc` was printed as a version; now an expected error | tests/test_m3.py |

Each test was run against the code before its fix and failed, then passed after the fix. Headline numbers that changed: the README accuracy counts, from `cross-checked 9, single-source 10` to `cross-checked 8, single-source 11`, and the PARITY.md cell count, from 1929 to 664 plus 1265.

## Findings: blocker

None.

## Findings: major

### MAJ-1. Parity counted a missing column as a different value (fixed, `90a17e2`)

Evidence: in `parity/jp_vs_en/*.jsonl` at `1b187d9`, 1,265 of the 1,929 `value_differs` records had one side null. They break down as `t_unit.csv` 752 (JP has one more column), `unit138.csv` 111 (EN 80 columns, JP 117), and `unit498.csv` to `unit501.csv` 384 plus 18 more (EN 84 columns, JP 53). docs/PARITY.md called all 1,929 "a different number in one region" and added "Regions do differ at the same version number", although the two sides are different versions (JP 15.0.0, EN 14.7.0).

Reproduce: count `value_differs` records with `ahead_value` or `behind_value` null in `git show 1b187d9:parity/jp_vs_en/t_unit.csv.jsonl` and the unit files. The raw column counts come from `git -C BCData show ce139aa:14.7.0en/DataLocal/unit499.csv | awk -F, '{print NF}'`, and the same for `15.0.0jp`.

Fix: the summary now has `cells_different` (664) and `cells_one_side_only` (1,265), in the schema, the JSON, the Markdown and PARITY.md. REPORT_FORMAT 4 to 5. A rebuild from `ce139aa` changed only the parity files and `inputs_sha256` in the index.

### MAJ-2. `build` on the wrong source did not fail closed (fixed, `0ba81af`)

Evidence: `bc-changes build --source <the bc-changes repo itself>` printed "0 pair(s) built", exited 0, and rewrote `changes/index.json` so that `source.head_commit` named that repo's commit. A wrong `--source` in the workflow would commit that. This breaks A7, which says a run that is not valid writes nothing.

Reproduce at `1b187d9`: `uv run bc-changes build --source .`, then `git diff changes/index.json`.

Fix: `pipeline.run` raises `SourceError` before writing when no requested region has a data version; the CLI prints what to check and exits 1.

### MAJ-3. Site scrolled sideways at phone width (fixed, `85b07ff`)

Evidence: Chromium (Playwright, 360 by 740, light and dark). `document.documentElement.scrollWidth` was 494 to 495 against a client width of 360. The element was `<select id="file">`, whose option labels ("unitbuy.csv (27 values, ...)") set its width. CLAUDE.md section 5 requires no horizontal scroll.

After the fix: scrollWidth 360 in light and dark mode, after opening a file's values, and after switching region. In the same run: Tab reaches every control in order (link, region, versions, file, Show values, search region, query, Search, then the `<summary>` of each report list), each with a 3 px outline. There were no console errors, and all 16 requests went to the page's own origin. With JavaScript off, the page still shows the report list, parity and lag. Search by name ("Sidmi") and by ID ("744") returned unit 824 and unit 744 plus enemy 744.

### MAJ-4. Names were labeled cross-checked (fixed, `2315d81`)

Evidence: docs/ACCURACY.md rated "Unit and enemy names" `cross-checked`, citing bc-dataset's suite label. Every vendored slice in `labels/names/*.json` has `registry_status: single-source`. bc-dataset's cross-check was JP names against battlecatsinfo, which has no EN or KR names (its EN names come from Fandom: docs/inputs/bc-dataset/RECON.md line 186) and reads the same game files. A3 does not allow cross-checked here.

I also compared 14 names in the sampled records and the README example against the raw `resLocal` files at `ce139aa` (for example EN unit 824 "Sorceress Sidmi", JP unit 619 form 2 "大賢女リリンπ", TW unit 559 "地獄警官艾瑪"). All 14 match. That checks the extraction, not a second source, so it does not raise the status.

### MAJ-5. Cross-checked row keys and IDs rest on sources that may share an origin (open, needs a human)

Evidence: 8 rows of docs/ACCURACY.md are `cross-checked`: `t_unit.csv`, `unitbuy.csv`, `unitlevel.csv` and `unitNNN.csv` keyed by position, plus `unit_id`, `form`, `enemy_id`, and unitbuy and unitlevel rows as `unit_id`. Each rests on two or three of: Battle Cats Ultimate, tbcml and nyanko.

- tbcml's README credits Battle Cats Ultimate "for what some of the numbers mean in various csvs" (RECON 3.6). These two share an origin.
- nyanko (Battle-Cats-Complete at `9597acb`) has a `data/README.md` line 13, "BCU Cryptology", for Battle Cats Ultimate's pack format. So its authors work with Battle Cats Ultimate's formats. D38 already says nyanko's independence "was not checked".
- `unitlevel.csv` rests on Battle Cats Ultimate and nyanko only.

Under a strict reading, all 8 rows are single-source. Things that support the keys and do not depend on these programs: the first column cannot be an ID (in EN 14.7.0, `unitlevel.csv` has 1 distinct first value in 830 rows, `unitbuy.csv` 17, `t_unit.csv` 257 of 752). Row counts only grow across history (RECON 3.6). `Enemyname.tsv` line 748 is the placeholder name ダミー, and `t_unit.csv` row 749 (enemy 747) is a placeholder copy of the template row. That is consistent alignment, but it comes from the same upstream.

Not fixed: whether to lower 8 statuses is a judgment for Andrew, not a clear defect. Options: ask the Battle-Cats-Complete authors where their layouts came from, or record one golden case per key (HUMAN_VERIFICATION step 7), which would make the keys `verified-in-game`.

## Findings: minor

1. **NOTICE and README said nothing raw was copied (fixed, `6e351ee`).** `fixtures/real/` has excerpts with unchanged bytes: 5 lines of `t_unit.csv` at two versions and 25 lines of `unitbuy.csv` at two versions. They have PROVENANCE.json. This is allowed as a small sample (CLAUDE.md section 3), but the two files said otherwise.
2. **`diff --old-version` accepted any text (fixed, `af4be9b`).**
3. **Spec acceptance criterion 6 is only partly met (open, needs a human).** Besides item 1, a keyed file added whole (a new `unitNNN.csv`) lists every row with all its values. So do new rows of `t_unit.csv`, `unitbuy.csv` and `unitlevel.csv`: there are 2,902 `row_added` records over the history. Comments are stripped and text is masked, but for a new unit this is the whole stats file in numbers. D49 withholds values only for whole list files. Numbers are facts and allowed, and the files are small. Andrew should decide whether that is "a diff" or "a copy". Rule to apply if it is a copy: withhold values for whole keyed files the way D49 does for list files.
4. **A no-op `bc-changes vendor` rebuilds everything (open).** It rewrites `vendored_on` in `labels/columns.json` and `labels/names/*.json` even when nothing else changed. Those bytes are in the build fingerprint (`build.Context.fingerprint`), so the next build rebuilds all 112 pairs (about 4 minutes) and changes `inputs_sha256` in the index. Reproduce: `uv run bc-changes vendor --inputs docs/inputs/bc-dataset && git diff --stat`. Left open because a fix changes the vendoring contract. Suggested fix: keep the old date when the content is unchanged.
5. **Loose numbers in docs (open, accepted).** `tools/claims.py --lint-numbers` finds no output number outside a marker in the README. Its README hits are "30 seconds", the exit codes 0 to 3, "Apache License 2.0" and a version in a link path. The 5-record self-check table in docs/ACCURACY.md and the records in RECON and DECISIONS hold game values outside markers. They are dated records of what was read, not live claims.
6. **Stale template text (open).** docs/MAINTAINING.md still has "Removing the template demo", an M1 task already done. Harmless.
7. **Node warning in `make test` (open).** "MODULE_TYPELESS_PACKAGE_JSON" because package.json (template file) has no `"type": "module"`. Cosmetic.
8. **Unused claim producers (open).** `failed-pairs`, `family-count`, `pairs-total` and `upstream-head` warn on every `make verify`. Cosmetic.

Observations that are not findings:

- In the README example, 6 of the 7 new EN 14.7.0 units show "(no name)". The raw EN 14.7.0 data has no name for them either: `Unit_Explanation824_en.csv` is missing and `Unit_Explanation826_en.csv` holds "826-1". The output is correct. JP names exist for most of them.
- Unsuffixed early folders (`11.7.1` to `12.1.0`) are mapped to EN from commit messages (single-source). New supporting evidence: their `resLocal` holds only `_en` files (754 in `11.7.1`, 781 in `12.1.0`). Same upstream, so the status stays single-source.

## Step 1: fresh clone, `make verify`, `make ship-check`

| Commit | Command | Result |
|---|---|---|
| `1b187d9` | `make verify` | pass: ruff clean, 249 passed and 3 skipped (golden: no case files; two template-only ship-check tests), 5 node tests, 16 schemas over 2,394 data files, dictionary current, 30 claims and 12 caveats, 3 console examples, site offline, social preview |
| `1b187d9` | `make ship-check` | pass |
| `1b187d9` | `make verify` with the proxy set to a dead port and `UV_OFFLINE=1` | pass |
| `6e351ee` | `make verify`, `make ship-check` | pass (255 passed, 3 skipped) |
| final | `make verify`, `make ship-check` | pass (see PROGRESS.md) |

No failures. Clones were made with `git clone` of the local repo into the audit scratch folder.

## Step 2: spec acceptance criteria

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | `make verify` passes from a fresh clone using fixtures only | met | step 1, including the offline run |
| 2 | Layer 2 labels only from `confirmed` entries | met | `labels/columns.json`: 79 entries, all `single-source`. Over all `changes/*/*/*.jsonl`, `parity/*/*.jsonl` and appended-column summaries, 16,975 records checked: every column is `col_<index>`, every direction `unknown` or absent |
| 3 | Deterministic reports, fixed templates only | met | `bc-changes build --source <BCData ce139aa> --rebuild` in a fresh clone: 112 pairs, 0 output files changed (4 min 33 s). Every sentence in `report.py` is a fixed string with values filled in |
| 4 | Parity carries both versions and the staleness note | met | `parity/jp_vs_en.md` table and note; `tests/test_parity_report.py` |
| 5 | Ledger entries cited and validated; lag shows n | met (empty ledger) | `data/release_dates.yml` has 0 entries; `lag/lag.json` n = 0, forecast hidden; `lag.check_entries` and the schema enforce https citations and real dates; tests in `tests/test_lag.py` |
| 6 | No raw upstream data in the repo or its history | partly met | minor 1 and minor 3. Largest blob in history: 220 KB (a report). No whole upstream file, no `resLocal` file, no asset |
| 7 | Every README number from `make claims` | met | `tools/claims.py --lint-numbers`: README hits are not output numbers (minor 5) |

v1 scope (spec section 4): items 1 to 5 present and working. Item 6, the update workflow, could not be run (it runs in GitHub Actions). I read it: minimal permissions, actions pinned to SHAs that `git ls-remote` confirms are the tagged commits (checkout v7.0.1, setup-python v7.0.0, setup-uv v10.3.0), concurrency, timeout, dispatch trigger, `make verify` before commit, commit only on change. Spec section 8 edge cases each have a test (`tests/test_diff.py`, `tests/test_build.py`, `tests/test_normalize.py`).

## Step 3: 20 random records re-derived from raw sources

Method: the script in the appendix lists every non-header record in `changes/*/*/*.jsonl` (10,496 records) and draws 20 with `random.Random(20261030).sample`. For each one it reads both files with `git show <stamped commit>:<folder>/DataLocal/<file>` from a blobless clone of `https://github.com/fieryhenry/BCData.git` at `ce139aa`. It parses them with its own code: BOM, padding, line endings, `//` cut, comma split, trim, trailing empties. It does not use the repo's normalizer. It then compares the value, the added row or the run of rows.

| # | Record | Raw upstream | Output | Result |
|---|---|---|---|---|
| 1 | TW 12.6.1 to 12.7.0, `unitbuy.csv` row 559 col 23 | 0 to 15560 | 0 to 15560 | match |
| 2 | JP 11.7.2 to 11.8.0, `unit620.csv` row 2 col 86 | 0 to 100 | 0 to 100 | match |
| 3 | TW 13.1.0 to 13.2.0, `MapStageDataA_048.csv` run old 2+20, new 2+20 | same rows | same rows | match |
| 4 | JP 13.3.0 to 13.4.0, `unitbuy.csv` row 740 col 57 | 130300 to -1 | 130300 to -1 | match |
| 5 | JP 14.7.2 to 15.0.0, `unit811.csv` row 2 col 7 | 75 to 1600 | 75 to 1600 | match |
| 6 | EN 11.8.0 to 11.9.0, `unitbuy.csv` row 228 col 32 | 0 to 36 | 0 to 36 | match |
| 7 | KR 14.4.0 to 14.5.0, `unit814.csv` row 2 added | 117 values, row absent before | same | match |
| 8 | TW 13.6.0 to 13.7.0, `unit772.csv` row 2 added | 117 values | same | match |
| 9 | JP 12.0.1 to 12.1.2, `unitbuy.csv` row 456 col 29 | 0 to 3 | 0 to 3 | match |
| 10 | TW 14.5.0 to 14.6.0, `unitbuy.csv` row 213 col 19 | 0 to 35 | 0 to 35 | match |
| 11 | JP 12.1.2 to 12.2.0, `unitlevel.csv` row 698 added | 20 values | same | match |
| 12 | EN 13.3.0 to 13.4.0, `unit757.csv` row 2 added | 113 values | same | match |
| 13 | JP 13.4.0 to 13.5.0, `unitbuy.csv` row 616 col 51 | 35 to 40 | 35 to 40 | match |
| 14 | JP 12.4.0 to 12.5.1, `unitbuy.csv` row 67 col 27 | 0 to 200000 | 0 to 200000 | match |
| 15 | JP 14.7.2 to 15.0.0, `unit811.csv` row 2 col 49 | 0 to 1 | 0 to 1 | match |
| 16 | EN 13.6.3 to 13.7.0, `unit774.csv` row 0 added | 113 values | same | match |
| 17 | EN 13.6.3 to 13.7.0, `unitbuy.csv` row 728 col 14 | 1951 to 1952 | 1951 to 1952 | match |
| 18 | EN 14.0.0 to 14.1.0, `unitbuy.csv` row 289 col 34 | 0 to 161 | 0 to 161 | match |
| 19 | EN 12.4.1 to 12.5.0, `unitbuy.csv` row 174 col 53 | 0 to 60 | 0 to 60 | match |
| 20 | EN 11.7.1 to 11.8.0, `MapStageDataS_293.csv` run old 0+5, new 0+3 | same rows | same rows | match |

20 of 20 match. The names on records 1, 2, 6, 9, 10, 11, 13, 14 and 16 to 19 match the raw `Unit_Explanation<id+1>_<lang>.csv` first field (MAJ-4).

The parity headline was also re-derived from the raw files. JP 15.0.0 has 837 rows in `unitbuy.csv` and `unitlevel.csv` and 837 `unitNNN.csv` files; EN 14.7.0 has 830 of each. That gives 7 units, and the JP-only files are `unit831.csv` to `unit837.csv`. `t_unit.csv` has 762 rows in JP and 752 in EN, giving 10 enemies, and lines 751 to 760 of JP `Enemyname.tsv` match the 10 names in the report. Placeholder enemies are 702 and 747 in both regions, so the placeholder rule removes nothing here. All match.

## Step 4: headline claims under varied choices

Sensitivity scripts used the repo's own diff functions with one choice changed at a time, against the same BCData clone.

| README claim | Choice varied | Result | Survives? |
|---|---|---|---|
| 108 published, 4 held | mass-change limit (default 50%) | 10% to 30%: 106 and 6; 40% to 90%: 108 and 4; 99%: 112 and 0 | yes, from 40% to 90% |
| same | removed-rows rule | no pair removes keyed rows; no pair has a format problem | yes |
| Example EN 14.6.0 to 14.7.0: 56 files changed, 27 values | `//` comment strip off | 58 files changed, 27 values | number moves |
| same | field trim off | 57 files changed | number moves |
| same | numeric equality off; newline unify off | no change | yes |
| same (also JP 14.7.2 to 15.0.0, EN 11.7.1 to 11.8.0) | comment strip off | JP: values 77 to 80, appended values 1058 to 1055; EN 11.7: values 55 to 61, runs 33 to 39 | numbers move; the documented normalization is a choice |
| same | key by row position swapped for "no row identity" (all keyed families diffed as lists) | values changed 27 to 0, rows added 40 to 0, runs 8 to 16 | no: every value change depends on the row key (MAJ-5) |
| same | key by first column instead | impossible: first column not unique (MAJ-5) | n/a |
| Parity: 7 units, 1 form, 10 enemies | placeholder rule off | 0 placeholder rows in the gap, so no change | yes |
| Parity: 1,929 "different" values | meaning of a null side | 664 real differences, 1,265 missing columns | no, fixed (MAJ-1) |
| Coverage EN 11.7.1 to 14.7.0 | unsuffixed folders not EN | EN would start at 12.2.0 and lose 6 pairs | yes on evidence: those folders hold only `_en` files |
| Accuracy counts 0, 9, 10, 3 | A3 independence applied to names | 0, 8, 11, 3 | no, fixed (MAJ-4) |
| same | A3 independence applied to nyanko | 0, 0, 19, 3 | no, open (MAJ-5) |
| 0 column meanings confirmed | n/a | 79 registry entries, all single-source | yes |

Places where one source decides a label or value: all 79 vendored column entries (none applied); the placeholder rule; the EN alias; the stage and map "no identity" rule; names (now single-source).

## Step 5: legal and content sweep

- Assets: the only image is `.github/social-preview.png` (text and flat shapes, Pillow's CC0 font). There are no sprites, icons, audio or game text. `resLocal` is never read by the pipeline; names come from bc-dataset.
- Raw data: see minor 1 and minor 3.
- Secrets: ship-check's patterns pass. A `git grep` for token and key prefixes finds only the ship-check pattern and its test, which builds its token at run time.
- Personal data: only the maintainer's public GitHub profile, ORCID and noreply address.
- Commit author: every commit (19 from Stages 1 and 2, the rest from this audit) uses `77601626+ASM-21@users.noreply.github.com`, checked with `git log --format=%ae | sort | uniq -c`.
- Non-affiliation text: verbatim in README, NOTICE, the site footer, docs/TAKEDOWN.md and every Markdown report.
- docs/TAKEDOWN.md: present, plain, names the issue tracker and the GitHub profile.
- NOTICE: lists BCData GitHub copy (none found), Forgejo (not read), Battle Cats Ultimate (none found), tbcml (GPL-3.0-or-later), nyanko (Apache-2.0, `data/LICENSE`), bc-dataset (Apache-2.0), the LICENSE text source and the font.
- Copied code: I compared the three most complex functions with the upstream code named in RECON, read at the pinned commits. Those functions are `diff._keyed` with `_compact_appended`, `normalize.table`, and `fetch.GitHistory.versions`. The upstream code was Battle Cats Ultimate `pack/PackData.java` L155-159, tbcml `src/tbcml/io/bc_csv.py` `CSV.parse`, and nyanko `data/src/cat/unit/unitbuy.rs` `parse_inner`. No sign of copying. The upstream readers split decoded strings line by line; tbcml also drops empty fields and empty lines and unpads PKCS7. bc-changes cuts comments on bytes before decoding, keeps interior blank lines so indexes match line numbers, drops only trailing empty fields, and strips padding with a regex. Names, structure and comments differ. The diff engine and history walker have no upstream counterpart.

## Step 6: DECISIONS, PROGRESS and the status table

Read after steps 1 to 5. PROGRESS claimed criteria 1 to 7 all met. Criterion 6 is partly met (step 2). DECISIONS agrees with what I found except where noted in MAJ-1 and MAJ-4.

- `verified-in-game`: 0 rows, and `tests/golden/` holds no case file, so there is no finding.
- `cross-checked`: names had no second independent source (MAJ-4, fixed). The other 8 rows have the open independence question (MAJ-5).

## Step 7: docs

- Commands: every command shown in README and docs was run. That is `make verify` (all targets inside it), `make ship-check`, and `bc-changes fetch` (twice; the second updates in place), `build` (with and without `--rebuild`), `diff`, `lag`, `crosscheck`, `vendor`, `site`, `issues --dry-run`, and `tools/claims.py --lint-numbers`. All worked. `vendor` has the side effect in minor 4.
- Claim markers: see criterion 7 and minor 5.
- Scope words: "accurate", "complete" and "verified" appear only as headings ("How accurate it is"), as scoped statements ("Not complete: it covers ...") or as status names.

## Step 8: CLI and site

- `bc-changes --help` and all 8 subcommands' `--help`: each has at least two examples, and the exit codes are listed.
- Error paths tried: missing `--source` (exit 2, usage); a source folder that does not exist (exit 1, says to run `fetch`); a source with no data versions (was exit 0, now exit 1, MAJ-2); `diff` with folders that do not exist (exit 1); a bad `--region` (exit 2); a bad version (was accepted, now exit 1); `crosscheck --root /tmp` and a run outside a checkout (exit 1, says what is missing); `issues` with a missing file (exit 1). No stack traces.
- Site: MAJ-3.

## Appendix: re-derivation script

Run with `python -I rederive.py <bc-changes checkout> <BCData blobless clone> 20261030 20`. It reads only, writes nothing, and imports nothing from the repo.

```python
import glob, json, random, subprocess, sys
from decimal import Decimal, InvalidOperation
repo, up, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
def blob(c, p):
    r = subprocess.run(["git", "-C", up, "show", f"{c}:{p}"], capture_output=True)
    return None if r.returncode else r.stdout
def rows(d):
    d = d[3:] if d.startswith(b"\xef\xbb\xbf") else d
    d = d.rstrip(bytes(range(0, 9)) + b"\x0b\x0c" + bytes(range(14, 32)))
    out = []
    for ln in d.replace(b"\r\n", b"\n").replace(b"\r", b"\n").split(b"\n"):
        k = ln.find(b"//"); ln = ln[:k] if k >= 0 else ln
        t = ln.decode(); f = [x.strip() for x in t.split(",")] if t.strip() else []
        while f and f[-1] == "": f.pop()
        out.append(f)
    while out and not out[-1]: out.pop()
    return out
def num(v):
    try: return Decimal(v)
    except (InvalidOperation, TypeError): return None
def mask(v):
    if v in (None, ""): return v
    return v if all(c in "+-0123456789." for c in v) and num(v) is not None else "[text]"
recs = []
for p in sorted(glob.glob(f"{repo}/changes/*/*/*.jsonl")):
    for i, line in enumerate(open(p, encoding="utf-8")):
        r = json.loads(line)
        if r["record"] != "header": recs.append((p[len(repo)+1:], i, r))
for rel, ln, r in random.Random(seed).sample(recs, n):
    region, pair = rel.split("/")[1:3]
    rep = json.load(open(f"{repo}/changes/{region}/{pair}.json", encoding="utf-8"))
    fr, to, f = rep["from"], rep["to"], r["file"]
    ob = blob(fr["commit"], f"{fr['folder']}/DataLocal/{f}")
    nb = blob(to["commit"], f"{to['folder']}/DataLocal/{f}")
    a, b = (rows(ob) if ob is not None else None), (rows(nb) if nb is not None else None)
    # cell: compare a[i][c], b[i][c] with r["old"], r["new"] after mask(), and require a real change
    # row_added: require row i absent from a and [mask(x) for x in b[i]] == r["values"]
    # hunk: require the old and new slices to equal r["old_rows"], r["new_rows"] and differ
```

The full version, with the three comparisons written out, printed the table in step 3.

## Post-audit changes

Made after the audit by the build session, on 2026-10-31.

| Item | Change | Commit |
|---|---|---|
| MAJ-5 (row keys) | Andrew's decision of 2026-10-31 (DECISIONS D59): two sources whose independence is not shown are `cross-checked*`; a source that took its meanings from another is not independent; nyanko does not count. The row-key rules for `t_unit.csv`, `unitbuy.csv`, `unitlevel.csv` and `unitNNN.csv` are now `single-source`. `key_independence_unproven` added to file families and report file entries. | `f161a39`, outputs `fbaaaec` |
| MAJ-5 (ID rows) | Re-vendored bc-dataset `04eb5bc` (after its audits). The ID rows take bc-dataset's own labels (DECISIONS D62): `unit_id` and `unitbuy.csv` row as `unit_id` are cross-checked*; `form`, `enemy_id` and `unitlevel.csv` row as `unit_id` are single-source (the old combined unitbuy and unitlevel row is split). Counts now: verified-in-game 0, cross-checked 0, cross-checked* 2, single-source 18, unverified 3. | `3078ccb`, outputs `d352b17` |
| Minor 3 | Conservative default, reversible (D60): a keyed file added or removed whole keeps counts and hashes only; rows added inside existing files keep their values. | `f161a39`, outputs `fbaaaec` |
| Minor 4 | A no-op `bc-changes vendor` keeps `vendored_on`, so nothing rebuilds (D61). | `f161a39` |
| Minor 6 | Stale "Removing the template demo" section removed from MAINTAINING.md. | `f161a39` |
| Minor 3, reversed | Andrew's decision of 2026-11-02 (DECISIONS D63, supersedes D60): a keyed file added or removed whole lists its rows with values again, as plain numbers; whole list files still keep counts only (D49). | `3664c94`, outputs `6ac4366` |
| MAJ-5, battlecatsinfo | battlecatsinfo took its formulas from Battle Cats Ultimate (https://github.com/battlecatsinfo/battlecatsinfo.github.io/issues/50), so the two are one source (DECISIONS D64). Re-vendored bc-dataset `b584f08`: `unit_id` and the unitbuy row become single-source. Counts now: verified-in-game 0, cross-checked 0, cross-checked* 0, single-source 20, unverified 3. | `7edcf04`, outputs `87fc892` |
| ship-check size rule | The new `docs/inputs/bc-dataset/columns.yml` (314 KB) failed the 256 KB data-file check. Folders named `inputs` (sibling-repo copies with provenance) are now exempt; this repo's own outputs keep the limit (DECISIONS D65). | `19bbeef` |
| Human checks (steps 1, 2, 3, 5, 6, 7) | Wiki checks of 2026-11-11 recorded: cross-check lists filled, release dates added, placeholder and name findings noted, first golden case (DECISIONS D66; docs/HUMAN_VERIFICATION.md, "Results recorded"). | `58dd81e` |
| Live source (D67) | BCData on fieryhenry's Forgejo, read by git, for versions newer than the GitHub copy, with his agreement and credit (DECISIONS D67; docs/LIVE_DATA.md). Report format 8: tree ids, repository and date kind; the history outputs were rebuilt with the same content. | `dddc92d`, outputs `75b7c04` |
| First live run (D68) | GitHub Actions run 43681134056 applied: 49 new pairs (EN, KR and TW to 15.6.1, JP to 15.7.2), parity JP 15.7.2 versus EN 15.6.1; run logs in `out/live-changes/`, record and checks in docs/LIVE_DATA.md "Runs" (bc-dataset cross-check: 18,588 values, 0 different). The parity detail file the run's patch missed (`unit138.csv.jsonl`) removed as the run did. HUMAN_VERIFICATION step 4 now gives the exact files; the four held pairs are unchanged. Found: two claim producers gave wrong text with live outputs (fixed in D69). | outputs `4058c7c`, docs `ec52b94`, `be18f19` |
| Claim producers (D69) | The README example block was empty: the excerpt ended at the header table's `|---|` row when a report had no "Format events" section. It is now read line by line and taken from the newest EN pair that changed at least one file (EN 15.5.0 to 15.6.0). The parity dates follow `date_kind`: "uploaded <date>" for the GitHub copy, "uploaded <date> or earlier" for Forgejo. `tests/test_claim_producers.py` (8 tests). | `969b317` |
| bc-dataset inputs `f48d1eb` (D70) | Snapshot of bc-dataset `f48d1eb` (live tables: EN, KR and TW 15.6.1, JP 15.7.2), copied by the orchestrator. Slices regenerated with `bc-changes vendor`: names for the live versions; 16 registry columns cross-checked* (Battle Cats Ultimate and the wiki sample, independence not shown), none confirmed, so no label is applied and no diff value changes. ACCURACY cross-checked* row, docs and claims updated; tests for the flag. Parser parity with bc-dataset D-60/D-66, D-61, D-63 checked: no engine defect; stand-in units and rows above the form count documented and proposed as OPEN_QUESTIONS Q18 and Q19. Reports not rebuilt here: that needs the live source (done by run 44633423220, D71). | inputs `b14029e`, `b3f23ac` |
| Live rebuild (D71) | GitHub Actions run 44633423220 rebuilt all 161 pairs (157 published, the same 4 held) and the parity report with the `f48d1eb` names; its patch matches its `changed_files.txt` exactly and is applied unchanged, with the run's logs in `out/live-changes/`. Only names, the registry note and fingerprints changed (511 JSON and JSONL files compared). bc-dataset cross-check: 18,588 values, 0 different; names of all 1,382 new units, forms and enemies equal bc-dataset's tables. | outputs `24efb41` |
