# Maintaining

How the shared machinery from bc-template works, and how to keep it working with almost no effort. The sections up to "Dependencies and the lockfile" come from the template and stay true in every repo. The sections from "This repo's pipelines" on are this repo's own.

## Make targets

| Target | What it does |
|---|---|
| `make verify` | `lint`, `test`, schema validation, data dictionary check, claims check, console examples, site offline check, social preview check. Must pass from a fresh clone. |
| `make lint` | `ruff check .` with the settings in pyproject.toml. |
| `make test` | `pytest`, then `node --test`. If node is missing it is skipped with a note, unless JavaScript tests exist, in which case it fails. |
| `make claims` | Rewrites every claim marker from its producer, then lists numbers outside claim markers (warnings only). |
| `make examples` | Runs every `console example` block in README.md and docs/. |
| `make dictionary` | Regenerates docs/DATA_DICTIONARY.md from the schemas. |
| `make social-preview` | Regenerates .github/social-preview.png from project.json. |
| `make ship-check` | The final gate. Fails on the untouched template by design. |

Python runs through `uv run --frozen`, so every command uses the versions pinned in uv.lock. `make verify PY=python3` uses another interpreter that already has the packages.

## Claims and caveats

A number in README.md or docs/ that comes from an output sits inside a claim marker, written as `<!-- claim:some-id -->42<!-- /claim -->`. A producer in `claims/*.py` returns the text, through a module-level `CLAIMS: dict[str, Callable[[], str]]`. `make claims` rewrites the markers; `make verify` fails, showing the expected and the found text, when a marker is stale. Markers inside code spans and code blocks are treated as examples and ignored, and docs/inputs/ is never scanned.

A caveat paragraph starts with `<!-- caveat:some-id -->`. Every ID in caveats.txt must appear exactly once in README.md or docs/, so deleting a caveat fails the build.

`python tools/claims.py --lint-numbers` lists numbers outside claim markers. It ignores versions, years, section and step numbers, numbered list items, headings, URLs and console examples. Treat each line it prints as a question: should this number come from an output?

## Console examples

A fenced block with the info string `console example` is run by `make examples`. Lines starting with `$ ` are commands, run through the shell from the repo root with a timeout (60 seconds unless `timeout=N` is given). The lines after a command are its expected output, stdout and stderr together. A line that is exactly `...` matches any number of lines. Every command must exit 0, except that `exit=N` in the info string sets the expected exit code of the last command in the block.

Example commands must not modify tracked files. In a git checkout the runner compares the working tree before and after and fails if a tracked file changed. Write scratch output to a temporary or ignored location.

## Schemas and the data dictionary

Every output has a JSON Schema (Draft 2020-12) in `schemas/` with a `schema_version` property. `schemas/MAP.yml` maps glob patterns of data files to schemas; `tools/validate_schemas.py` checks JSON, JSONL and YAML files and prints the file, the path inside it and the rule broken.

Every property needs `description`, `x-unit` (a string, or null when there is no unit) and `examples`. `tools/data_dictionary.py` writes docs/DATA_DICTIONARY.md from the schemas and lists every field that lacks one of these. `make verify` fails if the committed dictionary is stale; run `make dictionary` and commit.

## Outputs, fetching and failures

- Write outputs with `tools/stable_json.py` (`write_if_changed`, `write_jsonl_if_changed`). Keys are sorted, the format is fixed, and a file is only rewritten when its bytes change, so a workflow can commit only when output changed.
- Fetch with `tools/polite_http.py`. Create one `PoliteClient` per run. It sends a User-Agent with the repo URL, uses ETag and Last-Modified with a cache in `.cache/http/`, retries only network errors and 5xx with capped exponential backoff, stops at once on 403 or 429, and refuses a second fetch of the same URL in one run. `BC_OFFLINE=1` serves fixtures only.
- When a pipeline gate fails, keep the last good output and call `tools/gh_issue.py` with a stable failure key. It keeps exactly one issue per key, found by a hidden marker in the issue body: it updates the open one, reopens the newest closed one, or creates one. The workflow job needs `permissions: issues: write` and `GITHUB_TOKEN` in its environment. `--dry-run` makes no network calls.

## Static site

If the repo has a `site/` folder, `tools/site_offline_check.py` fails on any load from another origin in HTML, SVG, CSS or JS. Plain `<a href>` links are allowed. Namespace URIs that browsers never fetch go in tools/site_offline_allow.txt. Vendor third-party files into `site/` instead, and record their licence in NOTICE.

## Social preview

`make social-preview` draws the 1280x640 image from `repo_name`, `description` and `repo_url` in project.json, with flat shapes and Pillow's embedded Aileron font (licence in NOTICE). `make verify` fails when the committed image no longer matches project.json. Upload the image in the repo settings by hand; it is listed in docs/LAUNCH_CHECKLIST.md.

## Scheduled workflows and the keepalive

The rule, from the GitHub documentation source (repository github/docs at commit 497671ebee089b38c8dc13ee9d09422405556ef3, read through raw.githubusercontent.com on 2026-10-19):

