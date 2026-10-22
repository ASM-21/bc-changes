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

## Stage 2 (from 2026-10-21)

D15. Andrew's decisions on the Stage 1 report (2026-10-21): all seven recommended defaults accepted. D4 (appended columns are a change type) and D6 (mass changes are held, not failed) are confirmed. Stage 2 starts on the BCData GitHub copy; the blocked checks (Forgejo layout and licence, release dates, GitHub name search) are rerun before M3. No layer 2 labels and no names until bc-dataset's outputs exist. Parity stays in v1 with both data versions and dates on every claim. Andrew asks fieryhenry about BCData use before launch. The name stays bc-changes. This session runs M1 and M2 only.

D16. Only `DataLocal/` is compared. `resLocal*` holds localized text, including descriptions that must never be shipped (CLAUDE.md section 3), so it is never read. Names arrive later from bc-dataset (D10).

D17. Values that are not plain numbers are never printed. A scan of `14.7.0en/DataLocal` at `ce139aa` (2026-10-22) with the normalizer found no such values in the keyed families, but found Japanese text outside `//` comments in 5 `MapStageData*` files and odd tokens in 2 `stage*` files. Comparison uses the real values; output shows `[text]` in place of any value that is not a plain number. Conservative fallback for a fact we cannot see: the change is still reported, only its text is withheld.

D18. Numeric equality extends D8 to decimals: two plain numbers are equal when equal as decimals, so `010` and `10`, or `1.0` and `1`, are not a change (spec section 8, "numeric values that differ only by formatting"). A file whose rows all compare equal is unchanged even when its normalized hash differs.

D19. `//` comments are stripped from `.csv` files only. Other text files (`.json`, `.tsv`, `.preset`) are compared whole after BOM, padding and newline normalization, because `//` can be part of a value there (for example a URL). Files that are not UTF-8 are compared by raw bytes. All of these are file_only: counts and hashes, no values.

D20. Correction to RECON 3.6: `unitlevel.csv` is keyed by row in Battle Cats Ultimate (`PackData.java` L257-263 at `8920447`), but tbcml at `9bb62d9` does not read this file (`git grep`, 2026-10-22). Its key status in `labels/file_families.json` is single-source, not cross-checked.

D21. Outputs carry no wall-clock retrieval time, because the spec requires byte-identical outputs for the same input. Provenance is the repository URL, the full commit sha and the commit date of each side, which pin the exact bytes read.

D22. The lag output lives at `lag/lag.json` (the spec names the file but not its folder). The forecast's backtest is leave-one-out on the known pairs; the forecast is hidden when n is below 5 or the largest backtest error is above 7 days. The median is rounded half up to whole days for the prediction. Both limits are parameters and are printed in the output.

D23. Parity is grouped by file and row, not by entity type. Mapping files and rows to units, enemies and stages belongs to bc-dataset's ID scheme (D10, Andrew's decision 4). The grouping is added when bc-dataset's outputs arrive.

D24. Code lives in `src/bc_changes/` (spec section 10) and pytest finds it through `pythonpath`. The package is not installable yet; packaging and the CLI are M3. Writers that produce committed outputs use `tools/stable_json.py`, which exists only in a repo checkout; the pipeline always runs from a checkout.

D25. A keyed file whose row count shrinks, or whose widest row loses columns, is not an ordinary change. Rows removed from a keyed file hold the pair (like D6) because history shows rows only appended. Columns removed, or old values shifted to new indexes, is a format change: the pair fails and is not built (spec section 5).

D26. Removing `template_demo/` in M1 switches on the ship-check step in `.github/workflows/ci.yml`, which fails until M4 replaces the skeleton docs (README, ACCURACY, HUMAN_VERIFICATION, FIRST_RUN_CHECKLIST, LAUNCH_CHECKLIST, MAINTAINING, TAKEDOWN). The workflow is template code and is not changed. Nothing is pushed before M4, so CI never runs in that state. `make verify` passes after every milestone.

D27. Correction to RECON 3.8: in `unitbuy.csv` from EN 14.3.0 to 14.4.0, column 14 was not simply multiplied by 10. Small values were (1 became 10), but 1009 became 1000090 and 1930 became 1910000 (real sample in `fixtures/real/unitbuy_mass_change`, commits `824f872` and `04b9019`). The meaning stays UNKNOWN (Q12); the diff reports the values as they are.

