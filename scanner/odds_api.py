"""Odds API client (the-odds-api.com v4).

The key is read from the ODDS_API_KEY environment variable only. It is
never printed or logged; request URLs are reported with the key redacted.
"""
import os
import time
import urllib.parse
import urllib.request
import json

BASE = "https://api.the-odds-api.com/v4"


def key_configured() -> bool:
    return bool(os.environ.get("ODDS_API_KEY"))


def _get(path, params):
    if not key_configured():
        raise RuntimeError("ODDS_API_KEY is not set in the environment")
    q = dict(params)
    q["apiKey"] = os.environ["ODDS_API_KEY"]
    url = f"{BASE}{path}?{urllib.parse.urlencode(q)}"
    fetched_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read().decode())
        headers = {k.lower(): v for k, v in r.headers.items()}
    return {
        "fetched_at_utc": fetched_at,
        "source": "the-odds-api.com",
        "path": path,
        "requests_remaining": headers.get("x-requests-remaining"),
        "requests_used": headers.get("x-requests-used"),
        "data": data,
    }


def list_sports():
    return _get("/sports", {})


def get_odds(sport_key, markets="h2h,spreads,totals", regions="us"):
    return _get(f"/sports/{sport_key}/odds",
                {"regions": regions, "markets": markets, "oddsFormat": "american"})
