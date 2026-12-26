#!/usr/bin/env python3
"""Counts my commits on GitHub and saves them to stats.json, which generate.py draws.

Without a token only public repos are counted. Set GITHUB_TOKEN to a personal
token that can read private repos to include those too.
"""
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

USER = "ShiningMonk-233"
GOAL_YEAR = 2027
STATS = Path(__file__).resolve().parent / "stats.json"


def count(query):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "commit-goal"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    url = "https://api.github.com/search/commits?" + urlencode({"q": query, "per_page": 1})
    with urlopen(Request(url, headers=headers), timeout=30) as reply:
        data = json.load(reply)
    if data["incomplete_results"]:
        raise SystemExit("GitHub returned a partial count, keeping the old numbers")
    return data["total_count"]


total = count(f"author:{USER}")
year = count(f"author:{USER} author-date:{GOAL_YEAR}-01-01..{GOAL_YEAR}-12-31")
STATS.write_text(json.dumps({"total": total, "goal_year": GOAL_YEAR, "year": year}, indent=2) + "\n")
print(f"total {total}, {GOAL_YEAR}: {year}")
