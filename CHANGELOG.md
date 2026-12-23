# Changelog

All notable changes to this repo are listed here. The format follows
[Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), and versions
follow [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).
Breaking changes to outputs or schemas happen only in major versions.

## [Unreleased]

### Fixed

- Names now come from bc-dataset's published releases en-16.0.0, jp-16.1.0,
  kr-16.0.0 and tw-16.0.0 instead of unpublished 15.6.1 and 15.7.2 dry-run
  zips (D87). After the next scheduled update rebuilds the reports, 82 new
  units, forms and enemies in 17 reports that showed "(no name)" have a name,
  for example EN unit 886 and enemy 792 in 15.7.1 to 16.0.0 and JP units 882
  to 885 in 15.7.2 to 16.0.0, and six names follow the game's 16.0 renames. Column labels and the stand-in rule are unchanged.

- https://asm-21.github.io/bc-changes/ answered 404, because the site lives
  in `site/`; a root `index.html` now sends visitors there (D86). The README
  links the site and shows one screenshot of it.

- Accessibility: text boxes and drop-down menus now have borders with at least
  3:1 contrast in light and dark mode (WCAG 2.1 1.4.11), so they can be found on
  the page by people with low vision; the borders were about 1.5:1.

### Added

- docs/COLUMN_GUIDE.md: for each numbered column (`col_<index>`) of the unit,
  enemy, unit-buy, level-growth and stage files, the name, meaning, unit and
  better direction bc-dataset gives it, all single-source and not confirmed.
  Reports are unchanged (D85). `make verify` checks the page is current.
- Stand-in units (DECISIONS D73): a unit file that repeats the Cat's published
  values and has no name (bc-dataset's placeholder rule) is no longer a new
  unit. Reports list it under "Stand-in units (not counted as new)"; when it
  first gets values of its own it is a new unit and is listed under "Stand-in
  units filled". Parity leaves stand-ins out. Over the history, 13 JP unit
  files and unit 788 in EN and TW are stand-ins when added; 6 of them (JP 677
  to 679, 758, 778 and 810) get values of their own later.
- Forms from the picture book count (DECISIONS D74): a form is new when cell 2
  of the unit's `nyankoPictureBookData.csv` row rises (at most the file's
  rows), so 247 True Forms that fill a row the file already had are now
  listed (262 since the rebuild of 2026-11-27, D82). A row above the count is shown as "not a listed form".
- `labels/unit_rule.json`, vendored from bc-dataset's registry, and its schema.
- The four 14.3 to 14.4 `unitbuy.csv` pairs are accepted (DECISIONS D72) and
  published since the rebuild of 2026-11-26 (D78).
- `bc-changes vendor --releases DIR`: where to find the release zips that
  `docs/inputs/bc-dataset/PROVENANCE.json` names by file name (D79).
- Live source: versions newer than BCData's GitHub copy are read from BCData
  on fieryhenry's Forgejo by git (one shallow fetch of trees, then one batched
  fetch of the file contents a run needs), with his agreement and credit.
  `bc-changes fetch --live`, `bc-changes build --live`, exit code 4 when the
  host refuses. docs/LIVE_DATA.md has the Actions commands.
- Reports record each side's DataLocal tree id, repository and what its date
  means; pairs are rebuilt only when their content changes.
- First live data (GitHub Actions run 43681134056, BCData on Forgejo at
  `8644713`): 49 new version pairs, EN, KR and TW up to 15.6.1 and JP up to
  15.7.2, and the parity report for JP 15.7.2 versus EN 15.6.1. The run's logs
  are in `out/live-changes/`; docs/LIVE_DATA.md "Runs" has the record and the
  checks. The four 14.3 to 14.4 pairs stayed held then (accepted later, D72).

- Wiki cross-check lists filled for EN 14.7.0, JP 15.0.0 and EN 13.7.0, with
  investigated differences recorded under `explained` (new True Forms that fill
  an existing row; one placeholder enemy).
- Release dates for JP and EN, versions 12.0 to 15.7 and JP 16.0, from one
  wiki page; lag statistics now shown with n. The forecast stays hidden (its
  backtest fails).
- First golden case (wiki evidence): JP 14.2.0, unit 545 form 2, column 3.

- Diff engine in three layers: keyed and positional diffs of the `DataLocal`
  tables, column labels from bc-dataset's registry (confirmed entries only),
  and fixed-template Markdown reports.
- Sanity gates: repeat commits, format changes, mass changes (held for
  review), removed rows, report size.
- Reports for every consecutive version pair in the BCData GitHub copy, per
  region, with new units, forms and enemies by ID and name.
- Parity report (JP versus EN) grouped by unit, form and enemy, with both data
  versions and a staleness note.
- Release-date ledger with validation, lag statistics with n, and a modeled
  forecast hidden until it has enough data and passes its backtest.
- `bc-changes` command: fetch, build, diff, lag, vendor, crosscheck, issues,
  site.
- Update workflow, "Add a release date" issue form, static site, wiki
  cross-check harness with empty templates.
- Built on bc-template: shared tools, CI and keepalive workflows, "Report a
  wrong value" issue form.
