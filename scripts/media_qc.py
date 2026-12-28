#!/usr/bin/env python3
"""Measure a media file before spending credits viewing it.

Uses the already-installed ffprobe and ffmpeg. No network.
Usage: media_qc.py FILE [--expect 1080x1920] [--min-seconds 25]
       [--max-seconds 60] [--require-audio]
Exit 1 on hard failures.
"""
import argparse
import json
import re
import subprocess
import sys


def probe(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams",
         "-of", "json", path],
        capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ffprobe failed: {r.stderr.strip()[:300]}")
    return json.loads(r.stdout)


def detect(path, filt, pattern):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-vf", filt,
                        "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    return re.findall(pattern, r.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--expect", default=None, help="expected WxH, e.g. 1080x1920")
    ap.add_argument("--min-seconds", type=float, default=0)
    ap.add_argument("--max-seconds", type=float, default=0)
    ap.add_argument("--require-audio", action="store_true")
    a = ap.parse_args()

    info = probe(a.file)
    fmt = info.get("format", {})
    duration = float(fmt.get("duration", 0))
    size_mb = int(fmt.get("size", 0)) / 1e6
    video = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    hard, soft = [], []

    print(f"duration {duration:.1f}s | size {size_mb:.1f} MB")
    if video:
        fps_raw = video.get("avg_frame_rate", "0/1")
        num, _, den = fps_raw.partition("/")
        fps = int(num) / max(int(den or 1), 1)
        print(f"video {video['width']}x{video['height']} {video['codec_name']} {fps:.0f}fps")
        if a.expect and f"{video['width']}x{video['height']}" != a.expect:
            hard.append(f"resolution {video['width']}x{video['height']} != expected {a.expect}")
    else:
        hard.append("no video stream")
    if audio:
        print(f"audio {audio['codec_name']} {audio.get('sample_rate', '?')}Hz")
    elif a.require_audio:
        hard.append("no audio stream but audio required")
    if a.min_seconds and duration < a.min_seconds:
        hard.append(f"duration {duration:.1f}s below minimum {a.min_seconds}s")
    if a.max_seconds and duration > a.max_seconds:
        hard.append(f"duration {duration:.1f}s above maximum {a.max_seconds}s")

    if video and duration > 0:
        blacks = detect(a.file, "blackdetect=d=0.5:pix_th=0.10",
                        r"black_duration:([\d.]+)")
        black_total = sum(float(b) for b in blacks)
        share = black_total / duration * 100
        print(f"black frames: {black_total:.1f}s ({share:.1f}% of duration)")
        if share > 5:
            hard.append(f"black share {share:.1f}% exceeds 5%")
    if audio and duration > 0:
        r = subprocess.run(["ffmpeg", "-v", "info", "-i", a.file,
                            "-af", "volumedetect,silencedetect=noise=-45dB:d=1",
                            "-vn", "-f", "null", "-"],
                           capture_output=True, text=True)
        mean = re.search(r"mean_volume:\s*(-?[\d.]+) dB", r.stderr)
        silences = re.findall(r"silence_duration:\s*([\d.]+)", r.stderr)
        sil_total = sum(float(s) for s in silences)
        if mean:
            print(f"mean volume {mean.group(1)} dB")
            if float(mean.group(1)) < -35:
                hard.append("mean volume below -35 dB; narration likely too quiet")
        print(f"silence over 1s: {sil_total:.1f}s ({sil_total / duration * 100:.1f}%)")
        if sil_total / duration > 0.25:
            soft.append("silence share above 25%; check pacing")

    for h in hard:
        print(f"FAIL: {h}")
    for s in soft:
        print(f"note: {s}")
    if hard:
        print(f"MEDIA QC FAILED ({len(hard)} hard issues)")
        sys.exit(1)
    print("MEDIA QC PASS")


if __name__ == "__main__":
    main()
