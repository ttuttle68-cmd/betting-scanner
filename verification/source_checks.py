"""Strict validation helpers for independent sportsbook quotes.

Quote timestamps must be timezone-aware ISO-8601 values. The default
synchronization window is 120 seconds; invalid or naive timestamps fail
closed. A two-sided market must contain at least two distinct outcomes
with finite, non-zero American prices.
"""
from datetime import datetime
import math


def _parse_aware_timestamp(value: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("timestamp must be a non-empty ISO-8601 string")
    normalized = value.strip()
    if normalized.endswith(("Z", "z")):
        normalized = normalized[:-1] + "+00:00"
    parsed = datetime.fromisoformat(normalized)
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamp must include a timezone offset")
    return parsed


def quotes_synchronized(
    ts_a: str, ts_b: str, max_skew_seconds: int = 120
) -> bool:
    """Return True only when two timezone-aware quote times are within skew."""
    if isinstance(max_skew_seconds, bool) or max_skew_seconds < 0:
        return False
    try:
        a = _parse_aware_timestamp(ts_a)
        b = _parse_aware_timestamp(ts_b)
    except (TypeError, ValueError, OverflowError):
        return False
    return abs((a - b).total_seconds()) <= max_skew_seconds


def has_two_sided_prices(outcomes) -> bool:
    """Fail closed unless two distinct outcomes have valid American prices."""
    if not isinstance(outcomes, (list, tuple)) or len(outcomes) < 2:
        return False
    names = set()
    for outcome in outcomes:
        if not isinstance(outcome, dict):
            return False
        name = outcome.get("name")
        price = outcome.get("price")
        if not isinstance(name, str) or not name.strip():
            return False
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            return False
        if not math.isfinite(price) or price == 0:
            return False
        names.add(name.strip().casefold())
    return len(names) >= 2
