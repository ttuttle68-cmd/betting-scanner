import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from verification.source_checks import has_two_sided_prices, quotes_synchronized


def test_utc_z_timestamps_within_two_minutes():
    assert quotes_synchronized(
        "2026-12-03T12:00:00Z", "2026-12-03T12:01:59Z"
    )


def test_offsets_compare_as_same_instant():
    assert quotes_synchronized(
        "2026-12-03T12:00:00-08:00", "2026-12-03T20:01:00Z"
    )


def test_stale_quotes_fail_closed():
    assert not quotes_synchronized(
        "2026-12-03T12:00:00Z", "2026-12-03T12:02:01Z"
    )


def test_naive_or_malformed_timestamps_fail_closed():
    assert not quotes_synchronized("2026-12-03T12:00:00", "2026-12-03T12:00:30Z")
    assert not quotes_synchronized("not-a-time", "2026-12-03T12:00:30Z")


def test_negative_skew_limit_fails_closed():
    assert not quotes_synchronized(
        "2026-12-03T12:00:00Z", "2026-12-03T12:00:00Z", -1
    )


def test_two_sided_market_requires_distinct_valid_outcomes():
    assert has_two_sided_prices([
        {"name": "Chiefs", "price": -110},
        {"name": "Rams", "price": 100},
    ])
    assert not has_two_sided_prices([{"name": "Chiefs", "price": -110}])
    assert not has_two_sided_prices([
        {"name": "Chiefs", "price": -110},
        {"name": "Chiefs", "price": 105},
    ])
    assert not has_two_sided_prices([
        {"name": "Chiefs", "price": -110},
        {"name": "Rams", "price": float("nan")},
    ])
