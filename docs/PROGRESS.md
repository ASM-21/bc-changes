Status: STAGE 2 IN PROGRESS

# PROGRESS

Stage: 2 (build). M1, M2 and M3 are done. **Next: M4 (docs and handoff).**

## Done
- Stage 1: verdict GO WITH CHANGES (docs/STAGE1_REPORT.md). Andrew accepted all seven recommended defaults (DECISIONS D15).
- M1 contracts (2026-10-22) and M2 core (2026-10-22): see git history and DECISIONS D16 to D33.
- Top-up recon after bc-dataset inputs (2026-10-23): every recheck item done; verdict still GO WITH CHANGES; DECISIONS D34 to D47; RECON section 10; STAGE1_REPORT "Top-up" section.
- M3 delivery (2026-10-23 to 2026-10-29), DECISIONS D48 to D57:
  - Layer 2: `labels/columns.json` vendors bc-dataset's registry slice (79 columns, none `confirmed`, so no label is applied).
  - IDs and names: entity rules from bc-dataset's ID scheme in `labels/file_families.json`; names from bc-dataset's names table in `labels/names/<region>.json`.
  - Outputs: per-pair report JSON plus per-file JSONL detail parts (no data file over 256 KB), Markdown reports with new content by ID and name, parity by entity, `changes/<region>/entities.json`, lag.
  - Pipeline: incremental `bc-changes build`, `fetch`, `diff`, `lag`, `vendor`, `crosscheck`, `issues`, `site`; `.github/workflows/update.yml`; "Add a release date" issue form; static site in `site/`.
  - Real outputs committed from the BCData GitHub copy at `ce139aa`: 108 pairs published, 4 held (unitbuy.csv mass change in 14.4.0, all regions), parity JP 15.0.0 versus EN 14.7.0. A second run rebuilds nothing.
  - `make verify` passes. `make ship-check` fails only on the 7 skeleton docs (M4).

## Next: M4 (docs and handoff)
README, docs/HOW_TO_READ_A_DIFF.md, docs/PARITY.md, docs/LAG.md, ACCURACY, HUMAN_VERIFICATION, FIRST_RUN_CHECKLIST, LAUNCH_CHECKLIST, MAINTAINING (pipeline sections), TAKEDOWN review, UPSTREAM update, NOTICE, CHANGELOG, CONTRIBUTING, ROADMAP; claims for README numbers; the 5-record self-check (not the audit); `make verify` and `make ship-check`.

## Blockers and open items
- Live Forgejo source stays off until Andrew has fieryhenry's answer and the blocked checks are rerun (D34, D41).
- bc-dataset's Stage 3 audit had not finished when its snapshot was copied (Q16). If it changes the registry, IDs or names, re-vendor and rebuild.

## Resume prompt
Paste the same Stage 2 prompt from the orchestrator in a new session; it starts from this file.
