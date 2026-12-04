# Accuracy

How far each output of this tool can be trusted (CLAUDE.md A3). Evidence for every row is in [RECON.md](RECON.md) and [DECISIONS.md](DECISIONS.md). The independent audit (Stage 3) ran on 2026-10-30 and 2026-10-31; its findings, its 20-record re-derivation and its sensitivity runs are in [AUDIT.md](AUDIT.md). The 5-record self-check at the end of this page is the builder's, not the audit.

## Status table

| Rule or output | Status | Basis | Source | Shown |
|---|---|---|---|---|
| Values in a diff are the values in the upstream files after normalization | single-source | derived | BCData at the stamped commits: the GitHub copy for older versions, the Forgejo repository for newer ones (RECON 3, D67) | yes |
| A data version is the upstream folder name, not the commit message | single-source | source | BCData history (RECON 3.4, D2) | yes |
| Unsuffixed early folders are EN | single-source | source | commit messages only (data/folder_aliases.yml) | yes |
| Normalization (BOM, line endings, padding, `//` comments, spaces, trailing empties) removes formatting only | single-source | derived | data inspection; Battle Cats Ultimate strips `//` (RECON 3.3, 3.6) | yes |
| `t_unit.csv` rows are keyed by position after 2 header lines | single-source | source | Battle Cats Ultimate; tbcml credits it for CSV meanings, so not independent; nyanko not counted (D59) | yes |
| `unitbuy.csv` rows are keyed by position | single-source | source | Battle Cats Ultimate; tbcml not independent of it; nyanko not counted (D59) | yes |
| `unitlevel.csv` rows are keyed by position | single-source | source | Battle Cats Ultimate; nyanko not counted (D59) | yes |
| `unitNNN.csv` has one row per form | single-source | source | Battle Cats Ultimate; tbcml not independent of it; nyanko not counted (D59) | yes |
| Stage and map files are lists with no row identity | single-source | source | data inspection (D5) | yes |
| A row that copies `t_unit.csv` row 2 is a placeholder | single-source | derived | data inspection (D7, Q4) | yes, tagged |
| `unit_id` is the number in `unitNNN.csv` minus 1 | single-source | source | bc-dataset ID_SCHEME at `f48d1eb`: Battle Cats Ultimate; battlecatsinfo agrees but took its formulas from it, so it is a consistency check, not a second source (D37, D64) | yes |
| `form` is the row of `unitNNN.csv` | single-source | source | bc-dataset ID_SCHEME at `f48d1eb`: Battle Cats Ultimate only (D37, D62, D64) | yes |
| A unit's listed forms: cell 2 of its `nyankoPictureBookData.csv` row, at most its file's rows; a row above that is not a form | single-source | derived | bc-dataset ID_SCHEME at `f48d1eb` (its D-60, D-66): BCSFE-Python reads that cell as the unit's number of forms; on the raw EN, KR and TW 14.7.0 and JP 15.0.0 folders every count agrees with bc-dataset's own code (D74). The wiki's unit pages agree for EN units 222 to 225 at 13.7.0; for EN units 111 and 517 the wiki lists True Forms the count leaves out (open, D83) | yes |
| A stand-in unit: its listed forms repeat the Cat's published values and it has no name; not a new unit | single-source | derived | bc-dataset ID_SCHEME at `f48d1eb` (its D-61, D-66); same stand-ins as bc-dataset's code on those folders; the wiki agrees for JP 740 (D73) and for JP 810 filled at 15.0.0 (D83). The name half is checked at the newest version only (D39) | yes, tagged |
| `enemy_id` is the `t_unit.csv` row minus 2 | single-source | source | bc-dataset ID_SCHEME at `f48d1eb`: Battle Cats Ultimate only (D37, D62, D64) | yes |
| `unitbuy.csv` row is `unit_id` | single-source | source | bc-dataset registry at `f48d1eb`: its `unitbuy.csv` columns, read by row, are single-source (D37, D64) | yes |
| `unitlevel.csv` row is `unit_id` | single-source | source | bc-dataset registry at `f48d1eb`: its `unitlevel.csv` columns are single-source (D37, D62, D64) | yes |
| Unit and enemy names | single-source | source | bc-dataset names table at `f48d1eb`: registry status and label both single-source (D39, D64, D70) | yes, with status |
| Column meanings with a passing wiki sample (layer 2): <!-- claim:starred-label-columns -->`unitNNN.csv` columns 0, 1, 2, 3, 4, 5, 6, 7 and 13; `t_unit.csv` columns 0, 1, 2, 3, 5, 6 and 12<!-- /claim --> | cross-checked* | source | bc-dataset registry at `f48d1eb`: Battle Cats Ultimate and a recorded wiki sample agree; the wiki has not been shown to work independently of Battle Cats Ultimate, so `independence_unproven` is true (bc-dataset D-54 to D-56; D70). Its registry status stays single-source, not `confirmed` | no: `col_<index>`, because only `confirmed` meanings are applied (D35) |
| Other column meanings (layer 2) | single-source | source | bc-dataset registry at `f48d1eb`: one source, no entry `confirmed` (D35, D70) | no: `col_<index>` |
| Buff or nerf direction | single-source | derived | depends on column meanings (D36) | no: `unknown` |
| Commit dates are upload dates, not release dates | single-source | source | git history (D33); for live versions the date is that of the commit read, labeled as such (D67) | yes, labeled |
| Live versions continue the history: the live copy of the history's newest version has the same content | single-source | derived | git tree ids, or files compared after normalization; a difference fails the pair (D67) | yes, in changes/index.json |
| Parity: rows and files in JP data but not EN data | single-source | derived | the two newest folders (D12) | yes, with both versions and dates |
| Release dates (JP and EN, minor versions X.Y as X.Y.0) | single-source | source | one wiki page, Game_Updates revision 516670 (D66) | yes |
| JP to EN lag statistics | single-source | derived | from the cited dates; n is <!-- claim:lag-n -->32<!-- /claim --> (D66) | yes, with n |
| EN arrival forecast | unverified | modeled | hidden below n <!-- claim:lag-min-n -->5<!-- /claim --> or on a failed backtest (D22); now <!-- claim:lag-forecast -->hidden: Backtest failed: largest error 13 days is above the allowed 7 days.<!-- /claim --> | no |

