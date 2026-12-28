#!/usr/bin/env python3
"""Validate a planned schedule slot before any composer opens. Offline.

Usage:
  slot_validator.py --date 2027-01-02 --time 09:00 --tz America/New_York
      [--link-post] [--existing slots.json] [--buffer-until 2027-01-05]

Rules encoded: January 2027 ET link-days 2,7,11,14,18,21,25,28 for both
Pages; February 2027 onward Monday and Thursday ET link-days; max 8
unique links per month is a planning note. Prints the slot in ET, UTC
and Dhaka. Exit 1 on hard failures.
"""
import argparse
import json
import sys
from datetime import datetime, date
from zoneinfo import ZoneInfo

JAN_2027_LINK_DAYS = {2, 7, 11, 14, 18, 21, 25, 28}
ET = ZoneInfo("America/New_York")
DHAKA = ZoneInfo("Asia/Dhaka")
UTC = ZoneInfo("UTC")


def is_link_day(d):
    if d.year == 2027 and d.month == 1:
        return d.day in JAN_2027_LINK_DAYS
    if (d.year, d.month) >= (2027, 2):
        return d.weekday() in (0, 3)  # Monday, Thursday
    return None  # before the rationing plan; unknown


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--date", required=True, help="YYYY-MM-DD in --tz")
    ap.add_argument("--time", required=True, help="HH:MM 24h in --tz")
    ap.add_argument("--tz", default="America/New_York")
    ap.add_argument("--link-post", action="store_true")
    ap.add_argument("--existing", default=None,
                    help="JSON list of existing slots, each with date and time in ET")
    ap.add_argument("--buffer-until", default=None,
                    help="furthest buffered ET date YYYY-MM-DD for depth report")
    a = ap.parse_args()
    tz = ZoneInfo(a.tz)
    local = datetime.fromisoformat(f"{a.date}T{a.time}").replace(tzinfo=tz)
    et = local.astimezone(ET)
    hard, notes = [], []
    print(f"slot ET {et:%Y-%m-%d %H:%M %Z} | UTC {local.astimezone(UTC):%Y-%m-%d %H:%M}"
          f" | Dhaka {local.astimezone(DHAKA):%Y-%m-%d %H:%M}")
    if a.link_post:
        verdict = is_link_day(et.date())
        if verdict is False:
            hard.append(f"{et.date()} ET is not a link-day; link posts wait for the next one")
        elif verdict is None:
            notes.append("date predates the link rationing plan; verify allowance manually")
        else:
            notes.append("ET link-day confirmed; keep to 8 unique links this month")
    if a.existing:
        slots = json.load(open(a.existing, encoding="utf-8"))
        for s in slots:
            if s.get("date") == f"{et:%Y-%m-%d}" and s.get("time") == f"{et:%H:%M}":
                hard.append(f"slot collision with existing entry {s}")
    if a.buffer_until:
        until = date.fromisoformat(a.buffer_until)
        depth = (until - date.today()).days
        print(f"buffer depth: {depth} day(s) ahead (until {until} ET)")
        if depth < 7:
            notes.append("buffer below the 7-day target")
    for h in hard:
        print(f"FAIL: {h}")
    for n in notes:
        print(f"note: {n}")
    if hard:
        print("SLOT INVALID")
        sys.exit(1)
    print("SLOT OK")


if __name__ == "__main__":
    main()