D28. "Reordering rows does not show as change" (spec section 5) holds for files with an ID column. The reviewed BCData families have none: the row index is the identity (RECON 3.6), so in a keyed file a swap of two rows is reported as changed values, which is what the data says. In positional files a moved row is reported as a removed run and an inserted run, never as changed values. Tests: `tests/test_diff.py`.

D29. The mass-change gate (D6) counts rows of keyed files only, needs at least 20 rows in the old file, and holds the pair above 50% of rows changed. A row whose only change is values appended at the end is not counted, because the `columns_appended` event already explains it (EN 12.2.0 to 12.3.0 appended one column to all 642 rows of `t_unit.csv`). Positional files are not gated by share: their rows have no identity, and small stage files are often rewritten whole. The three limits are parameters of `build.Context`.

D30. The column-shift check (D4) looks for positive evidence: a wider row counts as shifted only when it equals the old row with columns inserted before the end. A widened row that also has real value changes is not a shift (JP 11.9.0 to 11.10.0: `unit678.csv` to `unit680.csv` were copies of `unit001.csv` and were filled with real, wider rows). The pair fails when more than half of the widened rows of a file are shifted.

D31. Committed real outputs wait for M3. In M2 the engine was run over the whole history of the GitHub copy in the session scratchpad (results in PROGRESS.md), but `changes/` and `parity/` keep their empty-but-valid state: publishing is the update workflow's job (spec section 4 item 6), ship-check limits data files outside `fixtures/`, `samples/` and `data/` to 256 KB, and the first real publish should come from the live upstream once Forgejo is checked. Two small real excerpts (25 and 5 lines of two files, bytes unchanged, with PROVENANCE.json) are committed under `fixtures/real/` for tests.

D32. Refinement of D3 after the full-history run: EN 12.3.0 has two DataLocal trees because the upload was split (commit `f1225ca` added 96 files, `41c08d1` the full 6678). An earlier tree is consistent with the final one when every file they share is equal after normalization and no file disappears; files that only the final tree has are the rest of the upload. Any other difference still fails every pair that touches the version.

D33. Refinement of D3: content is read from the folder's final DataLocal tree, but reports stamp the commit that first introduced that exact tree, with its date. "The last commit in which the folder exists" can be an unrelated later commit: for EN 14.7.0 it is `ce139aa` (2026-06-18, a README edit), while the data arrived in `f5303ad` (2025-10-21). The content is the same either way; the stamp is the honest upload date.

## Inherited from bc-template

Made while building the template, 2026-10-19 to 2026-10-21.

