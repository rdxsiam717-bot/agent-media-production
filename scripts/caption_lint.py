#!/usr/bin/env python3
"""Lint publishable copy against standing locks. Stdlib only, offline.

Usage: caption_lint.py FILE --platform facebook|instagram|youtube|generic
       caption_lint.py --text "..." --platform instagram
Exit 1 on hard failures so pipelines can gate on it.
"""
import argparse
import re
import sys

HOLIDAY = ["halloween", "christmas", "xmas", "easter", "valentine",
           "thanksgiving", "new year"]
CLICKBAIT = ["you won't believe", "shocking", "mind-blowing", "insane",
             "must watch", "unbelievable", "secret they"]
LIMITS = {"facebook": (63206, 10), "instagram": (2200, 3),
          "youtube": (5000, 15), "generic": (100000, 30)}


def lint(text, platform, require_link):
    hard, soft = [], []
    low = text.lower()
    max_len, max_tags = LIMITS[platform]
    if len(text) > max_len:
        hard.append(f"length {len(text)} exceeds {platform} limit {max_len}")
    tags = re.findall(r"#\w+", text)
    if len(tags) > max_tags:
        hard.append(f"{len(tags)} hashtags exceeds {platform} cap {max_tags}")
    for word in HOLIDAY:
        if re.search(rf"\b{re.escape(word)}\b", low):
            hard.append(f"banned holiday term: '{word}'")
    if re.search(r",\s+(and|or|but)\b", low):
        hard.append("comma before and/or/but breaks the standing comma rule")
    for phrase in CLICKBAIT:
        if phrase in low:
            hard.append(f"clickbait phrase: '{phrase}'")
    if require_link and not re.search(r"https?://", text):
        hard.append("no link present; link-free posts are banned for the Pages")
    if platform == "instagram" and len(tags) == 0:
        soft.append("no hashtags; up to 3 relevant tags are allowed")
    if text.count("!") > 2:
        soft.append("more than 2 exclamation marks; tone check")
    return hard, soft


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", nargs="?")
    ap.add_argument("--text", default=None)
    ap.add_argument("--platform", choices=list(LIMITS), default="generic")
    ap.add_argument("--require-link", action="store_true")
    a = ap.parse_args()
    if a.text is not None:
        text = a.text
    elif a.file:
        text = open(a.file, encoding="utf-8").read()
    else:
        ap.error("give a file or --text")
    hard, soft = lint(text, a.platform, a.require_link)
    for h in hard:
        print(f"FAIL: {h}")
    for s in soft:
        print(f"note: {s}")
    if hard:
        print(f"LINT FAILED ({len(hard)} hard issues)")
        sys.exit(1)
    print("LINT PASS")


if __name__ == "__main__":
    main()
