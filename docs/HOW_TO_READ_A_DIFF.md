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

<!-- caveat:how-col-index -->A column gets a name (for example `hp`) only when bc-dataset's registry marks it `confirmed`: two sources agree and a player checked a sample on the wiki. No column has passed that yet (<!-- claim:confirmed-label-count -->0<!-- /claim --> confirmed), so every column shows as `col_<index>`, which means "meaning not confirmed". It is still the right column and the right value; only its name is unknown.

To find out what a column might be, look at the unit or enemy on the [Battle Cats Wiki](https://battlecats.miraheze.org/) and compare its numbers. Do not treat a guess as fact.

## Layer 3: the report

The Markdown report is fixed text with the numbers filled in. Nothing in it is written by an AI or by hand. It lists:

- **New units, forms and enemies**, by ID and name. IDs follow bc-dataset's ID scheme: `unit_id` is the number in `unitNNN.csv` minus 1, `form` is the row of that file (0 normal, 1 evolved, 2 true, 3 ultra), and `enemy_id` is the row of `t_unit.csv` minus 2.
- **Placeholder rows.** In JP data, some enemy rows are exact copies of a template row and get real values in a later version. They are tagged as placeholders and are not counted as new content.
- **Direction.** `buff` or `nerf` only for a confirmed column whose registry entry says whether higher is better; `neutral` for a confirmed column that is neither; otherwise `unknown`. Today every direction is `unknown`.

Long sections stop after 200 lines and point to the full data: the report's JSON file and its detail files under `changes/<region>/<from>__<to>/`, one JSONL file per data file.

## Dates

<!-- caveat:how-dates -->Each report shows the upstream commit and the date it was committed. For versions from BCData's GitHub copy, that is when the data was uploaded. For newer versions, read from its live repository, it is the date of the commit a run read, so the data may be older; the report says so next to the date. Neither is when the update was released in the game.
