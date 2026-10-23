# Stage 1 report: bc-changes

Recon dates: 2026-10-19 and 2026-10-21 (UTC). Details and citations: docs/RECON.md. Choices: docs/DECISIONS.md. Unknowns: docs/OPEN_QUESTIONS.md.

## Verdict

**GO WITH CHANGES**, with three parts left INCONCLUSIVE because hosts were blocked.

Neither NO-GO condition is triggered, tested against the BCData GitHub copy:
- Per-version data was retrieved for long runs of consecutive data versions in all four regions (EN 33 pairs, JP 36, KR 22, TW 21).
- The main tables have no ID column, but row order is a justified key: two implementations (Battle Cats Ultimate and tbcml) read them by row position, and three years of history show rows only appended.

The GO WITH CHANGES condition "release dates cannot be cited" applies provisionally: no citable date could be read here, so the lag ledger ships empty (D11). The parity report stays in v1, because JP and EN both have usable history.

Inconclusive because blocked: the live upstream (Forgejo), its licence, release dates, and the GitHub name-collision search. Hosts blocked from this sandbox: git.battlecatsmodding.org, codeberg.org, battlecats.miraheze.org, battlecats.fandom.com (shell), gitlab.com, bc.godfat.org, apps.apple.com, play.google.com, www.apkmirror.com, archive.org, ponos.co.jp; github.com web pages, the GitHub API, and GitHub search answered 403. Recommendation: rerun the Forgejo, licence, release-date and name-search checks with open network before M3 (delivery). Stage 2 milestones M1 and M2 can proceed on the GitHub copy.

## Evidence table

| Upstream fact | Source | Result | Status |
|---|---|---|---|
| BCData live repo moved to Forgejo; GitHub copy no longer used | BCData README at `ce139aa` | Stated in README | single-source |
| GitHub copy coverage | BCData history, `latest.txt` at `ce139aa` | EN 11.7.1 to 14.7.0, JP 11.7.2 to 15.0.0, KR and TW 12.4.1 to 14.7.0; last data commit 2025-11-06 | single-source (S1) |
| Layout: `<version><region>/DataLocal`, `resLocal*`; HEAD keeps only the newest folder per region | `run.py` and tree at `ce139aa` | Confirmed; old versions live only in history | cross-checked (code and tree agree; same author) |
| Version maps to folder name, not commit message | history, 275 commits | Two commit messages name the wrong version | single-source (S1) |
| Two commits can exist for one version | history | Yes: 7 folders; the checked ones were line-ending, padding or split uploads | single-source (S1) |
| Versions can be skipped | `apk_list.json` vs history | EN 13.3.1 listed, never in BCData | single-source (S1) |
| Encoding: UTF-8, mixed CRLF and LF, 8 BOM files, `//` comments | full scan of two version folders | Confirmed | single-source (S1) |
| `t_unit.csv` keyed by row, 2 header rows | BCU `PackData.java` L155-159 at `8920447`; tbcml `enemy.py` L229-235 at `9bb62d9` | Agree | cross-checked, with caveat: tbcml credits BCU for CSV meanings |
| `unitbuy.csv`, `unitlevel.csv` keyed by row; `unitNNN.csv` one row per form | BCU `PackData.java` L224-258, `Unit.java` L122-135; tbcml `cats.py` L1344-1370 | Agree on row keying | cross-checked (same caveat) |
| Rows only appended over time | history, EN, JP, KR, TW | Yes, except placeholder rows filled later in JP | single-source (S1) |
| Column counts change between versions | history | `t_unit.csv` 102 to 110 (EN), 111 (JP 15.0.0); appended columns | single-source (S1) |
| Real updates can change most rows of a file | history | `unitbuy.csv` 14.3.0 to 14.4.0: 788 of 799 rows | single-source (S1) |
| Same version differs by region | `14.7.0en` vs `14.7.0jp` | `unitbuy.csv` 273 rows differ; `t_unit.csv` none | single-source (S1) |
| bc-dataset column registry exists | docs/inputs/bc-dataset/ | Not yet | n/a |
| Release dates per region | Miraheze, stores, APKMirror, archive.org | Blocked; one Fandom page read only through a summarizing tool, no citations | unverified |
| Global 15.6, JP 15.7 | Forgejo, Miraheze | Blocked | unverified |
| BCData licence | history at `ce139aa` | None found | single-source (absence) |

## What failed or is unverified

- Forgejo BCData: not reachable (CONNECT 403 by curl and git, 2026-10-19 and 2026-10-21). Its layout, its 15.x coverage and its licence are unverified (Q1 to Q3).
- Codeberg: not reachable. The seed that Codeberg holds BCData is not confirmed; the GitHub README links Codeberg only for BCSFE-Python and tbcml.
- Release dates: none citable (Q6).
- Column meanings: no independent pair of sources (Q9).
- IDs and names: belong to bc-dataset, which does not exist yet (Q10, Q11).
- GitHub repository search: unavailable (Q13).
- JP placeholder rows: seen in the data, meaning not confirmed (Q4).

## Proposed scope changes

1. Append-only column growth becomes a reported change type instead of a hard stop (D4). Under the spec as written, 5 of 33 EN pairs and 5 of 36 JP pairs would never publish.
2. The changed-share gate holds a pair for human release instead of failing it forever (D6).
3. Two diff modes: keyed for entity tables and per-entity files, positional with an "inserted or removed rows" flag for stage list files (D5).
4. Placeholder rows are tagged and left out of parity counts (D7).
5. v1 ships with no layer 2 labels and no names until bc-dataset delivers (D9, D10). Reports use file and row.
6. The lag ledger ships empty, with validator and issue form; statistics hidden at n below 5 (D11).
7. v1 covers APK-shipped data only (what BCData captures), and the README says so (Q15).
8. Until Forgejo is checked, the published history is the GitHub copy (through EN 14.7.0, JP 15.0.0), and the README says how old that is.

