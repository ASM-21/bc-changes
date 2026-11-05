# DECISIONS

Choices made without asking, per CLAUDE.md section 0 (pick the conservative default and log it). Each one lists what Andrew can overrule. Evidence references point to docs/RECON.md.

## Stage 1 (2026-10-19 to 2026-10-21)

D1. Develop against the BCData GitHub copy; design the live run for Forgejo in Actions.
Forgejo (git.battlecatsmodding.org) and Codeberg were blocked in this sandbox (RECON section 2). The GitHub copy at `ce139aa` holds history from 2022-07-27 to 2025-11-06 in four regions (RECON 3.4, 3.5). CLAUDE.md A10 allows a GitHub mirror as the second source. The first live run against Forgejo happens in GitHub Actions and must be designed so that a failed or surprising first run changes nothing. The Forgejo layout is not assumed to match the GitHub copy; the fetch module must check it (`latest.txt` format, folder naming) and fail closed on mismatch.

D2. A data version is `(region, folder version)`, identified by the folder name, never by the commit message.
Commit messages are wrong in at least two cases (RECON 3.4). Unsuffixed early folders (`11.7.1` to `12.1.0`) are mapped to `en` with status `single-source` (commit messages only), recorded as a mapping table in docs/UPSTREAM.md rather than inferred in code.

D3. When one version has several commits, use the last commit in which the folder exists, and diff the earlier trees against it after normalization.
Observed repeat commits were line-ending or padding rewrites or split uploads (RECON 3.4). If normalized content differs between commits of one version, the pipeline opens an anomaly issue and does not publish a diff for pairs touching that version until a human marks which tree is canonical.

D4. Appended columns are a recognized change type, not a format break. (Departs from spec section 5; Andrew to confirm.)
`t_unit.csv` gained columns five times in EN history and rows within one file can differ in length (RECON 3.7). Proposed rule: if every old column keeps its index and only trailing columns are added, report a `columns_appended` event for the file and diff the shared columns normally; new columns are listed as added with their values. Any other column change (columns removed, or old values shifted to new indexes, detected by a high share of rows changing in a pattern consistent with a shift) remains a format change and fails closed as the spec says. Conservative fallback if Andrew rejects this: keep the spec rule and accept that those pairs are not published.

D5. Two diff modes chosen per file family from a vendored, reviewed list.
Entity tables keyed by row (`t_unit.csv` with a 2-row header offset, `unitbuy.csv`, `unitlevel.csv`, and similar) and per-entity files (`unitNNN.csv`, key = file name + row) use keyed diffs (RECON 3.6). List-like files (`stage*.csv`, `MapStageData*.csv`) have no row identity; for them layer 1 reports a positional diff and also flags "rows inserted or removed, later rows shifted" when the row count changes, instead of claiming many independent value changes. The reports never interpret list-file rows. The file-family table is data, cited to RECON, and any file not in it gets the conservative positional mode with no labels.

D6. The changed-share gate opens an issue and holds the pair; it does not discard it. (Clarifies spec section 8; Andrew to confirm.)
Real releases change most rows of a file (788 of 799 rows of `unitbuy.csv` in 14.3.0 to 14.4.0, RECON 3.8). Rule: above the threshold, the pair is built but not published; an issue is opened; a maintainer adds an entry to an `accepted_mass_changes` list (file, pair, reviewer, reason) to release it. This keeps "fail closed" while not blocking real updates forever.

D7. Placeholder rows are reported, not hidden.
JP data contains rows that are exact copies of row 2 of `t_unit.csv` and later receive real values (RECON 3.6). Rows identical to the file's known placeholder pattern are tagged `placeholder_row` in layer 1, so a later fill shows as "filled placeholder", and parity does not count them as "in JP". The placeholder pattern itself is `single-source` (data inspection only) until bc-dataset or a second source confirms it. If it cannot be confirmed, the tag is shown as `unverified` with the raw evidence.

D8. Normalization before diffing.
Strip a UTF-8 BOM, convert CRLF to LF, strip trailing padding control bytes, drop text after `//` on DataLocal CSV lines, trim surrounding whitespace on each field, drop trailing empty fields and blank trailing lines (RECON 3.3). Numeric fields are compared as numbers only when both sides parse as integers; anything else compares as trimmed text. Each normalization step is a named, tested function so the audit can switch it off and see the effect.

