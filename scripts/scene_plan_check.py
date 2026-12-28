#!/usr/bin/env python3
"""Validate a scene plan CSV before generating visuals. Offline.

Columns: scene,narration,visual,seconds,source
Usage: scene_plan_check.py scenes.csv --format short|longform
       [--target-seconds 45]
Checks duration against narration word count at 150 wpm, scene length
limits, missing visuals and unsourced factual scenes. Exit 1 on failure.
"""
import argparse
import csv
import sys

WPM = 150
LIMITS = {"short": (55, 8), "longform": (3600, 15)}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv")
    ap.add_argument("--format", choices=list(LIMITS), default="short")
    ap.add_argument("--target-seconds", type=float, default=0)
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.csv, newline="", encoding="utf-8-sig")))
    rows = [r for r in rows if (r.get("narration") or "").strip()]
    if not rows:
        sys.exit("no scenes with narration")
    max_total, max_scene = LIMITS[a.format]
    hard, notes = [], []
    total_secs = 0.0
    total_words = 0
    visuals = {}
    for r in rows:
        scene = r.get("scene", "?")
        words = len(r["narration"].split())
        total_words += words
        try:
            secs = float(r["seconds"])
        except (TypeError, ValueError):
            hard.append(f"scene {scene}: missing seconds")
            continue
        total_secs += secs
        spoken = words / WPM * 60
        if secs > max_scene:
            hard.append(f"scene {scene}: {secs:.0f}s exceeds {max_scene}s scene limit")
        if abs(secs - spoken) > max(2.0, spoken * 0.35):
            notes.append(f"scene {scene}: planned {secs:.0f}s vs spoken ~{spoken:.0f}s")
        visual = (r.get("visual") or "").strip()
        if not visual:
            hard.append(f"scene {scene}: no visual planned")
        elif visual.lower() in visuals:
            notes.append(f"scene {scene}: visual repeats scene {visuals[visual.lower()]}")
        visuals[visual.lower()] = scene
        if not (r.get("source") or "").strip():
            notes.append(f"scene {scene}: no source recorded")
    spoken_total = total_words / WPM * 60
    print(f"scenes {len(rows)} | planned {total_secs:.0f}s | "
          f"narration {total_words} words ~{spoken_total:.0f}s at {WPM} wpm")
    if total_secs > max_total:
        hard.append(f"total {total_secs:.0f}s exceeds {a.format} limit {max_total}s")
    if a.target_seconds and abs(total_secs - a.target_seconds) > a.target_seconds * 0.15:
        hard.append(f"total {total_secs:.0f}s misses target {a.target_seconds:.0f}s by over 15%")
    for h in hard:
        print(f"FAIL: {h}")
    for n in notes:
        print(f"note: {n}")
    if hard:
        print("SCENE PLAN FAILED")
        sys.exit(1)
    print("SCENE PLAN PASS")


if __name__ == "__main__":
    main()
