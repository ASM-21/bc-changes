# RECON: bc-changes, Stage 1

Recon run 2026-10-19 and 2026-10-21 (UTC) in a cloud sandbox behind an egress proxy. The session was interrupted by a usage limit and a machine restart between those dates; every result below carries the date it was obtained. No product code was written. Nothing here comes from memory: each fact cites a file at a pinned commit (S1), an independent implementation read for understanding (S2), or is marked unverified.

Scratch work (clones, samples, scripts) lives outside the repo in the session scratchpad and is not committed. No raw upstream data is committed.

## 1. Inputs present versus inputs the spec expects

| Expected by spec | Present on 2026-10-19 | Notes |
|---|---|---|
| docs/inputs/RECON_SEEDS.md | yes | Treated as hypotheses. Each lead is checked in section 6. |
| docs/inputs/bc-dataset/registry/columns.yml | no | bc-dataset has not finished Stage 1. Andrew chose to run this recon first. |
| docs/inputs/bc-dataset/docs/ID_SCHEME.md | no | Same. |
| docs/inputs/bc-dataset/docs/RECON.md | no | Same. |
| docs/inputs/bc-dataset/LATEST.json | no | Same. |
| docs/PROGRESS.md | no | Created by this stage. |

Consequence: the layer 2 registry slice, the canonical ID mapping (`unit_id`, `enemy_id`, `stage_id`) and the name sources cannot be taken from bc-dataset yet. No stand-ins were built. Items to recheck once bc-dataset output arrives are listed in docs/STAGE1_REPORT.md.

## 2. Reachability log

Method: `curl` (HTTPS through the proxy) with User-Agent `bc-changes-recon/0.1 (+https://github.com/ASM-21/bc-changes)`, one request per resource, no retries on 403. `git ls-remote` and `git clone --filter=blob:none --no-checkout` for git hosts. WebFetch and WebSearch tools were also tried where noted; their output is a model summary, so it counts as a lead only, never as S1 or S3 evidence.

| Resource | Method | Result | Date (UTC) | Used instead |
|---|---|---|---|---|
| https://git.battlecatsmodding.org/fieryhenry/BCData (Forgejo, the live upstream) | curl | blocked: proxy answered 403 to CONNECT | 2026-10-19 | GitHub copy (below) |
| same, `.git` | git ls-remote | blocked: CONNECT 403 | 2026-10-21 | GitHub copy |
| same | WebFetch | tool refused: "You've hit your weekly limit" | 2026-10-19 | none |
| https://codeberg.org/fieryhenry/BCData | curl | blocked: CONNECT 403 | 2026-10-19 | GitHub copy |
| same, `.git` | git ls-remote | blocked: CONNECT 403 | 2026-10-21 | GitHub copy |
| same | WebFetch | not fetched: tool reported an earlier client error in this session | 2026-10-19 | none |
| https://github.com/fieryhenry/BCData (web page) | curl | HTTP 403 | 2026-10-19 | git and raw.githubusercontent.com |
| https://api.github.com/repos/fieryhenry/BCData | curl | HTTP 403 (API bound to session repos) | 2026-10-19 | git |
| https://github.com/fieryhenry/BCData.git | git ls-remote, partial clone | ok | 2026-10-19 | n/a |
| https://raw.githubusercontent.com/fieryhenry/BCData/HEAD/README.md | curl | ok (200, 1761 bytes) | 2026-10-19 | n/a |
| https://battlecats.miraheze.org/wiki/Main_Page | curl | blocked: CONNECT 403 | 2026-10-19 | none |
| https://battlecats.miraheze.org/wiki/Version_15.6_Update | WebFetch | client error | 2026-10-19 | none |
| https://battlecats.miraheze.org/wiki/Version_14.7_Update | WebFetch | client error | 2026-10-21 | none |
| https://battlecats.fandom.com/wiki/Battle_Cats_Wiki | curl | blocked: CONNECT 403 | 2026-10-19 | none |
| https://battle-cats.fandom.com/wiki/Version_11.3_Update | WebFetch | ok, summary only (lead) | 2026-10-21 | n/a |
| https://gitlab.com/godfat/battle-cats-rolls | curl | blocked: CONNECT 403 | 2026-10-19 | none |
| https://bc.godfat.org/ | curl | blocked: CONNECT 403 | 2026-10-19 | none |
| https://apps.apple.com/us/app/the-battle-cats/id850057092 | curl | blocked: CONNECT 403 | 2026-10-19 | none |
| https://play.google.com/store/apps/details?id=jp.co.ponos.battlecatsen | curl | blocked: CONNECT 403 | 2026-10-19 | none |
| https://www.apkmirror.com/ | curl | blocked: CONNECT 403 | 2026-10-21 | none |
| https://archive.org/details/jp.co.ponos.battlecatsen | curl | blocked: CONNECT 403 | 2026-10-21 | none |
| https://ponos.co.jp/ | curl | blocked: CONNECT 403 | 2026-10-21 | none |
| https://battlecats-db.com/ | curl, homepage reachability only | blocked: CONNECT 403 | 2026-10-21 | none. Note: this is a closed fan site that CLAUDE.md section 3 says not to scrape. Only a single reachability probe of the homepage was made; nothing was read. It must not be used. |
| https://github.com/battlecatsultimate (org page) | curl | HTTP 403 | 2026-10-19 | git on named repos |
| https://github.com/battlecatsultimate/BCU_java_util_common.git | git | ok | 2026-10-19 | n/a |
| https://github.com/fieryhenry/tbcml.git | git | ok | 2026-10-19 | n/a |
| https://github.com/fieryhenry/BCSFE-Python.git | git ls-remote | ok (HEAD 85fb94cb) | 2026-10-19 | not read further |
| GitHub repository search (API `search/repositories`, web `github.com/search`, `gh search repos`) | curl, gh | HTTP 403 for all three | 2026-10-21 | partial checks, section 7 |

