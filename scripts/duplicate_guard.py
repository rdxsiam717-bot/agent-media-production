#!/usr/bin/env python3
"""Fingerprint content against a local ledger before posting. Offline.

Usage:
  duplicate_guard.py check LEDGER.json --text "caption..." [--id FB_POST_ID]
  duplicate_guard.py check LEDGER.json --file image.jpg
  duplicate_guard.py record LEDGER.json --text "..." [--id ...] [--note "..."]

Text identity follows the standing mirror rule: the first 80 characters,
case-insensitive. Same source ID twice is also a duplicate. Exit 1 when
a duplicate is found on check.
"""
import argparse
import hashlib
import json
import pathlib
import sys
from datetime import datetime, timezone


def fingerprint(text=None, file=None):
    if file:
        data = pathlib.Path(file).read_bytes()
        return {"kind": "file", "sha256": hashlib.sha256(data).hexdigest(),
                "head80": ""}
    norm = " ".join(text.strip().split())
    return {"kind": "text",
            "sha256": hashlib.sha256(norm.lower().encode()).hexdigest(),
            "head80": norm[:80].lower()}


def load(path):
    p = pathlib.Path(path)
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"entries": []}


def find_dup(ledger, fp, source_id):
    for e in ledger["entries"]:
        if source_id and e.get("source_id") == source_id:
            return e, "same source ID already recorded"
        if fp["kind"] == "file" and e.get("sha256") == fp["sha256"]:
            return e, "identical file hash"
        if fp["kind"] == "text" and fp["head80"] and e.get("head80") == fp["head80"]:
            return e, "first-80-characters match (mirror rule)"
    return None, ""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", choices=["check", "record"])
    ap.add_argument("ledger")
    ap.add_argument("--text", default=None)
    ap.add_argument("--file", default=None)
    ap.add_argument("--id", default="", dest="source_id")
    ap.add_argument("--note", default="")
    a = ap.parse_args()
    if (a.text is None) == (a.file is None):
        ap.error("give exactly one of --text or --file")
    fp = fingerprint(a.text, a.file)
    ledger = load(a.ledger)
    dup, why = find_dup(ledger, fp, a.source_id)
    if a.action == "check":
        if dup:
            print(f"DUPLICATE: {why}; recorded {dup.get('recorded_at')} {dup.get('note', '')}")
            sys.exit(1)
        print("CLEAR: no duplicate in ledger")
        return
    if dup:
        print(f"NOT RECORDED: {why}")
        sys.exit(1)
    ledger["entries"].append({
        **fp, "source_id": a.source_id, "note": a.note,
        "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    })
    pathlib.Path(a.ledger).write_text(
        json.dumps(ledger, indent=1), encoding="utf-8")
    print(f"RECORDED: ledger now holds {len(ledger['entries'])} entries")


if __name__ == "__main__":
    main()
