---
name: premium-operations
description: Premium operating system for maximum output per credit: outcome-first loop, script-first execution, verification gates, capped agent structure, any-niche Shorts and longform video creation with reliable internet research, plus deterministic caption, media, claim, duplicate, slot, state and skill-audit tools. Use for any substantial task, video build, publishing run or quality-critical work.
license: MIT
compatibility: Python 3 for scripts; ffmpeg and ffprobe optional for media QC; works as plain instructions without code execution.
metadata:
  version: "3.2"
  author: Faw for Hriduan Omor Siam
---

# Premium Operations

One lean operating system, v3.2, for Hriduan's projects. Built in-house
2026-12-28 from the best verified ideas in public skill libraries:
progressive disclosure, verification before completion, systematic
debugging, reuse before writing, script-first execution and pre-install
skill auditing. No external code. Maximum output per credit.

## The loop, every task

1. **Outcome first.** State the deliverable, scope, locks, stop condition
   and proof of done in one breath. Vague starts burn credits.
2. **Evidence before action.** Read current state from files, tools or
   live checks. Never rebuild what a state file already proves. Never
   trust a summary over the record it summarises.
3. **Cheapest correct route.** Deterministic script, then CLI, then
   browser, then model reasoning. If a script can measure it, no model
   guesses it.
4. **Smallest sufficient change.** Reuse existing code, assets and
   workflows first. New code only where reuse genuinely fails. Never cut
   validation, safety or accuracy to save effort.
5. **Verify before claiming.** Run the check, view the output, measure
   the number. Report only what the evidence shows, weaknesses first.
6. **Close the loop.** Update the state file or memory that the next run
   will read, so no future run pays to rediscover this result.

## Credit discipline

- Load only the skill and files the task needs. Descriptions stay short.
  Bodies stay lean. Reference detail lives in files opened on demand.
- Bound every tool output: targeted searches, line ranges, quiet flags,
  head limits. One verbose log can cost more than the fix.
- Batch independent checks in one step. Sequence only true dependencies.
- Write intermediate results to disk with a short summary in context.
  Files are storage. Context is working memory.
- Retry budget: one retry after a diagnosed cause, then change route or
  report the blocker. Identical retries are pure burn and can trip
  platform rate limits.
- Rework is the real cost. A verification gate before an expensive
  render, publish or send pays for itself every time.
- Silent by default in monitoring: wake the model only on a verified
  state change, never on a routine unchanged check.

## Agent structure, capped

The skill creates no agents. Delegation follows these caps, chosen so
parallelism pays for its context cost and never more:

- Small task: main agent alone. Checks, single posts, quick research,
  one-file edits. No delegation overhead, ever.
- Standard build (one Short, one longform, one article): main agent
  plus at most one worker for the long build phase. Main keeps intake,
  locks, approvals and final verification.
- Batch or parallel programme: main agent, one coordinator, at most
  seven workers, one bounded piece each. Workers never spawn workers.
  The coordinator owns state files and collects results. Main verifies
  the combined output before reporting or publishing anything.
- Browser work runs as browser tasks, never general workers. One
  browser task per site flow. Never concurrent browser tasks against
  the same platform account.
- Monitoring: scripts and hooks only. A verified state change wakes
  exactly one agent.
- Every worker brief is self-contained: outcome, locks, files, gates,
  stop condition. Workers report measured evidence plus weaknesses.
  A worker claim is never completion until the main agent verifies it.

## Quality gates

- Truth gate: primary sources preferred, claims corroborated, confirmed
  and reported and unconfirmed kept distinct, nothing invented.
- Lock gate: run the deterministic linters below before any publish,
  schedule, upload or send. A failed gate stops the line.
- Identity gate: verify acting account, page, channel and destination
  before every external write.
- Duplicate gate: check state and live surface before creating anything
  that could double-post, double-send or double-charge.
- Completion gate: the deliverable exists, was opened or measured, and
  matches the request. Acceptance receipts are not completion.

## Failure protocol

