# Delta audit 3: e824e33..HEAD, before going public

Independent delta audit of the changes made after delta audit 2 (last audited head `e824e33`), by a fresh session that did not build this repo, run 2026-11-27 (UTC) in a cloud sandbox, with one pause for a usage limit. Scope: `e824e33..c090700`, 7 commits, which carry out Andrew's decisions of 2026-11-25: the four held 14.3 to 14.4 pairs accepted on the orchestrator's pre-check (D72), stand-in units as bc-dataset's D-61 (D73, Q18), forms from the picture book count bounded by the file's rows (D74, Q19), one scheduled run a day (D75), report format 10 and its full live rebuild in GitHub Actions run 45912475276 (D77, D78), and file names instead of build-machine paths in the vendored inputs (D79). Every "done", "matches" and "passes" in the repo was treated as unverified. The repo after this audit is at the commit that adds this section.

## Summary

**Verdict: push after the listed fixes.** The code fixes are committed. One step is left, and it needs the live source: run the live workflow once with `--rebuild` and apply its patch unchanged. It should change exactly 8 output files, the four history reports that miss True Forms (major 1), besides the run's own files in `out/live-changes/` (docs/LAUNCH_CHECKLIST.md, "Outputs"). Then tag `v1.0.0` and push.

| Severity | Found | Fixed | Open |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Major | 1 | 1 in code; the four reports wait for the rebuild | 0 |
| Minor | 3 | 2 | 1 |

Top risks:

