Status: STAGE 2 IN PROGRESS
<!-- skeleton -->

# PROGRESS

Stage: 2 (build). Scope of this session, per Andrew (2026-10-21): M1 and M2 only. Current milestone: M2 (core). M1 done.

## Done
- Stage 1: verdict GO WITH CHANGES (docs/STAGE1_REPORT.md). Andrew accepted all seven recommended defaults (DECISIONS D15).
- M1 contracts (2026-10-22): schemas for change reports, the change index, parity, lag, the release date ledger, accepted mass changes, folder aliases, the file family table, the column registry and golden cases; docs/DATA_DICTIONARY.md regenerated; golden-test loader (tests/golden.py); claim producers (claims/bc_changes.py); empty-but-valid outputs (changes/index.json, lag/lag.json, labels/columns.json, data/release_dates.yml); docs/UPSTREAM.md started; template demo removed. `make verify` passes.

## Next
- M2 core: fetch (git history to snapshots), keyed and positional diff, gates, layer 2 labels, Markdown reports, parity, real-sample fixtures.

## Blockers
- None for M1 and M2. M3 waits for the rerun of the blocked checks (Forgejo layout and licence, release dates, GitHub name search).
- Labels and names wait for bc-dataset outputs in docs/inputs/bc-dataset/.

## Resume prompt
Paste the same Stage 2 prompt Andrew gave on 2026-10-21 (M1 and M2 only) in a new session.