D9. No layer 2 labels until bc-dataset's registry arrives.
No column meaning has two independent sources (RECON section 9). The vendored `labels/columns.json` starts empty with a PROVENANCE note explaining why. Every column is `col_<index>` with "meaning not confirmed". This is the spec's own fallback.

D10. No names in reports until bc-dataset's ID and name sources arrive.
Name files exist (RECON section 5), but the field layout and the file-number-to-ID mapping are single-source. Reports show file name and row index until then. Description text in `resLocal` is never read into outputs (CLAUDE.md section 3).

D11. Lag ledger ships empty with its validator and issue form; lag statistics hidden while n is below the minimum.
No release date could be read from a citable source in this sandbox (RECON section 8). `data/release_dates.yml` starts empty; `lag.json` reports n = 0 and no statistics; the forecast stays hidden (spec section 6, minimum n = 5). This is the spec's GO WITH CHANGES path for uncitable dates, applied provisionally because the hosts were blocked rather than shown to lack dates.

D12. Parity compares the newest JP and EN data versions available, and prints the staleness explanation and both commit dates on every claim (spec section 6). With the GitHub copy that means JP `15.0.0` against EN `14.7.0`, both from 2025, which the report header must say plainly.

D13. Sibling inputs: nothing to reconcile yet.
docs/inputs/bc-dataset/ is empty (RECON section 1). No differences between sibling output and the spec can be listed. This must be redone when bc-dataset's files are copied in.

D14. Name: keep `bc-changes`.
No collision found in the partial checks that could run (RECON section 7). GitHub repository search was unavailable, so this is provisional.

## Stage 2 (from 2026-10-21)

D15. Andrew's decisions on the Stage 1 report (2026-10-21): all seven recommended defaults accepted. D4 (appended columns are a change type) and D6 (mass changes are held, not failed) are confirmed. Stage 2 starts on the BCData GitHub copy; the blocked checks (Forgejo layout and licence, release dates, GitHub name search) are rerun before M3. No layer 2 labels and no names until bc-dataset's outputs exist. Parity stays in v1 with both data versions and dates on every claim. Andrew asks fieryhenry about BCData use before launch. The name stays bc-changes. This session runs M1 and M2 only.

D16. Only `DataLocal/` is compared. `resLocal*` holds localized text, including descriptions that must never be shipped (CLAUDE.md section 3), so it is never read. Names arrive later from bc-dataset (D10).

D17. Values that are not plain numbers are never printed. A scan of `14.7.0en/DataLocal` at `ce139aa` (2026-10-22) with the normalizer found no such values in the keyed families, but found Japanese text outside `//` comments in 5 `MapStageData*` files and odd tokens in 2 `stage*` files. Comparison uses the real values; output shows `[text]` in place of any value that is not a plain number. Conservative fallback for a fact we cannot see: the change is still reported, only its text is withheld.

D18. Numeric equality extends D8 to decimals: two plain numbers are equal when equal as decimals, so `010` and `10`, or `1.0` and `1`, are not a change (spec section 8, "numeric values that differ only by formatting"). A file whose rows all compare equal is unchanged even when its normalized hash differs.

D19. `//` comments are stripped from `.csv` files only. Other text files (`.json`, `.tsv`, `.preset`) are compared whole after BOM, padding and newline normalization, because `//` can be part of a value there (for example a URL). Files that are not UTF-8 are compared by raw bytes. All of these are file_only: counts and hashes, no values.

D20. Correction to RECON 3.6: `unitlevel.csv` is keyed by row in Battle Cats Ultimate (`PackData.java` L257-263 at `8920447`), but tbcml at `9bb62d9` does not read this file (`git grep`, 2026-10-22). Its key status in `labels/file_families.json` is single-source, not cross-checked.

D21. Outputs carry no wall-clock retrieval time, because the spec requires byte-identical outputs for the same input. Provenance is the repository URL, the full commit sha and the commit date of each side, which pin the exact bytes read.

D22. The lag output lives at `lag/lag.json` (the spec names the file but not its folder). The forecast's backtest is leave-one-out on the known pairs; the forecast is hidden when n is below 5 or the largest backtest error is above 7 days. The median is rounded half up to whole days for the prediction. Both limits are parameters and are printed in the output.

D23. Parity is grouped by file and row, not by entity type. Mapping files and rows to units, enemies and stages belongs to bc-dataset's ID scheme (D10, Andrew's decision 4). The grouping is added when bc-dataset's outputs arrive.

