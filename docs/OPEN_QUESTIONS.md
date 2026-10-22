# OPEN QUESTIONS

Each item is UNKNOWN until sourced (CLAUDE.md A1, A4). "Blocked" means a host was unreachable from the Stage 1 sandbox (docs/RECON.md section 2), not that the answer does not exist.

| # | Question | Why it matters | Status | How to resolve |
|---|---|---|---|---|
| Q1 | Does the Forgejo BCData repo keep the same layout as the GitHub copy (`<version><region>/DataLocal`, `latest.txt`, one folder per region, old versions only in history)? | The fetch module and version mapping depend on it. | Blocked (Forgejo, Codeberg) | Rerun the Forgejo checks with open network, or have the first Actions run record the tree and fail closed on mismatch. |
| Q2 | Does Forgejo BCData have per-version commits for 15.x in all four regions, and are any versions skipped? | Coverage of the versions players care about now. | Blocked | Same as Q1. |
| Q3 | Licence or terms for BCData (any copy). | NOTICE status; whether committing derived diffs is acceptable to the maintainer. | None found in the GitHub copy's history (RECON 3.10). Forgejo blocked. | Check Forgejo repo for a licence; consider asking fieryhenry before launch (LAUNCH_CHECKLIST). |
| Q4 | Are the JP rows that copy `t_unit.csv` row 2 deliberate placeholders for unreleased enemies? Do other files have placeholders? | Parity counts and "added versus changed" labels. | Single-source (data inspection, RECON 3.6). Also seen 2026-10-22: in JP 11.9.0, `unit678.csv` to `unit680.csv` are copies of `unit001.csv` (one with a Shift_JIS comment) and get real rows in 11.10.0; no placeholder rule is applied to unit files. | bc-dataset recon; a second implementation's handling; human check on the wiki for the affected enemies. |
| Q5 | Which unsuffixed early folders (`11.7.1` to `12.1.0`) are EN? | Version history for EN before 12.2.0. | Single-source (commit messages) | Cross-check with `apk_list.json` or a wiki version page. |
| Q6 | Release dates per region per version, with citations. | Lag ledger and forecast. | Blocked (Miraheze, stores, APKMirror, archive.org). Fandom readable only via a summarizing tool, and the one page read had no citations. | Human fills `data/release_dates.yml` through the issue form, each with a URL; or rerun with Miraheze reachable. |
| Q7 | Is the Fandom wiki stale for non-unit content after 13.6, and is Miraheze the canonical wiki? | Where report pages link. | Blocked | Rerun with open network. |
| Q8 | Current versions: global 15.6 and JP 15.7 (October 2026 research)? | Staleness statement in README and parity header. | Blocked | Forgejo `latest.txt` or Miraheze version pages. |
| Q9 | Column meanings for any file. | Layer 2 labels and buff or nerf direction. | No independent pair of sources (RECON section 9) | bc-dataset registry (`registry/columns.yml`). |
| Q10 | Mapping from row index or file number to `unit_id`, `form`, `enemy_id`, `stage_id`. | Reports by ID and parity by entity type. | Single-source hints only (tbcml file numbering, BCU and tbcml `t_unit.csv` offset) | bc-dataset `docs/ID_SCHEME.md`. |
| Q11 | Which `resLocal` field is the name, per language and file. | Names in reports, names only. | Single-source (data inspection) | bc-dataset name sources. |
| Q12 | What the mass changes in `unitbuy.csv` (14.4.0 column 14; 12.0.0 column 50) mean. | Report wording only; layer 1 is fine without it. | Unknown | bc-dataset registry. Never guessed in reports. |
| Q13 | Are there name collisions or overlapping tools on GitHub for `bc-changes`, `bc-diff`, `bc-patchnotes`? | Findability, and whether to build at all. | Partial: none found in web search and owner-scoped checks; GitHub search blocked | Rerun GitHub repository search by name and description. |
| Q14 | What the Battle-Cats GitHub organization and godfat/battle-cats-rolls contain. | Overlap and credits. | Blocked (github.com org page 403, gitlab.com blocked) | Rerun with open network. |
| Q15 | Are server-side data changes (not shipped in an APK) relevant to "what changed"? | BCData captures APK local packs only (RECON 3.4). | Open | Decide scope: v1 covers APK data only and says so. |