1. **15 True Forms are missing from four published history reports (major 1, fixed in code, outputs wait for the rebuild).** When the picture book count rose while the unit file changed only from CRLF to LF, the pair build never read the count. Affected: EN 12.0.0 to 12.1.0 (Savior Mystica CC, unit 188; Nameless Eyewaltz CC, 506), EN 12.6.1 to 12.7.0 (Crystal Li'l Gau Gau, 67), KR 12.6.1 to 12.7.0 (units 26, 66 to 69) and TW 12.6.1 to 12.7.0 (26, 66 to 69, 160, 161), each form 2. A player or wiki editor reading those reports would not see these True Forms under "New forms of existing units". A scheduled run will not correct them, because their inputs did not change.
2. **Public readers met names they cannot look up (minor 2, fixed).** "The orchestrator" and `captures/...` files appear in four published reports, `data/` and the docs, with nothing saying what they are or that they are private.

What held up:

- Run apply: run 45912475276's `repo.patch` (sha256 `6e59f092...b9bd8b8f`, as recorded) passes `git apply --check` on `51a8017`, and the tree it gives equals `851a0fd` in every path except `out/live-changes/`. The 12 files there are byte-equal to the run folder (`repo.patch` itself is not committed). 1,881 file diffs, 10 of them deletions: the parity detail files of JP 497 to 500 and 740 to 745. `changed_files.txt` adds up: 1,781 M, 10 D, 8 new single files and 4 new folders (91 files: en 22, jp 19, kr 22, tw 28), with 9 of the M lines being run logs the patch leaves out. `851a0fd..c090700` touches no report output (README changes only in the wording around its claim markers). Nothing was hand-edited.
- A history-only build at `c090700` from BCData's GitHub copy at `ce139aa`, in a scratch clone, reproduces all 112 history pairs byte for byte (2,567 files).
- The accepted pairs' entries say truthfully what they rest on: the orchestrator's pre-check and Andrew's acceptance, with no claim that Andrew compared the files himself. Re-derived line by line from the eight raw files with this audit's own parser: in all four pairs 799 common lines, 788 changed, 0 changed cell counts, 788 with column 14 changed, 12 lines added and the same 11 unchanged lines (units 0, 729, 732, 734, 739, 755, 761, 764, 770, 775 and 782). The ordinary edits are on units 76, 623, 723 and 776 (EN), 76, 623 and 723 (JP), 76, 342, 375, 623, 635, 689, 723 and 726 (KR), and 76, 342, 375, 623, 635, 689 and 723 (TW). Each report's `unitbuy.csv` cell records equal the raw changed cells exactly (807, 806, 815 and 812).
- Stand-in and form rules against bc-dataset's own code (`f48d1eb`, the vendored commit) on 22 history versions from the GitHub copy: EN 14.2.0, 14.3.0, 14.4.0, 14.7.0; KR and TW 14.3.0, 14.4.0; JP 11.8.0, 11.9.0, 11.10.0, 13.2.0, 13.3.0, 13.4.0, 13.7.1, 14.0.0, 14.1.0, 14.1.1, 14.3.3, 14.4.0, 14.7.2, 15.0.0. On the 15 versions bc-dataset can build (JP 14.0.0 on, and all EN, KR, TW ones), its `build_region` with that version's own name files gives the same stand-in sets and the same form count for all 11,967 units. On the 7 older JP versions its full build stops on a `Map_option.csv` layout it does not know, so its unit loop was run with its own functions: the sets and all counts agree in 6 (16,981 units over the 22 versions). The seventh is JP 11.9.0 (observation below).
- Across all 112 history pairs, every change of a stand-in set is reported, as a stand-in added or as a filled stand-in, including the 18 pairs where the Cat's `unit001.csv` changed. A unit that turns real reads as added: JP 11.9.0 to 11.10.0 lists 677 to 679 under "New units" and "Stand-in units filled", and so do 758 (JP 14.0.0), 778 (JP 14.1.1) and 810 (JP 15.0.0).
- Live pairs: the form changes the live reports list add up, unit by unit, to bc-dataset's `form_count` at EN, KR and TW 15.6.1 and JP 15.7.2 minus the count at the history's newest version (EN 13, JP 14, KR 13, TW 13 net forms; 0 units differ). So major 1 does not reach the live pairs.
- Schedule: `update.yml` runs once a day (`41 17 * * *`) with one `fetch --live`; bc-dataset's `build.yml` runs at `41 5 * * *`; no other suite workflow reads the Forgejo.
- Folder stamp (delta audit 2 minor 7): all 224 history sides now name a commit and folder whose `DataLocal` tree is the stated `datalocal_tree`.
- D79: `bc-changes vendor --inputs docs/inputs/bc-dataset --releases <the dist folder>` changes nothing, and `tests/test_public_ready.py` fails when a build-machine path is put back into a tracked file.
- The parity fix `8fbf3ab`: its test fails when the fix is reverted.

Observations that are not findings:

- JP 11.9.0 units 677 to 679 (World Trigger collaboration). Their unit files copy the Cat's published values, and so do their name files: `Unit_Explanation678_ja.csv` to `680` hold the Cat's names (ネコ, ネコビルダー, ネコモヒカン). bc-dataset's rule, given that version's names, would call them real units named after the Cat. bc-changes skips the name half before the region's newest version (D73), calls them stand-ins and lists them as new in 11.10.0, when they get values of their own; that is the better reading. bc-dataset cannot build JP 11.9.0 (those three files have Shift_JIS comments and its `Map_option.csv` layout is unknown to it), so the two tools publish nothing different.
- A unit with no picture book row takes its count from `unitbuy.csv` (D74). If its evolution cells changed while its unit file stayed the same, the count would not be read. This does not happen in the 112 history pairs or, by the chain check above, in the live ones.

## Fixes made

| Commit | Severity | Fix | Test |
|---|---|---|---|
| `65a2593` | major 1 | The pair build reads the form count of every unit whose picture book row differs and whose file is on both sides, also when the file's content id differs but its text is equal after normalization. The second live batch keeps the same-content rule. The four reports change only with the live rebuild (D80). | `tests/test_units.py::test_a_rising_form_count_is_listed_when_the_file_changes_only_in_line_endings` |
| `a5ebb76` | minor 2 | The top of DECISIONS.md and HUMAN_VERIFICATION.md says who the orchestrator is, that bc-suite-wip and the captures are private, and where their results are restated (D81). `data/accepted_mass_changes.yml` is left as it is, because it is a build input: any edit, even a comment, changes every pair's fingerprint. | `tests/test_public_ready.py::test_names_a_public_reader_cannot_look_up_are_explained` |
| this commit | minor 3 | LAUNCH_CHECKLIST said "Outputs: done" and knew only bc-dataset's Audit 4. It now gives the rebuild step with its expected 8 files, tags after it, and records bc-dataset's Audit 5 (`63c1dd8`): since `a06b9be` that repo changed only stage, stage restriction and unit group columns and wording, not the unit rule, IDs or names. | docs only (the claim checks in `make verify` still pass) |

Each new test was run against the code without its fix and failed, then passed with it.

## Findings

### Major 1. True Forms from the picture book count were not listed when the unit file changed only in its line endings (fixed in code, `65a2593`; outputs wait for the rebuild)

Evidence: for every history pair, this audit computed every unit's form count on both sides with the repo's own `UnitView` and compared the rises with the report's `forms_added`. 108 pairs agree. In 4 pairs, 15 rises are not listed. In each case the picture book cell rose from 2 to 3, the unit file has 3 rows on both sides, and its content id differs while its text is equal after normalization. For example, EN 12.6.1 `unit068.csv` has CRLF line endings and 12.7.0 has LF. `content_of` read a count only for units whose file is in the report's file list, or for those `picture_book_changed_units` returned, which required the same content id on both sides. These files were neither. The prediction for the rebuild: a history-only build with the fix changes exactly the 8 files of the four reports (only `content.forms_added` and the "New forms of existing units" table), and the other 2,559 history files are byte-identical. Parity is not affected, since it reads the count of every unit file whose content id differs.

Reproduce: revert `65a2593`'s change to `src/bc_changes/build.py` and run its test.

### Minor 2. Names a public reader cannot look up (fixed, `a5ebb76`)

The four accepted reports say "the orchestrator's line-by-line pre-check ... (captures/2026-11-19-held-pairs-precheck.md, in the suite folder)". `data/crosscheck/`, `data/release_dates.yml`, a golden case and the docs cite other captures. bc-dataset's audit 5 found and fixed the same (its A5-m4). The pre-check's numbers were already restated in D72, and every edit it found is listed in the reports.

### Minor 3. LAUNCH_CHECKLIST out of date (fixed, the commit that adds this section)

See the table above.

### Minor 4. The stand-in sentence in reports says more than the rule checks (open, wording)

Every report with a stand-in section says a stand-in "has no name in this region". Before the region's newest version the name half is not checked (D73, and HOW_TO_READ_A_DIFF says so). JP 11.8.0 to 11.9.0 lists 677 to 679 as stand-ins while its JSON gives them names from the newest names table. A fix is a template change, and every report with that section would change, so it belongs with the next report format. Suggested wording: "repeats the Cat's (unit 0) published values (and, at the region's newest version, has no name)".

Carried over, still open: delta audit 2 minor 9 (every run fetches all of HEAD's trees; D76), and the cosmetic minors listed there.

## Step 1: fresh clone, `make verify`, `make ship-check`

| Commit | Command | Result |
|---|---|---|
| `c090700` | `make verify` | pass: ruff clean, 312 passed and 2 skipped, 5 node tests, 17 schemas over 3,335 data files, dictionary current, 41 claims and 14 caveats, 3 console examples, site offline, social preview |
| `c090700` | `make ship-check` | pass |
| final | both | pass (314 passed, 2 skipped) |

Clones were made with `git clone` of the local repo into the audit's scratch folder. From a fresh clone, the README's commands work as a stranger would run them: `uv sync`, `bc-changes crosscheck` (three `ok_explained` lines, as the README claim says), `bc-changes fetch --dest DIR` against the GitHub copy, and `bc-changes build --source DIR` without `--live`, which stops with exit code 1, says why and writes nothing. `pip install git+...@v1.0.0` works once the tag exists (LAUNCH_CHECKLIST).

## Step 2: each commit in `e824e33..c090700`

| Commit | Does what it says | Notes |
|---|---|---|
| `eb447d4` D72, D75 | yes: four entries, truthful (above); cron once a day | the reason text cites a private capture (minor 2) |
| `d0ffb57` D73, D74, D76, D77 | yes, except major 1: the rules match bc-dataset's code on 21 of 22 versions and the 22nd is the observation above; folder stamp fixed (224 of 224 sides) | the builder's own check of D73 left names out on both sides; this audit compared with that version's names |
| `8fbf3ab` | yes; its test fails without the fix | |
| `51a8017` | docs | |
| `851a0fd` D78 | yes: the run's patch, unchanged, plus its 12 files | |
| `5c5ac8e` D79 | yes: vendor rerun changes nothing; the test catches a planted path | the markers cover this sandbox's paths and session links only |
| `c090700` | docs | LAUNCH_CHECKLIST, minor 3 |

## Step 3: re-derived lines

Method. `<scratch>/tools/sample.py` reads only the committed outputs of the history pairs and draws with `random.Random(f"20261127:{stratum}")`: **seed 20261127**. `<scratch>/tools/rederive.py` reads the raw files from BCData's GitHub copy (`git show <commit>:<folder>/DataLocal/<file>`, after checking the stated `datalocal_tree`) with its own parser: strip a BOM, unify line endings, cut at `//` on bytes, split, trim, drop trailing empty cells, drop blank lines at the end. It imports nothing from this repo. For "copies the Cat" it uses bc-dataset's own `_apply` and `ability_rows` (registry at `f48d1eb`), because the claimed rule is bc-dataset's. All 14 lines match.

| # | Stratum (population) | Line | Raw upstream | Result |
|---|---|---|---|---|
| L01 | new unit (536) | JP 14.5.1 to 14.6.0, unit 818 | `unit819.csv` new; `unitbuy` and `unitlevel` 817 to 823 rows; does not copy the Cat | match |
| L02 | new unit | EN 14.2.0 to 14.3.0, unit 787 | `unit788.csv` new; 787 to 799 rows; does not copy the Cat | match |
| L03 | new form, row added (69) | KR 13.0.0 to 13.1.0, unit 304 form 3 | picture book 3 to 4; file 3 to 4 rows | match |
| L04 | new form by count (243) | JP 13.0.0 to 13.1.1, unit 222 form 2 | picture book 2 to 3; file 3 rows on both sides | match |
| L05 | new form by count | TW 12.7.0 to 13.0.0, unit 554 form 2 | picture book 2 to 3; 3 rows on both sides | match |
| L06 | new form by count, file unchanged | EN 11.8.0 to 11.9.0, unit 482 form 2 (a True Form found only by the count) | picture book 2 to 3; `unit483.csv` the same | match |
| L07 | stand-in added (15) | JP 13.2.0 to 13.3.0, unit 744 | `unit745.csv` new; its 2 listed forms copy the Cat's (Cat has 3) | match |
| L08 | stand-in added | TW 14.2.0 to 14.3.0, unit 788 | `unit789.csv` new; 2 forms copy the Cat's | match |
| L09 | stand-in filled (6) | JP 14.1.0 to 14.1.1, unit 778 | copies the Cat in 14.1.0, not in 14.1.1 | match |
| L10 | accepted pair, column 14 (3,152) | KR 14.3.0 to 14.4.0, `unitbuy.csv` row 278 col 14 | 1200 to 1523000; the only cell changed on the line | match |
| L11 | accepted pair, other column (88) | TW 14.3.0 to 14.4.0, row 76 col 41 | 0 to 170; line also changes cols 14, 24, 26, 38 to 44, 55 | match |
| L12 | accepted pair, other column | KR 14.3.0 to 14.4.0, row 723 col 27 | 0 to 1000000; line also changes cols 14, 23, 25, 28 to 31 | match |
| L13 | unit row above the count (678) | EN 12.6.1 to 12.7.0, `unit723.csv` row 2 (new file) | picture book 2, so row 2 is not a form; 109 values | match |
| L14 | unit row above the count | JP 12.4.0 to 12.5.1, `unit715.csv` row 2 (new file) | picture book 2; 109 values | match |

Not repeated here: the bc-dataset value cross-check of docs/LIVE_DATA.md "Runs" (18,588 values) and any re-derivation from the live Forgejo files, which this sandbox cannot reach. The live pairs were checked through the chain check above.

## Step 4: public-readiness sweep

| Check | Result |
|---|---|
| Secrets | none: no token, key or private key pattern in tracked files (ship-check's own scan passes too) |
| Personal data | only the author's name, GitHub handle, noreply address and ORCID (CITATION.cff, CLAUDE.md), as the identity block sets |
| Build-machine paths and session links in current files | none (`tests/test_public_ready.py`); session links appear only in commit trailers |
| Commit addresses | all 74 commits (and the new ones) authored and committed by Andrew Morrissey, `77601626+ASM-21@users.noreply.github.com`; one branch, no tags |
| Non-affiliation text | verbatim in README, NOTICE, docs/TAKEDOWN.md, the site footer and all 162 Markdown reports |
| docs/TAKEDOWN.md | present: prompt removal, a GitHub issue or the maintainer's profile |
| NOTICE | upstream table with pins and licence status; fieryhenry's statement quoted; the suite's two Forgejo reads a day |
| fieryhenry's credit, in the words he suggested | README, NOTICE, docs/LIVE_DATA.md, docs/UPSTREAM.md, `data/source.yml`, the site footer and the footer of all 162 Markdown reports |
| README links and commands | every relative link in README and docs resolves; commands checked in Step 1 |
| docs/LAUNCH_CHECKLIST.md | out of date, fixed (minor 3) |
| Private names | "the orchestrator" and the captures, fixed (minor 2) |

## Post-audit changes (after delta audit 3)

Made by build sessions on 2026-11-29 and 2026-12-04. Not audited yet.

| Item | Change | Commit |
|---|---|---|
| Major 1, closed | Live run 46020929158 with the `rebuild` input (`--rebuild`), at `23a5f79`, Forgejo `8644713`, applied unchanged: every exit code 0, 161 pairs published, 0 held. It changes exactly the 8 predicted files, and in each only `content.forms_added` and the "New forms of existing units" table, which gain the 15 forms of D80 (EN 188, 506; EN 67; KR 26, 66 to 69; TW 26, 66 to 69, 160, 161; form 2 each). Nothing else changed (D82). | `65a2593` (code), `38fa4d0` (outputs), record in the commit after it |
| HUMAN_VERIFICATION step 8, wiki part | The orchestrator's reading of five unit pages (2026-11-30, Andrew's Chrome, read only) recorded: units 222 to 225 form 2 (EN 13.7.0) and unit 810 (JP 15.0.0) move from `explained` to `expected` in `data/crosscheck/`, each with its unit page revision as `wiki_url`. `crosscheck`: EN 13.7.0 ok_explained, 19 matched, 1 explained (111); JP 15.0.0 ok, 19 matched. No output changed (the lists are not build inputs). 111 and 517 stay open (D83). | `aad0913` |
| "New" means new in the files | README and docs/HOW_TO_READ_A_DIFF.md gain caveats `readme-new-in-files` and `how-new-in-files` (in caveats.txt): a unit, form or enemy listed as new can be in the files before players can get it, with EN unit 810 as the example (in the 14.4.0 files with values of its own; its wiki page, revision 518913, says EN 14.6). OPEN_QUESTIONS Q20, a note in HUMAN_VERIFICATION step 8, and a test that keeps the example true. No output changed (D84). | the commit that adds this row |

# Delta audit 2: bd1c9ea..HEAD (live data)

Independent delta audit of the changes made after the last audited head `bd1c9ea`, by a fresh session that did not build this repo, run 2026-11-20 to 2026-11-25 (UTC) in a cloud sandbox, with pauses for usage limits. Scope: `bd1c9ea..2386ab6`, 14 commits: the wiki checks (D66), the Forgejo live source and report format 8 (D67), the two live runs applied (D68, D71), the claim producer fixes (D69), and the re-vendored bc-dataset `f48d1eb` names and labels with the parser parity notes (D70). Every "done", "verified", "matches" and "passes" in the repo was treated as unverified. docs/DECISIONS.md and docs/PROGRESS.md were read only after the checks below. The repo after this audit is at the commit that adds this section.

## Summary

**Verdict: ship after the listed fixes.** The fixes are committed. One step is left before the `v1.0.0` tag: one full live rebuild in GitHub Actions, because report format 9 rewrites the date sentence of every report. The core held up. 32 sampled lines (seed `20261125`) were re-derived with an independent parser, 23 of them from the raw Forgejo files, and all 32 match. 269 report file entries agree with the raw files' digests. Both run patches equal the committed outputs. The bc-dataset cross-check reproduces exactly with code written for this audit.

| Severity | Found | Fixed | Open |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Major | 2 | 2 | 0 |
| Minor | 7 | 4 | 3 |

Top risks:

1. **The live host was asked for more than a run reads (major 1, fixed).** Every scheduled run starts from an empty runner folder and fetched the parity pair's file contents again, about 1,300 files at the history's JP 15.0.0 versus EN 14.7.0, twice a day, even when nothing was rebuilt. That broke the documented promise of "exactly the file contents the run reads". It now fetches them only when parity is rebuilt.
2. **A documented command rolled the published parity report back (major 2, fixed).** README and MAINTAINING.md gave `bc-changes build --source DIR` without `--live`. On today's outputs that rebuilds parity from JP 15.0.0 versus EN 14.7.0 and drops `source.live` from the index. It now stops with exit code 1 and writes nothing.
3. **The suite reads the Forgejo four times a day (minor 8, open, for Andrew).** bc-changes runs at 07:41 and 19:41 UTC and bc-dataset at 05:41 and 17:41. The message fieryhenry agreed to described one workflow running at most twice a day.

What held up:

- The live fetch is git only: one shallow, blobless fetch of trees, then one batched blob fetch, with lazy fetching off everywhere else. The User-Agent names the repo, and 403 or 429 stops the run with exit code 4 and no retry. No web, raw or API path is used.
- Run apply: run 43681134056's `repo.patch`, applied to `75b7c04`, equals `4058c7c` except for the `unit138.csv.jsonl` deletion. That deletion is in the run's `changed_files.txt` (line 11, `D`). Run 44633423220's patch, applied to `1604b89`, equals `24efb41` exactly. All 12 files in `out/live-changes/` are byte-equal to the run folders. Nothing was hand-edited.
- No mixed pair exists today: the live copies of all six overlapping versions have the same DataLocal tree as the GitHub copy.
- The three D70 cases:
  - `Map_option.csv` is `file_only` in every report and in parity. In the raw files its rows grow from 17 to 18, 19 and 20 cells at 15.1.0, 15.3.0 and 15.6.0.
  - All 20 live "new form" entries are within bc-dataset's form count. Rows above the count occur only inside whole new unit files: 154 rows, of which 4,004 values map to bc-dataset columns (154 × 26).
  - The placeholder-turns-real case (JP 11.9.0 to 11.10.0) reads as changed values, as Q18 says.
- The D69 README example rule picks EN 15.5.0 to 15.6.0. EN 15.6.0 to 15.6.1 has the same tree. The example's summary (16 rows added, 33 values, 243 appended values) re-derives from raw.

## Fixes made

| Commit | Severity | Fix | Test |
|---|---|---|---|
| `229abf4` | major 1 | The parity pair's file contents were added to the live batch on every run, so a fresh runner downloaded them even when parity was not rebuilt. Now only when parity is due (`_parity_due`, shared with the rebuild check). docs/LIVE_DATA.md says so. | `tests/test_live.py::test_fresh_fetch_with_nothing_new_fetches_no_file_contents` (also checks that a due parity still fetches) |
| `56dc0a6` | major 2 | A build without `--live` after a live build replaced parity with older data and nulled `source.live`. Now `LiveRequired`, exit 1, nothing written. README's command table and MAINTAINING.md give the `--live` commands. MAINTAINING.md also said the workflow runs weekly from one source. | `tests/test_live.py::test_build_without_live_after_a_live_build_fails_closed` |
| `d2e4193` | minor 3 | README said "JP and EN dates for versions 12.0.0 to 16.0.0", but EN's newest date is 15.7.0. New producer `release-date-regions` gives each region's range. | `tests/test_claim_producers.py::test_release_date_regions_names_each_region_range` |
| `99eaaa9` | minor 4 | Report format 9. The fixed sentence "Commit dates are when the data was uploaded" contradicted the live date cell; D69 had left this open. It now follows each side's `date_kind`, and so does the parity note. A pair joining the GitHub copy and the Forgejo named only the Forgejo; it now names both. The `commit_date_utc` schema descriptions, and so DATA_DICTIONARY.md, follow `date_kind`. **The committed reports change on the next full live rebuild.** | `tests/test_live.py::test_report_wording_follows_each_side_source_and_date_kind` |
| `9b97270` | minors 5, 6 | NOTICE pinned bc-dataset at `b584f08`; the slices are from `f48d1eb`. Stale docs: LAUNCH_CHECKLIST (bc-dataset's Audit 4 has now run; rebuild before tagging; "every changed number" was too wide), HUMAN_VERIFICATION step 4 and MAINTAINING.md (where the reviewer's note appears; the ordinary edits in the held pairs), and OPEN_QUESTIONS Q16. | `tests/test_notice.py::test_notice_names_the_vendored_bc_dataset_commit` |

Each new test was run against the code without its fix and failed, then passed with it. `make verify` (289 passed, 2 skipped) and `make ship-check` pass from a fresh clone of the commit that adds this section.

## Findings: blocker

None.

## Findings: major

### Major 1. The parity pair was re-downloaded from the live host on every run (fixed, `229abf4`)

Evidence: in `pipeline.run` at `2386ab6`, `add(*sides)` for the parity pair ran without a condition. The batch skips contents already in the local store. update.yml fetches into `$RUNNER_TEMP`, which is empty on every run, so every scheduled run fetched the parity pair's differing files from fieryhenry's Forgejo. That holds even when no pair and no parity report would be rebuilt. At the history's JP 15.0.0 versus EN 14.7.0, 757 files differ, which is 1,331 contents. The live parity pair is of the same order, out of the 2,779 a full build fetches. The existing test `test_new_live_commit_with_same_trees_rebuilds_nothing` passed only because it reused the same fetch folder.

Reproduce: run the new test against `2386ab6`'s `pipeline.py`: 3 contents fetched on a run that builds nothing.

### Major 2. `build` without `--live` replaced the parity report with older data (fixed, `56dc0a6`)

Evidence: `bc-changes build --source <GitHub copy> --rebuild`, run in a fresh clone of `2386ab6`, exited 3. It rebuilt the 112 history pairs byte for byte, but rewrote `parity/jp_vs_en.*` to JP 15.0.0 versus EN 14.7.0 (8 files) and set `source.live` to null in `changes/index.json`. This is the command README and MAINTAINING.md gave. Committing it would publish an older parity report. CLAUDE.md A7 says a run that is not valid writes nothing. This is the same class as the first audit's MAJ-2.

## Findings: minor

3. **README release-date range said EN had a 16.0.0 date (fixed, `d2e4193`).** `release_date_range` took every ledger version regardless of region. LAG.md uses the same producer correctly, for the whole ledger.
4. **Live date wording; mixed-pair source (fixed in code, `99eaaa9`; outputs wait for the rebuild).** D69 recorded the date sentence as loose and left it open. A synthetic run shows the mixed-pair case: the live source lacks the history's newest version, the older side's commit comes from the GitHub copy, and the Markdown said "Source: BCData (fieryhenry), Forgejo". No committed pair is mixed today. The JSON was right, since each side carries its `repo_url`.
5. **NOTICE named the old bc-dataset commit (fixed, `9b97270`).** Reproduce: `grep "| bc-dataset" NOTICE` at `2386ab6` against `provenance.source_commit` in `labels/columns.json`.
6. **Docs out of date (fixed, `56dc0a6`, `9b97270`):**
   - MAINTAINING.md: "runs weekly", one source, history-only local commands.
   - LAUNCH_CHECKLIST: "Its delta audit ... has not run yet". bc-dataset's Audit 4 ran on 2026-11-25, verdict ship, and changed none of the vendored files: `registry/columns.yml`, ID_SCHEME.md and the names are the same at its `a06b9be`.
   - The draft announcement's "every changed number": whole files keep counts and hashes only.
   - HUMAN_VERIFICATION step 4 and MAINTAINING.md said the reviewer's note goes "at the top" of the report. It is in a section "Large changes released by a maintainer".
   - Step 4 asked whether every value except column 14 stays the same. In each pair 3 to 8 lines also carry ordinary edits; step 4 now says so.
7. **One history side's commit and folder do not name a real path (open, before this scope).** EN 12.0.0 is stamped with commit `58ed07a` and folder `12.0.0`. At `58ed07a` the folder was `12.0.0en`; `d307543` renamed it. So `git show 58ed07a:12.0.0/DataLocal/...` fails for `changes/en/11.10.0__12.0.0` and `12.0.0__12.1.0`. It is 1 of 116 history sides, and the same at `faf3e80`. The `datalocal_tree` added in format 8 is correct, so the content is identified exactly. Left open: a fix changes the history walker (stamp the folder name the first commit had) and needs a rebuild. It is worth doing with the next rebuild.
8. **Suite fetch frequency (open, for Andrew).** Each tool keeps to twice a day, but the two schedules together read the Forgejo four times a day. HUMAN_ACTIONS item 1's message described "a scheduled GitHub Actions workflow ... at most twice a day". Options: run one of the two once a day, or tell fieryhenry that two tools each read twice a day.
9. **Every run fetches all of HEAD's trees (open, suggestion).** The first fetch is not sparse: it brings the trees of all 55 version folders, even when the live commit has not moved since the last run. A `git ls-remote` against `source.live.commit` in `changes/index.json` could skip the run's fetches. That would be a new step, so it is not made here.

Carried over, still open and cosmetic: the first audit's minors 5, 7 and 8, and the first delta audit's minors 3 (four `note` fields in `labels/file_families.json`) and 4 (width of the `inputs` size exemption). The `inputs` folder still holds the only large tracked inputs file.

Observations that are not findings:

- The first live pair of each region starts from the Forgejo copy of the history's newest version, which has the same tree. So EN 14.7.0 is dated "2026-10-24 (date of the commit read)" in the live pairs and with its upload date in the history pair. Both are labelled.
- The stand-in rule depends on how it compares. Under strict raw-row equality with `unit001.csv`, only JP 497 to 500 are stand-ins in the 15.x folders read. Their files equal the Cat row for row. bc-dataset's rule compares published stat columns of listed forms and also catches JP 740 to 745, whose files are 112 cells wide against the Cat's wider rows. D70's 727 parity records rest on bc-dataset's rule. A decision on Q18 should name the rule.
- The README example's three new units (873 to 875) are not stand-ins under either rule. The raw rows differ from the Cat's, and bc-dataset lists real stats for them.

## Step 1: fresh clone, `make verify`, `make ship-check`

| Commit | Command | Result |
|---|---|---|
| `2386ab6` | `make verify` | pass: ruff clean, 284 passed and 2 skipped, 5 node tests, 16 schemas over 3,249 data files, dictionary current, 39 claims and 14 caveats, 3 console examples, site offline, social preview |
| `2386ab6` | `make ship-check` | pass |
| `9b97270` | both | pass (289 passed, 2 skipped) |
| final | both | pass |

Clones were made with `git clone` of the local repo into the audit's scratch folder.

## Step 2: each change in `bd1c9ea..2386ab6`

| Change | Does what it says | Notes |
|---|---|---|
| D66 wiki checks (`58dd81e`) | yes. Three cross-check lists pass (`crosscheck`: EN 13.7.0 11 matched with 5 explained, EN 14.7.0 13 matched with 2 explained, JP 15.0.0 18 matched). 65 release dates, all citing one revision. The golden case is labelled as wiki evidence, so verified-in-game stays 0. | Lag recomputed by hand: median 27.0, 16 to 40, n = 32 |
| D67 live source, format 8 (`dddc92d`, `75b7c04`) | yes. Git only; batched blob fetch; lazy fetch off; UA; 403/429 means exit 4; overlap check by tree id. | major 1, minor 4 |
| D68 first run (`4058c7c`, `ec52b94`, `be18f19`) | yes, patch equal; the one deletion added by hand is recorded in the run's `changed_files.txt` | |
| D69 producer fixes (`969b317`, `b43190e`) | yes; 8 tests; example rule checked | date sentence left open there, fixed here (minor 4) |
| D70 re-vendor, parity notes (`b14029e`, `b3f23ac`, `1604b89`) | yes. `bc-changes vendor --inputs docs/inputs/bc-dataset` changes nothing. The 16 cross-checked* columns come from the registry. The three parity cases are checked above. | NOTICE pin, minor 5 |
| D71 rebuild (`24efb41`, `2386ab6`) | yes, patch equal; `2386ab6` changes docs only | |
| update.yml twice a day | yes, `41 7,19 * * *` | minor 8 |

Held-pairs gate: in a scratch clone of `2386ab6`, entries for EN and KR 14.3.0 to 14.4.0 were added to `data/accepted_mass_changes.yml` (marked SYNTHETIC, not a review, never committed), followed by a build of EN and KR. Both pairs published, with the note in "Large changes released by a maintainer". `unitbuy.csv` lists 788 rows with column 14 changed, 12 rows added and the same 11 unchanged rows as the orchestrator's pre-check. The rows that also change other columns are EN units 76, 623, 723 and 776, and KR units 76, 342, 375, 623, 635, 689, 723 and 726, as the pre-check says. Rows 100, 300, 500 and 700 give the pre-check's values (2207 to 2010060, 1205 to 1525000, 1298 to 1546030, 1095 to 1050050). So an accepted pair reports those edits as normal value changes. The eight links in HUMAN_VERIFICATION step 4 resolve to the tree ids in `changes/index.json`.

## Step 3: re-derived lines

Method. `sample.py` reads only the committed outputs and draws with `random.Random(20261125)` per stratum: history versus live, and the kind of line. For each drawn line, `bcchanges_delta2.py` reads the raw files with its own parser and writes only derived values: single cells, counts, booleans, and sha256 of parsed rows. The parser strips BOM and padding, unifies line endings, cuts at `//`, splits, trims and drops trailing empties; it does not use the repo's normalizer. The script uses the standard library only and imports nothing from the repo. `compare.py` then checks each value against the committed line.

- Live raw files: GitHub Actions run 45625433266 of the suite's `audit-rederive.yml`, BCData on Forgejo at `8644713`, 515 raw files in 19 folders. The script (sha256 `859cead9...9bf1`) was reviewed and committed by the orchestrator at `24c77e3`; it exited 0 with empty stderr.
- History files: the GitHub copy, read by each side's `datalocal_tree`.
- Fixed requests: the README example pair and one placeholder-turns-real pair as a whole.

| # | Stratum (population) | Line | Raw upstream | Result |
|---|---|---|---|---|
| S01 | history cell (5,999) | EN 11.10.0 to 12.0.0, `unitbuy.csv` row 143 col 50 | 50 to 60 | match |
| S02 | history cell | JP 11.9.0 to 11.10.0, `unit680.csv` row 2 col 4 (stand-in turning real) | 15 to 58 | match |
| S03 | history new enemy (454) | JP 14.1.1 to 14.2.0, enemy 715 | `t_unit.csv` 717 to 723 rows; not a template copy | match |
| S04 | history whole file (3,381) | KR 13.4.1 to 13.5.0, `SkillAcquisition.csv` | 151 to 153 rows, both digests equal | match |
| S05 | history new form (65) | JP 14.6.0 to 14.7.0, unit 360 form 3 | `unit361.csv` 3 to 4 rows | match |
| S06 | history list file (1,595) | EN 11.7.1 to 11.8.0, `stageSpace09_Invasion_00.csv` | old row 4 and new row 4, digests equal | match |
| S07 | history added row (2,902) | KR 14.1.1 to 14.2.0, `unitlevel.csv` row 784 | 20 values, absent before, digest equal | match |
| S08 | history new unit (503) | JP 13.1.1 to 13.2.0, unit 733 | `unit734.csv` new, 3 rows; `unitbuy` and `unitlevel` 733 to 737 rows | match |
| H01 | fixed | JP 11.9.0 to 11.10.0, `unit678.csv` to `unit680.csv` | all rows equal the Cat's in 11.9.0; 123 values changed and 504 appended values in 11.10.0 | match |
| S09 | live cell (955) | EN 15.4.0 to 15.5.0, `unitbuy.csv` row 455 col 35 | 0 to 1 | match |
| S10 | live cell | KR 15.5.0 to 15.6.0, `unit734.csv` row 2 col 30 | 0 to 1 | match |
| S11 | live cell | KR 14.7.1 to 15.0.0, `unitbuy.csv` row 517 col 23 | 0 to 15518 | match |
| S12 | live new enemy (146) | EN 15.4.0 to 15.5.0, enemy 781 | `t_unit.csv` 781 to 788 rows; not a template copy | match |
| S13 | live new enemy | KR 14.7.1 to 15.0.0, enemy 756 | 752 to 762 rows; not a template copy | match |
| S14 | live whole file (1,220) | TW 14.7.1 to 15.0.0, `GatyaDataSetN2.csv` | 116 to 101 rows, digests equal | match |
| S15 | live new form (20) | EN 15.2.0 to 15.3.0, unit 427 form 3 | `unit428.csv` 3 to 4 rows | match |
| S16 | live new form | JP 15.6.0 to 15.7.2, unit 401 form 3 | `unit402.csv` 3 to 4 rows | match |
| S17 | live list file (608) | EN 15.2.0 to 15.3.0, `stageRNA031_03.csv` | old row 1 and new row 1, digests equal | match |
| S18 | live list file | EN 15.1.1 to 15.2.0, `MapStageDataS_337.csv` | old row 0 and new row 0, digests equal | match |
| S19 | parity different value (694) | `unitbuy.csv` row 752 col 57 | JP 130400, EN 130500 | match |
| S20 | parity one side (534) | `unit500.csv` row 0 col 52 | JP has no column 52, EN 0 | match |
| S21 | parity row (17) | `unitbuy.csv` row 876 | 63 values in JP, no row in EN | match |
| S22 | parity unit (6) | unit 880 | `unit881.csv` only in JP; `unitbuy` 876 (EN) and 882 (JP) rows | match |
| S23 | live added row (1,039) | EN 15.2.0 to 15.3.0, `unitbuy.csv` row 859 | 63 values, absent before, digest equal | match |
| S24 | live added row | JP 15.6.0 to 15.7.2, `unit880.csv` row 2 (whole new file) | 119 values, digest equal | match |
| S25 | live new unit (183) | JP 15.3.1 to 15.4.0, unit 861 | `unit862.csv` new; `unitbuy` and `unitlevel` 861 to 866 rows | match |
| S26 | live new unit | KR 15.1.0 to 15.2.0, unit 850 | `unit851.csv` new; 840 to 854 rows | match |
| R01 | README example | EN 15.5.0 to 15.6.0, unit 873 | `unit874.csv` new, 3 rows; `unitbuy` and `unitlevel` 873 to 876 rows | match |
| R02 | README example | unit 196 form 3 | `unit197.csv` 3 to 4 rows | match |
| R03 | README example | enemy 786 | `t_unit.csv` 788 to 790 rows; not a template copy | match |
| R04 | README example | `Map_option.csv` (whole file) | 1,287 to 1,291 rows, digests equal | match |
| R05 | README example | summary of the 9 keyed files | 16 rows added, 33 values changed, 243 appended values | match |

32 of 32 match, 23 of them from live pairs. Every surveyed raw file was also compared with every report entry that names it at that version: 114 history entries and 155 live entries, 0 different.

bc-dataset cross-check, repeated with code written for this audit (`bcds_crosscheck.py`) from the method in docs/LIVE_DATA.md "Runs". It compares the last value of every listed cell of the four keyed families with the `raw`, `x2` and `flag` columns of bc-dataset's live tables. Result: 18,588 compared, 0 different (EN, KR and TW 4,717 each, JP 4,437), and 4,004 with no bc-dataset row, the same figures as D68 and D71. This is a consistency check between two derivations of the same files, not a second source.

## Step 4: headline claims under varied choices

| Claim | Choice varied | Result | Survives? |
|---|---|---|---|
| 157 published, 4 held | mass-change limit | live pairs: no file of 20 rows or more changes more than 5% of its rows, so no change from 5% to 90%. History: 40% to 90% as in the first audit. | yes |
| Coverage EN 11.7.1 to 15.6.1 and the rest | 19 live pairs join folders with the same tree (EN 6, KR 5, TW 5, JP 3) | ranges unchanged; those reports are all zeros | yes |
| README example EN 15.5.0 to 15.6.0 | "newest EN pair" without "changed a file" | EN 15.6.0 to 15.6.1, all zeros (why D69 exists) | yes, under D69's rule |
| same: 3 new units | stand-in rule (Q18) | 873 to 875 are real under both rules | yes |
| same: 16 rows added | form-count rule (Q19) | `unit875.csv` has 3 rows, bc-dataset counts 2 forms; 1 row is above the count | the number moves by 1 under Q19 |
| Parity: 6 units, 1 form, 4 enemies | stand-in rule; form-count rule; placeholder rule | 876 to 881 are not stand-ins; unit 401 form 3 is within JP's count of 4; 0 placeholder rows | yes |
| Parity: 694 different values (PARITY.md) | stand-in rule | 325 of them come from JP stand-in files under bc-dataset's rule (727 records with the one-side cells); 115 under strict row equality | moves; PARITY.md says so |
| Parity dates "uploaded 2026-10-24 or earlier" | date of the commit read versus upload date | a depth-1 fetch has no history, so "or earlier" is the honest form | yes |
| Lag median 27.0, 16 to 40, n = 32 | window | since 14.0: 25.0 (n = 16); since 15.0: 21.5 (n = 8); time zones are not given, so each lag can be off by a day | yes as stated (all cited dates); the recent lag is shorter |
| Release dates "12.0.0 to 16.0.0" | per region | EN ends at 15.7.0 | no; fixed (minor 3) |
| Accuracy counts 0, 0, 1, 23, 1 | is the wiki independent of Battle Cats Ultimate? | the 16 columns stay cross-checked* until shown | yes |
| 0 column meanings confirmed | n/a | 97 entries, 0 confirmed | yes |
| bc-dataset check: 18,588 values, 0 different | reimplemented | same figures | yes |

## Step 5: legal and content sweep of the diff

- Raw data: the reports and parity files hold derived diffs. Whole new keyed files list their rows, as Andrew decided (D63). `out/live-changes/` holds logs and a manifest of folder names and tree ids. No file under `game_data/` or `resLocal` and no whole upstream file was added. The largest new blobs are the bc-dataset registry copy (334 KB, under `docs/inputs/`) and reports (232 KB at most).
- Secrets and personal data: ship-check passes. The range adds only the maintainer's public profile and noreply address.
- Commit addresses: all 65 commits use `77601626+ASM-21@users.noreply.github.com`, and this audit's commits end with the two trailers.
- Non-affiliation text: verbatim in README, NOTICE, the site footer, TAKEDOWN.md and every report.
- TAKEDOWN.md: present and plain.
- fieryhenry's credit, as he asked for it: verbatim with both links in README, docs/LIVE_DATA.md, data/source.yml and the footer of every report and of parity. NOTICE has it in plain-text form, and the site footer as links.
- His permission: README, NOTICE and D67 say he agreed to automated fetches and to publishing derived outputs, asking only for credit, and that for his part there is no licence or terms. That matches captures/2026-11-09-fieryhenry-reply.md, items 1 to 3. PONOS's rights caveat stays. The GitLab mirror he offered is not used, for the robots.txt reason recorded in D67.

## Step 6: docs, site and commands

- Commands, run in a fresh clone:
  - `--help` for all 8 subcommands: exit 0, at least two examples each.
  - `fetch` (GitHub copy, twice), `lag`, `crosscheck`, `vendor` (no change), `site` (no change), `issues --dry-run` (4 problems): all work.
  - `fetch --live` and `build --live` need the Forgejo, which this sandbox cannot reach. docs/LIVE_DATA.md marks them as runner commands.
  - `make examples` runs the README's console blocks.
- Claim markers: `tools/claims.py --lint-numbers` finds only non-output numbers in the README: "30 seconds", a version in a link path, exit codes, HTTP codes, licence 2.0.
- LAUNCH_CHECKLIST against the repo: `.nojekyll`, the social preview, the three labels, the description (153 characters) and the topics are present; stale items fixed (minor 6). The draft is 119 words.
- Scope words: "complete", "accurate" and "verified" appear only as headings, scoped statements or status names.
- Site: Chromium through Playwright, 360 by 740, light and dark, with and without JavaScript, a fresh clone served on a local port. `scrollWidth` is 360 on load, after choosing a pair, after opening a file's values and after a search. A search for "Koneko" gives units 783 and 873. There are 11 requests with JavaScript and 2 without, all to the page's own origin, and no console errors.

## Step 7: DECISIONS, PROGRESS and ACCURACY

Read after the checks above.

- Every change in scope has a decision with its basis: D66 (the capture), D67 (fieryhenry's reply and the layout survey), D68 and D71 (the run records), D69 (D68's findings), D70 (bc-dataset `f48d1eb` and its D-54 to D-66).
- D70's figures check out: 20 of 20 forms within the count, 727 stand-in records, 4,004 values on rows above the count.
- Every ACCURACY row cites its evidence. The golden case is wiki evidence and is not counted as verified-in-game.
- PROGRESS lists the four held pairs and Q18 and Q19 as open for Andrew. HUMAN_VERIFICATION step 4 gives the exact files, the question and how to record the answer.

## Open items

| Item | Why open | Who |
|---|---|---|
| Full live rebuild for report format 9 | Changes every report's date sentence; needs the Forgejo | orchestrator (bcchanges-live.yml), before tagging |
| Four held 14.3 to 14.4 pairs | Andrew decided on 2026-11-25 to accept them on the orchestrator's pre-check; the builder records the entries after this audit, so they are still held here. This audit's simulation shows what the published pairs will hold. | builder, then the same rebuild |
| Minor 7, EN 12.0.0 folder stamp | history walker change and rebuild | builder, with the next rebuild |
| Minor 8, four Forgejo reads a day | a promise to a third party | Andrew |
| Minor 9, skip unchanged runs | a new step | later |
| Q18 stand-ins, Q19 form count | need Andrew's decision (and bc-dataset D-61) | Andrew; name the stand-in rule |

Items for a browser: none left. The site check above ran in Chromium here.

## Appendix: scripts

Kept in the audit's scratch folder (its `rederive/` subfolder), not in the repo; the build-machine path is left out (D79). The scripts are `sample.py`, `make_requests.py`, `bcchanges_delta2.py` (runner copy in `audit/`, as committed to the suite's runner at `24c77e3`), `layout_history.py`, `compare.py` and `bcds_crosscheck.py`. Run as:

```
python3 -I sample.py <bc-changes checkout> 20261125 sample.json
python3 -I make_requests.py . <bc-changes checkout>
python3 -I bcchanges_delta2.py --input <game_data> --out <dir> [--requests hist_requests.json]
python3 -I compare.py <bc-changes checkout> sample.json <dir> live|history
python3 -I bcds_crosscheck.py <bc-changes checkout> <unzipped bc-dataset tables>
```

The live output is in the runner's `audit-rederive` branch at `runs/2026-11-25-bcchanges-delta2-45625433266/`. It has the script hash, the BCData commit and the sha256 of the 515 raw files read.

## Post-audit changes (after delta audit 2)

Made by the build session from 2026-11-25 to 2026-11-27, from Andrew's decisions of 2026-11-25 and 2026-11-26. Not audited yet.

| Item | Change | Commit |
|---|---|---|
| Held pairs (open item) | The four 14.3 to 14.4 `unitbuy.csv` pairs accepted on the orchestrator's pre-check; four entries in `data/accepted_mass_changes.yml`; a test that an accepted mass change still lists ordinary edits (DECISIONS D72). Published by the format 10 rebuild (D78). | `eb447d4` |
| Minor 8, fetch cadence | update.yml once a day at 17:41 UTC; with bc-dataset's 05:41 run the suite reads the Forgejo twice a day; LIVE_DATA, NOTICE, MAINTAINING, FIRST_RUN_CHECKLIST (D75). | `eb447d4` |
| Q18, stand-in units | bc-dataset's placeholder rule, single-source; stand-ins tagged, out of "New units" and parity, a new unit when filled; `labels/unit_rule.json` vendored; the name half at the newest version only (D73). Same stand-ins as bc-dataset's code on four raw folders. | `d0ffb57` |
| Q19, form counts | Forms from `nyankoPictureBookData.csv` bounded by the file's rows; rows above are `unit_row`; a second live batch for unit files a count needs (D74). Same counts as bc-dataset's code on four raw folders; 247 True Forms found over the history. | `d0ffb57` |
| Minor 7, folder stamp | A history snapshot names the folder as it was in its stamped commit (D76). | `d0ffb57` |
| Carried-over minors | `file_families.json` notes cite D59; size exemption by path `docs/inputs/`; package.json `type: module`; unused claim producers removed and the inert `upstream-head` marker made active (D76). Minor 9 and the first audit's minor 5 stay open with reasons (D76). | `d0ffb57` |
| Report format 10 | One new format for D73 and D74 (and format 9); new output fields optional in the schemas until the rebuild; the wiki cross-check is pending while reports predate the inputs; the three lists updated for format 10 (D77). A full history build in a scratch clone found a name clash in parity, fixed with a test. | `d0ffb57`, `8fbf3ab`, docs `51a8017` |
| Format 10 rebuild | Live run 45912475276 (at `51a8017`) applied unchanged: 161 pairs published, 0 held, parity rebuilt; the patch (1,881 diffs, 10 parity deletions) matches `changed_files.txt` (1,803 lines: 4 new folders listed once, 9 run files). Wiki cross-check: three `ok_explained`. bc-dataset cross-check: 18,588 values, 0 different; the entity type of every unit-file row the live pairs list agrees with bc-dataset's `form_count`. README parity sentence reads the same for any count (D78). | `851a0fd`, record in the commit after `5c5ac8e` |
| Build-machine paths | docs/inputs/bc-dataset/PROVENANCE.json names the dev-only zips by file name; the delta audit 2 appendix line names only `rederive/`; `bc-changes vendor --releases`; `tests/test_public_ready.py` (D79, after bc-calc `45479ec`). Git history kept as is (Andrew, 2026-11-26). | `5c5ac8e` |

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
