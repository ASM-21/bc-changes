# How to read a diff

Each report compares two data versions of one region, for example EN 14.6.0 to 14.7.0. It has three layers.

## Layer 1: what changed in the files

The tool reads the game's data tables (the `DataLocal` folder in fieryhenry's BCData) for both versions and lists what differs:

- **Files added or removed.** A whole file is new or gone. A new unit's stats file lists each row (each form) with its values as numbers, like any added row, and the unit is also listed by ID and name under new units. A whole stage or map file added or removed gives only its row count and a hash.
- **Rows added or removed.** In tables where each row is one thing (one unit, one enemy, one form), a row is matched by its position. Row numbers count from 0, so row 3 is line 4 in a text editor.
- **Values changed.** The same row has a different number in one column. Columns also count from 0.
- **Appended columns.** Sometimes an update adds new columns at the end of every row. The report lists each new column once, with its most common value and how many rows have it; only rows with another value are listed one by one.
- **Changed runs of rows.** Stage and map files are lists, not one-row-per-thing tables, so rows cannot be matched. The report says which runs of rows were inserted, removed or replaced, and never claims that one row "became" another.
- **Other files.** Files the tool has no row rule for are only listed as changed, with row counts.

Formatting differences are not changes: line endings, a byte order mark, padding, comments after `//`, spaces around values, trailing empty fields, and numbers written differently (`010` and `10`) are all ignored. Values that are not plain numbers are shown as `[text]`.

## Layer 2: column names

<!-- caveat:how-col-index -->A column gets a name (for example `hp`) only when bc-dataset's registry marks it `confirmed`: two independent sources agree and a sample was checked on the wiki. No column has passed that yet (<!-- claim:confirmed-label-count -->0<!-- /claim --> confirmed), so every column shows as `col_<index>`, which means "meaning not confirmed". For <!-- claim:starred-label-count -->16<!-- /claim --> stat columns the wiki sample agrees with the code source, but the wiki has not been shown to be independent of it, so bc-dataset labels them cross-checked*, not confirmed (docs/ACCURACY.md). It is still the right column and the right value; only its name is unknown.

To find out what a column might be, look at the unit or enemy on the [Battle Cats Wiki](https://battlecats.miraheze.org/) and compare its numbers. Do not treat a guess as fact.

## Layer 3: the report

The Markdown report is fixed text with the numbers filled in. Nothing in it is written by an AI or by hand. It lists:

- **New units, forms and enemies**, by ID and name. IDs follow bc-dataset's ID scheme: `unit_id` is the number in `unitNNN.csv` minus 1, `form` is the row of that file (0 normal, 1 evolved, 2 true, 3 ultra), and `enemy_id` is the row of `t_unit.csv` minus 2.
- <!-- caveat:how-new-in-files -->**"New" means new in the files.** A unit, form or enemy listed as new is new in that version's game files. Players may not be able to get it until a later version, because content can be in the files before it is released. For example, unit 810 (Agent Staal) arrives in the EN 14.4.0 files with values of its own (not as a stand-in), so the EN 14.3.0 to 14.4.0 report lists it under "New units"; its wiki page ([Agent_Staal_(Uber_Rare_Cat), revision 518913](https://battlecats.miraheze.org/w/index.php?title=Agent_Staal_(Uber_Rare_Cat)&oldid=518913)) says it came to EN in 14.6. No source this tool reads says when content can be obtained, so reports do not mark such cases (DECISIONS D84, OPEN_QUESTIONS Q20). For a wiki version page, check each item's own page.
- **Placeholder rows.** In JP data, some enemy rows are exact copies of a template row and get real values in a later version. They are tagged as placeholders and are not counted as new content.
- <!-- caveat:how-stand-in-units -->**Stand-in units.** Some unit files only repeat the Cat's values (unit 0) and hold no real unit in that region yet. A unit is a stand-in when each of its listed forms gives the same values as the Cat's form in the same position, on the values bc-dataset publishes, and the region's names table gives it no name (bc-dataset's placeholder rule, single-source; DECISIONS D73). The name half is checked at the region's newest version only, because this repo keeps only the newest names. A stand-in is listed under "Stand-in units (not counted as new)", not under "New units". When it first gets values of its own, it is listed under "New units" and "Stand-in units filled" (for example JP 11.9.0 to 11.10.0, `unit_id` 677 to 679). Its rows in the detail files say `stand_in: true`.
- <!-- caveat:how-rows-above-form-count -->**Forms come from the form count, not from rows.** Most unit files hold a third row before a true form exists. A unit's number of forms is cell 2 of its row in `nyankoPictureBookData.csv`, at most its file's rows (bc-dataset's rule, single-source; DECISIONS D74). A form is new when that count rises, even if the file did not change (a True Form filling a row the file already had). A row at or above the count is shown as "not a listed form" (`unit_row` in the detail files), not as a form. For a few units the picture book does not count a True Form the wiki names (EN 13.7.0 unit 111, EN 14.7.0 unit 517); bc-dataset gives them the same count.
- **Direction.** `buff` or `nerf` only for a confirmed column whose registry entry says whether higher is better; `neutral` for a confirmed column that is neither; otherwise `unknown`. Today every direction is `unknown`.

Long sections stop after 200 lines and point to the full data: the report's JSON file and its detail files under `changes/<region>/<from>__<to>/`, one JSONL file per data file.

## Dates

<!-- caveat:how-dates -->Each report shows the upstream commit and the date it was committed. For versions from BCData's GitHub copy, that is when the data was uploaded. For newer versions, read from its live repository, it is the date of the commit a run read, so the data may be older; the report says so next to the date. Neither is when the update was released in the game.
