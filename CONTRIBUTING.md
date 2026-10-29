# Contributing

Thank you for helping. This is a small volunteer project for The Battle Cats
community. Accuracy matters more than size, so every change needs a source or a
test.

## Before you start

- Read the rules in CLAUDE.md, especially sections 3 (legal and content) and
  4 (accuracy). They apply to people and to AI helpers alike.
- No game art, sprites, icons, audio, logos or story text. No raw game files.
- Never post or ask for transfer codes, confirmation codes or account data.

## Set up and check

You need Python 3.12 or later and [uv](https://docs.astral.sh/uv/).

```sh
make verify
```

`make verify` runs the linter, the tests, schema validation, the data
dictionary check, the claims check and every console example in the docs. A
pull request should leave it passing.

## Easy first contributions

- Report a wrong value with the "Report a wrong value" issue form. This is the
  most useful thing a player can do.
- Check one item in docs/HUMAN_VERIFICATION.md in the game and send the result.
- Fix a typo or an unclear sentence in the README or docs/.
- Add a FAQ entry, in the words players actually use, to the README.
- Add a test for a case that is not covered yet.
- Add a release date with the "Add a release date" form, with a source link.
- Fill one wiki cross-check list in `data/crosscheck/` (docs/HUMAN_VERIFICATION.md, steps 1 and 2).

## How a wrong-value report becomes a fix

1. Someone opens a "Report a wrong value" issue with the game version, the
   region, what the game or wiki shows, what this tool shows, and evidence (a
   screenshot or exact steps).
2. A maintainer checks the evidence. If it is not enough to decide, the issue
   stays open with a question. Nothing changes on a guess.
3. If the report is accepted, the observation is recorded as a file:
   - a golden case in `tests/golden/` when it is something the player saw in
     the game (status `verified-in-game`), with the game version, region,
     date and a link to the issue; or
   - a correction upstream of this tool when it is about a column meaning, an
     ID or a name: those come from bc-dataset (`labels/columns.json` and
     `labels/names/` are vendored copies), so the fix goes to bc-dataset and is
     then re-vendored here; or a change to `labels/file_families.json` (how a
     file's rows are keyed) with its sources, when it is about how this tool
     reads upstream files.
4. The golden case or correction lands first, so the test fails. Then the fix
   lands and the test passes. Both go in the same pull request.
5. docs/ACCURACY.md and the CHANGELOG are updated, and the issue is closed
   with a link to the pull request.

## Pull requests

- Keep each pull request to one change, with a clear title.
- Plain words, short sentences, no em dashes in docs.
- Numbers in README.md or docs/ go inside claim markers and come from
  `make claims`, never typed by hand. See docs/MAINTAINING.md.
- By contributing you agree that your contribution is licensed under the
  Apache License 2.0, like the rest of the repo.