D24. Code lives in `src/bc_changes/` (spec section 10) and pytest finds it through `pythonpath`. The package is not installable yet; packaging and the CLI are M3. Writers that produce committed outputs use `tools/stable_json.py`, which exists only in a repo checkout; the pipeline always runs from a checkout.

D25. A keyed file whose row count shrinks, or whose widest row loses columns, is not an ordinary change. Rows removed from a keyed file hold the pair (like D6) because history shows rows only appended. Columns removed, or old values shifted to new indexes, is a format change: the pair fails and is not built (spec section 5).

D26. Removing `template_demo/` in M1 switches on the ship-check step in `.github/workflows/ci.yml`, which fails until M4 replaces the skeleton docs (README, ACCURACY, HUMAN_VERIFICATION, FIRST_RUN_CHECKLIST, LAUNCH_CHECKLIST, MAINTAINING, TAKEDOWN). The workflow is template code and is not changed. Nothing is pushed before M4, so CI never runs in that state. `make verify` passes after every milestone.

D27. Correction to RECON 3.8: in `unitbuy.csv` from EN 14.3.0 to 14.4.0, column 14 was not simply multiplied by 10. Small values were (1 became 10), but 1009 became 1000090 and 1930 became 1910000 (real sample in `fixtures/real/unitbuy_mass_change`, commits `824f872` and `04b9019`). The meaning stays UNKNOWN (Q12); the diff reports the values as they are.

D28. "Reordering rows does not show as change" (spec section 5) holds for files with an ID column. The reviewed BCData families have none: the row index is the identity (RECON 3.6), so in a keyed file a swap of two rows is reported as changed values, which is what the data says. In positional files a moved row is reported as a removed run and an inserted run, never as changed values. Tests: `tests/test_diff.py`.

D29. The mass-change gate (D6) counts rows of keyed files only, needs at least 20 rows in the old file, and holds the pair above 50% of rows changed. A row whose only change is values appended at the end is not counted, because the `columns_appended` event already explains it (EN 12.2.0 to 12.3.0 appended one column to all 642 rows of `t_unit.csv`). Positional files are not gated by share: their rows have no identity, and small stage files are often rewritten whole. The three limits are parameters of `build.Context`.

D30. The column-shift check (D4) looks for positive evidence: a wider row counts as shifted only when it equals the old row with columns inserted before the end. A widened row that also has real value changes is not a shift (JP 11.9.0 to 11.10.0: `unit678.csv` to `unit680.csv` were copies of `unit001.csv` and were filled with real, wider rows). The pair fails when more than half of the widened rows of a file are shifted.

D31. Committed real outputs wait for M3. In M2 the engine was run over the whole history of the GitHub copy in the session scratchpad (results in PROGRESS.md), but `changes/` and `parity/` keep their empty-but-valid state: publishing is the update workflow's job (spec section 4 item 6), ship-check limits data files outside `fixtures/`, `samples/` and `data/` to 256 KB, and the first real publish should come from the live upstream once Forgejo is checked. Two small real excerpts (25 and 5 lines of two files, bytes unchanged, with PROVENANCE.json) are committed under `fixtures/real/` for tests.

D32. Refinement of D3 after the full-history run: EN 12.3.0 has two DataLocal trees because the upload was split (commit `f1225ca` added 96 files, `41c08d1` the full 6678). An earlier tree is consistent with the final one when every file they share is equal after normalization and no file disappears; files that only the final tree has are the rest of the upload. Any other difference still fails every pair that touches the version.

D33. Refinement of D3: content is read from the folder's final DataLocal tree, but reports stamp the commit that first introduced that exact tree, with its date. "The last commit in which the folder exists" can be an unrelated later commit: for EN 14.7.0 it is `ce139aa` (2026-06-18, a README edit), while the data arrived in `f5303ad` (2025-10-21). The content is the same either way; the stamp is the honest upload date.

## Top-up after bc-dataset inputs (2026-10-23)

