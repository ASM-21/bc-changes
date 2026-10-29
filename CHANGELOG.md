# Changelog

All notable changes to this repo are listed here. The format follows
[Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), and versions
follow [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).
Breaking changes to outputs or schemas happen only in major versions.

## [Unreleased]

### Added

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
