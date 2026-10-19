# SPEC: bc-changes

Repo name: `bc-changes`. Alternates if there is a name collision: `bc-diff`, `bc-patchnotes`.
Repo description (apply later): "What changed in every Battle Cats update, as structured diffs, plus what is in the JP version that has not reached EN yet. Auto-generated from game data."
Extra topics: `patch-notes`, `changelog`, `balance-changes`, `data-diff`, `jp-leaks`.

Read the sections "Stage 1 stop conditions" and "Inputs from sibling repos" at the end of this file before starting Stage 1. This file is saved as docs/SPEC.md in the repo.

## 1. What this is and who it is for

A pipeline that diffs consecutive game-data versions per region and publishes (a) machine-readable diffs, (b) deterministic human-readable change reports, (c) a parity report of content present in JP data but absent from EN data, and (d) a documented history of the JP-to-EN release lag. Audiences: players planning cat food and tickets who watch JP for upcoming content, content creators, wiki editors writing version pages, analysts studying balance changes.

## 2. Why it is worth building (October 2026 research; confirm in Stage 1)

- Wiki version pages are written by hand, one region at a time. battlecats-db.com covers JP only and is closed. EN players routinely watch JP for what is coming; JP led global by about 3 weeks for 15.6 (JP August 24, global September 14, 2026, per research).
- Nobody publishes structured, per-version, cross-region diffs.

## 3. Upstream facts to verify in Stage 1

- BCData (fieryhenry): Forgejo at git.battlecatsmodding.org/fieryhenry/BCData, Codeberg, and an archived GitHub copy (older). Record how versions and regions are laid out, how a version maps to a commit, file formats and encodings, and license status (unverified per research).
- Whether a file has a stable row key (an ID column, or row order). This decides how diffs must be computed. Record the answer per file with sources.
- Whether the bc-dataset column registry exists yet. If not, use a minimal vendored registry (section 5) and fixtures.
- Release dates per region per version: find citable sources (Miraheze version pages, store changelogs). BCData commit dates are NOT release dates.
- If Forgejo or Codeberg is unreachable from your sandbox, develop against the GitHub mirror (older versions) and fixtures, and design the first live run for Actions.

## 4. v1 scope

1. Diff engine, three layers (section 5).
2. Per-region, per-version-pair outputs under `changes/<region>/<from>__<to>.json` and `.md`.
3. Parity report: `parity/<ahead>_vs_<behind>.json` and `.md` (default JP ahead of EN), by entity type (units and forms, enemies, stages), plus "same ID, different values" for regional differences, always stamped with both sides' data versions.
4. Release-date ledger `data/release_dates.yml` (curated, each entry with a citation URL, validated), and `lag.json` computed from it.
5. Static viewer in `site/`: pick region and version pair, read the report, search by unit ID or name, see parity. Plain HTML reading its own JSON.
6. Update workflow: detect a new upstream data version, build the new pair, commit only derived outputs, open one issue on anomalies. No raw upstream data is ever committed (CLAUDE.md section 3); the workflow shallow-fetches upstream at run time.

## 5. The three diff layers