Inputs read: docs/inputs/bc-dataset/ (snapshot of bc-dataset at `17e5326`, Stage 2 complete, Stage 3 audit not finished; PROVENANCE.json lists each file's sha256). CLAUDE.md section 8 says these inputs win over the contract guesses. Every difference found is below.

D34. Orchestrator decision of 2026-10-22, under Andrew's instruction "keep going and dig deep to build everything and complete": the blocked checks (Forgejo layout and licence, release dates, GitHub name search) still cannot run from the sandbox, so M3 proceeds without them. The BCData GitHub copy is the source, the live Forgejo source is switched off by default (the same pattern bc-dataset uses under its decision D-2), and it stays off until Andrew has fieryhenry's answer and the blocked checks have been rerun. The release-date ledger ships empty (D11). The GitHub name search moves to docs/LAUNCH_CHECKLIST.md. This replaces the "M3 waits for the rerun" blocker in D15.

D35. The registry has no `confirmed` entry, so layer 2 applies no label. registry/columns.yml has 167 entries (120 columns, 47 abilities). Every one has registry `status: single-source` and suite label `verification: cross-checked`; its data dictionary defines `confirmed` as "two sources plus a passing wiki sample check", and no wiki check is recorded yet. Spec section 5 applies labels only for `confirmed`, so every column stays `col_<index>`. `labels/columns.json` now vendors the 79 registry columns that name a DataLocal file and a single raw index (t_unit 30, unitNNN 26, unitbuy 3, unitlevel 20), each with its registry status, so a later re-vendor switches a label on as soon as bc-dataset confirms it. Abilities and derived columns are not vendored: they are not single raw columns.

D36. Direction from the registry's `higher_is_better`, which takes the values `true`, `false` and `neutral` (not a boolean as M1 assumed): `true` and `false` give buff or nerf, `neutral` gives `neutral` for any change, anything else gives `unknown`. A confirmed column whose bc-dataset transform is not `raw` (`x2` or `flag`) would get the label `<name>_raw`, because diffs show raw values. Neither rule fires today (D35).

D37. IDs follow bc-dataset's docs/ID_SCHEME.md. `unit_id` is the number in `unitNNN.csv` minus 1 and `form` is the row index of that file (both cross-checked there). `enemy_id` is the `t_unit.csv` row after its 2 header lines; this repo counts row indexes from 0 over every line, so `enemy_id = row_index - 2`, and rows 0 and 1 belong to no enemy. `unitbuy.csv` and `unitlevel.csv` rows are `unit_id` (registry meaning text "row = unit_id"; Battle Cats Ultimate `pack/PackData.java` L224-263 at `8920447`; nyanko `data/src/cat/unit/unitbuy.rs` L479-513 and `unitlevel.rs` L85-110 at `9597acb`, read 2026-10-23: "A line's position in the file is that unit's identifier"). Difference from spec section 4 item 3: bc-dataset defines no `stage_id` (its OQ-7), so stage and map files are never grouped by stage; parity by entity covers units, forms and enemies only.

D38. Row-key sources updated from the same reading: `unitlevel` goes from single-source to cross-checked (Battle Cats Ultimate and nyanko); `unitbuy`, `t_unit` (nyanko `HEADER_LINES = 2`, `data/src/enemy/unit/t_unit.rs` L10) and `unit_stats` (nyanko `unitid.rs` L12-13, "each row describes one form in ascending order") gain nyanko as a source. Caveat kept from bc-dataset's RECON: nyanko may have learned from Battle Cats Ultimate; that was not checked.

D39. Names come only from bc-dataset's `names` table, names only. The table is not in docs/inputs/ (only a 20-row sample is), so the names slice is read from the dev-only dry-run release zips listed in docs/inputs/bc-dataset/PROVENANCE.json (sha256 checked) and vendored as `labels/names/<region>.json` with its own provenance: bc-dataset commit `17e5326`, zip sha256, not published, not audited. The zips are never committed. Names exist only for the newest version per region (en 14.7.0, jp 15.0.0, kr 14.7.0, tw 14.7.0). ID_SCHEME says IDs never change across versions, so a name is shown for its ID in every pair, and every report says which version the names come from. A name that changed between versions would show the newer one; that is a known limit. Name status: registry single-source, suite label cross-checked (JP names compared with battlecatsinfo by bc-dataset); reports print that status. bc-dataset drops empty, repeated, digit-only and placeholder (ダミー) names, so some forms have no name.

D40. Contract field name: the data-version block of every output (`from`, `to`, `ahead`, `behind`) uses `game_version`, the name CLAUDE.md section 8 and bc-dataset use, instead of `version`. Nothing has been published, so schema_version stays 1.0.0.

D41. Forgejo layout differs from the working assumption in D1. bc-dataset's RECON (section 3b) reports, as leads: top-level `game_data/`, `metadata.json`, tags and tar.xz releases per region and version; and as S1 for what it claims, thasmin/bcplanner's `scripts/game-data/README.md` at `128e2b2` describes `game_data/<lang>/<version>/DataLocal/`. It also reports (lead) a robots.txt that disallows raw files, archives, release downloads, the API and source views for all user agents. Consequences: the history walker reads `<version><region>` folders only and would find none on Forgejo, so it fails closed there; no Forgejo adapter is built in v1; switching Forgejo on needs the Q1 to Q3 rerun, a reading of the exact robots.txt and terms, and fieryhenry's answer (D34). Not a stop condition: the source in use is the GitHub copy, read with git.

D42. docs/inputs/bc-dataset/LATEST.json agrees with this repo's recon: en 14.7.0, jp 15.0.0, kr 14.7.0, tw 14.7.0, all from `ce139aa`. No bc-dataset release is published yet (`asset_url` null), which is why the vendored slices point at a commit, not a tag. When bc-dataset publishes, re-vendor from the release asset (docs/MAINTAINING.md).

D43. Version facts from bc-dataset's RECON: JP 15.7.1 and TW 15.5 per battlecatsinfo `data/config.json` at `4baf8c1b` (single-source, read by bc-dataset, not re-read here); EN and KR current versions unverified. Used only to say how far behind the GitHub copy is, with that status.

D44. Checked for agreement: bc-dataset says commit `f5303ad` added `14.7.2jp`; this repo's RECON 3.9 compared `14.7.0jp` from `1aea13d`. Both are true (`git ls-tree`, 2026-10-23): JP had 14.7.0 then 14.7.2 before 15.0.0. No change needed.

D45. Placeholder rows (Q4): the inputs neither confirm nor refute the `t_unit.csv` row-2 copy pattern. bc-dataset drops the placeholder name ダミー from names, which is a rule about names, not rows. The row rule stays single-source.

D46. Mass-change columns (Q12): in the registry, `unitbuy.csv` index 50 is `max_level` (single-source, not confirmed), so it stays `col_50`; index 14 is in the registry's `not_published` list with no meaning, so it stays UNKNOWN.

D47. No stop condition is triggered by the inputs: the source needs no secret or login, nothing is bypassed, no licence or terms evidence forbids the planned use of the GitHub copy, and the facts the tool needs (row keys, IDs) are sourced. The Forgejo robots.txt lead (D41) concerns a source that stays off.

## M3 delivery (2026-10-23)

D48. The package is installable (`[build-system]` with setuptools, `package = true` in uv) so `bc-changes` is a command and `pip install git+https://github.com/ASM-21/bc-changes@<tag>` works. uv.lock changed only in marking the project editable. Commands still run from a checkout, because they read labels/ and data/ and write through tools/stable_json.py (D24); the CLI says so when run elsewhere.

D49. Report size. 89 of the 108 real JSON reports from M2 were over the 256 KB data-file limit in tools/ship_check.toml. The limit was not raised; the outputs were reshaped. (1) Each pair's JSON keeps the summary, content and one entry per file with counts and hashes; row-level records go to `changes/<region>/<pair>/<file>.jsonl`, split into numbered parts below 192 KB. (2) A list (positional) file added or removed as a whole keeps only row counts and hashes (`values_withheld`): its rows would be a copy of the upstream file, not a diff (CLAUDE.md section 3). This was 18 MB of the M2 output. (3) A pair whose report JSON would pass 248 KB fails with key `too-large/...` instead of being written. Result on the real history: no data file over 256 KB, about 12 MB of git objects.

D50. Appended columns are summarized per column: the most common value (ties: the smallest text), how many rows gained the column, and how many hold that value. Only rows with another value stay listed as cells. This is lossless and removes most of the 13.7.0 bulk (2802 cells in `t_unit.csv`, nearly all appended zeros).

D51. Every detail file starts with a header record carrying `schema_version`, the file name and the part number, so every output carries its schema version without repeating it on every line.

D52. The pipeline is incremental. A pair is rebuilt only when it is new, when either side's stamped commit changed, or when an input fingerprint changed (file families, registry slice, names slice, accepted mass changes, folder aliases, and a REPORT_FORMAT number in the code). A held or failed rebuild of a pair already published keeps the published files and records the failure key next to them (CLAUDE.md A7). Upstream is read from a blobless clone (`--filter=blob:none`), not a shallow one, because old versions exist only in history (RECON 3.2); git fetches only the file contents a build reads.

D53. Parity names come from the ahead region's names file, in its language (JP names for JP-only content), because the behind region by definition lacks names for that content.

D54. The site is plain HTML, CSS and one ES module in `site/`, served by GitHub Pages from the repository root (branch deploy, `.nojekyll`), so it reads `../changes/`, `../parity/` and `../labels/names/` from its own origin with no copy step. The list of all reports, the parity summary and the lag summary are written into site/index.html by the pipeline, so they work without JavaScript. Turning Pages on is a launch-checklist item.

D55. The update workflow refreshes claim markers (`tools/claims.py --write`) before `make verify`, so new outputs do not fail the docs check, and commits outputs, README and docs as the GitHub Actions bot only when something changed. Held or failed pairs become one issue each through `bc-changes issues`; a failed run opens one `pipeline:update` issue.

D56. Supersedes D31: the real outputs of the whole GitHub-copy history (at `ce139aa`) are committed, built locally with the same command the workflow runs. Under D34 the GitHub copy is the source, so there is no later "live" first publish to wait for. The workflow's first run should find nothing to rebuild (FIRST_RUN_CHECKLIST).

D57. Wiki cross-check templates (spec section 9) are three pairs from the history that exists here: EN 14.6.0 to 14.7.0, JP 14.7.2 to 15.0.0, EN 13.6.3 to 13.7.0. The spec's suggestion of 15.6 is outside the GitHub copy. The templates ship with status `template`; the harness skips them until a human fills them from the wiki.

D58. Partial rerun of the blocked checks (RECON section 11): the Forgejo robots.txt is Forgejo's default and disallows the web paths for raw files, source views, commits, tags, branches, archives, release downloads and the API, but does not list git's clone and fetch paths; the GitHub name search found no collision for bc-changes, bc-diff or bc-patchnotes. Neither changes a decision: the Forgejo layout and licence are still unread and fieryhenry has not been asked, so the live source stays off (D34); the name stays bc-changes (D14). The GitHub search item in LAUNCH_CHECKLIST is marked done with the date.

## After the Stage 3 audit (2026-10-31)

D59. Independence of sources (audit MAJ-5). Andrew's decision of 2026-10-31, for the whole suite: when two sources agree but their independence is not shown, the label is `cross-checked*` until the second source confirms it worked independently. Status values stay the four of CLAUDE.md A3; a boolean `independence_unproven` (`key_independence_unproven` in `labels/file_families.json` and in each report's file entries) marks the starred case, as bc-dataset and bc-calc do. Applied here: (1) tbcml's README credits Battle Cats Ultimate "for what some of the numbers mean in various csvs", so the two are not independent and count as one source; (2) nyanko does not count as a source (Andrew's decision for bc-dataset, its D-29, applied here too). So the row-key rules for `t_unit.csv`, `unitbuy.csv`, `unitNNN.csv` (Battle Cats Ultimate with tbcml) and `unitlevel.csv` (Battle Cats Ultimate with nyanko) are `single-source`, not `cross-checked`. This supersedes the statuses in D20 and D38. Nothing in the diffs changes; only labels. The four ID rows of docs/ACCURACY.md, which cite bc-dataset's ID scheme, wait for bc-dataset's own labels under the same rule (re-vendor when its new outputs arrive).

