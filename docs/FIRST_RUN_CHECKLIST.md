# First run checklist

What a human checks after the first real run in GitHub Actions (CLAUDE.md A10). The first part comes from the template and applies to every repo; the second part is this repo's.

## From the template

1. CI: open the Actions tab after the first push and confirm the `ci` workflow ran `make verify` and passed. Assumed, not verified from this sandbox: that the ubuntu-latest runner image provides `make` and `node`. If `make` is missing the job fails at once; if `node` is missing, `make test` skips JavaScript tests with a note, or fails if the repo has JavaScript tests.
2. Action pins: the three action SHAs in docs/MAINTAINING.md were checked with `git ls-remote` on 2026-10-19. Confirm each step in the first run log shows the same commit. No line is marked `# SHA UNVERIFIED`.
3. Keepalive: run the `keepalive` workflow once by hand (Actions tab, "Run workflow", default branch). On an active repo it should print "keepalive: not needed" and make no commit.
4. Keepalive assumption, unverified: the GitHub docs read on 2026-10-19 say scheduled workflows are disabled after 60 days without "repository activity", but do not say whether a push made with the workflow's GITHUB_TOKEN counts. Once the repo has been quiet for about 50 days, check in the Actions tab that a keepalive commit appeared and that scheduled workflows are still enabled. If they were disabled, re-enable them by hand and record it in docs/DECISIONS.md.
5. Keepalive push permission: the first time the keepalive commits, confirm the push succeeded. If branch protection blocks the bot, allow it or switch the job to open a pull request instead.
6. Issue forms: confirm "Report a wrong value" appears under New issue and blank issues are offered only to maintainers. Create the label `wrong-value` in the repo, since an issue form does not create missing labels.
7. Failure issues: the first time a pipeline gate fails, confirm exactly one issue was opened for its failure key, and that a second failure updated that issue instead of opening another.
8. Social preview: upload `.github/social-preview.png` in the repo settings and check it in a link preview.

## This repo

9. Labels: create the labels `release-date` and `pipeline-failure` in the repo (issue forms and the update workflow use them; an issue form does not create missing labels).
10. Update workflow, first run: open the Actions tab, run `update` by hand ("Run workflow", leave "rebuild" off). Expected: the history fetch clones `https://github.com/fieryhenry/BCData.git`, the live fetch prints the Forgejo commit and its version folders, and the build reports that no pair was built and every pair is unchanged (the committed outputs already hold every pair up to that commit), so no commit is made. If it builds pairs, compare `changes/index.json` before and after: only pairs whose content (tree ids) or inputs changed should differ.
11. Held pairs: none is held since the format 10 rebuild (DECISIONS D72, D78), so the run should open no issue with a key starting `held/`. If a later run holds a pair, it opens or updates one issue per held pair; confirm there is exactly one issue per key, labeled `pipeline-failure`.
12. Fail closed: if any step fails, confirm no commit was made and one `pipeline:update` issue was opened. The committed outputs must be unchanged.
13. Site: after GitHub Pages is turned on (docs/LAUNCH_CHECKLIST.md), open `https://asm-21.github.io/bc-changes/site/`. Check that the lists show without JavaScript (turn it off in the browser), that the viewer loads a report, and that searching `unit 0` in EN finds a unit.
14. Live source: the scheduled run fetches from fieryhenry's Forgejo once a day (17:41 UTC); with bc-dataset's run at 05:41 UTC the suite reads it twice a day. Check in the run log that the live fetch step took seconds, not minutes, and that the build fetched file contents in two batches ("live: N file content(s) fetched in two batches (A and B)"; DECISIONS D74). If the host ever answers 403 or 429 (exit code 4), leave it a day, then check the maintainer's notes before running again.
15. Upstream change: if `bc-changes fetch` ever fails because the GitHub copy moved or vanished, the run fails closed and opens an issue. The last reports stay. Decide then whether to point `repo_url` at another copy, after checking it the same way as RECON section 3.