## 3. BCData: what was actually read

Source read: the GitHub copy https://github.com/fieryhenry/BCData at HEAD `ce139aac2d644ecca895e90fc1151f8f1729ae74` (commit date 2026-06-18, message "Mention how this is no longer used"). 275 commits. Whether GitHub marks it archived could not be checked (API and web blocked).

### 3.1 Status of the GitHub copy (S1)

README.md at `ce139aa` says, in substance: this repo is no longer used by new versions of the save editor; new game data is stored on the self-hosted Forgejo instance at git.battlecatsmodding.org/fieryhenry/BCData; the data is used by the save editor (BCSFE-Python). This confirms the seed that the live upstream moved to Forgejo. It does not confirm the seed that Codeberg holds a copy of BCData: the README links Codeberg only for BCSFE-Python and tbcml.

Newest data in the GitHub copy (from `latest.txt` at `ce139aa`): `14.7.0en`, `15.0.0jp`, `14.7.0kr`, `14.7.0tw`. The last data commit is `17c3935` (2025-11-06, "jp 15.0.0"). So the GitHub copy is roughly 11 months behind the upstream commit stream, and behind the versions the October 2026 research reported (global 15.6, JP 15.7, both still unverified here).

### 3.2 Layout (S1, `ce139aa`)

- One folder per region at a time, named `<version><region>`, for example `14.7.0en/`, `15.0.0jp/`. Inside: `DataLocal/` (game data tables), `resLocal/` (localized text), and for EN also `resLocal_de`, `_es`, `_fr`, `_it`, `_th`.
- `<region>_server/` folders hold downloaded server files (audio, packs). Not relevant to diffs and must not be fetched.
- `latest.txt`: four lines, EN, JP, KR, TW, each the current folder name.
- `apk_list.json`: a map from region and version to archive.org APK URLs.
- `run.py` (S1, `ce139aa`) builds the folder name as `f"{gv.to_string()}{cc.get_code()}"`, extracts the `DataLocal` and `resLocal*` packs from the APK using tbcml, then `delete_old()` removes every other folder for that region and `update_latest_txt()` rewrites the region's line. This is why HEAD holds only the newest version per region: **older versions exist only in git history**.
- `.github/workflows/update-data.yml` (S1) has its schedule commented out and runs only on manual dispatch.

File counts in `14.7.0en/DataLocal` at `ce139aa`: 8295 files (8087 `.csv`, 165 `.json`, 33 `.tsv`, 10 `.preset`). Families with the most files: `stageRS*`, `stageRA*`, `unitNNN.csv` (830 files), `stageRC*`, `MapStageData*`.

### 3.3 Encoding and format (S1, scanned 2026-10-21 over every file in `14.7.0en/DataLocal` and `15.0.0jp/DataLocal` at `ce139aa`)

