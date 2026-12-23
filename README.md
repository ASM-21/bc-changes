# bc-changes: what changed in each Battle Cats update

bc-changes shows what changed in The Battle Cats game data between versions, for EN, JP, KR and TW, as structured diffs and plain reports, plus what is in JP data but not yet in EN data. It is for players watching JP for upcoming content, wiki editors writing version pages, and anyone studying balance changes.

> Warning: this tool never asks for, stores or sends transfer codes, confirmation codes or any account data. Never paste them anywhere.

<!-- caveat:readme-raw-diff -->These are raw data diffs. No column meaning is confirmed yet, so every changed value is shown as a column number (`col_14`), not as "attack" or "health", and buff or nerf is always "unknown". Read a report together with the [Battle Cats Wiki](https://battlecats.miraheze.org/) for what a change means; [docs/COLUMN_GUIDE.md](docs/COLUMN_GUIDE.md) lists what bc-dataset thinks each numbered column in the unit, enemy and stage files is (single-source, not confirmed).

<!-- caveat:readme-new-in-files -->"New" in a report means new in that version's game files, not that players could get it in that version: a unit, form, enemy or stage can be in the files before it is released. For example, unit 810 (Agent Staal) has a file with values of its own from EN 14.4.0, so the EN 14.3.0 to 14.4.0 report lists it as a new unit, but its wiki page ([Agent_Staal_(Uber_Rare_Cat), revision 518913](https://battlecats.miraheze.org/w/index.php?title=Agent_Staal_(Uber_Rare_Cat)&oldid=518913)) says it came to EN in 14.6. Before adding an item to a wiki version page, check the item's own page.

<!-- caveat:readme-stale-source -->The data comes from fieryhenry's BCData: its GitHub copy for older versions and its live repository on his Forgejo for newer ones, which he agreed to ([docs/LIVE_DATA.md](docs/LIVE_DATA.md)). BCData captures the data packed in the app, so it can trail the game by days. Versions covered: <!-- claim:coverage -->EN 11.7.1 to 16.0.0, JP 11.7.2 to 16.1.0, KR 12.4.1 to 16.0.0, TW 12.4.1 to 16.0.0<!-- /claim -->.

## Use it in 30 seconds

Open a report: every version pair has a Markdown file in `changes/<region>/`, for example [changes/en/14.6.0__14.7.0.md](changes/en/14.6.0__14.7.0.md). The list of all pairs is [changes/index.json](changes/index.json), and the JP versus EN report is [parity/jp_vs_en.md](parity/jp_vs_en.md). The site at <https://asm-21.github.io/bc-changes/> (the `site/` folder) shows the same reports with search by unit ID, enemy ID or name.

![The site's report for EN 15.7.1 to 16.0.0: region and version pickers, the source commits and upload dates, and the counts of files, rows and values that changed.](docs/img/site-report.png)

Or, from a clone with [uv](https://docs.astral.sh/uv/) installed, run `uv sync` once and then `uv run bc-changes ...`. Inside the environment the command is just `bc-changes`:

```console example
$ bc-changes crosscheck
...
```

That compares the reports with lists of new units, forms and enemies taken from three wiki version pages (and, for a few items a version page leaves out, from the unit's own wiki page), one line per list. Today: <!-- claim:crosscheck-results -->EN 13.7.0 pending (its report predates the current inputs); EN 14.7.0 pending (its report predates the current inputs); JP 15.0.0 pending (its report predates the current inputs)<!-- /claim -->. "Explained" differences were checked by hand; the reasons are in each file ([docs/HUMAN_VERIFICATION.md](docs/HUMAN_VERIFICATION.md), "Results recorded"). A list is "pending" while its report predates the current inputs (a new report format or new vendored data), until the next update run rebuilds it.

To diff two folders of data files yourself:

```console example
$ bc-changes diff fixtures/real/t_unit_appended_column/12.2.0en fixtures/real/t_unit_appended_column/12.3.0en --region en --old-version 12.2.0 --new-version 12.3.0
# Battle Cats data changes: EN 12.2.0 to 12.3.0
...
```

## Example output

Real output from the newest EN report that changed at least one file, copied here by `make claims`:<!-- claim:readme-example -->

From [changes/en/15.7.1__16.0.0.md](changes/en/15.7.1__16.0.0.md):

#### Summary

| Count | Value |
|---|---|
| Files compared | 9082 |
| Files added | 120 |
| Files removed | 1 |
| Files changed | 48 |
| New units | 6 |
| Stand-in units (not counted as new) | 0 |
| New enemy rows (placeholder rows included) | 8 |
| Rows added (row-keyed files, including whole new files) | 37 |
| Rows removed (row-keyed files, including whole removed files) | 0 |
| Values changed (row-keyed files) | 17 |
| Values in appended columns | 201 |
| Changed runs of rows (list files) | 10 |

#### New units

| unit_id | Name (form 0) | Evidence |
|---|---|---|
| 882 | (no name) | unit883.csv added; unitbuy.csv row 882 added; unitlevel.csv row 882 added |
| 883 | (no name) | unit884.csv added; unitbuy.csv row 883 added; unitlevel.csv row 883 added |
| 884 | (no name) | unit885.csv added; unitbuy.csv row 884 added; unitlevel.csv row 884 added |
| 885 | (no name) | unit886.csv added; unitbuy.csv row 885 added; unitlevel.csv row 885 added |
| 886 | (no name) | unit887.csv added; unitbuy.csv row 886 added; unitlevel.csv row 886 added |
| 887 | (no name) | unit888.csv added; unitbuy.csv row 887 added; unitlevel.csv row 887 added |

#### New forms of existing units

A form is new when the unit's form count rises: cell 2 of its row in `nyankoPictureBookData.csv`, at most its file's rows (bc-dataset's rule, single-source). A row of a unit file above that count is shown as a row, not as a form.

| unit_id | form | Name |
|---|---|---|
| 159 | 3 | (no name) |

#### New enemies

A placeholder row is an exact copy of the enemy table's template row (a single-source rule); it is listed but is not counted as new content by the cross-check.

| enemy_id | Name | Placeholder row |
|---|---|---|
| 792 | (no name) | no |
| 793 | (no name) | no |
| 794 | (no name) | no |
| 795 | (no name) | no |
| 796 | (no name) | no |
| 797 | (no name) | no |
| 798 | (no name) | no |
| 799 | (no name) | no |

<!-- /claim -->

Reports have <!-- claim:published-pairs -->175<!-- /claim --> published version pairs in all. <!-- claim:held-pairs -->0<!-- /claim --> pairs are held for a maintainer's review because one file changed in most of its rows ([docs/MAINTAINING.md](docs/MAINTAINING.md)).

The parity report compares <!-- claim:parity-versions -->JP 16.1.0 (uploaded 2026-12-14 or earlier) versus EN 16.0.0 (uploaded 2026-12-14 or earlier)<!-- /claim -->: the units, forms and enemies in JP data only number <!-- claim:parity-units -->4<!-- /claim -->, <!-- claim:parity-forms -->6<!-- /claim --> and <!-- claim:parity-enemies -->4<!-- /claim -->. That can mean EN has not received them, or that the EN data in the source is older than the EN game; the report cannot tell which ([docs/PARITY.md](docs/PARITY.md)).

## What it is not

- Not a wiki. For what a unit, enemy or stage does, use the [Battle Cats Wiki](https://battlecats.miraheze.org/).
- Not patch notes from PONOS. It compares data files; it does not know why something changed.
- Not a source of release dates. Upload dates of the data are not release dates. Release dates come only from cited sources in `data/release_dates.yml`: dates for <!-- claim:release-date-regions -->JP 12.0.0 to 16.0.0, EN 12.0.0 to 15.7.0<!-- /claim --> from one wiki page ([docs/LAG.md](docs/LAG.md)).
- Not complete: it covers the data tables packed in the app (`DataLocal`). Changes the game downloads from its servers are not seen.
- Not a save editor or account tool, and it never will be.

Sibling tools in the same suite: bc-dataset (clean tables of units and enemies, the source of this tool's IDs and names), bc-events, bc-calc, bc-checklist and bc-counters.

## How accurate it is

Every rule this tool relies on has a status (details in [docs/ACCURACY.md](docs/ACCURACY.md)): <!-- claim:accuracy-counts -->verified-in-game 0, cross-checked 0, cross-checked* 1, single-source 25, unverified 1<!-- /claim -->.

| Status | Meaning |
|---|---|
| verified-in-game | Matches something a player saw in the game, stored as a test file. |
| cross-checked | Two independent sources agree. |
| cross-checked* | Two sources agree, but the second one's independence is not shown. |
| single-source | One source only. |
| unverified | Plausible, no source. Hidden. |

The values in each diff are copied from the source files, not interpreted. What they mean is the open question: <!-- claim:confirmed-label-count -->0<!-- /claim --> column meanings are confirmed. The independent audit is in [docs/AUDIT.md](docs/AUDIT.md).

## Install and usage

Install from a git tag (no PyPI): `pip install git+https://github.com/ASM-21/bc-changes@v1.0.0`. The commands read the tables in `labels/` and `data/`, so run them from a clone of this repository.

| Command | What it does |
|---|---|
| `bc-changes fetch --dest DIR` | Clone the history source, BCData's GitHub copy (blobless), into DIR. |
| `bc-changes fetch --live --dest LIVE` | Fetch the live source's newest commit (trees only) into LIVE. |
| `bc-changes build --source DIR --live LIVE` | Build every new or changed version pair, the parity report, lag and site files. |
| `bc-changes diff OLD NEW --region en` | Diff two local folders and print a report. |
| `bc-changes lag` | Check `data/release_dates.yml` and recompute `lag/lag.json`. |
| `bc-changes crosscheck` | Compare reports with the wiki lists in `data/crosscheck/`. |
| `bc-changes issues`, `vendor`, `site` | Maintainer commands; see `--help`. |

Every command has `--help` with examples. Exit codes: 0 done, 1 expected error (the message says what to do), 2 usage error, 3 some pairs held or failed, 4 the live host answered 403 or 429 (stopped without retrying).

How to read a report: [docs/HOW_TO_READ_A_DIFF.md](docs/HOW_TO_READ_A_DIFF.md).

## Data dictionary

Every output file is described field by field in [docs/DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md), generated from the JSON Schemas in `schemas/`.

## FAQ

**Is this what is coming to EN next?** Partly. The parity report lists what JP data has and EN data lacks. Some of it may never come to EN, and the data here is older than the game. See [docs/PARITY.md](docs/PARITY.md).

**Why does it say `col_14` instead of the stat name?** Column names are shown only when two independent sources and a wiki check agree on them. Some stat columns now have a code source and a passing wiki check, but the wiki has not been shown to be independent of that code source, so they are cross-checked*, not confirmed ([docs/ACCURACY.md](docs/ACCURACY.md)). None is confirmed yet. [docs/HOW_TO_READ_A_DIFF.md](docs/HOW_TO_READ_A_DIFF.md) explains how to read numbers without names.

**Why is a new unit file under "Stand-in units", not "New units"?** Some unit files only repeat the Cat's values until the real unit arrives, for example a unit another region has first. The report tags them (bc-dataset's placeholder rule, single-source) and lists the unit as new when its file first gets values of its own. A form is new when the game's picture book file counts it, so a True Form can show as new while its row was already in the file ([docs/HOW_TO_READ_A_DIFF.md](docs/HOW_TO_READ_A_DIFF.md)).

**Why is buff or nerf always "unknown"?** Whether a higher number helps depends on what the column means, which is not confirmed yet.

**Where do the unit and enemy names come from?** From bc-dataset's names table for the newest version of each region (<!-- claim:names-versions -->EN 16.0.0, JP 16.1.0, KR 16.0.0, TW 16.0.0<!-- /claim -->). Some forms have no name there and show "(no name)".

**When does EN get the next JP update?** Not predicted. From cited release dates, EN has followed JP by <!-- claim:lag-summary -->median 27.0 days, shortest 16, longest 40, n = 32<!-- /claim -->. The forecast stays hidden because its own backtest misses by more than a week ([docs/LAG.md](docs/LAG.md)). You can add or correct a date with the "Add a release date" issue form.

## Report a wrong value or contribute

Use the "Report a wrong value" issue form for anything that does not match the game or the wiki. To add a release date, use "Add a release date"; each date needs a source link. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits, license and non-affiliation

- Game data sourced from [BCData](https://git.battlecatsmodding.org/fieryhenry/BCData) which is hosted by [fieryhenry](https://codeberg.org/fieryhenry). Older versions are read from its [GitHub copy](https://github.com/fieryhenry/BCData), newer ones from the Forgejo repository, at build time; fieryhenry agreed to automated fetches and to publishing derived outputs, asking only for credit and saying that for his part there is no licence or terms. The game data itself is PONOS's (below). The only raw copies are two short excerpts kept as test fixtures in `fixtures/real/`, each with a PROVENANCE.json.
- IDs, names and the column registry: bc-dataset, a sibling tool in this suite.
- How rows are keyed was learned by reading [Battle Cats Ultimate](https://github.com/battlecatsultimate/BCU_java_util_common), [tbcml](https://github.com/fieryhenry/tbcml) and the nyanko crate in [Battle-Cats-Complete](https://github.com/Battle-Cats-Complete/Battle-Cats-Complete). No code was copied.
- Explanations of the game: the [Battle Cats Wiki](https://battlecats.miraheze.org/) on Miraheze.

Code and docs are under the Apache License 2.0 ([LICENSE](LICENSE), [NOTICE](NOTICE)). Takedown requests: [docs/TAKEDOWN.md](docs/TAKEDOWN.md).

Unofficial fan project. Not affiliated with or endorsed by PONOS Corp. The Battle Cats, its names and its game data are the property of PONOS.
