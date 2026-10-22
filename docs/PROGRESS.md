Status: STAGE 2 IN PROGRESS

# PROGRESS

Stage: 2 (build). Scope set by Andrew on 2026-10-21: M1 and M2 only in this session, then stop. M1 and M2 are done. **Next: M3 (delivery)**, which waits for the items under "Blockers".

## Done
- Stage 1: verdict GO WITH CHANGES (docs/STAGE1_REPORT.md). Andrew accepted all seven recommended defaults (DECISIONS D15).
- M1 contracts (2026-10-22): schemas for every output and input (change report, change index, parity, lag, release date ledger, accepted mass changes, folder aliases, file family table, column registry, golden case); docs/DATA_DICTIONARY.md generated; golden-test loader (tests/golden.py, tests/test_golden.py); claim producers (claims/bc_changes.py); empty-but-valid outputs (changes/index.json, lag/lag.json, labels/columns.json, data/release_dates.yml, data/accepted_mass_changes.yml); docs/UPSTREAM.md; template demo removed.
- M2 core (2026-10-22), in `src/bc_changes/`: `versions` (folder names, aliases, integer-tuple ordering), `normalize` (named steps, comments cut at byte level), `fetch` (first-parent history walk of a blobless clone, batched blob prefetch, folder snapshots), `key` (family table), `label` (confirmed-only labels, direction), `diff` (keyed, positional and file-only modes; appended-column events; removed or shifted columns as format changes; text masking), `build` (gates: repeat-commit content, format change, mass change, keyed row removal; accepted mass changes; deterministic writers), `report` (fixed Markdown templates with caps), `parity` (files, rows, same row different value, fixed staleness note), `lag` (stats with n, modeled forecast hidden below n 5 or on a failed backtest). Tests: SYNTHETIC data and a SYNTHETIC git repository for every spec section 8 edge case, plus two small real excerpts in fixtures/real/ with PROVENANCE.json. `make verify` passes (231 tests).
- Real-data run (2026-10-22, session scratchpad only, nothing committed; D31): the engine built every consecutive pair in the BCData GitHub copy at `ce139aa`. EN 33 pairs, JP 36, KR 22, TW 21: 108 published, 4 held (unitbuy.csv 98.6% of rows changed in the 14.4.0 update, all four regions), 0 failed, 0 schema-invalid. Parity JP 15.0.0 versus EN 14.7.0: 115 files only in JP, 25 rows only in JP, 1929 same-row differences. A second run over unchanged input rewrote no published file (only new or changed pairs). Findings from the run: D27, D30, D32, D33.

## Next: M3 (delivery)
- Update workflow (spec section 4 item 6): shallow, blobless fetch at run time, build new pairs only, commit only derived outputs, open one issue per failure key (held and failed pairs already carry keys), keep the last good output on failure.
- Output size: 89 of the 108 real JSON reports are over ship-check's 256 KB limit for data files outside fixtures/, samples/ and data/ (largest about 1.4 MB, 58 MB in total), mostly positional hunks and full rows of added files. M3 must choose (for example: move hunk rows and added-file rows to a per-pair detail file under an allowed folder, publish JSON as release assets, or compact rows) and log it in DECISIONS.
- CLI with `--help` and examples, packaging (D24: `src/` not installable yet; writers use tools/stable_json.py), static site in `site/`, the "Add a release date" issue form, and running parity and lag in the pipeline.
- Later milestone work already known: the crosscheck harness and empty `data/crosscheck/` templates (spec section 9), docs HOW_TO_READ_A_DIFF, PARITY, LAG, README, ACCURACY, HUMAN_VERIFICATION, FIRST_RUN_CHECKLIST, LAUNCH_CHECKLIST, MAINTAINING pipelines section (M4), and the 5-record self-check (M4, not the audit).

## Blockers (what M3 waits for)
- A rerun, with open network, of the checks blocked in Stage 1: the Forgejo BCData layout and licence (OPEN_QUESTIONS Q1 to Q3), citable release dates (Q6), and a real GitHub repository search for the name (Q13). Andrew's decision: M3 does not start before this rerun.
- Layer 2 labels and names wait for bc-dataset's outputs in docs/inputs/bc-dataset/ (registry/columns.yml, docs/ID_SCHEME.md, docs/RECON.md, LATEST.json). Until then every column is `col_<index>` and rows are file and row index.
- Andrew asks fieryhenry about BCData use before launch (D15).
- Note: ship-check fails until M4 replaces the skeleton docs (D26). Nothing is pushed before then.

## Resume prompt
After the blocked checks are rerun: "Read CLAUDE.md, docs/SPEC.md, docs/PROGRESS.md, docs/DECISIONS.md and docs/RECON.md (plus the rerun results). Run Stage 2 M3 for bc-changes, then M4." If this session's M1 and M2 prompt is resumed by mistake, there is nothing left to do in it.