| Property | 14.7.0en DataLocal | 15.0.0jp DataLocal |
|---|---|---|
| Files | 8295 | 8397 |
| Decode as UTF-8 | all | all |
| UTF-8 BOM | 8 | 8 |
| CRLF line endings | 1299 | 1144 |
| LF line endings | 6996 | 7253 |
| Contain `//` comments | 6549 | 6630 |
| Contain tabs | 5525 | 5592 |

Other observations from sampled files:
- `DataLocal` tables are comma separated, usually with a trailing comma, often with inline `//` comments in Japanese after the values (example: `unit001.csv` row 1).
- `resLocal` separators differ by region: `Unit_Explanation1_en.csv` uses `|`; `Unit_Explanation1_ja.csv` uses `,`.
- The same file can switch line endings between regions or versions: `t_unit.csv` is CRLF in `14.7.0en` and LF in `15.0.0jp`.
- Early history contained padding bytes at the end of files (commit `a786fbc`, 2022-07-27, "Removed padding cause github messes up the line endings so padding breaks"; the diff shows trailing `0x0F` bytes removed from `11.7.1/DataLocal/unitlevel.csv`).

Implication: normalization (line endings, BOM, trailing padding, trailing separators, comments, whitespace) must happen before diffing, exactly as spec section 8 anticipates.

### 3.4 How a version maps to a commit (S1, from `git log` and `git ls-tree` over all 275 commits)

- A version is identified by the folder name, not by the commit message. Messages are unreliable: `b888cc1` says "12.3.0jp data" but adds folder `13.0.0jp`; `208ea22` says "12.4.0en data" but adds `13.4.0en`. Many later commits are titled only "update game data" and touch several regions at once.
- Early EN folders had no region suffix: `11.7.1`, `11.8.0`, `11.9.0`, `11.10.0`, `12.0.0`, `12.1.0` (commit messages say "en 11.7.1", "en 11.8.0 data", "Added en 11.10 data"). `12.0.0en` was added in `58ed07a` and renamed to `12.0.0` in `d307543` ("Renamed"). From `12.2.0en` onward every folder has a suffix. Treating unsuffixed folders as EN is an inference from commit messages: single-source.
- KR and TW appear from `12.4.1kr` / `12.4.1tw` (2023-07-19). JP from `11.7.2jp` (2022-07-27). EN from `11.7.1` (2022-07-27).
- Distinct version folders in history: 118 including one `.zip` (older versions were briefly zipped, `a5c2a1d`, `643d5fd`). Per region this gives long runs of consecutive data versions (section 3.5).
- **Two or more commits can exist for one version.** Folder trees that changed while the name stayed the same: `11.7.1` (2 trees), `11.8.0` (2), `12.3.0en` (3; DataLocal and resLocal added in separate commits), `12.6.1en`, `12.6.1kr`, `12.6.1tw`, `12.7.0jp` (2 each). For `dae0dc6` (2023-10-04, "Update Game Data"), which changed all four of those 12.6.1/12.7.0 folders, `git diff --ignore-cr-at-eol` shows no remaining changes: it was a line-ending-only rewrite. `a786fbc` and `6f58efb` removed padding. So the observed repeat commits are formatting changes or split uploads, not content changes, but this was checked for these cases only.
- Versions can be skipped: `apk_list.json` lists EN `13.3.1`, but no `13.3.1en` folder ever appears. "Consecutive" in BCData means consecutive data snapshots, not consecutive releases.
- Data comes from the APK's local packs only (`run.py`). Server-side data changes that do not ship in an APK are not captured.

Recommended mapping for the tool: a data version is `(region, folder version)`; its content identity is the git tree hash of the folder after normalization. Use the last commit in which that folder exists. If a version has more than one distinct tree, diff them after normalization and record both commits; if they differ in content, treat that as an anomaly issue.

### 3.5 Per-version data can be retrieved for consecutive versions (S1)

Tested on 2026-10-19 by reading `t_unit.csv` and `unitbuy.csv` from every EN folder (33 version pairs, plus one pseudo-pair from the `12.0.0en` to `12.0.0` rename, which showed no change), every JP folder (36 pairs), and `unitbuy.csv` for every KR and TW folder (22 and 21 pairs). Every requested file existed in every version. Sample (EN, `t_unit.csv`, rows after normalization): 616 at 11.7.1, 752 at 14.7.0. Example pair `14.6.0en` (`32abe0e`/`1aea13d`) to `14.7.0en` (`f5303ad`): `t_unit.csv` 746 to 752 rows, 0 changed rows in the shared prefix; `unitbuy.csv` 823 to 830 rows, 6 changed rows.

