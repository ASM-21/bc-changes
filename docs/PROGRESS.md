Status: STAGE 3 COMPLETE

# PROGRESS

## Delta audit 2 of `bd1c9ea..2386ab6` (live data), complete on 2026-11-25

Fresh session: docs/AUDIT.md, section "Delta audit 2: bd1c9ea..HEAD (live data)". Verdict: ship after the listed fixes. Findings: 0 blocker, 2 major (both fixed: `229abf4` the live host was asked for the parity pair's files on every run; `56dc0a6` a build without `--live` replaced parity with older data), 7 minor (4 fixed: `d2e4193`, `99eaaa9`, `9b97270`; 3 open with reasons). 32 of 32 sampled lines (seed 20261125; 23 from the raw Forgejo files through audit-rederive run 45625433266) match; both run patches equal the committed outputs; the bc-dataset cross-check reproduces (18,588 values, 0 different). `make verify` and `make ship-check` pass from a fresh clone.

Next: the full live rebuild for report format 9 (`99eaaa9`), in the same run as the builder's record of Andrew's 2026-11-25 acceptance of the four held pairs; then LAUNCH_CHECKLIST.md.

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

## Commits since the delta audit (last audited head `bd1c9ea`)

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

Resume prompt: Run a delta audit of `bd1c9ea..HEAD` in a fresh session that did not build this repo, the way the 2026-11-06 delta audit did (docs/AUDIT.md, first section): fresh clone, `make verify` and `make ship-check`; check each commit in the table above against its decision (D66 to D71); re-derive a random sample of records from the live pairs from raw BCData on Forgejo commit `8644713` (in GitHub Actions; this sandbox cannot reach it); check that the `unit138.csv.jsonl` removal in `4058c7c` matches the first run's `changed_files.txt` (in that commit) and that `24efb41` matches the rebuild's; repeat the bc-dataset cross-check of docs/LIVE_DATA.md "Runs"; and check the D69 producer fixes and their tests, including the choice of the newest EN pair that changed a file for the README example; check the D70 re-vendor (rerun `bc-changes vendor` and expect no change; the 16 cross-checked* columns against bc-dataset's registry) and its placeholder and form-count findings (Q18, Q19); and check the rebuild of D71: only names, the registry note and fingerprints changed, and every report names bc-dataset `f48d1eb`. The repo is clean at the PROGRESS commit and nothing waits for a run. (Done on 2026-11-25: see "Delta audit 2" above; that audit leaves one full live rebuild to run.) After that, Andrew's steps: HUMAN_VERIFICATION step 4 (the held pairs), then LAUNCH_CHECKLIST.md.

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
- The live Forgejo source is on since D67 (fieryhenry agreed on 2026-11-09); the first live run (D68) and the rebuild with the `f48d1eb` names (D71) are applied. The scheduled update workflow in the public repo has not run yet (FIRST_RUN_CHECKLIST).
- Four held pairs, 14.3 to 14.4, wait for Andrew's review (HUMAN_VERIFICATION step 4).
- Report format 9 (delta audit 2, `99eaaa9`) fixes the date sentence that D69 left open and names both sources in a mixed pair; the committed reports change at the next full live rebuild, which must run before tagging.
- Delta audit 2 open items: the EN 12.0.0 folder stamp (minor 7), four scheduled Forgejo reads a day across the suite (minor 8, for Andrew), and skipping runs when the live commit has not moved (minor 9).
- Stand-in unit files and rows above the form count: proposals Q18 and Q19, for Andrew (Q18 follows bc-dataset D-61, which also waits for him).
- bc-dataset's delta audit of its changes since `b584f08` ran on 2026-11-25 (its Audit 4, verdict ship) and changed none of the files vendored here; re-vendor from its first published release (Q16, MAINTAINING).

## Resume prompt at the end of Stage 2 (superseded: the current one is near the top)
Stage 2 is complete. Start Stage 3 with its own audit prompt in a fresh session.