D60. (Superseded by D63.) Whole keyed files added or removed (audit minor 3; conservative default, reversible, for Andrew to confirm). A keyed file added or removed as a whole (in practice a new `unitNNN.csv`) keeps only row count, widest row and hash, with `values_withheld` set, the way D49 does for whole list files. Listing every row of a new unit file is a copy of that file in numbers, not a diff. Rows added inside a file that exists in both versions (new rows of `t_unit.csv`, `unitbuy.csv`, `unitlevel.csv`, or a new form row of a unit file) keep their values. New units and their names are still listed under new content. Summary `rows_added` and `rows_removed` now count only listed rows. To reverse: remove the withholding branch in `diff._keyed` and raise REPORT_FORMAT. Test: `tests/test_diff.py::test_whole_keyed_file_added_keeps_counts_not_values`.

D61. A vendor run that changes nothing keeps the old `vendored_on` date (audit minor 4). Before, a no-op `bc-changes vendor` rewrote the date, which is part of the build fingerprint, so the next build rebuilt all pairs. Now the date is replaced only when other content changed. Test: `tests/test_m3.py::test_vendor_noop_keeps_date`.

D62. The ID rows follow bc-dataset's own labels (audit MAJ-5, second half). bc-dataset at `04eb5bc` (after its audits; its D-29 and D-41) applies Andrew's independence rule itself: `unit_id` is cross-checked with `independence_unproven: true` (Battle Cats Ultimate and battlecatsinfo), `form` and `enemy_id` are single-source, its `unitbuy.csv` columns read by row are cross-checked* and its `unitlevel.csv` columns single-source. Rule here: an ID row takes bc-dataset's label as is; cross-checked with `independence_unproven` becomes cross-checked*; single-source stays single-source. The old row "unitbuy.csv and unitlevel.csv row is unit_id" is split in two because the two files now have different labels. The entity rules in `labels/file_families.json` carry the same status and an `independence_unproven` flag; a rule that uses two IDs (`unitNNN.csv`: `unit_id` and `form`) takes the lower one. `labels/columns.json` now carries `independence_unproven` per entry. bc-dataset's new stage names are skipped when vendoring: stage files are still not grouped by `stage_id` here, which is possible now that bc-dataset defines one (later work, not v1 scope). The names slices record `audited: true`, from the input's `source_status`.