## Licence and terms findings

| Upstream | Use | Evidence | Status for NOTICE |
|---|---|---|---|
| BCData (GitHub copy) | data source at run time; nothing raw committed | No licence file or statement in the whole history | none found |
| BCData (Forgejo) | planned live source | blocked | unverified |
| Battle Cats Ultimate (BCU_java_util_common) | read for row keying only | No licence file in history; one-line README | none found; read only, no code copied |
| tbcml | read for row keying only | GPL-3.0 LICENSE; `pyproject.toml` says GPL-3.0-or-later | GPL-3.0-or-later; not copied, not a dependency |
| Game data itself | derived diffs only | CLAUDE.md section 3: facts and numbers, no raw dumps | PONOS property; non-affiliation text required |

No evidence was found that the planned use is forbidden. Absence of a licence on BCData means the tool must not copy or redistribute BCData files, which the spec already forbids. Recommend telling fieryhenry before launch (LAUNCH_CHECKLIST).

## Name collision result

Partial. `ASM-21/bc-changes`, `ASM-21/bc-diff` and `ASM-21/bc-patchnotes` do not exist. Web searches found no repo with these names and no tool that publishes structured per-version Battle Cats data diffs. GitHub repository search (API, web, gh CLI) answered 403, so the required search by name and description could not run. Overlap check on the seeds: none of piggecutlet/battlecats-events (event TSVs, active), thasmin/bcplanner (gacha planner), GeckMan/Battle-Cats-Progress-Tracker (progress app), nicholas-c-git/battle-cats-ml (event prediction), twkim96/catsroll (gacha), xirba13/battle-cats-gacha-explorer (gacha) does version diffs. bctggbcxghbn-blip/game-event-calendar is not about Battle Cats. The closest existing resource is hand-written wiki version pages. On current evidence the tool is still worth building.

## Decisions I need from Andrew

1. Accept appended columns as a reported change type instead of a stop (D4)? Recommended default: yes.
2. Hold mass-change pairs for maintainer release rather than failing them permanently (D6)? Recommended default: yes.
3. Start Stage 2 (M1, M2) on the GitHub copy before Forgejo is checked? Recommended default: yes, and rerun the blocked checks before M3.
4. Wait for bc-dataset before adding any labels or names? Recommended default: yes; ship file and row only until then.
5. Keep parity in v1 even though the GitHub copy's JP and EN data are from 2025? Recommended default: yes, with the dates printed on every claim.
6. Ask fieryhenry about BCData use before launch? Recommended default: yes, as a courtesy and to learn the licence.
7. Keep the name `bc-changes`? Recommended default: yes, pending a real GitHub search.

## Items to recheck once bc-dataset outputs are copied in

- `registry/columns.yml`: build `labels/columns.json` from `confirmed` entries only; check whether it confirms the placeholder pattern (Q4) and the meaning of the mass-change columns (Q12).
- `docs/ID_SCHEME.md`: row and file-number to `unit_id`, `form`, `enemy_id`, `stage_id` (Q10); compare with the `t_unit.csv` 2-row offset and tbcml's `unit{id+1}` file numbering.
- `docs/RECON.md`: compare its BCData layout, version mapping and licence findings with this recon; log every difference in DECISIONS.
- `LATEST.json`: compare with Forgejo `latest.txt` and with the versions found here.
- Name sources (Q11).

## Stage 2 estimate

| Milestone | Content | Sessions |
|---|---|---|
| M1 contracts | schemas for change, parity, lag outputs; file-family table; normalization spec; golden-test loader; empty but valid outputs; claims | 1 |
| M2 core | fetch from a git URL with a pinned commit; normalize; keyed and positional diff; anomaly gates (format change, mass change, repeat commits); parity; lag from an empty ledger; deterministic Markdown reports; SYNTHETIC fixtures plus small real samples | 2 |
| M3 delivery | update workflow (shallow, blobless fetch at run time, nothing raw committed), CLI, static site | 1 to 2 |
| M4 docs and handoff | README, HOW_TO_READ_A_DIFF, PARITY, LAG, UPSTREAM, ACCURACY, HUMAN_VERIFICATION, FIRST_RUN and LAUNCH checklists, 5-record self-check | 1 |

Total: about 5 to 6 sessions, plus a short Stage 1 rerun for the blocked checks before M3, plus the bc-dataset integration pass when its outputs exist.

## Top-up after bc-dataset inputs (2026-10-23)

The bc-dataset snapshot at `17e5326` (not yet audited) was read and every item in "Items to recheck" above was rechecked; details in docs/RECON.md section 10 and DECISIONS D34 to D47.

- Verdict: **GO WITH CHANGES still holds.** No NO-GO or stop condition is triggered.
- Labels: the registry exists but has no `confirmed` entry, so v1 still applies no layer 2 label. The labels switch on by re-vendoring once bc-dataset records its wiki checks.
- IDs and names: available now. Reports show `unit_id`, `form` and `enemy_id` with names from bc-dataset's names table. Stages stay ungrouped, because bc-dataset defines no `stage_id`.
- Forgejo: bc-dataset's leads say its layout differs from the GitHub copy and its robots.txt disallows raw and release downloads. Per the orchestrator's decision of 2026-10-22 (D34), the live Forgejo source stays off; the GitHub copy is the source.
- Row keys: `unitlevel.csv` keying is now cross-checked (nyanko read at `9597acb`).
