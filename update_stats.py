#!/usr/bin/env python3
"""Counts my GitHub contributions and saves them to stats.json, which generate.py draws.

These are the yearly totals from the profile page: commits, pull requests, issues,
reviews and new repos. Needs GITHUB_TOKEN. Private contributions are only
included if the token is my own.
"""
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

USER = "ShiningMonk-233"
GOAL_YEAR = 2027
STATS = Path(__file__).resolve().parent / "stats.json"


def ask(fields):
    query = f'{{ user(login: "{USER}") {{ {fields} }} }}'
    request = Request("https://api.github.com/graphql", data=json.dumps({"query": query}).encode(),
                      headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "contribution-goal"})
    with urlopen(request, timeout=30) as reply:
        data = json.load(reply)
    if data.get("errors"):
        raise SystemExit(f"GitHub error, keeping the old numbers: {data['errors']}")
    return data["data"]["user"]


def count(year):
    found = ask(f'contributionsCollection(from: "{year}-01-01T00:00:00Z", to: "{year}-12-31T23:59:59Z") '
                "{ contributionCalendar { totalContributions } }")
    return found["contributionsCollection"]["contributionCalendar"]["totalContributions"]


first = int(ask("createdAt")["createdAt"][:4])
years = {year: count(year) for year in range(first, datetime.now(timezone.utc).year + 1)}
total, done = sum(years.values()), years.get(GOAL_YEAR, 0)
STATS.write_text(json.dumps({"total": total, "goal_year": GOAL_YEAR, "year": done}, indent=2) + "\n")
print(f"by year {years}, total {total}")
