# Launch checklist

What Andrew does by hand when the repo is ready to go public (CLAUDE.md section 6). Draft only: nothing here is posted by an AI session. The Stage 3 audit comes first.

## Repo settings

- Description (153 characters): "What changed in every Battle Cats update, as structured diffs, plus what is in the JP version that has not reached EN yet. Auto-generated from game data."
- Topics: `battle-cats`, `the-battle-cats`, `nyanko-daisensou`, `ponos`, `patch-notes`, `changelog`, `balance-changes`, `data-diff`, `jp-leaks`.
- Social preview: upload `.github/social-preview.png`.
- Labels: `wrong-value`, `release-date`, `pipeline-failure`.
- GitHub Pages: Settings, Pages, "Deploy from a branch", branch `main`, folder `/ (root)`. The site is then at `https://asm-21.github.io/bc-changes/site/`. The `.nojekyll` file keeps GitHub from processing the repository.
- Actions: allow the workflows to write (Settings, Actions, General, "Read and write permissions"), so the update workflow can commit outputs and open issues.
- Tag `v1.0.0` after the rebuild below ("Outputs"), so `pip install git+https://github.com/ASM-21/bc-changes@v1.0.0` works and the tag holds the corrected reports.

## Name check

Done 2026-10-22 through the GitHub search API (docs/RECON.md section 11): no repository named `bc-changes`, `bc-diff` or `bc-patchnotes` exists, and no Battle Cats tool publishes per-version data diffs. Repeat the search for `bc-changes` just before announcing; if a Battle Cats project took the name since, use `bc-diff` or `bc-patchnotes`.

## Before announcing

- fieryhenry (BCData, tbcml): done. On 2026-11-09 he agreed to automated fetches from his Forgejo and to publishing derived outputs, asking only for credit (DECISIONS D67). The credit line he suggested is in the README, NOTICE, the site footer and every report. Let him know when the repo goes public.
- bc-dataset: snapshot `f48d1eb` is vendored (live data: EN, KR and TW 15.6.1, JP 15.7.2; DECISIONS D70). Its delta audit of those changes (its Audit 4, 2026-11-25, verdict ship) changed none of the files vendored here: `registry/columns.yml`, ID_SCHEME.md and the names are the same at its `a06b9be`. Its Audit 5 (`63c1dd8`, 2026-11-26, verdict push public now) and the commits before it changed `registry/columns.yml` only in stage, stage restriction and unit group columns and ID_SCHEME.md only in wording; the unit rule (`labels/unit_rule.json`), the IDs and the names are unchanged. Every report uses its names since the rebuild of 2026-11-19 (D71). When bc-dataset publishes its first release, re-vendor `labels/` from it (docs/MAINTAINING.md) and rebuild.
- Outputs: one live rebuild left. The full live rebuild in report format 10 (DECISIONS D73, D74, D77; it includes format 9's date sentence) is committed: GitHub Actions run 45912475276, every report and the parity report, with the four accepted 14.3 to 14.4 pairs (D72, D78). Delta audit 3 then fixed the form count in code (`65a2593`, D80): four history reports miss 15 True Forms. A scheduled run does not rebuild them (their inputs did not change), so run the live workflow once with `--rebuild` (as for D78) and apply its patch unchanged. Expected: exactly 8 output files change, `changes/en/12.0.0__12.1.0`, `changes/en/12.6.1__12.7.0`, `changes/kr/12.6.1__12.7.0` and `changes/tw/12.6.1__12.7.0` (.json and .md; only `content.forms_added` and the "New forms of existing units" table), besides the run's own files in `out/live-changes/`. Any other change means the Forgejo moved or something is wrong, so stop and look. After that, the first scheduled run should build nothing new (FIRST_RUN_CHECKLIST step 10).
- The Battle Cats Wiki editors (Miraheze community pages): reports may help version pages; ask whether linking from the wiki is welcome.

## Where to announce

r/battlecats, the Miraheze wiki community pages, and Battle Cats Discord servers whose rules allow tool announcements.

## Draft announcement

> bc-changes is a free, open-source list of what changed in Battle Cats game data between versions, for EN, JP, KR and TW. Each update gets a plain report: new units, forms and enemies by ID and name, and changed numbers in unit, enemy and stage tables. A second report lists what is in JP data but not yet in EN data, with both data dates, because a gap can also mean the source is behind. It reads fieryhenry's BCData and does not explain mechanics; the wiki does that. Column meanings are not confirmed yet, so changes show as column numbers. Corrections and release dates with sources are welcome through the issue forms. Unofficial fan project, not affiliated with PONOS.
