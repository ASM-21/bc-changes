# JP to EN release lag

`lag/lag.json` holds how many days after JP a version reached EN, computed only from release dates in `data/release_dates.yml`.

## Where dates come from

<!-- caveat:lag-commit-dates -->Only cited release dates count. The dates on reports are upload dates of the data, not release dates, and are never used here. Each entry in `data/release_dates.yml` needs the region, the version, the date as the source states it, the source URL (a wiki page revision link is best) and the date the source was read. `bc-changes lag` checks every entry.

The ledger has <!-- claim:release-date-entries -->65<!-- /claim --> entries, for versions <!-- claim:release-date-range -->12.0.0 to 16.0.0<!-- /claim -->, all from one wiki page: [Game_Updates, revision 516670](https://battlecats.miraheze.org/w/index.php?title=Game_Updates&oldid=516670), which gives a Japanese and an International date per minor version (X.Y). Each X.Y is recorded as X.Y.0; patches (X.Y.Z) get no date, because the page does not give them. Japanese is `jp`, International is `en`. KR and TW have no dates. To add one, use the "Add a release date" issue form, or edit the file in a pull request.

## What is shown

- Statistics: median, shortest and longest lag in days, always with n, the number of versions with both dates. Now: <!-- claim:lag-summary -->median 27.0 days, shortest 16, longest 40, n = 32<!-- /claim -->.
- Forecast of when EN gets the newest JP version: `modeled`. Shown only when n is at least <!-- claim:lag-min-n -->5<!-- /claim --> and a leave-one-out backtest stays within 7 days. Now <!-- claim:lag-forecast -->hidden: Backtest failed: largest error 13 days is above the allowed 7 days.<!-- /claim --> Otherwise hidden, with the reason in `lag/lag.json`.

Sources rarely give a time zone, so a lag can be off by one day.
