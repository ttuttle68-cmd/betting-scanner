"""Connectivity check + test scan.

Usage: python -m scanner.scanner [--sports americanfootball_nfl,...]

Writes a JSON report to reports/ with source + timestamps for every
fetch. With no ODDS_API_KEY configured it reports NOT_CONFIGURED and
exits 0 — an unverified feed is a PASS, never a guess.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from scanner import odds_api  # noqa: E402

DEFAULT_SPORTS = ["americanfootball_nfl", "americanfootball_ncaaf", "basketball_nba"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sports", default=",".join(DEFAULT_SPORTS))
    args = ap.parse_args()
    report = {
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "key_configured": odds_api.key_configured(),
        "sports": {},
    }
    if not report["key_configured"]:
        report["status"] = "NOT_CONFIGURED"
        report["note"] = "ODDS_API_KEY not present in the environment; no odds retrieved."
    else:
        try:
            sports = odds_api.list_sports()
            report["sports_list_count"] = len(sports["data"])
            report["requests_remaining"] = sports["requests_remaining"]
            for key in args.sports.split(","):
                try:
                    res = odds_api.get_odds(key)
                    events = res["data"]
                    report["sports"][key] = {
                        "status": "OK",
                        "events": len(events),
                        "fetched_at_utc": res["fetched_at_utc"],
                        "source": res["source"],
                        "sample_event": (events[0].get("home_team"), events[0].get("away_team")) if events else None,
                    }
                except Exception as e:  # report, never invent
                    report["sports"][key] = {"status": "ERROR", "error": str(e)[:200]}
            report["status"] = "DONE"
        except Exception as e:
            report["status"] = "ERROR"
            report["error"] = str(e)[:200]
    out_dir = os.path.join(os.path.dirname(__file__), "..", "reports")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "connectivity-report.json")
    with open(out, "w") as f:
        json.dump(report, f, indent=2)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
