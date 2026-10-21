Status: STAGE 1 COMPLETE

# PROGRESS

Stage: 1 (recon). Milestone: none (Stage 2 not started).
Last session: 2026-10-19 to 2026-10-21 (UTC), interrupted once by a usage limit and a sandbox restart; resumed and finished.

## Done
- docs/RECON.md: reachability log, BCData layout and version mapping (GitHub copy at `ce139aa`), encoding scan, row-key evidence (BCU at `8920447`, tbcml at `9bb62d9`), seed checks, partial name check.
- docs/DECISIONS.md: D1 to D14.
- docs/OPEN_QUESTIONS.md: Q1 to Q15.
- docs/STAGE1_REPORT.md: verdict GO WITH CHANGES, with Forgejo, licence, release dates and GitHub search inconclusive (blocked).

## Next
- Andrew answers the seven decisions in docs/STAGE1_REPORT.md.
- Rerun the blocked checks (Forgejo, Codeberg, Miraheze, release dates, GitHub repository search) with open network before Stage 2 M3.
- Merge bc-template files (orchestrator), then Stage 2 M1.
- When bc-dataset finishes, copy its outputs to docs/inputs/bc-dataset/ and do the recheck list in STAGE1_REPORT.

## Blockers
- Hosts blocked in this sandbox (list in STAGE1_REPORT).
- bc-dataset outputs do not exist yet.

## Resume prompt
"Read CLAUDE.md, docs/SPEC.md, docs/PROGRESS.md, docs/STAGE1_REPORT.md and docs/DECISIONS.md. Andrew's decisions: <answers>. Start Stage 2 M1 for bc-changes."
