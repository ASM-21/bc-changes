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
- `bc-changes build --live`: one batched `git fetch` of exactly the file contents the run reads, that is, files that differ between the two versions of a pair still to be built, the meeting-point check, and the parity pair. A file that is the same in many versions is fetched once. Every other git call runs with lazy fetching switched off, so nothing else is requested. If a needed file is still missing after the batch, the run fails closed.
- The User-Agent is `bc-changes (+https://github.com/ASM-21/bc-changes)`. Nothing is retried. An HTTP 403 or 429 stops the run at once with exit code 4: do not rerun at once; wait at least a day.
- No web path is used: no raw, source view, archive, API or release URL. The host's robots.txt disallows those for every user agent; git's own fetch paths are not listed (RECON section 11). The GitLab mirror is not used: gitlab.com's robots.txt disallows the paths it sits on.
- Only `DataLocal/` is compared. `resLocal` text is never read.
- The scheduled workflow (`.github/workflows/update.yml`) runs at most twice a day.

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

The history pairs are already committed, so the build reuses them (they have the same content and inputs) and builds only the live pairs: EN 14.7.0 to 15.6.1 (including 15.1.1), JP 15.0.0 to 15.7.2, KR and TW 14.7.0 to 15.6.1, then the parity report for JP 15.7.2 versus EN 15.6.1.

Commit back: `changes/`, `parity/`, `lag/`, `site/index.html`, and the README and docs/ files whose claim markers the run rewrote (all derived), plus the `out/live-changes/` folder (logs, exit codes, fetch_manifest.json, problems.json, changed_files.txt, sizes.txt). None of it holds a raw file: reports hold derived diffs (values that changed, with their row and column) and the manifest lists the commit, folder names and tree ids. Do not commit `.cache/` (the two clones), and never any file from `game_data/`.

## After the run

- Read `problems.json`: held pairs (more than half the rows of a file changed) and failed pairs (format changes) each need the review in docs/MAINTAINING.md.
- Read `build.log` for format events: columns appended to `t_unit.csv` and the unit files are expected from bc-dataset's survey (110 to 111 cells at 15.0.0, 113 at 15.3.0; unit files up to 119). New columns stay `col_<index>` unless bc-dataset's registry labels them `confirmed`.
- `Map_option.csv` gained a column inside its rows at 15.1.0, 15.3.0 and 15.6.0 (survey, bc-dataset D-63). bc-changes compares it as a whole file (counts and hashes only, no values), so the moved columns do not show as false value changes.
