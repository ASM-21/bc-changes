Status: STAGE 3 COMPLETE

# PROGRESS

## HUMAN_VERIFICATION step 8, wiki part, recorded on 2026-12-04

Builder session (subagent of the suite orchestrator). The orchestrator read five unit pages in Andrew's Chrome on 2026-11-30, read only. This session recorded them (D83). Units 222 to 225: each unit page states its True Form was added in BCJP 13.1 and BCEN 13.7 (revisions 518339 to 518342). Unit 810: its page (518913) states it was added to BCTW and BCKR in 14.4, BCEN in 14.6 and BCJP in 15.0. Both cases are settled: the EN 13.7.0 report's new forms 222 to 225 form 2 and the JP 15.0.0 report's new unit 810 agree with the wiki. Under the cross-check's own definitions (D83) they move from `explained` to `expected`, each with its unit page as `wiki_url`. `bc-changes crosscheck` before: EN 13.7.0 ok_explained, 15 matched, 5 explained; EN 14.7.0 ok_explained, 13 matched, 2 explained; JP 15.0.0 ok_explained, 18 matched, 1 explained. After: EN 13.7.0 ok_explained, 19 matched, 1 explained (unit 111 form 2); EN 14.7.0 unchanged; JP 15.0.0 ok, 19 matched. No report output changed: the lists are not build inputs. Docs updated: HUMAN_VERIFICATION step 8 and results item 6, DECISIONS D83 (and pointers in D73 and D74), OPEN_QUESTIONS Q18 and Q19, ACCURACY (evidence only; statuses unchanged), README claim and sentence, LIVE_DATA, AUDIT post-audit row, CHANGELOG. `make verify` passes.

Still open: units 111 and 517 (EN), an in-game Cat Guide check for Andrew (HUMAN_VERIFICATION step 8). Observation recorded, not settled: the EN 14.3.0 to 14.4.0 report lists unit 810 as a new unit (its file arrives with values of its own), while the wiki gives BCEN 14.6 (D83; no cross-check list covers that pair).

