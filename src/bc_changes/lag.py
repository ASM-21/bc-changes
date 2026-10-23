"""Release lag between two regions, from the curated ledger data/release_dates.yml.

Scope: pairs and statistics are `derived` from cited dates only. The forecast
is `modeled` (CLAUDE.md A11): it is shown only when n reaches the minimum
(spec section 6, default 5) AND a leave-one-out backtest stays within the
allowed error. Otherwise it is hidden, and the reason says why.

Dates are compared as calendar dates as the sources state them. Sources
rarely give a time zone, so any lag can be off by one day.
"""

from __future__ import annotations

import datetime as dt
import math
import statistics
from pathlib import Path
from typing import Any

import yaml

from bc_changes.versions import version_key

SCHEMA_VERSION = "1.0.0"
DEFAULT_MIN_N = 5
DEFAULT_MAX_ERROR_DAYS = 7


class LedgerError(ValueError):
    """The ledger breaks a rule the schema cannot express."""


def load_ledger(path: Path) -> list[dict[str, Any]]:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    entries = data.get("entries") or []
    check_entries(entries)
    return entries


def check_entries(entries: list[dict[str, Any]]) -> None:
    seen: set[tuple[str, str]] = set()
    for entry in entries:
        key = (entry["region"], entry["game_version"])
        if key in seen:
            raise LedgerError(f"duplicate entry for region {key[0]} version {key[1]}")
        seen.add(key)
        for field in ("release_date", "citation_accessed"):
            try:
                dt.date.fromisoformat(str(entry[field]))
            except ValueError as exc:
                raise LedgerError(f"{key[0]} {key[1]}: {field} is not a real date") from exc
        if not str(entry["citation_url"]).startswith("https://"):
            raise LedgerError(f"{key[0]} {key[1]}: citation_url must start with https://")


def _days(a: str, b: str) -> int:
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


def _round_half_up(x: float) -> int:
    return math.floor(x + 0.5)


def compute(entries: list[dict[str, Any]], *, ahead: str = "jp", behind: str = "en",
            ledger_path: str = "data/release_dates.yml", min_n: int = DEFAULT_MIN_N,
            max_error_days: int = DEFAULT_MAX_ERROR_DAYS) -> dict[str, Any]:
    by_region: dict[str, dict[str, dict[str, Any]]] = {}
    for entry in entries:
        by_region.setdefault(entry["region"], {})[entry["game_version"]] = entry
    a_side = by_region.get(ahead, {})
    b_side = by_region.get(behind, {})
    pairs = []
    for version in sorted(set(a_side) & set(b_side), key=version_key):
        a, b = a_side[version], b_side[version]
        pairs.append({
            "ahead_citation_url": a["citation_url"],
            "ahead_release_date": a["release_date"],
            "behind_citation_url": b["citation_url"],
            "behind_release_date": b["release_date"],
            "game_version": version,
            "lag_days": _days(a["release_date"], b["release_date"]),
        })
    lags = [p["lag_days"] for p in pairs]
    n = len(lags)
    stats = {
        "max_days": max(lags) if lags else None,
        "median_days": statistics.median(lags) if lags else None,
        "min_days": min(lags) if lags else None,
        "n": n,
    }

    # Backtest: predict each known lag from the median of the others.
    errors = []
    if n >= 2:
        for i, actual in enumerate(lags):
            others = lags[:i] + lags[i + 1:]
            errors.append(abs(_round_half_up(statistics.median(others)) - actual))
    backtest_max = max(errors) if errors else None

    pending = [v for v in a_side if v not in b_side]
    target = max(pending, key=version_key) if pending else None
    newest = pairs[-1]["game_version"] if pairs else None
    if target is not None and newest and version_key(target) < version_key(newest):
        target = None  # only forecast a version newer than every known pair

    forecast = {
        "ahead_release_date": a_side[target]["release_date"] if target else None,
        "backtest_max_abs_error_days": backtest_max,
        "backtest_n": len(errors),
        "basis": "modeled",
        "game_version": target,
        "max_allowed_error_days": max_error_days,
        "predicted_behind_date": None,
        "reason": "",
        "shown": False,
    }
    if n < min_n:
        forecast["reason"] = f"n is {n}, below the minimum of {min_n}."
    elif backtest_max is None or backtest_max > max_error_days:
        forecast["reason"] = (f"Backtest failed: largest error {backtest_max} days is above "
                              f"the allowed {max_error_days} days.")
    elif target is None:
        forecast["reason"] = f"No {ahead} version newer than the known pairs lacks a {behind} date."
    else:
        predicted = (dt.date.fromisoformat(a_side[target]["release_date"])
                     + dt.timedelta(days=_round_half_up(stats["median_days"])))
        forecast["predicted_behind_date"] = predicted.isoformat()
        forecast["shown"] = True
        forecast["reason"] = (f"n is {n} and the backtest's largest error is {backtest_max} days "
                              f"(allowed {max_error_days}).")

    return {
        "ahead_region": ahead,
        "basis": "derived",
        "behind_region": behind,
        "forecast": forecast,
        "ledger": ledger_path,
        "min_n_for_forecast": min_n,
        "pairs": pairs,
        "schema_version": SCHEMA_VERSION,
        "stats": stats,
    }


def write(root: Path) -> bool:
    """Recompute lag/lag.json from the ledger. Returns True when the file changed."""
    from tools.stable_json import write_if_changed

    entries = load_ledger(root / "data" / "release_dates.yml")
    return write_if_changed(root / "lag" / "lag.json", compute(entries))