- data/reusables/actions/scheduled-workflows-disabled.md: "In a public repository, scheduled workflows are automatically disabled when no repository activity has occurred in 60 days."
- content/actions/reference/workflows-and-actions/events-that-trigger-workflows.md, section `schedule`: scheduled workflows run only on the default branch, with `GITHUB_SHA` the last commit on the default branch and `GITHUB_REF` the default branch. The same page says a deactivated scheduled workflow is reactivated when a user with write permission commits a change to its `cron` schedule.
- data/reusables/actions/schedule-delay.md: scheduled runs can be delayed at busy times, including the start of every hour, so the cron minute here is 17.
- content/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows.md: how to re-enable a disabled workflow by hand (Actions tab, or `gh workflow enable`).

`.github/workflows/keepalive.yml` runs weekly. `tools/keepalive.py` checks the committer date of the newest commit and, only if it is more than 45 days old, rewrites `.github/keepalive.txt` and commits it as `github-actions[bot]`; the workflow then pushes. With a weekly run the commit lands between day 45 and day 52, before day 60. Do not change it to commit daily. Not stated in the pages above, and so unverified: that a push made with the workflow's GITHUB_TOKEN counts as "repository activity". This is in docs/FIRST_RUN_CHECKLIST.md.

## CI and when ship-check runs

`.github/workflows/ci.yml` runs `make verify` on every push and pull request. Its last step runs `make ship-check` only when the folder `template_demo/` does not exist. The step is a shell test (`if [ -d template_demo ]`), so the template and a repo still in M1 stay green, and from the moment M1 deletes the demo every push is held to the ship rules. Checkout uses `fetch-depth: 0` because ship-check reads every commit author.

## What ship-check enforces

Settings live in tools/ship_check.toml; change them only with a line in docs/DECISIONS.md.

- Placeholder words and leftover skeleton markers in any text file, except CLAUDE.md, docs/SPEC.md, tools/ship_check.py and tests/tools/. The word list is in tools/ship_check.py.
- Template leftovers: `template_demo/`, any other path with template_demo in its name, TEMPLATE_README.md, project.json still naming the template, and CITATION.cff whose title or repository-code does not match project.json.
- Em dashes and en dashes in docs: Markdown, text, CFF and HTML files, NOTICE and the issue forms.
- Image, audio, video and archive files, except `.github/social-preview.png`.
- Data files over 256 KB outside folders named fixtures, samples, data or inputs (`inputs` added for sibling-repo copies, DECISIONS D65).
- Loads from other origins in `site/`.
- Secret patterns (GitHub, AWS, Slack and Google keys, private keys, long quoted values assigned to names like api_key or password).
- Commit authors other than the noreply address in CLAUDE.md section 1 and the GitHub Actions bot.
- Workflow lines marked `# SHA UNVERIFIED`.

## Pinned actions

Each third-party action is pinned to a full commit SHA with the tag in a comment. They were checked on 2026-10-19 with `git ls-remote --tags` against the action's own repository (each tag is a lightweight tag that points straight at the commit), and the action.yml at each SHA was read to confirm the inputs used.

| Action | Tag | Commit |
|---|---|---|
| actions/checkout | v7.0.1 | 3d3c42e5aac5ba805825da76410c181273ba90b1 |
| actions/setup-python | v7.0.0 | 5fda3b95a4ea91299a34e894583c3862153e4b97 |
| astral-sh/setup-uv | v10.3.0 | 1c37ad07a6a961277cf70c0d37d6f313000f5884 |

To update one: run `git ls-remote --tags https://github.com/OWNER/ACTION`, take the commit for the new tag (for an annotated tag, the line ending in `^{}`), read its action.yml, and change the SHA and the comment together. If a SHA cannot be checked, mark the line `# SHA UNVERIFIED` and add it to docs/FIRST_RUN_CHECKLIST.md; ship-check will refuse to pass until it is checked.

## Dependencies and the lockfile

The lockfile is uv.lock, made with uv 0.11.32; CI installs the same uv version. The tools' packages are in the `tools` dependency group and pytest and ruff in `dev`; a tool's own runtime dependencies go in `[project] dependencies`. `exclude-newer` in pyproject.toml makes uv ignore releases newer than a fixed date, so a lock never picks up a package released days earlier. To refresh: move that date to about two weeks before today, run `uv lock --upgrade`, run `make verify`, and commit pyproject.toml and uv.lock together.

## This repo's pipelines

### The update workflow

`.github/workflows/update.yml` runs once a day (17:41 UTC) and by hand ("Run workflow"; tick "rebuild" to rebuild every pair). It:

1. fetches the two sources named in `data/source.yml` into the runner's temp folder: the history with `bc-changes fetch` (a blobless git clone of the GitHub copy) and the live source with `bc-changes fetch --live` (one shallow fetch of trees from the Forgejo; docs/LIVE_DATA.md); nothing upstream enters the repo;
2. runs `bc-changes build --live`, which builds only pairs that are new or whose upstream commit or inputs changed, then parity, lag, the entity index and the generated parts of `site/index.html`;
3. rewrites claim markers and runs `make verify`; if anything fails, nothing is committed;
4. commits `changes/`, `parity/`, `lag/`, `site/index.html`, README.md and docs/ as the GitHub Actions bot, only if a file changed;
5. opens or updates one issue per held or failed pair (`bc-changes issues`), and one `pipeline:update` issue if the run failed.