Follow-up, same day (D84, on the orchestrator's request): that case showed the docs never said that "new" means new in the game files, which matters to wiki editors writing version pages. README and docs/HOW_TO_READ_A_DIFF.md now say so in two caveat paragraphs (`readme-new-in-files`, `how-new-in-files`, in caveats.txt), with 810 as the example; OPEN_QUESTIONS Q20 asks whether and how to mark such cases; HUMAN_VERIFICATION step 8 asks EN players to report other cases in an issue. A test keeps the example true. No report output changed.

| Commit | What |
|---|---|
| `aad0913` | Step 8 wiki part recorded: 222 to 225 and 810 to `expected` (D83). |
| this commit | "New" means new in the files: two caveats, Q20, step 8 note, test (D84). |

Next: unchanged from the entry below (push with the `v1.0.0` tag, then LAUNCH_CHECKLIST). The resume prompt below still applies. A later delta audit can check the two commits below against D83 and D84: only `data/crosscheck/`, caveats.txt, one test, README and docs change.

## Delta audit 3 of `e824e33..c090700`, before going public, complete on 2026-11-27

Fresh session: docs/AUDIT.md, section "Delta audit 3: e824e33..HEAD, before going public". Verdict: push after the listed fixes. Findings: 0 blocker; 1 major, fixed in code (`65a2593`, D80: 15 True Forms from the picture book count missing from four history reports, EN 12.0.0 to 12.1.0 and EN, KR and TW 12.6.1 to 12.7.0, where the unit file changed only in its line endings); 3 minor (2 fixed: `a5ebb76`, D81, who the orchestrator is and that the captures are private; the AUDIT commit, LAUNCH_CHECKLIST; 1 open: the stand-in sentence in reports, for the next report format). 14 of 14 sampled lines (seed 20261127) re-derived from the GitHub copy's raw files match. Run 45912475276's patch equals `851a0fd`; a history-only build at `c090700` reproduces all 112 history pairs byte for byte; the stand-in and form rules agree with bc-dataset's own code on 21 of 22 history versions (the 22nd, JP 11.9.0, is an observation, not a defect). `make verify` and `make ship-check` pass from a fresh clone of the AUDIT commit.

Done on 2026-11-29: the live rebuild D80 needs. GitHub Actions run 46020929158 (at `23a5f79`, with the runner's `rebuild` input, Forgejo `8644713`) is applied unchanged in `38fa4d0` (D82): every exit code 0, 161 pairs published, 0 held, and exactly the 8 predicted files changed, the four history reports EN 12.0.0 to 12.1.0 and EN, KR and TW 12.6.1 to 12.7.0, which now list the 15 True Forms (only `content.forms_added` and the "New forms of existing units" table changed). Delta audit 3's major 1 is closed (docs/AUDIT.md, "Post-audit changes (after delta audit 3)"). `make verify` and `make ship-check` pass from a fresh clone at the PROGRESS commit.

Next: push, with the `v1.0.0` tag the orchestrator makes at push time; then the rest of LAUNCH_CHECKLIST.md (Andrew). Nothing waits for a run.

Resume prompt: The repo is ready to push. The orchestrator tags `v1.0.0` at push time and pushes; then Andrew works through docs/LAUNCH_CHECKLIST.md (repo settings, Pages, Actions permissions) and docs/FIRST_RUN_CHECKLIST.md (the first scheduled `update` run should build nothing new). The commits after delta audit 3 (`38fa4d0` and the PROGRESS commit) are outputs of a run applied unchanged and their record; a later delta audit can check them against run 46020929158's `repo.patch` (sha256 `e26fc4f34bce68f11666f0562cfc556a4c971ef67e9418c8352b59fe0970b97a`).

Former resume prompt (done: run 46020929158 applied, D82): Apply the `--rebuild` live run that DECISIONS D80 asks for, the way D78 applied run 45912475276: patch unchanged after `git apply --check`, `changed_files.txt` checked, the run recorded in docs/LIVE_DATA.md "Runs" and in a decision, LAUNCH_CHECKLIST "Outputs" and this file updated. Any change beyond the 8 expected files (plus `out/live-changes/`) needs an explanation before it is committed (the Forgejo may have moved past `8644713`). Then `make verify` and `make ship-check` from a fresh clone.

### Commits since `c090700`

| Commit | What |
|---|---|
| `65a2593` | Form counts read for every unit whose picture book row differs, also when its file changed only in line endings; test (D80). |
| `a5ebb76` | DECISIONS and HUMAN_VERIFICATION say who the orchestrator is and that the captures are private; test (D81). |
| `23a5f79` | docs/AUDIT.md delta audit 3; D80, D81; LAUNCH_CHECKLIST; CHANGELOG; this file. |
| `38fa4d0` | Live rebuild 46020929158 (`rebuild=true`): the 15 True Forms in the four history reports, and `out/live-changes/` (D82). |
| this commit | Run record in docs/LIVE_DATA.md (and the runner's `rebuild` input), D82, AUDIT post-audit row closing major 1, LAUNCH_CHECKLIST, CHANGELOG, this file. |

## After delta audit 2: Andrew's decisions and the format 10 rebuild (builder, 2026-11-25 to 2026-11-27)

Last audited head: `e824e33`, the commit that added delta audit 2's section to docs/AUDIT.md. Changes since then, each with its decision (docs/AUDIT.md, "Post-audit changes (after delta audit 2)"):

1. The four held 14.3 to 14.4 `unitbuy.csv` pairs are accepted on the orchestrator's pre-check (D72); published by the rebuild (item 7), and their ordinary per-unit edits are listed like any change (test).
2. Stand-in units, bc-dataset's placeholder rule (D73): not new units; a new unit when they first get values of their own ("Stand-in units filled"); left out of parity.
3. Forms from the picture book count bounded by the file's rows (D74): a form is new when the count rises; rows above it are "not a listed form". The live build fetches in two batches.
4. update.yml once a day at 17:41 UTC; with bc-dataset's 05:41 run, two scheduled Forgejo reads a day (D75).
5. Delta audit 2's open minors and the carried-over ones: five fixed, two left open with reasons (D76).
6. Report format 10 (D77).
7. The format 10 rebuild, GitHub Actions run 45912475276 at `51a8017`, applied unchanged (D78): every exit code 0, no issues in `problems.json`, 161 pairs published, 0 held, parity rebuilt. The patch (1,881 file diffs, 10 of them deletions) matches the run's `changed_files.txt` (1,803 lines; the difference is the four new folders of the accepted pairs, listed once, and 9 run files; docs/LIVE_DATA.md "Runs"). The outputs are what the in-memory build predicted: 247 more forms over the history, 15 stand-ins, 6 filled; parity leaves out JP 497 to 500 and 740 to 745. Wiki cross-check: three `ok_explained` (EN 13.7.0 15 matched; EN 14.7.0 13; JP 15.0.0 18), the explained items for HUMAN_VERIFICATION step 8. bc-dataset cross-check: 18,588 values, 0 different, and the entity type of every unit-file row the live pairs list agrees with bc-dataset's `form_count`.
8. No build-machine paths in the current files (D79): docs/inputs/bc-dataset/PROVENANCE.json names the dev-only zips by file name, `bc-changes vendor --releases DIR` finds them, and `tests/test_public_ready.py` fails if a build-machine path or session link comes back. Andrew chose on 2026-11-26 to keep git history as it is.

`make verify` and `make ship-check` pass from a fresh clone at the PROGRESS commit. Nothing waits for a run.

### Commits since the last audited head `e824e33`

| Commit | What |
|---|---|
| `eb447d4` | Held pairs accepted (D72); update.yml once a day (D75); tests. |
| `d0ffb57` | Report format 10: form counts, stand-in units, `labels/unit_rule.json`, two-batch live fetch, folder stamp, pending cross-check, audit minors, tests (D73, D74, D76, D77). |
| `8fbf3ab` | Parity: the cell loop no longer overwrites the unit views; found by a full history build in a scratch clone (D77). |
| `51a8017` | Docs: DECISIONS D73 to D77, LIVE_DATA, HOW_TO_READ_A_DIFF, PARITY, ACCURACY, MAINTAINING, OPEN_QUESTIONS Q18 and Q19 resolved, HUMAN_VERIFICATION step 8, LAUNCH_CHECKLIST, CHANGELOG, AUDIT rows, PROGRESS. |
| `851a0fd` | Live rebuild 45912475276 in report format 10: every pair and parity, the four accepted pairs, `out/live-changes/` (D78). |
| `5c5ac8e` | PROVENANCE.json zips by file name, the AUDIT appendix path, `vendor --releases`, `tests/test_public_ready.py` (D79). |
| this commit | Run record in docs/LIVE_DATA.md, D78 and D79, README parity sentence, CHANGELOG, HUMAN_VERIFICATION, LAUNCH_CHECKLIST, FIRST_RUN_CHECKLIST, AUDIT rows, PROGRESS. |

Resume prompt: Run a short delta audit of the commits from `eb447d4` on (git range `e824e33..HEAD`; `eb447d4..HEAD` would leave `eb447d4` itself out) in a fresh session that did not build this repo, the way delta audit 2 did (docs/AUDIT.md). Fresh clone, `make verify` and `make ship-check`. Check each commit in the table above against its decision (D72 to D79). Check that `851a0fd` equals run 45912475276's `repo.patch` (sha256 `6e59f092cb45d8b7222ef69ba2e6fa40dcffbc29553afe746535b8deb9bd8b8f`) and matches its `changed_files.txt` (in `out/live-changes/`), deletions included. Re-derive a small random sample of format 10 records from raw BCData (the GitHub copy at `ce139aa` for history pairs; the Forgejo at `8644713` for live pairs, in GitHub Actions, as this sandbox cannot reach it), weighted to what format 10 changed: new forms from the picture book count, `unit_row` rows, stand-ins and filled stand-ins (for example JP 13.2.0 to 13.3.0, JP 11.9.0 to 11.10.0, the four 14.4.0 pairs) and the parity stand-ins. Repeat the wiki cross-check (`bc-changes crosscheck`) and the bc-dataset cross-check of docs/LIVE_DATA.md "Runs". Rerun `bc-changes vendor --inputs docs/inputs/bc-dataset --releases <folder with the dev-only zips>` and expect no change, and check that `tests/test_public_ready.py` fails when a build-machine path is put back. After that, LAUNCH_CHECKLIST.md.

Former resume prompt (done: run 45912475276 applied, D78): (1) The orchestrator runs bcchanges-live.yml from this branch. Expect: every exit code 0, build included (no pair is held now: 161 built, 161 published), the log line "live: N file content(s) fetched in two batches (A and B)", `make verify` 0 and `crosscheck` 0 with three `ok_explained` lines. (2) A builder applies the run as docs/LIVE_DATA.md says (patch unchanged, `changed_files.txt` checked, run recorded under "Runs", a decision), repeats the bc-dataset cross-check, and checks that the stand-ins and new forms in the outputs match D73 and D74 (EN 13.7.0, JP 11.10.0, JP 15.0.0, the 14.4.0 pairs) and that parity lists JP 497 to 500 and 740 to 745 under "Stand-in units left out". (3) Then a delta audit of `e824e33..HEAD` in a fresh session, as delta audit 2 did. After that, LAUNCH_CHECKLIST.md.

## Delta audit 2 of `bd1c9ea..2386ab6` (live data), complete on 2026-11-25

Fresh session: docs/AUDIT.md, section "Delta audit 2: bd1c9ea..HEAD (live data)". Verdict: ship after the listed fixes. Findings: 0 blocker, 2 major (both fixed: `229abf4` the live host was asked for the parity pair's files on every run; `56dc0a6` a build without `--live` replaced parity with older data), 7 minor (4 fixed: `d2e4193`, `99eaaa9`, `9b97270`; 3 open with reasons). 32 of 32 sampled lines (seed 20261125; 23 from the raw Forgejo files through audit-rederive run 45625433266) match; both run patches equal the committed outputs; the bc-dataset cross-check reproduces (18,588 values, 0 different). `make verify` and `make ship-check` pass from a fresh clone.

Next (then): the full live rebuild for report format 9, after the builder's record of Andrew's 2026-11-25 decisions. Superseded by the section above: format 10 includes format 9.

## Delta audit of the post-audit changes, complete on 2026-11-06

Fresh session, scope `faf3e80..41e1353`: docs/AUDIT.md, section "Delta audit: post-audit changes". Verdict: ship. Findings: 0 blocker, 0 major, 7 minor (5 fixed: `34b5bf2`, `477c6b0`, `3b1d06b`, `997588f` and the commit that adds the section; 2 partly open with reasons). No diff record changed since `faf3e80`; a full rebuild at `41e1353` changed 0 files; 14 of 14 sampled records (seed 20261105) matched raw BCData. `make verify` and `make ship-check` pass from a fresh clone after the fixes. Nothing new needs Andrew before shipping.

## Stage 3 (audit), complete on 2026-10-31

Independent audit by a fresh session: docs/AUDIT.md. Verdict: ship after the listed fixes, all six of which are committed (`85b07ff`, `0ba81af`, `90a17e2`, `2315d81`, `6e351ee`, `af4be9b`). Findings: 0 blocker, 5 major (4 fixed), 8 minor (2 fixed). 20 of 20 random records re-derived from raw BCData matched (seed 20261030); a full rebuild reproduced every output byte for byte. `make verify` and `make ship-check` pass from a fresh clone after the fixes.

Settled after the audit: the row-key and ID statuses (AUDIT MAJ-5) by D59, D62 and D64, all single-source now; whether whole new keyed files carry their values (AUDIT minor 3) by D63, yes. Minor items 5, 7 and 8 in AUDIT are left open with reasons.

Post-audit changes (2026-10-31, AUDIT.md "Post-audit changes"): MAJ-5 row-key statuses set to single-source under Andrew's independence rule (D59); minor 3 (D60, reversed on 2026-11-02 by Andrew's decision D63: whole new keyed files list their values), minor 4 (D61) and minor 6 done. On 2026-11-01 bc-dataset `04eb5bc` was re-vendored and the ID rows follow its labels (D62). On 2026-11-05 bc-dataset `b584f08` was re-vendored after battlecatsinfo said it took its formulas from Battle Cats Ultimate (D64). Status counts now: verified-in-game 0, cross-checked 0, cross-checked* 0, single-source 20, unverified 3.

On 2026-11-11 the wiki checks for HUMAN_VERIFICATION steps 1, 2, 3, 5, 6 and 7 were recorded (D66): three cross-check lists filled (all pass, with explained differences), JP and EN release dates for 12.0 to 15.7 (lag n = 32, forecast hidden by its backtest), first golden case. Step 4 (the held 14.4.0 pairs) is still open. The live-data switch is a later task.

On 2026-11-12 the live source was switched on in code (D67): BCData on fieryhenry's Forgejo, read by git, for versions newer than the GitHub copy. The commands for a live run are in docs/LIVE_DATA.md; this sandbox cannot reach the Forgejo, so runs happen in GitHub Actions.

On 2026-11-19 the first live run (GitHub Actions run 43681134056 of 2026-11-15, BCData Forgejo commit `8644713`) was applied (D68; docs/LIVE_DATA.md "Runs"). It added 49 version pairs, all published (EN, KR and TW 14.7.0 to 15.6.1, JP 15.0.0 to 15.7.2), and moved the parity report to JP 15.7.2 versus EN 15.6.1: 157 pairs published, 4 held. The new change lines match bc-dataset's live tables: 18,588 values compared, 0 different. The four held pairs (EN, KR, TW 14.3.0 and JP 14.3.3 to 14.4.0) are unchanged and wait for Andrew (HUMAN_VERIFICATION step 4, now with the exact files). The first application of this run was lost in a workspace reset; this is a redo from the same run files. `make verify` and `make ship-check` pass from a fresh clone at the PROGRESS commit.

Two claim-producer defects found during the redo (D68) were fixed the same day (D69): the README's example block came out empty, and the parity date claims said "uploaded" for a live commit date. The example now shows EN 15.5.0 to 15.6.0, the newest EN report that changed at least one file; the parity dates read "uploaded 2026-10-24 or earlier" for the Forgejo data. No diff value changed. The runner's patch step, which dropped the unit138 deletion, now stages with `git add -A` and diffs the index (runner commit `dc1e137`).

On 2026-11-19 the bc-dataset inputs moved to `f48d1eb`, whose tables are the live data (D70). The vendored slices were regenerated: names for EN, KR and TW 15.6.1 and JP 15.7.2, and 16 stat columns labeled cross-checked* (none confirmed, so no column name is applied). The names are part of every pair's fingerprint, so every pair had to be rebuilt; that needs the Forgejo, so it ran in GitHub Actions: run 44633423220 rebuilt all 161 pairs (157 published, the same 4 held) and the parity report with the new names, and nothing else changed (D71; docs/LIVE_DATA.md "Runs"). The bc-dataset cross-check still gives 18,588 values, 0 different. bd1c9ea is checked as the last audited head: it is the commit that added the delta-audit section to docs/AUDIT.md.

## Commits audited by delta audit 2 (`bd1c9ea..2386ab6`)

| Commit | What |
|---|---|
| `58dd81e` | Wiki checks of 2026-11-11 recorded (D66). |
| `7be552c` | AUDIT: post-audit row for `58dd81e`. |
| `dddc92d` | Live source: BCData on Forgejo by git (D67); credit; Actions commands in docs/LIVE_DATA.md. |
| `75b7c04` | History outputs rebuilt in report format 8. |
| `4058c7c` | First live run 43681134056: outputs (49 new pairs, parity) and `out/live-changes/` (D68). |
| `ec52b94` | First live run: record and checks in docs/LIVE_DATA.md, D68, HUMAN_VERIFICATION step 4, CHANGELOG. |
| `be18f19` | AUDIT post-audit rows for D67 and D68; PROGRESS. |
| `969b317` | Claims: README example no longer empty; parity date wording follows `date_kind`; `tests/test_claim_producers.py` (D69). |
| `b43190e` | D69 and the D68 note on the runner fix; CHANGELOG; AUDIT row for D69; PROGRESS. |
| `b14029e` | bc-dataset inputs: snapshot of `f48d1eb` (live data), by the orchestrator. |
| `b3f23ac` | Re-vendor from `f48d1eb`: names and registry slices, cross-checked* labels, parser parity notes, Q18 and Q19, tests (D70). |
| `1604b89` | AUDIT row for D70; PROGRESS. |
| `24efb41` | Live rebuild 44633423220: every pair and parity with the `f48d1eb` names, and `out/live-changes/` (D71). |
| this commit | Run record in docs/LIVE_DATA.md, D71, ACCURACY, CHANGELOG, LAUNCH_CHECKLIST, AUDIT row, PROGRESS. |

Former resume prompt (done by delta audit 2): Run a delta audit of `bd1c9ea..HEAD` in a fresh session that did not build this repo, the way the 2026-11-06 delta audit did (docs/AUDIT.md, first section): fresh clone, `make verify` and `make ship-check`; check each commit in the table above against its decision (D66 to D71); re-derive a random sample of records from the live pairs from raw BCData on Forgejo commit `8644713` (in GitHub Actions; this sandbox cannot reach it); check that the `unit138.csv.jsonl` removal in `4058c7c` matches the first run's `changed_files.txt` (in that commit) and that `24efb41` matches the rebuild's; repeat the bc-dataset cross-check of docs/LIVE_DATA.md "Runs"; and check the D69 producer fixes and their tests, including the choice of the newest EN pair that changed a file for the README example; check the D70 re-vendor (rerun `bc-changes vendor` and expect no change; the 16 cross-checked* columns against bc-dataset's registry) and its placeholder and form-count findings (Q18, Q19); and check the rebuild of D71: only names, the registry note and fingerprints changed, and every report names bc-dataset `f48d1eb`. The repo is clean at the PROGRESS commit and nothing waits for a run. (Done on 2026-11-25: see "Delta audit 2" above; that audit leaves one full live rebuild to run.) After that, Andrew's steps: HUMAN_VERIFICATION step 4 (the held pairs), then LAUNCH_CHECKLIST.md.

## Stage 2 record

Stage: 2 (build), complete on 2026-10-29. M1 to M4 done. `make verify` and `make ship-check` pass from a fresh clone (commit `9cb2b69`). Next: Stage 3, the independent audit, in a fresh session.

## Done
- Stage 1: GO WITH CHANGES; top-up after bc-dataset inputs (2026-10-23): verdict holds (STAGE1_REPORT, RECON section 10, DECISIONS D34 to D47).
- M1 contracts, M2 core (2026-10-22): DECISIONS D16 to D33.
- M3 delivery (2026-10-23 to 2026-10-29): DECISIONS D48 to D57. Registry slice and names vendored from bc-dataset `17e5326`; split reports under the size limit; incremental pipeline, CLI, update workflow, issue forms, site, cross-check harness; real outputs from the BCData GitHub copy at `ce139aa`.
- M4 docs (2026-10-29): README, ACCURACY (status table and 5-record self-check), HOW_TO_READ_A_DIFF, PARITY, LAG, UPSTREAM, HUMAN_VERIFICATION, FIRST_RUN_CHECKLIST, LAUNCH_CHECKLIST, MAINTAINING, TAKEDOWN, NOTICE, CHANGELOG, ROADMAP, CONTRIBUTING. Blocked checks partly rerun on 2026-10-22 recorded (RECON section 11, D58).

## Spec acceptance criteria
1. `make verify` passes from a fresh clone: met.
2. Layer 2 labels only from `confirmed` entries: met (none confirmed, none applied).
3. Deterministic reports from fixed templates: met (tests; a second build changes nothing).
4. Parity carries both data versions and the staleness note: met.
5. Ledger entries cited and validated; lag shows n: met (0 entries, n = 0, forecast hidden).
6. No raw upstream data in the repo or history: met (derived diffs; two small real samples in fixtures/real with provenance; whole added list files keep counts only).
7. README numbers from `make claims`: met.
Not verified here: the site in a browser, and the first run in GitHub Actions (FIRST_RUN_CHECKLIST).

## Final report (CLAUDE.md section 10)

1. Built: bc-changes, structured diffs of Battle Cats `DataLocal` tables between consecutive versions (EN, JP, KR, TW), Markdown reports with new units, forms and enemies by ID and name, a JP versus EN parity report, an empty cited release-date ledger with lag, a static site and a weekly update workflow. 108 pairs published, 4 held. One command: `bc-changes build --source <clone>` after `bc-changes fetch --dest <clone>`.
2. Status table at Stage 2 end: verified-in-game 0, cross-checked 9, single-source 10, unverified 3 (superseded; see the post-audit counts above).
3. Not verified: column meanings (no bc-dataset entry confirmed, so all columns show as `col_<index>` and direction is unknown); release dates (wiki unreachable); the live Forgejo source (layout and licence unread; off); bc-dataset's snapshot was not yet audited.
4. Top human tasks: fill the wiki cross-check for EN 14.7.0; add five or more cited JP and EN release dates; review the four held 14.4.0 pairs; ask fieryhenry about BCData use and Forgejo; turn on Pages and run the update workflow once (FIRST_RUN_CHECKLIST).
5. Decisions for Andrew: whether to accept the 14.4.0 mass change after review; when to message fieryhenry; whether parity names in JP (D53) are fine.
6. Name collision: none (GitHub search API, 2026-10-22).
7. The independent audit (Stage 3) has not been run. Only the 5-record self-check was run, and it is not the audit.

## Open items
- The live Forgejo source is on since D67 (fieryhenry agreed on 2026-11-09); the first live run (D68), the rebuild with the `f48d1eb` names (D71) and the format 10 rebuild (D78) are applied. The scheduled update workflow in the public repo has not run yet (FIRST_RUN_CHECKLIST).
- Four held pairs, 14.3 to 14.4: accepted on 2026-11-25 (D72); published since the format 10 rebuild (D78).
- Report format 10 (D77, including format 9's date sentence): in every committed report since run 45912475276 (D78).
- Git history keeps the old build-machine paths of docs/inputs/bc-dataset/PROVENANCE.json and docs/AUDIT.md (Andrew's choice of 2026-11-26); the current files are clean and a test keeps them so (D79).
- Delta audit 2 open items: minor 7 (folder stamp) fixed (D76); minor 8 (Forgejo reads) decided, once a day (D75); minor 9 (skip runs when the live commit has not moved) left open (D76).
- Stand-in units and form counts: done (D73, D74). Wiki part of HUMAN_VERIFICATION step 8 done on 2026-11-30 (D83): units 222 to 225 (EN) and 810 (JP) agree with the wiki. Open: units 111 and 517 (EN), an in-game Cat Guide check (step 8).
- bc-dataset's delta audit of its changes since `b584f08` ran on 2026-11-25 (its Audit 4, verdict ship) and changed none of the files vendored here; re-vendor from its first published release (Q16, MAINTAINING).

## Resume prompt at the end of Stage 2 (superseded: the current one is near the top)
Stage 2 is complete. Start Stage 3 with its own audit prompt in a fresh session.
