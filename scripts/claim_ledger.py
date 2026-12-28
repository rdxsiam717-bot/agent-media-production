#!/usr/bin/env python3
"""Check claim corroboration from a source ledger CSV. Stdlib, offline.

Columns: claim,publisher,url,date  (date as YYYY-MM-DD)
Flags single-domain claims and stale sources. Exit 1 if any claim has
fewer than --min-domains distinct publisher domains.
"""
import argparse
import csv
import sys
from collections import defaultdict
from datetime import date
from urllib.parse import urlparse


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv")
    ap.add_argument("--min-domains", type=int, default=2)
    ap.add_argument("--max-age-days", type=int, default=0,
                    help="flag sources older than this; 0 disables")
    a = ap.parse_args()
    claims = defaultdict(list)
    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            claims[row["claim"].strip()].append(row)
    if not claims:
        sys.exit("no claims found")
    failures = 0
    today = date.today()
    for claim, rows in claims.items():
        domains = {urlparse(r["url"]).netloc.removeprefix("www.")
                   for r in rows if r.get("url")}
        status = "OK" if len(domains) >= a.min_domains else "WEAK"
        if status == "WEAK":
            failures += 1
        print(f"[{status}] {claim}: {len(domains)} distinct domains"
              f" ({', '.join(sorted(domains)) or 'none'})")
        if a.max_age_days:
            for r in rows:
                try:
                    y, m, d = map(int, r["date"].split("-"))
                    age = (today - date(y, m, d)).days
                except (ValueError, KeyError, AttributeError):
                    print(f"  note: unparseable date for {r.get('publisher')}")
                    continue
                if age > a.max_age_days:
                    print(f"  note: {r['publisher']} source is {age} days old")
    if failures:
        print(f"LEDGER FAILED: {failures} claim(s) below {a.min_domains} domains")
        sys.exit(1)
    print("LEDGER PASS")


if __name__ == "__main__":
    main()
