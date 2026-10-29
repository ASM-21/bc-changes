# JP to EN release lag

`lag/lag.json` holds how many days after JP a version reached EN, computed only from release dates in `data/release_dates.yml`.

## Where dates come from

<!-- caveat:lag-commit-dates -->Only cited release dates count. The dates on reports are upload dates of the data, not release dates, and are never used here. Each entry in `data/release_dates.yml` needs the region, the version, the date as the source states it, the source URL (a wiki page revision link is best) and the date the source was read. `bc-changes lag` checks every entry.

The ledger has <!-- claim:release-date-entries -->0<!-- /claim --> entries today: no source could be read from the build sandbox. To add one, use the "Add a release date" issue form, or edit the file in a pull request.

## What is shown

- Statistics: median, shortest and longest lag in days, always with n, the number of versions with both dates. Now n is <!-- claim:lag-n -->0<!-- /claim -->, so nothing is shown.
- Forecast of when EN gets the newest JP version: `modeled`. Shown only when n is at least <!-- claim:lag-min-n -->5<!-- /claim --> and a leave-one-out backtest stays within 7 days. Otherwise hidden, with the reason in `lag/lag.json`.

Sources rarely give a time zone, so a lag can be off by one day.