1. Lockfile tool: uv (0.11.32 was installed), not pip-tools. uv.lock pins every package with hashes and `uv run --frozen` uses it as is. CI installs the same uv version.
2. Resolution cut-off: `exclude-newer = "2026-10-05T00:00:00Z"` in pyproject.toml, about two weeks before the lock was made, so no package released in the last two weeks is used. This picked Pillow 12.3.0, not 13.0.0 (released 2026-10-16).
3. Template packages live in dependency groups (`tools`, `dev`), not in `[project] dependencies`, so a tool installed with pip from a git tag does not pull in Pillow or pytest.
4. Font: Pillow's embedded Aileron Regular through `ImageFont.load_default(size=...)` instead of a vendored font file. Licence CC0 1.0, recorded in NOTICE as single-source. It covers printable ASCII only, so the preview tool refuses other characters.
5. The social preview check compares decoded pixels, not PNG bytes, because PNG compression can differ between builds of zlib while the pixels do not.
6. The committed social preview sits at `.github/social-preview.png`, the one image path ship-check allows.
7. `make claims` writes claim markers and then lints numbers; `make verify` runs the claims check only. Markers inside code spans and code blocks are documentation, not markers. docs/inputs/ is not scanned by the claims or examples tools, because it holds copies of other repos' docs.
8. `--lint-numbers` also skips console example blocks (their output is checked by `make examples`) and docs/DATA_DICTIONARY.md (generated from schemas). Dates such as 2026-10-19 are reported, since a date is a claim too.
9. caveats.txt sits at the repo root. A caveat marker found in the docs but not listed there is a warning, not a failure.
10. Console examples: `exit=N` applies to the last command of a block; earlier commands must exit 0. stdout and stderr are compared together. The runner also enforces the "do not modify tracked files" rule by comparing `git diff` before and after.
11. Schema validation requires every schema to declare Draft 2020-12 and a `schema_version` property, and YAML timestamps are read as strings so YAML and JSON behave the same. A MAP.yml pattern that matches no files is a warning, so empty-but-valid outputs do not fail.
12. The data dictionary also requires a top-level `title` and `description` on each schema, and walks nested objects, array items, `$defs`, `anyOf` and `oneOf`.
13. stable_json writes two-space indented JSON with `", "` and `": "` separators (compact separators for JSONL), floats in Python's shortest round-trip form, -0.0 as 0.0, and refuses NaN and Infinity.
14. polite_http retries only network errors and HTTP 5xx; any other 4xx fails at once without retry, and 403 and 429 raise StopFetching. The duplicate-URL guard counts a URL as fetched even when the fetch fails, so a caller cannot loop on it.
15. gh_issue uses the REST API through urllib, not the `gh` CLI, so it needs nothing but Python and GITHUB_TOKEN. It lists issues with `state=all` and ignores labels when searching, so removing a label never causes a duplicate. A closed issue with the same key is reopened rather than duplicated. It sends `Accept: application/vnd.github+json` and no API version header, so the API default version applies.
16. gh_issue tests use hand-written issue lists (`SYNTHETIC_issues.json`) in the shape of the REST API response, not recorded responses: the GitHub REST API answered HTTP 403 from this sandbox for repositories not attached to the session.
17. site_offline_check flags every absolute URL string in JavaScript, not only those passed to fetch and similar calls, because a string can reach `img.src` or similar. Namespace URIs go in the allow-list. `<link>` tags whose rel is only canonical, alternate, author, license or me are not loads and are allowed.
18. Keepalive measures the committer date of the newest commit, commits only when it is strictly more than 45 days old, and the workflow pushes. It commits as `github-actions[bot]` with the address shown in the actions/checkout README at the pinned commit.
19. ship-check allows two commit author addresses: Andrew's noreply address from CLAUDE.md and the GitHub Actions bot address, because the keepalive and "commit only when output changed" pipelines commit as the bot. This is wider than "only the noreply address in CLAUDE.md"; tools/ship_check.toml is the one place to narrow it.
20. ship-check limits: data files up to 256 KB outside folders named fixtures, samples or data (any depth). Its files are tracked files plus untracked files that are not ignored. It fails outside a git checkout, since commit authors cannot be checked there. It also checks that CITATION.cff matches project.json, so a renamed repo cannot keep the template's citation.
21. Demo files outside `template_demo/` (one schema, one claim producer, one doc page) all carry template_demo in their names, so ship-check catches any that M1 forgets.
22. Every listed doc in docs/ starts as a skeleton, including TAKEDOWN.md, which already holds real text and only needs review. Exceptions: docs/DATA_DICTIONARY.md is generated and has no marker, and docs/PROGRESS.md has the marker on its second line because CLAUDE.md section 0 requires its first line to be `Status: ...`.
23. CI does not use actions/setup-node. `make test` runs `node --test` when node is on PATH, skips it with a note when node is missing and no JavaScript tests exist, and fails when JavaScript tests exist without node.
24. The keepalive workflow pushes to `GITHUB_REF`, which for a scheduled run is the default branch per the GitHub docs. The schedule event has no webhook payload, so `github.event.repository` is not used.
25. The issue form's region dropdown lists only the suite's region codes (en, jp, kr, tw) and "not sure", without naming countries, so it states no game fact.
26. The two tests that run ship-check on a copy of the real template (fails untouched, passes once finished) run only while TEMPLATE_README.md exists, that is, only in bc-template. In a tool repo they skip, so placeholder or skeleton rules do not fail `make verify` in the middle of Stage 2; the repo meets ship-check for real at M4. The start-a-repo commands in TEMPLATE_README.md were tested end to end on 2026-10-21 in a scratch folder: `make verify` passed in the new repo, with these two tests skipped.