Counts: <!-- claim:accuracy-counts -->verified-in-game 0, cross-checked 0, cross-checked* 1, single-source 25, unverified 1<!-- /claim -->.

## What the statuses mean

- verified-in-game: matches something a player saw in the game, stored as a file in tests/golden/. Nothing has this status yet.
- cross-checked: two independent sources agree.
- cross-checked*: two sources agree, but the second has not been shown to work independently of the first. Counted apart from cross-checked until it is shown (DECISIONS D59). In output files this is status `cross-checked` with `independence_unproven: true`.
- single-source: one source only. Shown, with its status.
- unverified: no source. Hidden.
- source: read directly from upstream. derived: a fixed computation from sources. modeled: a forecast or heuristic.

## Unverified items

Hidden:

- Forecast: `modeled`, hidden while n is below the minimum or its backtest fails. With the cited dates the backtest fails, so it stays hidden.

Release dates are no longer unverified: `data/release_dates.yml` has <!-- claim:release-date-entries -->65<!-- /claim --> entries from one wiki page (single-source). KR and TW have none.

## Known limits

<!-- caveat:accuracy-column-meanings -->No column meaning is applied. bc-dataset's registry has <!-- claim:vendored-label-count -->97<!-- /claim --> entries for the files compared here, all with registry status `single-source`. For <!-- claim:starred-label-count -->16<!-- /claim --> of them a wiki sample is recorded and agrees with Battle Cats Ultimate, so bc-dataset labels them cross-checked* (`verification: cross-checked`, `independence_unproven: true` in `labels/columns.json`). They are still not `confirmed`, because the wiki has not been shown to work independently of Battle Cats Ultimate, and only `confirmed` meanings are applied. Until then a changed value says which column changed, not what it is.

<!-- caveat:accuracy-names-newest -->Names are the newest version's names (<!-- claim:names-versions -->EN 15.6.1, JP 15.7.2, KR 15.6.1, TW 15.6.1<!-- /claim -->), shown for every older pair because IDs do not change. A unit renamed between versions shows its newer name. They come from bc-dataset at `f48d1eb`, after its audits, from a dry-run release that is not published yet. Each report says which names it uses; since the rebuild of 2026-11-19 every report uses these (D71). New units and enemies that bc-dataset has no name for in that region stay without a name.

<!-- caveat:accuracy-apk-only -->Only the data tables shipped in the app (`DataLocal`) are compared. Server-delivered changes, text files and assets are not.

<!-- caveat:accuracy-list-files -->Stage and map files have no row identity. Their changes are listed as runs of inserted, removed or replaced rows. A whole stage or map file added or removed is listed with its row count only, because its rows have no identity and would copy the upstream file (D49). A new unit's stats file is different: its rows are listed with their values, as numbers, like any added row (D63).

<!-- caveat:accuracy-held-pairs -->Pairs where one row-keyed file changed in more than half its rows are held until a maintainer reviews them by hand. They have no report: <!-- claim:held-pairs -->0<!-- /claim --> pairs are held now.

## Self-check (not the audit)

On 2026-10-29, five records were picked with a fixed random seed from the committed outputs and re-derived from the raw upstream files with `git show` and a plain line and comma split, without the tool's own normalizer:

| Record | Report | Raw files | Result |
|---|---|---|---|
| JP 13.1.1 to 13.2.0, `unitbuy.csv` row 674, column 27 (unit 674) | 0 to 1000000 | 0 to 1000000 | match |
| JP 11.9.0 to 11.10.0, `unitbuy.csv` row 635, column 19 (unit 635) | 0 to 10 | 0 to 10 | match |
| JP 14.0.0 to 14.1.0, `unit360.csv` row 3 added (unit 359 form 3) | values of the new row | same values; old file had 3 rows | match |
| JP 14.1.1 to 14.2.0, `unit546.csv` row 2, column 3 (unit 545 form 2) | 210 to 580 | 210 to 580 | match |
| Parity JP 15.0.0 versus EN 14.7.0, `unit499.csv` row 2, column 81 (unit 498 form 2) | JP none, EN 0 | JP row shorter, EN 0 | match |

All five match. This shows the plumbing reads the right file, row and column for these records. It says nothing about what the values mean, and it is not the independent audit, which re-derives at least 20 records and tries to break each claim.