Gates (CLAUDE.md A7, DECISIONS D3 to D6, D25, D29, D49): a version whose commits hold different content fails its pairs (`repeat-commit/...`); a changed key scheme or removed or shifted columns fails the pair (`format-change/...`); a row-keyed file with more than half its rows changed, or with rows removed, holds the pair (`held/...`); a report larger than the size limit fails (`too-large/...`). A pair that was published keeps its files when a later rebuild is held or failed.

To run the same locally: `bc-changes fetch --dest /tmp/bcdata` and `bc-changes fetch --live --dest /tmp/bcdata-live`, then `bc-changes build --source /tmp/bcdata --live /tmp/bcdata-live`. The suite keeps to at most two live fetches a day, scheduled runs included (docs/LIVE_DATA.md). A build without `--live` stops with exit code 1 once the outputs hold live versions, because it would replace the parity report with older data. A second run with nothing new builds nothing.

### When a pair is held or failed

- `held/<region>/<from>__<to>`: compare the named file in both upstream versions by hand (five rows are enough to see the pattern). If the change is real, add one entry per file to `data/accepted_mass_changes.yml` with what you checked in `reason`; the next build publishes the pair with your note in its "Large changes released by a maintainer" section. If it looks broken, leave it held and say so in the issue.
- `repeat-commit/...`: the same version folder changed content between upstream commits. Read both commits; decide which one is right and record it in docs/DECISIONS.md before changing anything.
- `format-change/...`: columns were removed or moved, or a file stopped being text, or the form count rule could not read a unit's count (a picture book count outside 1 to 4, or a unit with no picture book row and no `unitbuy.csv` row; DECISIONS D74). Check the upstream file. If the format really changed, the file family rule in `labels/file_families.json` or the rule in `src/bc_changes/units.py` needs review, with sources, before the pair can be built. bc-dataset stops its build on the same counts; check whether it changed its rule.
- `too-large/...`: one report would pass the 256 KB limit. Do not raise the limit without a line in docs/DECISIONS.md; the detail split in `src/bc_changes/output.py` is the place to look.
- `pipeline:update`: read the run log linked in the issue. A fetch failure usually means the upstream moved or was unreachable; the last outputs are untouched.

### Inputs from bc-dataset

`labels/columns.json` (registry slice), `labels/unit_rule.json` (the values bc-dataset publishes for a unit form, which the stand-in rule compares; D73) and `labels/names/<region>.json` (names) come from bc-dataset (DECISIONS D35, D39). To refresh them after bc-dataset publishes a release or its audit changes something: copy its files into `docs/inputs/bc-dataset/` with a PROVENANCE.json listing their sha256 and the release assets (each zip by its file name only, never a path on your machine: `tests/test_public_ready.py` fails otherwise; D79), run `bc-changes vendor --inputs docs/inputs/bc-dataset --releases <folder with the zips>` (it looks in that folder and in one subfolder per tag, and checks each sha256), then `bc-changes build --source <clone>`. Changed inputs change the fingerprint, so every affected pair is rebuilt. Labels switch on by themselves for any registry entry marked `confirmed`. `vendor` does not copy bc-dataset's labels for the ID rules: if its ID_SCHEME.md or its `unitbuy.csv` and `unitlevel.csv` entries change status, update the `entity` blocks in `labels/file_families.json` and the ID rows of docs/ACCURACY.md by hand, the way D62 and D64 did, and record it in docs/DECISIONS.md.

### When the output format changes

Raise `REPORT_FORMAT` in `src/bc_changes/build.py` in the same commit as any change to what a report contains, so the next build rebuilds every pair. Run `make dictionary` when a schema changes.

### Release dates and the cross-check

`data/release_dates.yml` takes entries from the "Add a release date" issue form after checking the link. `bc-changes lag` validates it and rewrites `lag/lag.json`. `data/crosscheck/*.yml` are filled by people from wiki version pages (docs/HUMAN_VERIFICATION.md); `bc-changes crosscheck` compares them with the reports, and `make verify` fails if a filled list disagrees.

### The live upstream

`data/source.yml` names the GitHub copy of BCData (history) and BCData on fieryhenry's Forgejo (live, switched on with his agreement; DECISIONS D67). docs/LIVE_DATA.md says what a live run fetches and how the two sources meet. If the live host answers 403 or 429 the run stops with exit code 4 and the workflow opens one `pipeline:update` issue: do not rerun the same day, and check the maintainer's notes if it repeats. To switch the live source off, set `live_upstream.enabled: false`; builds then use the history only and keep the published live reports. A `source-mismatch/...` failure means the live copy of the history's newest version differs in content from the GitHub copy: compare the two folders by hand before changing anything.
