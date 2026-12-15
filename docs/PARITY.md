# Parity: in JP data, not in EN data

`parity/jp_vs_en.md` compares the newest JP data version with the newest EN data version in the source. Right now that is <!-- claim:parity-versions -->JP 16.1.0 (uploaded 2026-12-14 or earlier) versus EN 16.0.0 (uploaded 2026-12-14 or earlier)<!-- /claim -->.

## What it lists

- Units, forms and enemies in JP data only, by ID and with their JP names: <!-- claim:parity-units -->4<!-- /claim --> units, <!-- claim:parity-forms -->6<!-- /claim --> forms, <!-- claim:parity-enemies -->4<!-- /claim --> enemies.
- Files in JP data only, and files in EN data only (often language files).
- Rows in JP data only, in tables where each row is one thing.
- "Same row, different value": the same unit or enemy row has a different number in each region (<!-- claim:parity-cells -->353<!-- /claim --> values). The two sides are different data versions, so a difference can be a regional difference or a change made between the two versions; the report cannot tell which.
- "Same row, column in one region only": the row exists in both, but one region's file has more columns (<!-- claim:parity-cells-one-side -->3319<!-- /claim --> values). This is a format difference, not a value, and is counted apart.
- Stage and map files are compared as whole files: there is no stage ID to group them by.

Placeholder rows (exact copies of the template row) are left out, and so are stand-in units: a unit whose file only repeats the Cat's values in either region (bc-dataset lists JP `unit_id` 497 to 500 and 740 to 745, and 155 and 788 in several regions; DECISIONS D73). Their unit file rows and their rows of `unitbuy.csv` and `unitlevel.csv` are not compared; the report lists them under "Stand-in units left out" with how many values that leaves out. Forms only in JP data come from the two regions' form counts (D74).

## What it does not mean

<!-- caveat:parity-two-meanings -->"In JP data, not in EN data" means one of two things, and the report cannot tell which: EN has not received it yet, or the EN data in the source repository is older than the EN game. BCData records the data packed in the app, so either side can trail the game, and the two regions can be read at different points. Some JP content never comes to EN at all. Every parity report prints both data versions, both commits and both dates for this reason.

It is not a list of what EN gets next, and it is not a schedule.