D63. Supersedes D60. Andrew's decision of 2026-11-02: a brand-new keyed file (a new `unitNNN.csv`) shows its values in the diff as plain numbers, like any added row. Numbers are facts, and the diff is the product; bc-dataset still publishes the labeled tables. So a keyed file added or removed whole lists every row with its values again (`values_withheld` stays null), and summary `rows_added` and `rows_removed` include those rows. Whole list (stage and map) files keep counts and hashes only (D49, unchanged). Applied to removed files too, for symmetry with added ones (the behaviour before D60). Test: `tests/test_diff.py::test_whole_keyed_file_added_lists_its_values`.

D64. battlecatsinfo is not a second source. Its main developer said on https://github.com/battlecatsinfo/battlecatsinfo.github.io/issues/50 that most formulas were referenced from Battle Cats Ultimate early on. Under Andrew's rule of 2026-10-31 (D59), agreement between Battle Cats Ultimate and battlecatsinfo is one source. bc-dataset at `b584f08` (its D-53) relabels every column single-source and keeps battlecatsinfo as a consistency check. Following D62, the ID rows take bc-dataset's labels: `unit_id` and "`unitbuy.csv` row is `unit_id`" go from cross-checked* to single-source, and so do the matching entity rules in `labels/file_families.json`. No row of docs/ACCURACY.md is cross-checked or cross-checked* any more. The re-vendored registry slice now holds 97 columns (bc-dataset added registry entries), none confirmed, so no label is applied and no diff value changes.

