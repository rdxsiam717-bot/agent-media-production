#!/usr/bin/env python3
"""Score a research source list for reliability. Offline.

Columns: publisher,url,date
Usage: research_sources.py sources.csv [--max-age-days 365]
Tiers: primary/official and established reporting carry claims; forums,
content farms and anonymous sources only lead discovery. Exit 1 when
fewer than two strong distinct domains are present.
"""
import argparse
import csv
import sys
from datetime import date
from urllib.parse import urlparse

STRONG_SUFFIXES = (".gov", ".edu", ".ac.uk", ".gov.uk", ".int", ".mil")
STRONG_DOMAINS = {
    "reuters.com", "apnews.com", "bbc.com", "bbc.co.uk", "nature.com",
    "science.org", "who.int", "un.org", "worldbank.org", "imf.org",
    "arxiv.org", "pubmed.ncbi.nlm.nih.gov", "britannica.com",
    "theguardian.com", "nytimes.com", "wsj.com", "ft.com",
    "bloomberg.com", "economist.com", "nasa.gov", "esa.int",
}
WEAK_MARKERS = ["reddit.com", "quora.com", "medium.com", "blogspot",
                "wordpress.com", "fandom.com", "answers.", "forum"]


def tier(domain):
    if domain.endswith(STRONG_SUFFIXES) or domain in STRONG_DOMAINS:
        return "strong"
    if any(m in domain for m in WEAK_MARKERS):
        return "weak"
    return "standard"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv")
    ap.add_argument("--max-age-days", type=int, default=0)
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.csv, newline="", encoding="utf-8-sig")))
    rows = [r for r in rows if (r.get("url") or "").strip()]
    if not rows:
        sys.exit("no sources listed")
    strong_domains = set()
    counts = {"strong": 0, "standard": 0, "weak": 0}
    today = date.today()
    for r in rows:
        domain = urlparse(r["url"]).netloc.removeprefix("www.")
        t = tier(domain)
        counts[t] += 1
        if t == "strong":
            strong_domains.add(domain)
        age_note = ""
        if a.max_age_days and r.get("date"):
            try:
                y, m, d = map(int, r["date"].split("-"))
                age = (today - date(y, m, d)).days
                if age > a.max_age_days:
                    age_note = f" STALE {age}d"
            except ValueError:
                age_note = " BAD DATE"
        print(f"[{t}] {r.get('publisher', domain)} {domain}{age_note}")
    print(f"strong {counts['strong']} | standard {counts['standard']} | "
          f"weak {counts['weak']} | distinct strong domains {len(strong_domains)}")
    if len(strong_domains) < 2:
        print("SOURCES WEAK: need at least two strong distinct domains "
              "before scripting factual claims")
        sys.exit(1)
    print("SOURCES PASS")


if __name__ == "__main__":
    main()
