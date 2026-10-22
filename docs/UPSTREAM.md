# Upstream: where the data comes from

bc-changes reads game data tables from BCData, a repository of extracted game data maintained by fieryhenry. It never commits BCData files. It reads them at build time and commits only the diffs it derives. Evidence for everything on this page is in [RECON.md](RECON.md), with commits and line numbers.

## Which copy is used

- Live upstream: the Forgejo instance at git.battlecatsmodding.org (fieryhenry/BCData). The BCData README on GitHub says new data goes there. It could not be reached from the build sandbox, so its layout, its newest versions and its licence are not checked yet (OPEN_QUESTIONS Q1 to Q3).
- What the build uses today: the GitHub copy, https://github.com/fieryhenry/BCData, read at commit `ce139aa` (2026-06-18).

<!-- caveat:github-copy-stale -->The GitHub copy stopped receiving data in November 2025. Its newest folders are EN 14.7.0, JP 15.0.0, KR 14.7.0 and TW 14.7.0, so every report built from it is older than the game. Each report prints the upstream commit and its date. A commit date is when the data was uploaded, not when the game update was released.

## How a version maps to a folder and a commit

- One folder per region and version, named `<version><region>`, for example `14.7.0en`. Inside, `DataLocal/` holds the game data tables. Only `DataLocal/` is compared; `resLocal*` folders hold text, which this tool does not read.
- The repository keeps only the newest folder per region at its head. Older versions exist only in git history, so the build walks the history.
- A version is named by its folder, never by the commit message. Two commit messages in history name the wrong version.
- <!-- claim:folder-alias-count -->6<!-- /claim --> early EN folders have no region suffix (for example `11.7.1`). They are listed with the commit that added each one in `data/folder_aliases.yml`. That mapping rests on commit messages only (single-source).
- One version can have more than one commit (split uploads, line-ending rewrites). The build uses the last commit in which the folder exists, and compares the earlier trees with it after normalization. If they differ in content, pairs touching that version are not built until a maintainer decides (DECISIONS D3).
- Versions can be skipped. "Consecutive" means consecutive folders in BCData, not consecutive game releases.
- BCData extracts data from the app package only. Changes delivered by server download are not captured.

## Row keys: how a row is matched between versions

Most tables have no ID column. Whether a row index is a stable identity was checked in two independent implementations that read these files (Battle Cats Ultimate and tbcml) and against three years of history, where rows were only ever appended. `labels/file_families.json` records the rule for each file family with its sources:

- <!-- claim:keyed-family-count -->4<!-- /claim --> keyed families: the row index is the row's identity, so the diff reports added rows, removed rows and changed values.
- <!-- claim:positional-family-count -->2<!-- /claim --> positional families (stage and map stage files): rows are a list with no identity, so the diff reports runs of inserted, removed or replaced rows and never claims that one row became another.
- Every other file is compared as a whole file: the report says it changed and gives row counts and hashes, but shows no values.

Row indexes count from 0 and count every line of the file, so row 3 is line 4 in a text editor.

## Licence status

| Source | Licence evidence | How it is used |
|---|---|---|
| BCData (GitHub copy) | none found anywhere in its history | read at build time; nothing copied into this repo |
| BCData (Forgejo) | not checked (blocked) | planned live source |
| Battle Cats Ultimate common library | none found | read to learn how rows are keyed; no code copied |
| tbcml | GPL-3.0-or-later | read to learn how rows are keyed; no code copied |

Game data belongs to PONOS. This repository holds only derived diffs and a few small samples used as test fixtures.

## Check the committed tables

The committed tables are stored in a fixed JSON format, so a rebuild that changes nothing changes no bytes:

```console example
$ python tools/stable_json.py --check labels/file_families.json labels/columns.json changes/index.json lag/lag.json
ok: 4 file(s) already canonical
```