## Inherited from bc-template

Made while building the template, 2026-10-19 to 2026-10-21.

1. Lockfile tool: uv (0.11.32 was installed), not pip-tools. uv.lock pins every package with hashes and `uv run --frozen` uses it as is. CI installs the same uv version.
2. Resolution cut-off: `exclude-newer = "2026-10-05T00:00:00Z"` in pyproject.toml, about two weeks before the lock was made, so no package released in the last two weeks is used. This picked Pillow 12.3.0, not 13.0.0 (released 2026-10-16).
3. Template packages live in dependency groups (`tools`, `dev`), not in `[project] dependencies`, so a tool installed with pip from a git tag does not pull in Pillow or pytest.
4. Font: Pillow's embedded Aileron Regular through `ImageFont.load_default(size=...)` instead of a vendored font file. Licence CC0 1.0, recorded in NOTICE as single-source. It covers printable ASCII only, so the preview tool refuses other characters.
5. The social preview check compares decoded pixels, not PNG bytes, because PNG compression can differ between builds of zlib while the pixels do not.
6. The committed social preview sits at `.github/social-preview.png`, the one image path ship-check allows.
7. `make claims` writes claim markers and then lints numbers; `make verify` runs the claims check only. Markers inside code spans and code blocks are documentation, not markers. docs/inputs/ is not scanned by the claims or examples tools, because it holds copies of other repos' docs.
8. `--lint-numbers` also skips console example blocks (their output is checked by `make examples`) and docs/DATA_DICTIONARY.md (generated from schemas). Dates such as 2026-10-19 are reported, since a date is a claim too.
9. caveats.txt sits at the repo root. A caveat marker found in the docs but not listed there is a warning, not a failure.
10. Console examples: `exit=N` applies to the last command of a block; earlier commands must exit 0. stdout and stderr are compared together. The runner also enforces the "do not modify tracked files" rule by comparing `git diff` before and after.
11. Schema validation requires every schema to declare Draft 2020-12 and a `schema_version` property, and YAML timestamps are read as strings so YAML and JSON behave the same. A MAP.yml pattern that matches no files is a warning, so empty-but-valid outputs do not fail.
12. The data dictionary also requires a top-level `title` and `description` on each schema, and walks nested objects, array items, `$defs`, `anyOf` and `oneOf`.
13. stable_json writes two-space indented JSON with `", "` and `": "` separators (compact separators for JSONL), floats in Python's shortest round-trip form, -0.0 as 0.0, and refuses NaN and Infinity.
14. polite_http retries only network errors and HTTP 5xx; any other 4xx fails at once without retry, and 403 and 429 raise StopFetching. The duplicate-URL guard counts a URL as fetched even when the fetch fails, so a caller cannot loop on it.
15. gh_issue uses the REST API through urllib, not the `gh` CLI, so it needs nothing but Python and GITHUB_TOKEN. It lists issues with `state=all` and ignores labels when searching, so removing a label never causes a duplicate. A closed issue with the same key is reopened rather than duplicated. It sends `Accept: application/vnd.github+json` and no API version header, so the API default version applies.
16. gh_issue tests use hand-written issue lists (`SYNTHETIC_issues.json`) in the shape of the REST API response, not recorded responses: the GitHub REST API answered HTTP 403 from this sandbox for repositories not attached to the session.
17. site_offline_check flags every absolute URL string in JavaScript, not only those passed to fetch and similar calls, because a string can reach `img.src` or similar. Namespace URIs go in the allow-list. `<link>` tags whose rel is only canonical, alternate, author, license or me are not loads and are allowed.
18. Keepalive measures the committer date of the newest commit, commits only when it is strictly more than 45 days old, and the workflow pushes. It commits as `github-actions[bot]` with the address shown in the actions/checkout README at the pinned commit.
19. ship-check allows two commit author addresses: Andrew's noreply address from CLAUDE.md and the GitHub Actions bot address, because the keepalive and "commit only when output changed" pipelines commit as the bot. This is wider than "only the noreply address in CLAUDE.md"; tools/ship_check.toml is the one place to narrow it.
20. ship-check limits: data files up to 256 KB outside folders named fixtures, samples or data (any depth). Its files are tracked files plus untracked files that are not ignored. It fails outside a git checkout, since commit authors cannot be checked there. It also checks that CITATION.cff matches project.json, so a renamed repo cannot keep the template's citation.
21. Demo files outside `template_demo/` (one schema, one claim producer, one doc page) all carry template_demo in their names, so ship-check catches any that M1 forgets.
22. Every listed doc in docs/ starts as a skeleton, including TAKEDOWN.md, which already holds real text and only needs review. Exceptions: docs/DATA_DICTIONARY.md is generated and has no marker, and docs/PROGRESS.md has the marker on its second line because CLAUDE.md section 0 requires its first line to be `Status: ...`.
23. CI does not use actions/setup-node. `make test` runs `node --test` when node is on PATH, skips it with a note when node is missing and no JavaScript tests exist, and fails when JavaScript tests exist without node.
24. The keepalive workflow pushes to `GITHUB_REF`, which for a scheduled run is the default branch per the GitHub docs. The schedule event has no webhook payload, so `github.event.repository` is not used.
25. The issue form's region dropdown lists only the suite's region codes (en, jp, kr, tw) and "not sure", without naming countries, so it states no game fact.
26. The two tests that run ship-check on a copy of the real template (fails untouched, passes once finished) run only while TEMPLATE_README.md exists, that is, only in bc-template. In a tool repo they skip, so placeholder or skeleton rules do not fail `make verify` in the middle of Stage 2; the repo meets ship-check for real at M4. The start-a-repo commands in TEMPLATE_README.md were tested end to end on 2026-10-21 in a scratch folder: `make verify` passed in the new repo, with these two tests skipped.