So the spec's first NO-GO condition is **not** triggered for the GitHub copy, in any of the four regions.

### 3.6 Row keys (S1 data inspection plus S2 implementations)

Heuristic scan of `14.7.0en/DataLocal` (2026-10-21, every `.csv` with 5 or more rows): in almost every file family the first column is not a unique ID. `Charagroup.csv` is the only file in the sample whose first column runs in step with the row index. `t_unit.csv`, `unitbuy.csv`, `unitlevel.csv`, `unitexp.csv`, `unitlimit.csv`, `nyankoPictureBookData.csv` all have a non-unique first column. Per-unit stats are one file per unit (`unitNNN.csv`, fewer than 5 rows each: one row per form). Stage files (`stage*.csv`, `MapStageData*.csv`) are lists whose rows are not entities.

Independent implementations key these files by **row position**:
- S2, Battle Cats Ultimate, `battlecatsultimate/BCU_java_util_common` at `8920447e73bea56289a2da5a2a9294e24ff08c67`, file `pack/PackData.java` lines 155 to 159: reads `t_unit.csv`, discards two lines, then assigns one line per enemy in order, stripping everything after `//`. Lines 224 to 258: reads `unitbuy.csv` and `unitlevel.csv` one line per unit in order. `util/unit/Unit.java` lines 122 to 135: reads a unit's stats file one line per form.
- S2, tbcml, `fieryhenry/tbcml` at `9bb62d99b2b1e0da113c5592685a47f720bf7a4d`, file `src/tbcml/game_data/cat_base/enemy.py` lines 229 to 235: `csv.index = enemy_id + 2` for `t_unit.csv`. `src/tbcml/game_data/cat_base/cats.py` line 1347: stats file name `unit{cat_id+1:03}.csv`; line 1356 onward: `unitbuy.csv`, with the cat count taken as its number of lines (line 1365 onward).

Independence caveat: tbcml's README (S1, `9bb62d9`) credits Battle Cats Ultimate "for what some of the numbers mean in various csvs". The row-offset agreement (two header rows in `t_unit.csv`) is therefore labeled `cross-checked` with that caveat recorded; column meanings shared between them are not independent.

Empirical support (S1, history at `ce139aa`): across all EN, JP, KR and TW pairs tested, row counts only grew, and no old row content reappeared at a different index except in two explained cases:
- Placeholder rows. In JP `11.9.0jp` to `11.10.0jp`, `t_unit.csv` rows 619 to 623, and JP `13.3.0jp` to `13.4.0jp` rows 688 and 689, the old content was an exact copy of row 2 and the new content is different values. JP data appears to contain placeholder rows for entries that are filled in a later version. This matters for both diffs and parity (section 5 and OPEN_QUESTIONS Q4).
- A handful of `unitbuy.csv` rows in 13.5.0 to 13.6.0 (EN, KR, TW: 2 each) whose old content occurs elsewhere; not inspected individually.

Conclusion: the spec's second NO-GO condition is **not** triggered. Row order is the key for entity tables (`t_unit.csv` with a 2-row offset, `unitbuy.csv`, `unitlevel.csv`), justified by two implementations and by history. File name plus row index is the key for per-entity files (`unitNNN.csv`). For list-like stage files, row position is the only key and an inserted row shifts every row after it; these need a different diff treatment (DECISIONS D5).

### 3.7 Column counts change between versions (S1)

`t_unit.csv` (EN) column counts per row: 102 until 12.2.0, 103 at 12.3.0, 104 at 12.4.1, 105 at 13.1.0, a mix of 105 and 106 at 13.3.0, 110 at 13.7.0. JP reached 111 at 15.0.0. In each case the new column was appended (12.2.0en to 12.3.0en: every row changed only by a new column 102 with value `0`). Rows within one file can have different lengths (105 and 106 in the same file).

This conflicts with spec section 5, which treats any changed column count as a format change that must stop the pipeline. Under that rule 5 of the 33 EN version pairs (and 5 of 36 JP pairs) would refuse to build. See DECISIONS D4.

### 3.8 Real updates can change most rows of a file (S1)

