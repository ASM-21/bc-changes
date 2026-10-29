# Human verification

Numbered steps for checks only a person can do, ordered by impact (CLAUDE.md A8). Each step takes a player who has never seen this repo under five minutes. You need a web browser; steps 3 and 6 also need the game.

Never paste a transfer code, a confirmation code or any account data anywhere while doing these.

## How to record a result

- Wiki cross-check lists go in `data/crosscheck/<region>_<version>.yml`. Change `status: template` to `status: filled`, fill `wiki_page`, `filled_by` (your GitHub name) and `filled_on` (today, YYYY-MM-DD), and add one item per entry under `expected`. Then run `uv run --frozen bc-changes crosscheck`.
- Release dates go in `data/release_dates.yml`, one entry per region and version, through the "Add a release date" issue form or a pull request.
- In-game observations go in `tests/golden/<short-id>.yml` in the shape of `schemas/golden_case.schema.json` (fields: `id`, `kind: expected_change`, `region`, `from_version`, `to_version`, `file`, `row_index`, `column_index`, `expected_old`, `expected_new`, `evidence`, `recorded_by`, `recorded_on`). `evidence` says what you saw and where, with a screenshot link if you have one.
- If you cannot make a pull request, open an issue with the same information and a maintainer will record it.

## Steps

1. **Cross-check new content for EN 14.6.0 to 14.7.0 (highest impact: tests IDs, names and new-content detection at once).** Open the Battle Cats Wiki at https://battlecats.miraheze.org/ and search "Version 14.7 Update". From the page's history, copy the link of the revision you are reading (it contains `oldid=`) into `wiki_page` of `data/crosscheck/en_14.7.0.yml`. For each new cat, new form (for example an Ultra Form) and new enemy the page lists, find its ID: open the bc-changes site, choose region EN in "Find a unit or enemy", and search the name; the result shows the ID. Add an item: `type` (unit, form or enemy), `unit_id` and `form` or `enemy_id`, `name` as the wiki shows it, `wiki_url` (the revision link). Run `bc-changes crosscheck` and paste its output into your pull request. A mismatch is a finding, not a failure on your part.

2. **Same for JP 14.7.2 to 15.0.0 and EN 13.6.3 to 13.7.0.** Files `data/crosscheck/jp_15.0.0.yml` (wiki page for Version 15.0, using the JP release section) and `data/crosscheck/en_13.7.0.yml` (Version 13.7). Search JP names in the JP region of the site.

3. **Add release dates (unlocks the lag statistics).** On each wiki version page from 13.0 on, the page states when the version was released in Japan and internationally. For each version with both dates, open the "Add a release date" issue form twice (region jp, then region en), with the date as written and the revision link. Five versions with both dates make the lag statistics appear; the forecast also needs a passing backtest.

4. **Review the held 14.4.0 pairs.** Four pairs are held because `unitbuy.csv` changed in almost every row (column 14). Open https://github.com/fieryhenry/BCData, go to the commit history, and compare `14.3.0en/DataLocal/unitbuy.csv` with `14.4.0en/DataLocal/unitbuy.csv` for five rows of your choice. If the change looks like one deliberate change to one column and nothing else broke, add an entry per region to `data/accepted_mass_changes.yml` (`region`, `from_version`, `to_version`, `file`, `reviewed_by`, `reviewed_on`, and in `reason` what you compared). The next build publishes the pair with your note at the top.

5. **Check one placeholder fill.** In JP 11.9.0 to 11.10.0, enemy rows 619 to 623 of `t_unit.csv` (enemy_id 617 to 621) were copies of the template row and got real values. Open `changes/jp/11.9.0__11.10.0.md`, find "Placeholder enemy rows filled", then look up two of those enemies on the wiki's enemy list. The wiki numbers enemies in its own way, so note both its number and the ID here; whether the two match is part of the finding. Check whether the wiki says they first appeared in JP version 11.10. Record what you found in an issue titled "Placeholder check".

6. **Check five names.** Open `labels/names/en.json`, pick five unit IDs at random, and compare each form name with the unit's wiki page (or the in-game cat guide). Report any difference with the "Report a wrong value" form.

7. **Check one value in the game (first golden case).** The registry's single-source reading says column 3 of a unit file is attack damage at level 1. In `changes/jp/14.1.1__14.2.0.md`, unit 545 form 2 has column 3 going from 210 to 580. If you play JP and own that unit's true form, compare with the game; otherwise compare with the wiki's stat table for that form and its history. Record what you saw in `tests/golden/` as an `expected_change` case with your evidence. This also helps bc-dataset confirm the column.
