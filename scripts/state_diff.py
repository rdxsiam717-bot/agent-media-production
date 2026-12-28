#!/usr/bin/env python3
"""Compare two JSON state snapshots and report only changes. Offline.

Usage: state_diff.py old.json new.json [--ignore key1,key2]
Exit 0 when identical (silent monitoring), 2 when changed, 1 on error.
Nested dicts are flattened with dotted paths. Lists compare as values.
"""
import argparse
import json
import sys


def flatten(obj, prefix="", out=None):
    out = {} if out is None else out
    if isinstance(obj, dict):
        for k in sorted(obj):
            flatten(obj[k], f"{prefix}{k}.", out)
    else:
        out[prefix.rstrip(".")] = obj
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--ignore", default="",
                    help="comma-separated key substrings to ignore, e.g. checked_at")
    a = ap.parse_args()
    try:
        old = flatten(json.load(open(a.old, encoding="utf-8")))
        new = flatten(json.load(open(a.new, encoding="utf-8")))
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f"state read failed: {e}")
    ignores = [s for s in a.ignore.split(",") if s]
    def kept(k):
        return not any(s in k for s in ignores)
    changes = []
    for k in sorted(set(old) | set(new)):
        if not kept(k):
            continue
        if k not in old:
            changes.append(f"ADDED {k}: {new[k]!r}")
        elif k not in new:
            changes.append(f"REMOVED {k}: was {old[k]!r}")
        elif old[k] != new[k]:
            changes.append(f"CHANGED {k}: {old[k]!r} -> {new[k]!r}")
    if not changes:
        print("NO CHANGE")
        return
    for c in changes:
        print(c)
    print(f"{len(changes)} change(s)")
    sys.exit(2)


if __name__ == "__main__":
    main()
