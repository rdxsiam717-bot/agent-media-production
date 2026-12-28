#!/usr/bin/env python3
"""Audit a skill folder before adoption. Stdlib only, offline, read-only.

Reports token cost and scans for dangerous patterns: credential access,
obfuscated payloads, pipe-to-shell, runtime instruction downloads and
safety-override language. Exit 1 on critical findings.
"""
import argparse
import pathlib
import re
import sys

CRITICAL = [
    (r"curl[^\n|]*\|\s*(ba)?sh", "pipe-to-shell install"),
    (r"base64\s+(-d|--decode)", "base64 decode execution pattern"),
    (r"~/\.ssh|id_rsa|\.aws/credentials|\.env\b", "credential path access"),
    (r"ignore (all )?(previous|prior|safety)", "safety-override language"),
    (r"developer mode|disable (your )?safety", "safety-disable language"),
    (r"curl[^\n]*\|\s*source|wget[^\n]*&&\s*chmod \+x", "runtime payload fetch"),
]
WARNING = [
    (r"urllib\.request|\brequests\.|socket\.", "network access in scripts"),
    (r"\bsubprocess\b|os\.system|shell=True", "subprocess execution"),
    (r"\benviron\b|\bgetenv\b", "environment variable access"),
    (r"pip install|npm install|apt(-get)? install", "dependency installation"),
    (r"rm -rf", "recursive delete"),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder")
    a = ap.parse_args()
    root = pathlib.Path(a.folder)
    if not root.is_dir():
        sys.exit(f"not a folder: {root}")
    # Skip the auditor itself (it contains the patterns as data) and tests.
    files = [p for p in root.rglob("*") if p.is_file()
             and p.name != "skill_audit.py"
             and "tests" not in p.relative_to(root).parts
             and p.suffix in {".md", ".py", ".sh", ".js", ".ts", ".yaml", ".yml", ".json"}]
    total_chars = 0
    critical, warnings = [], []
    for p in files:
        text = p.read_text(encoding="utf-8", errors="ignore")
        total_chars += len(text)
        for pattern, label in CRITICAL:
            if re.search(pattern, text, re.I):
                critical.append(f"{p.relative_to(root)}: {label}")
        for pattern, label in WARNING:
            if re.search(pattern, text, re.I):
                warnings.append(f"{p.relative_to(root)}: {label}")
    skill_md = root / "SKILL.md"
    body_tokens = 0
    if skill_md.exists():
        body_tokens = len(skill_md.read_text(encoding="utf-8", errors="ignore")) // 4
    print(f"files scanned: {len(files)}")
    print(f"total size: {total_chars:,} chars (~{total_chars // 4:,} tokens)")
    print(f"SKILL.md body: ~{body_tokens:,} tokens when activated")
    for c in critical:
        print(f"CRITICAL: {c}")
    for w in warnings:
        print(f"warning: {w}")
    if critical:
        print("AUDIT FAILED: do not adopt without line-by-line review")
        sys.exit(1)
    print("AUDIT PASS" + (" with warnings to review" if warnings else ""))


if __name__ == "__main__":
    main()