- `unitbuy.csv`, `14.3.0en` to `14.4.0en`: 788 of 799 rows changed, all in column 14, each value multiplied by 10 (1 to 10, 2 to 20, ...). Same in JP, KR, TW.
- `unitbuy.csv`, `11.10.0` to `12.0.0` (EN): 261 rows changed, mostly column 50 (`50` to `60` in 239 rows, `40` to `50` in 18).

Whatever these mean (not interpreted here, A4), they are real data changes. A "changed share" threshold that fails closed would block these pairs. See DECISIONS D6.

### 3.9 Regional differences at the same version (S1)

`14.7.0en` (`f5303ad`) versus `14.7.0jp` (`1aea13d`): `t_unit.csv` 752 rows each, 0 differing; `unitlevel.csv` 830 rows each, 0 differing; `unitbuy.csv` 830 rows each, 273 differing, mostly column 57 (268 rows), then columns 19 and 51 (13 each). The DataLocal file name sets differ by 20 names (13 only in EN, mostly language-specific `.tsv` files). So "same ID, different values" (spec section 4 item 3) is real and measurable.

### 3.10 Licence (S1)

No LICENSE, COPYING or licence statement exists anywhere in the GitHub copy's history (`git log --all -- 'LICENSE*' 'COPYING*' 'license*'` returns nothing, 2026-10-19). README has no terms. Forgejo copy: not reachable, licence unknown.

## 4. Independent implementations read

| Project | Where read | Pinned commit | Licence evidence | Used for |
|---|---|---|---|---|
| Battle Cats Ultimate, common library | github.com/battlecatsultimate/BCU_java_util_common | `8920447e73bea56289a2da5a2a9294e24ff08c67` (2026-06-10) | none found: no LICENSE in history; README is one line | S2, row keying (section 3.6) |
| tbcml | github.com/fieryhenry/tbcml (README says see Codeberg; GitHub copy "may be deleted") | `9bb62d99b2b1e0da113c5592685a47f720bf7a4d` (2025-08-18) | GPL-3.0 (LICENSE file; `pyproject.toml` says GPL-3.0-or-later) | S2, row keying. Read only; no code copied. |
| BCSFE-Python | github.com/fieryhenry/BCSFE-Python | HEAD `85fb94cb` (ls-remote only) | not checked | not used |
| BCData `run.py` | as section 3 | `ce139aa` | none found | how folders and versions are produced |

Not read: `fieryhenry/battlecats` (CLAUDE.md section 3 forbids it). `battlecatsultimate/BCU_java_PC` returned an authentication prompt from `git ls-remote` (does not exist publicly or is private), 2026-10-19.

## 5. Name sources (not verified)

`resLocal` holds candidate name files: `Unit_Explanation<N>_<lang>.csv` (first field looks like a unit form name in the EN sample, followed by description text that must not be shipped), `Enemyname.tsv`, `StageName*_<lang>.csv`. Which field is the name and how a file number maps to `unit_id` is for bc-dataset to decide. tbcml's file numbering (`unit{cat_id+1:03}.csv`) suggests file number = ID + 1 for stats files, but that is one source and the canonical ID scheme belongs to bc-dataset. Status: single-source, not used.

## 6. Recon seeds checked