- `key_independence_unproven` in `labels/file_families.json` and in each
  report's file entries, and `independence_unproven` in `labels/columns.json`
  and the family ID rules, for the cross-checked* label (DECISIONS D59, D62).

### Changed

- Wiki cross-check (DECISIONS D83): units 222 to 225 form 2 in EN 13.7.0 and
  unit 810 in JP 15.0.0 are now expected items, each citing its unit page's
  revision, because those pages give the same versions as the reports (the
  version pages leave them out). EN 13.7.0 has 19 matched and 1 explained
  (unit 111); JP 15.0.0 passes with 19 matched and nothing explained. No
  report changed.
- README and docs/HOW_TO_READ_A_DIFF.md say that "new" in a report means new
  in that version's game files, not that players could get it then
  (DECISIONS D84): EN unit 810 is in the 14.4.0 files with values of its own,
  and its wiki page says EN 14.6. Whether to mark such cases is OPEN_QUESTIONS
  Q20. No report changed.
- Report format 10 (DECISIONS D77): every pair and the parity report rebuilt
  by GitHub Actions run 45912475276 (D78): 161 pairs published, 0 held; over
  the history 247 more forms and 15 stand-ins; parity leaves out ten JP
  stand-ins (737 values). The wiki cross-check passes again, and the new
  change lines still match bc-dataset's tables (18,588 values, 0 different).
- The live build fetches in two batches (the second for unit files the form
  count needs although they do not differ; D74).
- update.yml runs once a day, at 17:41 UTC; with bc-dataset's run the suite
  reads the Forgejo twice a day (DECISIONS D75).
- `bc-changes crosscheck` reports a list as pending while its report predates
  the current inputs (D77); the three lists are updated for format 10.
- ship-check exempts `docs/inputs/` by path, not any folder named `inputs`
  (D76).
- After the audit: row-key and ID rules are single-source, because the sources
  that agreed were not independent (DECISIONS D59, D62, D64). No diff value
  changed.
- A keyed file added or removed whole (a new unit's stats file) lists its rows
  with values; whole stage and map files keep counts only (DECISIONS D49, D63).
  Report format 7.
- Column registry and names re-vendored from bc-dataset `b584f08`; names
  unchanged (DECISIONS D64).
- A `bc-changes vendor` run that changes nothing keeps the old date, so nothing
  is rebuilt (DECISIONS D61).
- ship-check allows sibling-repo copies in folders named `inputs` above the
  data-file size limit (DECISIONS D65).
- docs/HUMAN_VERIFICATION.md step 4 gives the exact files of the four held
  pairs and what to decide (DECISIONS D68).
- The README example now shows the newest EN report that changed at least one
  file (DECISIONS D69).
- Column registry and names re-vendored from bc-dataset `f48d1eb` (live data:
  EN, KR and TW 15.6.1, JP 15.7.2). Sixteen stat columns are now labeled
  cross-checked* there; none is confirmed, so no column name is applied
  (DECISIONS D70).
- Every report and the parity report rebuilt with those names (GitHub Actions
  run 44633423220); no diff value changed (DECISIONS D71).
- Docs say how stand-in unit files and unit rows above the form count show in
  reports and parity (OPEN_QUESTIONS Q18, Q19).

### Fixed

- Delta audit 3 (docs/AUDIT.md): a True Form found by the picture book count
  was not listed when the unit file changed only in its line endings
  (DECISIONS D80). 15 forms are missing from four history reports (EN 12.0.0
  to 12.1.0; EN, KR and TW 12.6.1 to 12.7.0) were listed by the live
  rebuild 46020929158 (D82), which changed only those four reports.
  Docs now say who the orchestrator is and that its captures are not public
  (D81).
- A history report named a renamed folder by its later name next to the
  older commit it is stamped with (EN 12.0.0; D76).
- A claim marker in docs/UPSTREAM.md sat inside a code span, so the commit it
  states was never checked; unused claim producers removed; Node no longer
  warns about the module type (D76).
- The README example block was empty when the newest EN report had no
  "Format events" section (DECISIONS D69).
- The parity dates in README.md and docs/PARITY.md said "uploaded" for the
  date of a live commit read; they now say "uploaded <date> or earlier" for
  Forgejo data and "uploaded <date>" for the GitHub copy (DECISIONS D69).
- Delta audit 2 (docs/AUDIT.md): a run with nothing new no longer downloads
  the parity pair's files from the live host again; a build without `--live`
  stops instead of replacing the parity report with older data; the README
  release-date range is given per region.
- Report format 9: the fixed date sentence in each report and in the parity
  note says what a live date means (the date of the commit read, data
  uploaded then or earlier), and a pair joining the GitHub copy and the
  Forgejo names both repositories. In the committed reports since the format
  10 rebuild (D78).
- docs/inputs/bc-dataset/PROVENANCE.json and docs/AUDIT.md named folders on
  the build machine; they now give file names only, and a test fails if a
  build-machine path comes back in any tracked file (D79).
- The README parity sentence read "7 form"; it now reads the same for any
  count (D78).
