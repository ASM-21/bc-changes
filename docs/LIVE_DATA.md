# Live data from BCData on Forgejo

How bc-changes reads game versions newer than the GitHub copy from fieryhenry's BCData on his Forgejo, and the exact commands a GitHub Actions runner uses. Decision: DECISIONS D67.

Credit, in the words BCData's maintainer suggested: game data sourced from [BCData](https://git.battlecatsmodding.org/fieryhenry/BCData) which is hosted by [fieryhenry](https://codeberg.org/fieryhenry).

## Two sources, one history

- History: the GitHub copy of BCData (https://github.com/fieryhenry/BCData), every version up to its newest per region: EN, KR and TW 14.7.0, JP 15.0.0. Those reports are built from it, as before.
- Live: BCData on Forgejo (https://git.battlecatsmodding.org/fieryhenry/BCData), every version newer than that. Its folders are `game_data/<region>/<version>/DataLocal`.
- Where they meet: the live chain starts from the live copy of the history's newest version (EN 14.7.0, JP 15.0.0, ...). Before the first live pair is built, that folder is compared with the history's copy: equal git tree ids mean identical files; if the trees differ, the files are compared after normalization, and any real difference fails the pair (failure key `source-mismatch/...`) and opens an issue. Live versions at or below the history's newest are not used for pairs; they are only checked, and the result is listed in `changes/index.json` (`source.live.overlap`). bc-dataset found Forgejo's EN, KR and TW 14.7.0 identical to the GitHub copy.
- A pair is identified by the DataLocal tree ids of its two sides. When the live repository gets a new commit that does not change a version's files (for example a metadata update), nothing is rebuilt.
- Dates: a live fetch reads one commit with no history, so the date a report shows for a live version is the date of that commit, not when the folder was uploaded. Reports say so next to the date.

## What the fetch does, and does not do

- `bc-changes fetch --live`: one `git fetch --depth 1 --filter=blob:none` of one commit (HEAD unless `--commit` names a full commit id). This brings the commit and its trees, no file contents. The version folders are listed from those trees. latest.txt and metadata.json are not read.
- `bc-changes build --live`: two batched `git fetch` requests of exactly the file contents the run reads (DECISIONS D74). The first: files that differ between the two versions of a pair still to be built, the meeting-point check, and the parity pair when the parity report is rebuilt, plus the three files the form count and stand-in rules read on both sides of each of those pairs (`nyankoPictureBookData.csv`, `unitbuy.csv` and the Cat's `unit001.csv`). The second: unit files those rules need although they do not differ, read from the first batch (a unit whose picture book row changed; for parity, a unit whose `unitbuy.csv` or `unitlevel.csv` row differs). A file that is the same in many versions is fetched once. A run with nothing new to build fetches no file contents. Every other git call runs with lazy fetching switched off, so nothing else is requested. If a needed file is still missing after a batch, the run fails closed.
- The User-Agent is `bc-changes (+https://github.com/ASM-21/bc-changes)`. Nothing is retried. An HTTP 403 or 429 stops the run at once with exit code 4: do not rerun at once; wait at least a day.
- No web path is used: no raw, source view, archive, API or release URL. The host's robots.txt disallows those for every user agent; git's own fetch paths are not listed (RECON section 11). The GitLab mirror is not used: gitlab.com's robots.txt disallows the paths it sits on.
- Only `DataLocal/` is compared. `resLocal` text is never read.
- The scheduled workflow (`.github/workflows/update.yml`) runs once a day, at 17:41 UTC. bc-dataset, the suite's other tool that reads the Forgejo, runs once a day at 05:41 UTC, so the suite's scheduled reads total two a day, the most fieryhenry was told (DECISIONS D75). Runs started by hand come on top and are rare.

## Commands for GitHub Actions

The runner checks out this repo, installs uv 0.11.32 and Python 3.12, and runs the block below from the repo root. It keeps going after a failing step so its logs are always written, and ends with the exit codes in `$OUT/exit_codes.txt`. Exit codes: 0 done, 1 an expected error (the log says what to do), 3 some pairs were held or failed (normal: they are listed in problems.json), 4 the host answered 403 or 429.

```sh
git --version
uv sync --frozen
OUT=out/live-changes
mkdir -p "$OUT"
uv run --frozen bc-changes fetch --dest .cache/bcdata-github > "$OUT/fetch_history.log" 2>&1
echo "fetch_history $?" > "$OUT/exit_codes.txt"
uv run --frozen bc-changes fetch --live --dest .cache/bcdata-forgejo > "$OUT/fetch_live.log" 2>&1
echo "fetch_live $?" >> "$OUT/exit_codes.txt"
cp .cache/bcdata-forgejo/fetch_manifest.json "$OUT/fetch_manifest.json" 2>/dev/null
uv run --frozen bc-changes build --source .cache/bcdata-github --live .cache/bcdata-forgejo \
  --problems-out "$OUT/problems.json" > "$OUT/build.log" 2>&1
echo "build $?" >> "$OUT/exit_codes.txt"
uv run --frozen python tools/claims.py --write > "$OUT/claims.log" 2>&1
echo "claims $?" >> "$OUT/exit_codes.txt"
make verify > "$OUT/verify.log" 2>&1
echo "verify $?" >> "$OUT/exit_codes.txt"
uv run --frozen bc-changes crosscheck > "$OUT/crosscheck.log" 2>&1
echo "crosscheck $?" >> "$OUT/exit_codes.txt"
git status --porcelain > "$OUT/changed_files.txt"
du -sh changes parity > "$OUT/sizes.txt"
```

The runner has an optional `rebuild` input (off by default). Set, it adds `--rebuild` to the build line, so every pair is built again even when its content and inputs did not change, and it writes `$OUT/options.txt` (`rebuild=true`). Use it when a code fix changes outputs whose inputs stayed the same (D80, D82); a scheduled run never needs it.

The history pairs are already committed, so the build reuses them (they have the same content and inputs) and builds only the live pairs: EN 14.7.0 to 15.6.1 (including 15.1.1), JP 15.0.0 to 15.7.2, KR and TW 14.7.0 to 15.6.1, then the parity report for JP 15.7.2 versus EN 15.6.1.

Commit back: `changes/`, `parity/`, `lag/`, `site/index.html`, and the README and docs/ files whose claim markers the run rewrote (all derived), plus the `out/live-changes/` folder (logs, exit codes, fetch_manifest.json, problems.json, changed_files.txt, sizes.txt, and options.txt when the run set an option). None of it holds a raw file: reports hold derived diffs (values that changed, with their row and column) and the manifest lists the commit, folder names and tree ids. Do not commit `.cache/` (the two clones), and never any file from `game_data/`.

## After the run

- Read `problems.json`: held pairs (more than half the rows of a file changed) and failed pairs (format changes) each need the review in docs/MAINTAINING.md.
- Read `build.log` for format events: columns appended to `t_unit.csv` and the unit files are expected from bc-dataset's survey (110 to 111 cells at 15.0.0, 113 at 15.3.0; unit files up to 119). New columns stay `col_<index>` unless bc-dataset's registry labels them `confirmed`.
- `Map_option.csv` gained a column inside its rows at 15.1.0, 15.3.0 and 15.6.0 (survey, bc-dataset D-63). bc-changes compares it as a whole file (counts and hashes only, no values), so the moved columns do not show as false value changes.

## Runs

Each live run whose outputs were committed, newest first. The numbers are those of the run, at the time.

### 2026-11-27: run 46020929158, rebuild for the True Forms of D80

- Run: GitHub Actions run 46020929158 of `bcchanges-live.yml`, from this repo at `23a5f79`, with the commands above and the runner's new `rebuild` input set (`options.txt`: `rebuild=true`; suite runner `8850629`). Its files are in `out/live-changes/`, unchanged. Outputs committed in `38fa4d0` (DECISIONS D82). The previous run's files are in `851a0fd`.
- Why: delta audit 3 found 15 True Forms missing from four history reports, where the unit file changed only in its line endings; the code fix `65a2593` (D80) changes no input, so only a forced rebuild rewrites those reports.
- Source (`fetch_manifest.json`): BCData on Forgejo at the same commit `8644713249966c10a880e056c2f3e58fe21cd4a3`, retrieved 2026-11-27T15:00:28Z, the same 55 version folders (only `retrieved_utc` differs from the previous manifest). History: the GitHub copy at `ce139aa`. 3,018 file contents in two batches (2,780 and 238), as before.
- Exit codes: fetch_history 0, fetch_live 0, build 0, claims 0 (no marker rewritten), verify 0 (314 tests passed, 2 skipped), crosscheck 0 (the same three `ok_explained` lines). `problems.json` lists no issues.
- Built: 161 pairs, 0 reused: 161 published, 0 held; parity rebuilt. 8 output files changed, exactly those delta audit 3 predicted: `changes/en/12.0.0__12.1.0`, `changes/en/12.6.1__12.7.0`, `changes/kr/12.6.1__12.7.0` and `changes/tw/12.6.1__12.7.0`, each `.json` and `.md`. Parity, the index, the entity lists, README and the other docs are unchanged.
- Patch: sha256 `e26fc4f34bce68f11666f0562cfc556a4c971ef67e9418c8352b59fe0970b97a`, passed `git apply --check`, applied unchanged: 8 file diffs, 90 lines added, none removed, no deletion. `changed_files.txt` has 14 lines: those 8 files and 6 run files in `out/live-changes/` (5 changed, `options.txt` new), which the patch leaves out.
- What changed: each report JSON differs from the previous one only in `content.forms_added`, and each Markdown report only in new rows of "New forms of existing units". The 15 new entries are the ones D80 lists, form 2 each: EN 12.0.0 to 12.1.0 units 188 (Savior Mystica CC) and 506 (Nameless Eyewaltz CC); EN 12.6.1 to 12.7.0 unit 67 (Crystal Li'l Gau Gau); KR 12.6.1 to 12.7.0 units 26 and 66 to 69; TW 12.6.1 to 12.7.0 units 26, 66 to 69, 160 and 161. No form was lost. Forms added over all 161 reports: 380 (365 before); the history now has 262 forms more than before format 10, as D80 predicted.

### 2026-11-26: run 45912475276, rebuild in report format 10

- Run: GitHub Actions run 45912475276 of `bcchanges-live.yml`, from this repo at `51a8017`, with the commands above. Its files were in `out/live-changes/` until the next run replaced them (`fetch_history.log` is byte for byte the previous run's); they are in `851a0fd`, with the outputs (DECISIONS D78). The previous run's files are in `24efb41`.
- Why: report format 10 (D73, D74, D77) changes what every report and the parity report contain, so every pair was rebuilt; the four 14.3 to 14.4 pairs accepted in D72 publish with it.
- Source (`fetch_manifest.json`): BCData on Forgejo at the same commit `8644713249966c10a880e056c2f3e58fe21cd4a3`, retrieved 2026-11-26T23:42:22Z, the same 55 version folders. History: the GitHub copy at `ce139aa`. The live build fetched 3,018 file contents in two batches (2,780, then 238 unit files the form count needs; D74).
- Exit codes: fetch_history 0, fetch_live 0, build 0, claims 0, verify 0 (307 tests passed, 2 skipped), crosscheck 0. `problems.json` lists no issues.
- Built: 161 pairs, 0 reused: 161 published, 0 held; parity JP 15.7.2 versus EN 15.6.1 rebuilt. The build log counts 1,878 changed output files: 1,859 under `changes/`, 18 under `parity/` and `site/index.html`; `make claims` changed README.md, docs/ACCURACY.md and docs/PARITY.md, so the patch has 1,881 file diffs. 10 of them are deletions: `parity/jp_vs_en/unit498.csv.jsonl` to `unit501.csv.jsonl` and `unit741.csv.jsonl` to `unit746.csv.jsonl`, the detail files of the stand-ins JP 497 to 500 and 740 to 745, which parity now leaves out (D73).
- Patch against `changed_files.txt`: the patch (sha256 `6e59f092cb45d8b7222ef69ba2e6fa40dcffbc29553afe746535b8deb9bd8b8f`) passed `git apply --check` and was applied unchanged; the tree then matches it path for path, deletions included. `changed_files.txt` has 1,803 lines because `git status` lists a new folder once: 1,790 lines are single files that are also in the patch, 4 are the new folders `changes/<region>/14.3.0__14.4.0/` (JP `14.3.3__14.4.0/`) of the accepted pairs, which hold 91 files (EN 22, JP 19, KR 22, TW 28; 1,790 + 91 = 1,881), and 9 are the run's own files in `out/live-changes/`, which the patch leaves out.
- What changed, over the 161 published reports (before, run 44633423220, 157 reports): forms added 365 (85), units added 725 (686), enemies added 624 (600), stand-ins 15 (none), stand-ins filled 6. The 112 history pairs give 247 more forms than before (235 in the 108 that were already published, 12 in the four accepted pairs) and the 49 live pairs 33 more: True Forms that fill a row the unit file already had are now listed (D74). The stand-ins are 13 JP unit files (677 to 679, 740 to 745, 758, 778, 788 and 810) and unit 788 in EN and TW, each when its file is added; JP 677 to 679, 758, 778 and 810 are filled later and listed there as new units. Without the four accepted pairs, units added go from 686 to 678: 14 stand-ins out, 6 filled units in. All of this is what the in-memory history build of D77 predicted.
- Parity: 10 stand-in units left out (JP 497 to 500 and 740 to 745, 737 values), so "same row, different value" falls from 694 to 359 values and "column in one region only" from 534 to 132. In JP data only: the same 6 units (876 to 881) and 4 enemies, and 7 forms from the counts (401 form 3; 471, 472, 479, 567, 746 and 754 form 2), 1 before.
- Wiki cross-check (`bc-changes crosscheck`): the three lists, pending since D77, pass again: EN 13.7.0 ok_explained, 15 matched (explained: units 111, 222, 223, 224 and 225 form 2); EN 14.7.0 ok_explained, 13 matched (explained: enemy 747, unit 517 form 2); JP 15.0.0 ok_explained, 18 matched (explained: unit 810). These are the results the in-memory build predicted (D77), and a rerun on the committed outputs gives the same three lines; the explained items wait for HUMAN_VERIFICATION step 8 (its wiki part was done on 2026-11-30: units 222 to 225 and 810 are now expected items, D83).
- Cross-check with bc-dataset (2026-11-26), the method of the first run below, on the format 10 outputs: 18,588 values compared, 0 different; 4,004 on unit rows above bc-dataset's `form_count`, not comparable (the same numbers as before: format 10 changed no value). Every record's `unit_id`, `form` and `enemy_id` agrees with the row-key rules. New in format 10, the entity type: for each of the 565 unit-file rows the live pairs list (EN 142, JP 139, KR 142, TW 142), the last record is typed `unit_form` when the row is below bc-dataset's `form_count` at the newest version and `unit_row` when it is not, with no exception (154 rows are `unit_row`: EN 39, JP 37, KR 39, TW 39). bc-dataset's units tables leave out JP 497 to 500 and 740 to 745, the units parity leaves out as stand-ins, and unit 788 in EN and TW, a stand-in there; KR has 788. A one-off script, as before; not a second source, since the form count and stand-in rules are bc-dataset's.

### 2026-11-19: run 44633423220, rebuild with bc-dataset `f48d1eb` names

- Run: GitHub Actions run 44633423220 of `bcchanges-live.yml`, from this repo at `1604b89`, with the commands above. The runner now makes `repo.patch` from the index (`git add -A`, then `git diff --cached`), so deletions are kept. Its files were in `out/live-changes/` until the next run replaced them; they are in `24efb41`, with the outputs (DECISIONS D71).
- Why: the names and registry slices moved to bc-dataset `f48d1eb` (D70). They are part of every pair's fingerprint, so every pair was rebuilt.
- Source (`fetch_manifest.json`): BCData on Forgejo at the same commit `8644713249966c10a880e056c2f3e58fe21cd4a3`, retrieved 2026-11-19T22:58:08Z, the same 55 version folders. History: the GitHub copy at `ce139aa`.
- Exit codes: fetch_history 0, fetch_live 0, build 3 (the four held pairs only), claims 0, verify 0 (284 tests passed, 2 skipped), crosscheck 0.
- Built: 161 pairs, 0 reused: 157 published, 4 held (the same four 14.3 to 14.4 pairs, `unitbuy.csv` 98.6% of rows changed); parity JP 15.7.2 versus EN 15.6.1 rebuilt. 670 files changed: 661 under `changes/`, 8 under `parity/`, and README.md (claim markers). The patch matches `changed_files.txt` exactly; neither lists a deletion.
- What changed: only names, the registry note and the input fingerprints. With those fields left out, all 511 changed JSON and JSONL files equal the previous ones; the Markdown reports differ only in name cells and their "Names are from" line. Every published report and the parity report now name bc-dataset `f48d1eb` (EN, KR and TW 15.6.1, JP 15.7.2).
- Wiki cross-check (`bc-changes crosscheck`): the three filled lists pass as before.
- Cross-check with bc-dataset (2026-11-20), the method of the first run below: 18,588 values compared, 0 different; 4,004 on unit rows above bc-dataset's `form_count`, not comparable. The same as before the rebuild, as expected when only names changed. The names of all 1,382 new units, forms and enemies in the reports and the parity report equal bc-dataset's names tables; that is a plumbing check, not a second source, since the names were vendored from those tables.

### 2026-11-15: run 43681134056, the first live run

- Run: GitHub Actions run 43681134056 of `bcchanges-live.yml` (the suite's private runner), from this repo at `75b7c04`, with the commands above. Its files, unchanged (the logs, `exit_codes.txt`, `fetch_manifest.json`, `problems.json`, `changed_files.txt`, `sizes.txt` and the runner's `RUN.txt`), were in `out/live-changes/` until the next run replaced them; they are in commit `4058c7c`, with the outputs (DECISIONS D68).
- Source (`fetch_manifest.json`): BCData on Forgejo at commit `8644713249966c10a880e056c2f3e58fe21cd4a3` (committed 2026-10-24T09:49:37Z), retrieved 2026-11-15T05:27:19Z, 55 version folders: EN 14 (14.7.0 to 15.6.1), JP 15 (14.7.0 to 15.7.2), KR 13 and TW 13 (14.7.0 to 15.6.1). History: the GitHub copy at `ce139aa`.
- Exit codes: fetch_history 0, fetch_live 0, build 3 (some pairs held, as expected), claims 0, verify 0 (272 tests passed, 2 skipped), crosscheck 0.
- Meeting point: the live copies of EN, KR and TW 14.7.0 and of JP 14.7.0, 14.7.2 and 15.0.0 have the same DataLocal tree ids as the GitHub copy (`changes/index.json`, `source.live.overlap`).
- Built: 49 new pairs, all published. EN 13 (14.7.0 to 15.6.1), JP 12 (15.0.0 to 15.7.2), KR 12 and TW 12 (14.7.0 to 15.6.1). 19 of them join two folders with the same DataLocal tree and show no change (for example EN 15.6.0 to 15.6.1). The 112 history pairs were unchanged. In all: 157 published, 4 held.
- Parity: JP 15.7.2 versus EN 15.6.1, both read from the same commit. In JP data only: 6 units, 1 form, 4 enemies; 694 values differ on shared rows.
- Held: the four history pairs EN, KR and TW 14.3.0 to 14.4.0 and JP 14.3.3 to 14.4.0, as before (`unitbuy.csv`, 98.6% of rows changed). They wait for the review in docs/HUMAN_VERIFICATION.md, step 4.
- Wiki cross-check (`bc-changes crosscheck`): the three filled lists pass as before (EN 13.7.0 and EN 14.7.0 with their explained differences, JP 15.0.0).
- Cross-check with bc-dataset (2026-11-19): bc-dataset's live tables (its build at `9d8aafd` from the same Forgejo commit; dev-only zips EN 15.6.1, JP 15.7.2, KR 15.6.1 and TW 15.6.1, sha256 checked) against the new change lines. Per region, the 49 pairs were read in version order and the last value of every listed cell of `unitNNN.csv`, `t_unit.csv`, `unitbuy.csv` and `unitlevel.csv` was kept (changed and added cells, added rows), which is that cell's value in the newest version. Each kept cell that bc-dataset maps to a table column (`unit_form_stats`, `enemy_stats`, `enemies`, `units`; transforms raw, x2 and flag) was compared with bc-dataset's value. Result: 18,588 values compared, 0 different (EN, KR and TW 4,717 each, JP 4,437). 4,004 further values could not be compared: they sit on unit rows above bc-dataset's `form_count` (a third row of a unit file that bc-dataset does not list as a form), so bc-dataset has no row for them. Appended-column common values are not listed per row (D50) and were not compared. Every record's `unit_id`, `form` and `enemy_id` agreed with the row-key rules. The repo has no command for this check; it was a one-off script.
- Not in the run's `repo.patch`: the deletion of `parity/jp_vs_en/unit138.csv.jsonl`, which `changed_files.txt` records and the build makes (a parity detail file the new report no longer lists). The runner made the patch with `git add --intent-to-add` and then `git diff`, and `git add` stages a removal, so the diff left it out. The deletion was applied by hand to match `changed_files.txt`.