| Lead (seed) | Checked 2026-10-21 | Finding |
|---|---|---|
| BCData commits per release with messages like "jp 15.6.0 data" | GitHub copy history | Partly true for the GitHub copy: some messages are "jp 14.4.0 data", but many are "update game data", and two are wrong. 15.x on Forgejo not checkable. |
| BCData layout, version mapping, licence unverified | section 3 | Layout and mapping now verified for the GitHub copy. Licence: none found. |
| Battle Cats Ultimate licence unknown | section 4 | Still none found in BCU_java_util_common. |
| Versions: global 15.6, JP 15.7 | not checkable | Hosts blocked. GitHub copy stops at 14.7.0 EN, 15.0.0 JP. |
| Miraheze is canonical; Fandom stale after 13.6 | not checkable | Miraheze unreachable. Fandom reachable only through WebFetch. |
| piggecutlet/battlecats-events | blobless clone, HEAD `082278c` | exists; 96 commits 2025-11-02 to 2026-10-20; files `{en,jp,kr,tw}_{gatya,item,sale}.tsv`. Event data, not game-data diffs. No README.md or LICENSE at that path (404). No overlap with bc-changes. |
| bctggbcxghbn-blip/game-event-calendar | HEAD `3ac62d4` | README is in Japanese about an "エンドフィールド" (Endfield) event detector; no Battle Cats mention in README. Not Battle Cats. No LICENSE. |
| thasmin/bcplanner | HEAD `128e2b2` | "CatPlanner": gacha roll and Uber planner, encyclopedia, tier list. Last commit 2026-09-19. No LICENSE file. No version diffs. |
| GeckMan/Battle-Cats-Progress-Tracker | HEAD `165a0c0` | Next.js app with Prisma and Vercel config, 546 commits, last 2026-10-20. No LICENSE. No version diffs. |
| nicholas-c-git/battle-cats-ml | HEAD `fa2e64f` | Model to estimate event timing (README: "machine learning model that can estimate..."), files include event TSVs and `predict_epicfest.py`. No LICENSE. No version diffs. |
| twkim96/catsroll | HEAD `7aed257` | Gacha roll app (Hugging Face Space config in README). Apache-2.0 LICENSE. Outside this tool. |
| Battle-Cats GitHub organization | curl | github.com/Battle-Cats answered 403; org repos cannot be listed without the API. Unchecked. |
| godfat/battle-cats-rolls | curl | gitlab.com blocked. Unchecked. |

Additional repo found by web search: xirba13/battle-cats-gacha-explorer (HEAD `6f7f80c`, public-domain "Unlicense" text in LICENSE), a gacha web app. No overlap.

## 7. Name collision and overlap search

GitHub repository search was not available (API, web search page and `gh search repos` all returned 403 on 2026-10-21). This is a partial check only:

- `git ls-remote` on `ASM-21/bc-changes`, `ASM-21/bc-diff`, `ASM-21/bc-patchnotes`: none exist (authentication prompt, 2026-10-19).
- WebSearch (2026-10-19 and 2026-10-21) for `"bc-changes" battle cats github`, `github "bc-diff" OR "bc-patchnotes" battle cats`, and several phrasings of "Battle Cats game data diff between versions" returned no repository with those names and no tool that publishes per-version structured diffs. Results were tbcml, bcsfe, bcedd (PyPI), a gacha explorer, and Fandom version pages.
- Fandom version pages (for example Version_11.3_Update, read through WebFetch, summary only) have a "Release Dates" section listing Japanese and International dates without citations. These hand-written pages are the closest existing "what changed" resource; they are prose, per version, not structured diffs.

No overlapping maintained tool was found, but because GitHub search could not run, the collision check must be repeated with open network access before launch.

## 8. Release dates (lag ledger)

Not verified. Miraheze version pages, store listings (Apple, Google Play), APKMirror and archive.org were all blocked from the shell. Fandom version pages were reachable only through WebFetch, which returns a model summary (not citable as S3), and the one page read listed dates without sources. BCData commit dates are not release dates (spec section 3) and were not used as such.

## 9. Column meanings (layer 2)

No column label can be marked `confirmed` in this stage. BCU (`battle/data/DataUnit.java` lines 27 to 40 at `8920447`) and tbcml (`cats.py` lines 211 to 226 at `9bb62d9`) agree on several unit-stat column positions, but tbcml credits BCU for column meanings, so they are not independent (A3). The registry slice must come from bc-dataset (spec, "Inputs from sibling repos").

## 10. Top-up after bc-dataset inputs (2026-10-23)

