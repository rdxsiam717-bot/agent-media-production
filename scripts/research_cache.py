#!/usr/bin/env python3
"""Index verified research notes locally with freshness dates. Offline.

Usage:
  research_cache.py add INDEX.json --topic "chip export rules"
      --note-file notes.md --sources 6 [--days-valid 30]
  research_cache.py find INDEX.json "export"
  research_cache.py stale INDEX.json

Find prints matching entries with age and a FRESH or STALE verdict so
repeated topics reuse checked research instead of fresh searches.
"""
import argparse
import json
import pathlib
import sys
from datetime import date


def load(path):
    p = pathlib.Path(path)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"entries": []}


def save(path, data):
    pathlib.Path(path).write_text(json.dumps(data, indent=1), encoding="utf-8")


def age_days(entry):
    return (date.today() - date.fromisoformat(entry["recorded"])).days


def show(entry):
    age = age_days(entry)
    verdict = "FRESH" if age <= entry.get("days_valid", 30) else "STALE"
    print(f"[{verdict}] {entry['topic']} | recorded {entry['recorded']}"
          f" ({age}d ago, valid {entry.get('days_valid', 30)}d)"
          f" | sources {entry.get('sources', '?')} | {entry['note_file']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", choices=["add", "find", "stale"])
    ap.add_argument("index")
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--topic", default="")
    ap.add_argument("--note-file", default="")
    ap.add_argument("--sources", type=int, default=0)
    ap.add_argument("--days-valid", type=int, default=30)
    a = ap.parse_args()
    data = load(a.index)
    if a.action == "add":
        if not a.topic or not a.note_file:
            ap.error("add needs --topic and --note-file")
        data["entries"] = [e for e in data["entries"]
                           if e["topic"].lower() != a.topic.lower()]
        data["entries"].append({
            "topic": a.topic, "note_file": a.note_file,
            "sources": a.sources, "days_valid": a.days_valid,
            "recorded": date.today().isoformat(),
        })
        save(a.index, data)
        print(f"INDEXED: {a.topic} ({len(data['entries'])} entries total)")
    elif a.action == "find":
        hits = [e for e in data["entries"]
                if a.query.lower() in e["topic"].lower()]
        if not hits:
            print("NO CACHE HIT: fresh research needed")
            sys.exit(2)
        for e in hits:
            show(e)
    else:
        stale = [e for e in data["entries"]
                 if age_days(e) > e.get("days_valid", 30)]
        for e in stale:
            show(e)
        print(f"{len(stale)} stale entr{'y' if len(stale) == 1 else 'ies'}"
              f" of {len(data['entries'])}")


if __name__ == "__main__":
    main()