- Layer 1, raw diff: file, row key, column index, old value, new value; added and removed rows. Always correct and never interpreted. Diff by key, so reordering rows does not show as change. A changed column count or a changed key scheme is a format change: stop and open an issue instead of producing a misleading diff.
- Layer 2, labeled diff: apply column labels from `labels/columns.json`, a vendored copy of bc-dataset's registry slice (PROVENANCE.json), ONLY for columns with status `confirmed`. Everything else keeps the label `col_<index>` and is flagged "meaning not confirmed". Until bc-dataset exists, ship a minimal registry with only what you can confirm from two sources, which may be very little. That is acceptable.
- Layer 3, report: deterministic templated Markdown per pair: new content (by ID and name), removed content, changed values with direction (`buff`, `nerf`, `neutral`, `unknown` from the registry's `higher_is_better`; unknown stays unknown). No LLM-written prose. Stable ordering. Size caps per section with a pointer to the JSON.
- Names come only from verified name sources, names only (CLAUDE.md section 3).

## 6. Parity and lag, with honesty

- "In JP data, not in EN data" can mean the EN client has not shipped it, or that the EN data in the source repo is stale. Always print both data versions and commit dates next to every parity claim, and explain this in the report header.
- Lag statistics: median and range of JP-to-EN lag from `release_dates.yml`, with n. Forecast of EN arrival for the current JP version only if n is at least a documented minimum (default 5), labeled `modeled`, and hidden otherwise. `data/release_dates.yml` is the contribution surface: add an issue form "Add a release date" requiring a citation URL.

## 7. Docs to write

README (the order in CLAUDE.md section 5; first example is one real change report excerpt from `make claims`), docs/HOW_TO_READ_A_DIFF.md (plain-language guide to layers, buff and nerf labels, and what "meaning not confirmed" means), docs/PARITY.md (what "not in EN data yet" means and does not mean), docs/LAG.md, docs/DATA_DICTIONARY.md, docs/MAINTAINING.md, docs/UPSTREAM.md (how versions and commits map, key scheme, license status).

## 8. Edge cases that need tests

Added, removed and modified rows; reordered rows; whitespace and encoding differences that must not register as changes; a changed column count; a file that disappears; a region whose data version is behind; numeric values that differ only by formatting; huge diffs (more than a configured share of rows changed means probable format change: fail closed); two upstream commits for one version; a version missing for one region.

## 9. Accuracy plan specific to this tool

Adversarial audit items below are run in Stage 3 by a fresh session. Stage 2 runs only the 5-record self-check from CLAUDE.md section 9.

- Tests use `SYNTHETIC_` mini-datasets that exercise every change type, determinism (same input gives byte-identical outputs), idempotence, direction logic, and the rule that unconfirmed columns are never labeled.
- Cross-check against the wiki: choose three historical version updates documented on the Miraheze version pages (research suggests 15.6 added Catman's Ultra Form and a new Uber; confirm before using) and write a harness that compares your report's new-content list to a human-filled `data/crosscheck/<version>.yml` (each expected item with the wiki URL). Ship the harness and empty templates; the filling is a human task in docs/HUMAN_VERIFICATION.md.
- Adversarial audit: hand-diff 20 random changed rows from raw upstream files and compare; try swapping the key assumption (row order versus ID) on fixtures and show what changes; list every place where a column label rests on one source.

## 10. Repo layout

`src/bc_changes/` (fetch, key, diff, label, report, parity, lag, site), `labels/columns.json`, `data/release_dates.yml`, `changes/`, `parity/`, `fixtures/`, `schemas/`, `site/`, `tests/`, `docs/`, `.github/workflows/{update.yml, ci.yml, keepalive.yml}`.

## 11. Acceptance criteria

1. `make verify` passes from a fresh clone using fixtures only.
2. Every layer-2 label comes from a `confirmed` registry entry; everything else is `col_<index>`.
3. Reports are deterministic and contain no generated prose beyond fixed templates.
4. Parity output always carries both data versions and the staleness explanation.
5. `release_dates.yml` entries all have citations and pass validation; lag statistics show n.
6. No raw upstream data exists in the repo or its history.
7. Every README number comes from `make claims`.

Stretch (after all of the above): per-unit history pages (all changes to one unit across versions), an Atom feed of new change reports.

## Stage 1 stop conditions

NO-GO if any of these holds after you have actually tried:
- Per-version data cannot be retrieved for at least two consecutive versions in at least one region.
- The main data files have no stable row key and you cannot justify a row-order method from sources.

GO WITH CHANGES if:
- Only one region has usable history: drop the parity report from v1, keep per-version diffs, and say so in the README.
- Release dates for the versions in range cannot be cited: ship the diffs without the lag ledger.

Also report how a version maps to an upstream commit, and whether two commits can exist for one version.

## Inputs from sibling repos

Copy from the finished bc-dataset into `docs/inputs/bc-dataset/`: registry/columns.yml, docs/ID_SCHEME.md, docs/RECON.md (BCData layout, version mapping, licence evidence), LATEST.json. The registry slice for `labels/columns.json` must come from this, not from a guess.
