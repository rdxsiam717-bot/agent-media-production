#!/usr/bin/env python3
"""Scaffold a Short or longform video project package. Offline.

Usage:
  video_package.py OUTDIR --niche history --topic "Fall of Constantinople"
      --format short|longform|both [--minutes 10] [--language en]
      [--audience "history viewers"] [--voice ""] [--style ""]
Creates brief.json, script.md, scenes.csv, claims.csv, sources.csv and
metadata.md with word budgets and gates sized to the format.
"""
import argparse
import json
import pathlib
import sys

WPM = 150


def budget(fmt, minutes):
    if fmt == "short":
        return {"seconds": "30-55", "words": "75-140", "resolution": "1080x1920",
                "hook": "inside 2 seconds, cold open, one idea"}
    secs = int(minutes * 60)
    return {"seconds": str(secs), "words": str(int(minutes * WPM)),
            "resolution": "1920x1080",
            "hook": "inside 30 seconds, open loop plus roadmap"}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("outdir")
    ap.add_argument("--niche", required=True)
    ap.add_argument("--topic", required=True)
    ap.add_argument("--format", choices=["short", "longform", "both"],
                    default="both")
    ap.add_argument("--minutes", type=float, default=10,
                    help="longform target minutes")
    ap.add_argument("--language", default="en")
    ap.add_argument("--audience", default="")
    ap.add_argument("--voice", default="")
    ap.add_argument("--style", default="")
    a = ap.parse_args()
    out = pathlib.Path(a.outdir)
    if out.exists() and any(out.iterdir()):
        sys.exit(f"refusing to overwrite non-empty folder: {out}")
    out.mkdir(parents=True, exist_ok=True)
    formats = ["short", "longform"] if a.format == "both" else [a.format]
    brief = {
        "niche": a.niche, "topic": a.topic, "formats": formats,
        "language": a.language, "audience": a.audience,
        "voice": a.voice, "style": a.style,
        "budgets": {f: budget(f, a.minutes) for f in formats},
        "gates": ["research cache checked", "claim ledger passes",
                  "script approved where required", "scene plan validated",
                  "media QC passes", "duplicate guard clear",
                  "slot validator clear"],
        "status": "scaffolded",
    }
    (out / "brief.json").write_text(json.dumps(brief, indent=1), encoding="utf-8")
    script = [f"# {a.topic}", "", f"Niche: {a.niche}"]
    for f in formats:
        b = brief["budgets"][f]
        script += ["", f"## {f.title()} script",
                   f"Target {b['seconds']}s, about {b['words']} words, "
                   f"{b['resolution']}. Hook {b['hook']}.",
                   "", "HOOK:", "", "BODY (mark retention beats):", "",
                   "CLOSE:", ""]
    (out / "script.md").write_text("\n".join(script), encoding="utf-8")
    (out / "scenes.csv").write_text(
        "scene,narration,visual,seconds,source\n", encoding="utf-8")
    (out / "claims.csv").write_text(
        "claim,publisher,url,date\n", encoding="utf-8")
    (out / "sources.csv").write_text(
        "publisher,url,date\n", encoding="utf-8")
    (out / "metadata.md").write_text(
        f"# Metadata: {a.topic}\n\nTitle:\nThumbnail text:\n"
        "Description:\nChapters (longform):\nHashtags (max 3 for Shorts):\n"
        "\nChecks: title_check, caption_lint, duplicate_guard, slot_validator\n",
        encoding="utf-8")
    print(f"PACKAGE READY: {out} ({', '.join(formats)}, niche {a.niche})")
    for f in formats:
        b = brief["budgets"][f]
        print(f"  {f}: {b['seconds']}s, ~{b['words']} words, {b['resolution']}")


if __name__ == "__main__":
    main()