Read: everything in docs/inputs/bc-dataset/ (snapshot of bc-dataset at `17e5326`, not yet audited by bc-dataset's Stage 3), plus the dev-only release zips its PROVENANCE.json lists (sha256 matched, unpacked in the session scratchpad, never committed). One new upstream read: the nyanko crate in Battle-Cats-Complete at `9597acbc7e3ef8e277b691dc376a108a886b41c8` (blobless git clone, 2026-10-23), files `data/src/cat/unit/unitbuy.rs`, `unitlevel.rs`, `unitid.rs` and `data/src/enemy/unit/t_unit.rs`, read for row keying only. Network: unchanged from section 2 (Forgejo, Codeberg and Miraheze still blocked; GitHub search still answers 403).

Each item that docs/STAGE1_REPORT.md listed for recheck:

| Item | What the inputs say | Effect here |
|---|---|---|
| `registry/columns.yml` labels | 120 columns and 47 abilities; none has registry status `confirmed` (that needs a wiki sample check, not yet recorded) | No layer 2 label is applied (DECISIONS D35, D36) |
| Placeholder rows (Q4) | Not addressed for rows; names drop the placeholder name ダミー | Rule stays single-source (D45) |
| Mass-change columns (Q12) | `unitbuy.csv` index 50 is `max_level` (single-source); index 14 unpublished | Both stay `col_<index>` (D46) |
| `docs/ID_SCHEME.md` | `unit_id` = file number minus 1; `form` = row; `enemy_id` = `t_unit.csv` row after 2 header lines; no `stage_id` | Matches this recon's 2-row offset and tbcml's `unit{id+1}` numbering. Adopted (D37); stages stay ungrouped |
| `docs/RECON.md` layout and versions | Same GitHub copy layout, same HEAD `ce139aa`, same last data commits; adds that `f5303ad` added `14.7.2jp` | Agrees (D44) |
| `docs/RECON.md` Forgejo | Leads: `game_data/<lang>/<version>/DataLocal/`, tags and tar.xz releases, robots.txt disallowing raw files, archives, release downloads, API and source views | Differs from D1's working assumption; Forgejo stays off and no adapter is built (D34, D41) |
| `docs/RECON.md` licences | BCData none found (agrees); adds nyanko (Apache-2.0) and battlecatsinfo (MIT) as sources | nyanko read here for row keys (D38) |
| `LATEST.json` | en 14.7.0, jp 15.0.0, kr 14.7.0, tw 14.7.0 from `ce139aa`; not published | Agrees with `latest.txt` (D42) |
| Name sources (Q11) | `names` table: unit form and enemy names per region, names only | Vendored with provenance (D39) |

Row keys from nyanko at `9597acb` (S2): `unitbuy.rs` L479-513 and `unitlevel.rs` L85-110 key rows by line position ("A line's position in the file is that unit's identifier, which blank lines do not disturb"); `t_unit.rs` L10 `HEADER_LINES: usize = 2`; `unitid.rs` L12-13 "each row describes one form in ascending order beginning with the normal form". This makes `unitlevel.csv` row keying cross-checked (Battle Cats Ultimate and nyanko).

Verdict check: the Stage 1 verdict GO WITH CHANGES still holds. No NO-GO condition and no stop condition from CLAUDE.md section 0 is triggered by the inputs (D47).

## 11. Blocked checks partly rerun outside the sandbox (2026-10-22, recorded 2026-10-29)

These two checks were run by the suite's recon runner on GitHub Actions in Andrew's private repository ASM-21/bc-suite-wip (run 39859381455, 2026-10-22), not from this sandbox. The orchestrator passed on the captures; they were read here.

Forgejo robots.txt (S1 for what it says). `https://git.battlecatsmodding.org/robots.txt`, HTTP 200, 1489 bytes, sha256 `83e400f6d6889795dc289e78c84681912a5816bed8877aebbd2bd05c4cf26102`. Its first line is "# The default Forgejo robots.txt". One group for `User-agent: *` disallows, among others, `/api/`, `/*/*/src/`, `/*/*/raw/`, `/*/*/commit/`, `/*/*/commits/`, `/*/*/tags`, `/*/*/branches`, `/*/*/archive/`, `/*/*/releases/download` and `/*.bundle$`. It does not list git's smart HTTP paths (`/<owner>/<repo>.git/info/refs`, `git-upload-pack`). This confirms bc-dataset's lead (D41) that raw files, archives and release downloads are disallowed for bots. Whether a scheduled `git clone` falls under the site's wishes is a question for the maintainer, not for the robots.txt text (Q17). Still unread: the Forgejo repository layout and its licence. fieryhenry has not been asked. So the live source stays off (D34, D58).

GitHub name search (the check Stage 1 could not run). The GitHub REST search API, one request per exact name: `bc-changes` 2 results, no repository with exactly that name; `bc-diff` 62 results, none with exactly that name; `bc-patchnotes` 0 results. None is related to Battle Cats. The overlap queries (including "battle cats diff" and "battle cats data") found no tool that publishes per-version Battle Cats data diffs; the nearest are data viewers and info sites (battlecatsinfo, Battle-Cats-Complete) and fieryhenry's BCData itself. Search results are a snapshot and only the first page per query was read. Result: no name collision; the name stays `bc-changes` (D14).
