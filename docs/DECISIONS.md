# DECISIONS

Choices made without asking, per CLAUDE.md section 0 (pick the conservative default and log it). Each one lists what Andrew can overrule. Evidence references point to docs/RECON.md.

## Stage 1 (2026-10-19 to 2026-10-21)

D1. Develop against the BCData GitHub copy; design the live run for Forgejo in Actions.
Forgejo (git.battlecatsmodding.org) and Codeberg were blocked in this sandbox (RECON section 2). The GitHub copy at `ce139aa` holds history from 2022-07-27 to 2025-11-06 in four regions (RECON 3.4, 3.5). CLAUDE.md A10 allows a GitHub mirror as the second source. The first live run against Forgejo happens in GitHub Actions and must be designed so that a failed or surprising first run changes nothing. The Forgejo layout is not assumed to match the GitHub copy; the fetch module must check it (`latest.txt` format, folder naming) and fail closed on mismatch.

D2. A data version is `(region, folder version)`, identified by the folder name, never by the commit message.
Commit messages are wrong in at least two cases (RECON 3.4). Unsuffixed early folders (`11.7.1` to `12.1.0`) are mapped to `en` with status `single-source` (commit messages only), recorded as a mapping table in docs/UPSTREAM.md rather than inferred in code.

D3. When one version has several commits, use the last commit in which the folder exists, and diff the earlier trees against it after normalization.
Observed repeat commits were line-ending or padding rewrites or split uploads (RECON 3.4). If normalized content differs between commits of one version, the pipeline opens an anomaly issue and does not publish a diff for pairs touching that version until a human marks which tree is canonical.

D4. Appended columns are a recognized change type, not a format break. (Departs from spec section 5; Andrew to confirm.)
`t_unit.csv` gained columns five times in EN history and rows within one file can differ in length (RECON 3.7). Proposed rule: if every old column keeps its index and only trailing columns are added, report a `columns_appended` event for the file and diff the shared columns normally; new columns are listed as added with their values. Any other column change (columns removed, or old values shifted to new indexes, detected by a high share of rows changing in a pattern consistent with a shift) remains a format change and fails closed as the spec says. Conservative fallback if Andrew rejects this: keep the spec rule and accept that those pairs are not published.

D5. Two diff modes chosen per file family from a vendored, reviewed list.
Entity tables keyed by row (`t_unit.csv` with a 2-row header offset, `unitbuy.csv`, `unitlevel.csv`, and similar) and per-entity files (`unitNNN.csv`, key = file name + row) use keyed diffs (RECON 3.6). List-like files (`stage*.csv`, `MapStageData*.csv`) have no row identity; for them layer 1 reports a positional diff and also flags "rows inserted or removed, later rows shifted" when the row count changes, instead of claiming many independent value changes. The reports never interpret list-file rows. The file-family table is data, cited to RECON, and any file not in it gets the conservative positional mode with no labels.

D6. The changed-share gate opens an issue and holds the pair; it does not discard it. (Clarifies spec section 8; Andrew to confirm.)
Real releases change most rows of a file (788 of 799 rows of `unitbuy.csv` in 14.3.0 to 14.4.0, RECON 3.8). Rule: above the threshold, the pair is built but not published; an issue is opened; a maintainer adds an entry to an `accepted_mass_changes` list (file, pair, reviewer, reason) to release it. This keeps "fail closed" while not blocking real updates forever.

D7. Placeholder rows are reported, not hidden.
JP data contains rows that are exact copies of row 2 of `t_unit.csv` and later receive real values (RECON 3.6). Rows identical to the file's known placeholder pattern are tagged `placeholder_row` in layer 1, so a later fill shows as "filled placeholder", and parity does not count them as "in JP". The placeholder pattern itself is `single-source` (data inspection only) until bc-dataset or a second source confirms it. If it cannot be confirmed, the tag is shown as `unverified` with the raw evidence.

D8. Normalization before diffing.
Strip a UTF-8 BOM, convert CRLF to LF, strip trailing padding control bytes, drop text after `//` on DataLocal CSV lines, trim surrounding whitespace on each field, drop trailing empty fields and blank trailing lines (RECON 3.3). Numeric fields are compared as numbers only when both sides parse as integers; anything else compares as trimmed text. Each normalization step is a named, tested function so the audit can switch it off and see the effect.

D9. No layer 2 labels until bc-dataset's registry arrives.
No column meaning has two independent sources (RECON section 9). The vendored `labels/columns.json` starts empty with a PROVENANCE note explaining why. Every column is `col_<index>` with "meaning not confirmed". This is the spec's own fallback.

D10. No names in reports until bc-dataset's ID and name sources arrive.
Name files exist (RECON section 5), but the field layout and the file-number-to-ID mapping are single-source. Reports show file name and row index until then. Description text in `resLocal` is never read into outputs (CLAUDE.md section 3).

D11. Lag ledger ships empty with its validator and issue form; lag statistics hidden while n is below the minimum.
No release date could be read from a citable source in this sandbox (RECON section 8). `data/release_dates.yml` starts empty; `lag.json` reports n = 0 and no statistics; the forecast stays hidden (spec section 6, minimum n = 5). This is the spec's GO WITH CHANGES path for uncitable dates, applied provisionally because the hosts were blocked rather than shown to lack dates.

D12. Parity compares the newest JP and EN data versions available, and prints the staleness explanation and both commit dates on every claim (spec section 6). With the GitHub copy that means JP `15.0.0` against EN `14.7.0`, both from 2025, which the report header must say plainly.

D13. Sibling inputs: nothing to reconcile yet.
docs/inputs/bc-dataset/ is empty (RECON section 1). No differences between sibling output and the spec can be listed. This must be redone when bc-dataset's files are copied in.

D14. Name: keep `bc-changes`.
No collision found in the partial checks that could run (RECON section 7). GitHub repository search was unavailable, so this is provisional.