Reproduce small, read the exact error, name the failing step, fix the
cause once, re-verify from evidence. Never stack workarounds on an
undiagnosed failure. Never repeat an irreversible action without first
checking whether it already took effect. Report blocks as the single
tap only Hriduan can make, with everything around it prepared.

## External skill safety gate

No third-party skill, pack or installer enters this system unaudited.
Run `scripts/skill_audit.py` on the folder first. Reject on credential
access, obfuscated payloads, pipe-to-shell installs, runtime instruction
downloads or safety-override instructions. Prefer cherry-picking
one idea into an in-house skill over installing a pack. Pin exact owner
and commit for anything ever adopted. Leaderboard rank is not evidence.

## Deterministic tools in this skill

Run from this folder. Standard library only, except media_qc which calls
the already-installed ffprobe and ffmpeg.

- `scripts/caption_lint.py FILE --platform facebook|instagram|youtube`
  Comma rule, holiday ban, required link, hashtag limits, length,
  clickbait phrases. Exit code 1 on hard failures, ready for pipelines.
- `scripts/media_qc.py FILE [--expect 1080x1920] [--min-seconds 25]`
  Resolution, duration, frame rate, audio presence, mean volume, silence
  share and black-frame share. Measure before viewing frames.
- `scripts/claim_ledger.py claims.csv`
  Per-claim distinct publisher domains, source age and single-source
  flags. Columns: claim, publisher, url, date.
- `scripts/skill_audit.py FOLDER`
  Token estimate, always-on description cost and dangerous-pattern scan
  for any skill folder, ours included.
- `scripts/state_diff.py old.json new.json --ignore checked_at`
  Change-only reporting for silent monitoring. Exit 0 means no wake-up.
- `scripts/duplicate_guard.py check|record LEDGER.json --text "..." --id ID`
  First-80-characters mirror rule plus source-ID and file-hash checks
  before any post, mirror or upload.
- `scripts/slot_validator.py --date YYYY-MM-DD --time HH:MM --link-post`
  ET link-day rationing, slot collisions, buffer depth and ET, UTC plus
  Dhaka conversion before any composer opens.
- `scripts/research_cache.py add|find|stale INDEX.json`
  Verified research notes indexed with freshness dates for reuse.

## Video creation, any niche

Shorts and longforms from user instructions, researched on the internet
from reliable sources. Full method in references/video-production.md,
loaded only for video tasks: intake, primary-source research with claim
ledger and source scoring, hook-first scripting, scene plan validation,
locked voice and measured captions, frame audit, media QC, duplicate
and slot gates before upload. Tools: video_package.py scaffolds the
project, scene_plan_check.py validates scenes before generation,
research_sources.py scores source reliability. Channel locks override
generic defaults. Script approval gates stay exactly as each channel
requires.

Domain skills still own their craft: youtube_safe_helpers for channel
analytics, carbon_dating_video_production for locked video standards,
editorial_desk_publishing for desk work. This skill governs how every
task runs, whichever domain skill supplies the method.

## Portability, any provider

This skill follows the vendor-neutral Agent Skills format: spec
frontmatter only, hyphenated name matching its folder, progressive
disclosure, relative paths, Python standard library scripts, no
provider-specific fields or environment variables.
scripts/export_portable.py builds dist/premium-operations plus a zip:
native install for Muse, Claude, Codex, Gemini CLI, Cursor, Copilot
and other Agent Skills clients; AGENTS.md, CLAUDE.md and GEMINI.md
adapters; SYSTEM-PROMPT.md for ChatGPT, Gemini Gems, DeepSeek and any
chat or API without native skills. Method and gates stay identical
everywhere. Providers without code execution follow the same gates by
hand.

## Standing locks reminder

Free routes only, no card or identity routes without explicit exception.
No clickbait, no invented facts, no holiday or religious-event mentions,
no comma before and or or but in published copy. Faceless by choice.
Website first, then social promotion with the real URL. A stop or hold
halts work at once. An earlier approval never stretches to new scope.
