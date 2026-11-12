# Upstream: where the data comes from

bc-changes reads game data tables from BCData, a repository of extracted game data maintained by fieryhenry. It never commits BCData files. It reads them at build time and commits only the diffs it derives. Evidence for everything on this page is in [RECON.md](RECON.md), with commits and line numbers.

## Which copy is used

Game data sourced from [BCData](https://git.battlecatsmodding.org/fieryhenry/BCData) which is hosted by [fieryhenry](https://codeberg.org/fieryhenry).

- History: the GitHub copy, https://github.com/fieryhenry/BCData, last read at commit `<!-- claim:upstream-head -->ce139aa<!-- /claim -->`, for every version up to EN, KR and TW 14.7.0 and JP 15.0.0.
- Live: BCData on fieryhenry's Forgejo, https://git.battlecatsmodding.org/fieryhenry/BCData, for every newer version. Its folders are `game_data/<region>/<version>/DataLocal`. It is read by git fetch only, never by web paths, which its robots.txt disallows; its maintainer agreed to automated fetches on 2026-11-09 (DECISIONS D67). How the two meet, and the exact commands: [LIVE_DATA.md](LIVE_DATA.md).
- Both are set in `data/source.yml`.

<!-- caveat:github-copy-stale -->The GitHub copy stopped receiving data in November 2025; versions after EN, KR and TW 14.7.0 and JP 15.0.0 come only from the live repository. Each report prints the upstream commit and its date. For the GitHub copy that is the commit that first held the data, so the date is an upload date. For the live repository it is the commit a run read, so the folder may be older than that date. Neither is when the game update was released.

## How a version maps to a folder and a commit

- One folder per region and version, named `<version><region>`, for example `14.7.0en`. Inside, `DataLocal/` holds the game data tables. Only `DataLocal/` is compared; `resLocal*` folders hold text, which this tool does not read.
- The repository keeps only the newest folder per region at its head. Older versions exist only in git history, so the build walks the history.
- A version is named by its folder, never by the commit message. Two commit messages in history name the wrong version.
- <!-- claim:folder-alias-count -->6<!-- /claim --> early EN folders have no region suffix (for example `11.7.1`). They are listed with the commit that added each one in `data/folder_aliases.yml`. That mapping rests on commit messages only (single-source).
- One version can have more than one commit (split uploads, line-ending rewrites). The build uses the last commit in which the folder exists, and compares the earlier trees with it after normalization. If they differ in content, pairs touching that version are not built until a maintainer decides (DECISIONS D3).
- Versions can be skipped. "Consecutive" means consecutive folders in BCData, not consecutive game releases.
- BCData extracts data from the app package only. Changes delivered by server download are not captured.

## Row keys: how a row is matched between versions

Most tables have no ID column. Whether a row index is a stable identity was checked in implementations that read these files (Battle Cats Ultimate, tbcml and nyanko) and against three years of history, where rows were only ever appended. Under the suite's rules this is single-source: tbcml credits Battle Cats Ultimate for its CSV meanings, and nyanko does not count as a source (DECISIONS D59). `labels/file_families.json` records the rule for each file family with its sources:

- <!-- claim:keyed-family-count -->4<!-- /claim --> keyed families: the row index is the row's identity, so the diff reports added rows, removed rows and changed values.
- <!-- claim:positional-family-count -->2<!-- /claim --> positional families (stage and map stage files): rows are a list with no identity, so the diff reports runs of inserted, removed or replaced rows and never claims that one row became another.
- Every other file is compared as a whole file: the report says it changed and gives row counts and hashes, but shows no values.

Row indexes count from 0 and count every line of the file, so row 3 is line 4 in a text editor.

## IDs and names

IDs follow bc-dataset's ID scheme (DECISIONS D37): `unit_id` is the number in `unitNNN.csv` minus 1; `form` is the row of that file; `enemy_id` is the row of `t_unit.csv` minus 2 (rows 0 and 1 are header lines); rows of `unitbuy.csv` and `unitlevel.csv` are `unit_id`. Stage files have no ID: bc-dataset defines no `stage_id`. Names come from bc-dataset's names table, vendored in `labels/names/` (D39).

## Licence status

| Source | Licence evidence | How it is used |
|---|---|---|
| BCData (GitHub copy) | no licence file; maintainer: credit only, no licence or terms from him (2026-11-09) | read at build time; nothing copied into this repo |
| BCData (Forgejo) | same statement | read by git fetch at build time; nothing copied into this repo |
| Battle Cats Ultimate common library | none found | read to learn how rows are keyed; no code copied |
| tbcml | GPL-3.0-or-later | read to learn how rows are keyed; no code copied |
| nyanko crate in Battle-Cats-Complete | Apache-2.0 (`data/LICENSE`) | read to learn how rows are keyed; no code copied |
| bc-dataset (sibling) | Apache-2.0 | registry and names vendored with provenance |

Game data belongs to PONOS. This repository holds only derived diffs and a few small samples used as test fixtures.

## Check the committed tables

The committed tables are stored in a fixed JSON format, so a rebuild that changes nothing changes no bytes:

```console example
$ python tools/stable_json.py --check labels/file_families.json labels/columns.json changes/index.json lag/lag.json parity/jp_vs_en.json
ok: 5 file(s) already canonical
```
