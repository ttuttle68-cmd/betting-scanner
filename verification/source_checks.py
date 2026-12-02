"""Independent-book verification: a candidate price counts only when a
second named book's timestamped quote confirms the market exists and the
benchmark devig is computed from a synchronized read."""


def quotes_synchronized(ts_a: str, ts_b: str, max_skew_seconds: int = 300) -> bool:
    from datetime import datetime
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    a = datetime.strptime(ts_a, fmt)
    b = datetime.strptime(ts_b, fmt)
    return abs((a - b).total_seconds()) <= max_skew_seconds
