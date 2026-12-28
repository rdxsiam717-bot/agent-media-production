#!/usr/bin/env python3
"""Export this skill in portable Agent Skills format for any provider.

Builds dist/premium-operations/ with spec frontmatter (name matches the
hyphenated folder), scripts, references, per-provider adapters and a
plain system-prompt version for chat-only AIs, plus a zip bundle.
Offline, standard library only.

Usage: export_portable.py [--out DIR]
"""
import argparse
import pathlib
import shutil
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "premium-operations"
DESCRIPTION = (
    "Premium operating system for maximum output per credit: outcome-first "
    "loop, script-first execution, verification gates, capped agent "
    "structure, any-niche Shorts and longform video creation with reliable "
    "internet research, plus deterministic caption, media, claim, "
    "duplicate, slot, state and skill-audit tools. Use for any substantial "
    "task, video build, publishing run or quality-critical work."
)

INSTALL = """# Install Premium Operations on any AI

One canonical skill folder, many providers. The Agent Skills format uses
YAML frontmatter with name and description, progressive disclosure, plus
scripts/ and references/ loaded on demand.

## Native Agent Skills support

- Muse: keep the skill in the custom-skills folder. Already installed.
- Claude Code: copy this folder to ~/.claude/skills/premium-operations
  or .claude/skills/premium-operations inside a project.
- claude.ai: upload the zip where custom skills are supported.
- OpenAI Codex: copy to ~/.agents/skills/premium-operations or
  .agents/skills/premium-operations inside a project.
- Gemini CLI: copy to ~/.gemini/skills/premium-operations or the shared
  .agents/skills folder.
- Cursor, GitHub Copilot, Cline, Amp, Warp and other Agent Skills
  clients: copy to .agents/skills/premium-operations in the project, or
  the client personal skills folder named in its docs.

## Chat-only providers, no native skills

- ChatGPT: create a Custom GPT or Project, paste SYSTEM-PROMPT.md into
  its instructions, attach references/video-production.md as knowledge.
- Gemini: create a Gem with SYSTEM-PROMPT.md as its instructions.
- DeepSeek: paste SYSTEM-PROMPT.md as the system prompt in the API, or
  as the first message in chat. No native skill folder exists there.
- Any other AI or API: send SYSTEM-PROMPT.md as the system message.
  The method works without scripts; gates become manual checklists.

## Scripts

Python 3 standard library only, relative paths, no environment variables,
no network. media_qc.py additionally calls ffmpeg and ffprobe when present.
Run any script with --help. Providers without code execution simply skip
the scripts and follow the same gates by hand.

## Safety

Audit any modified copy with scripts/skill_audit.py before use. Keep the
folder name premium-operations so the frontmatter name matches, as the
spec requires.
"""

ADAPTER = """# Premium Operations

Follow the Premium Operations skill in premium-operations/SKILL.md for
substantial tasks, video builds and publishing runs. Load
premium-operations/references/video-production.md only for video work.
Run its deterministic scripts where code execution is available.
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=str(ROOT / "dist"))
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    bundle = out / NAME
    if bundle.exists():
        shutil.rmtree(bundle)
    bundle.mkdir(parents=True)

    body = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = (
        "---\n"
        f"name: {NAME}\n"
        f"description: {DESCRIPTION}\n"
        "license: Proprietary\n"
        "compatibility: Python 3 for scripts; ffmpeg and ffprobe optional "
        "for media QC; works as plain instructions without code execution.\n"
        "metadata:\n"
        "  version: \"3.2\"\n"
        "  author: Faw for Hriduan Omor Siam\n"
        "---\n\n"
    )
    (bundle / "SKILL.md").write_text(frontmatter + body, encoding="utf-8")
    (bundle / "SYSTEM-PROMPT.md").write_text(
        "# Premium Operations system prompt\n\n"
        "You operate under the following system. Follow it for every "
        "substantial task.\n\n" + body, encoding="utf-8")
    (bundle / "INSTALL.md").write_text(INSTALL, encoding="utf-8")
    for adapter in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
        (bundle / adapter).write_text(ADAPTER, encoding="utf-8")
    for sub in ("scripts", "references", "tests"):
        src = ROOT / sub
        if src.exists():
            shutil.copytree(src, bundle / sub,
                            ignore=shutil.ignore_patterns("__pycache__"))
    zip_path = out / f"{NAME}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(bundle.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(out))
    files = [p for p in bundle.rglob("*") if p.is_file()]
    print(f"PORTABLE BUNDLE READY: {bundle} ({len(files)} files)")
    print(f"ZIP: {zip_path} ({zip_path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
