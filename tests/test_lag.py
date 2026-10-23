import pytest

from bc_changes import lag


def _e(region, version, date):
    return {"region": region, "game_version": version, "release_date": date,
            "citation_url": f"https://example.org/SYNTHETIC/{region}/{version}",
            "citation_accessed": "2026-10-22"}


def _ledger(lags, extra=()):
    # SYNTHETIC ledger: JP releases on day 1 of month m, EN `lag` days later.
    out = []
    for i, d in enumerate(lags):
        out.append(_e("jp", f"1.{i}.0", f"2020-{i + 1:02d}-01"))
        out.append(_e("en", f"1.{i}.0", f"2020-{i + 1:02d}-{1 + d:02d}"))
    return out + list(extra)


def test_empty_ledger():
    out = lag.compute([])
    assert out["stats"] == {"n": 0, "median_days": None, "min_days": None, "max_days": None}
    assert out["forecast"]["shown"] is False
    assert "n is 0" in out["forecast"]["reason"]


def test_stats_and_hidden_below_min_n():
    out = lag.compute(_ledger([20, 21, 22, 23]))
    assert out["stats"] == {"n": 4, "median_days": 21.5, "min_days": 20, "max_days": 23}
    assert out["forecast"]["shown"] is False


def test_forecast_shown_when_backtest_passes():
    ledger = _ledger([20, 21, 21, 22, 21], extra=[_e("jp", "1.9.0", "2020-12-01")])
    out = lag.compute(ledger)
    f = out["forecast"]
    assert f["shown"] is True and f["basis"] == "modeled"
    assert f["game_version"] == "1.9.0" and f["predicted_behind_date"] == "2020-12-22"


def test_forecast_hidden_when_backtest_fails():
    ledger = _ledger([5, 21, 21, 28, 21], extra=[_e("jp", "1.9.0", "2020-12-01")])
    f = lag.compute(ledger)["forecast"]
    assert f["shown"] is False and "Backtest failed" in f["reason"]


def test_versions_sorted_as_integer_tuples():
    ledger = [_e("jp", "1.10.0", "2020-02-01"), _e("en", "1.10.0", "2020-02-10"),
              _e("jp", "1.9.0", "2020-01-01"), _e("en", "1.9.0", "2020-01-10")]
    assert [p["game_version"] for p in lag.compute(ledger)["pairs"]] == ["1.9.0", "1.10.0"]


def test_ledger_rules():
    with pytest.raises(lag.LedgerError):
        lag.check_entries([_e("jp", "1.0.0", "2020-01-01"), _e("jp", "1.0.0", "2020-01-02")])
    with pytest.raises(lag.LedgerError):
        lag.check_entries([_e("jp", "1.0.0", "2020-02-30")])
