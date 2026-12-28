<div align="center">

<img src="assets/banner.svg" alt="Agent Media Production — Premium Operations" width="100%"/>

<br/>

[![License: MIT](https://img.shields.io/badge/License-MIT-3fb950?style=for-the-badge)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-vendor--neutral-58a6ff?style=for-the-badge)](SKILL.md)
[![Tools](https://img.shields.io/badge/Deterministic%20tools-12-bc8cff?style=for-the-badge)](#-deterministic-gates)
[![Tests](https://img.shields.io/badge/Tests-ALL%20PASS-d29922?style=for-the-badge)](#-run-the-tests)
[![Python](https://img.shields.io/badge/Python-3%20stdlib%20only-39c5cf?style=for-the-badge)](#-deterministic-gates)

### <samp>maximum output per credit</samp>

**One lean operating system for AI agents.** Outcome-first work,
script-first execution, verification before completion, capped agent
structure, any-niche Shorts and longform video creation with reliable
internet research, plus twelve deterministic tools. No external code.

<sub>Works with <b>Muse</b> · <b>Claude</b> · <b>ChatGPT</b> · <b>Gemini</b> · <b>DeepSeek</b> · every AI that supports Agent Skills or a system prompt</sub>

<img src="assets/divider.svg" alt="" width="100%"/>

</div>

## ⚙️ How it works

<div align="center">
<img src="assets/workflow-loop.gif" alt="The Premium Operations loop" width="92%"/>
</div>

Every task runs the same six-step loop:

| Step | Rule | Why it pays |
|---|---|---|
| 🎯 **1. Outcome first** | Deliverable, scope, locks, stop condition, proof of done | Vague starts burn credits |
| 🔎 **2. Evidence** | Read current state from files, tools, live checks | Never rebuild what state proves |
| 🧮 **3. Script-first** | Deterministic script, then CLI, then browser, then model | Scripts measure, models guess |
| ✂️ **4. Smallest change** | Reuse code, assets and workflows before writing | Rework is the real cost |
| ✅ **5. Verify** | Run the check, view output, measure the number | Weaknesses first, always |
| 🔁 **6. Close the loop** | Save state for the next run | No run pays to rediscover |

> **Credit discipline is built in.** Progressive disclosure keeps the
> always-on cost near **100 tokens**. Reference detail loads only on
> demand. Tool outputs stay bounded. Retries are budgeted. Monitoring
> wakes the model only on a verified state change.

<div align="center"><img src="assets/divider.svg" alt="" width="100%"/></div>

## 🛡️ Deterministic gates

<div align="center">
<img src="assets/terminal-gates.gif" alt="Deterministic gates in action" width="92%"/>
</div>

| Tool | What it proves |
|---|---|
| `caption_lint.py` | Caption rules, hashtag limits, required links, clickbait phrases |
| `media_qc.py` | Resolution, duration, fps, audio, silence and black-frame share |
| `claim_ledger.py` | Every claim backed by distinct publisher domains |
| `research_sources.py` | Source reliability tiers for internet research |
| `scene_plan_check.py` | Video scenes fit duration, narration and source rules |
| `video_package.py` | Scaffolds a Short, longform or both-format project |
| `duplicate_guard.py` | No double-post, double-send or double-charge |
| `slot_validator.py` | Schedule slots, collisions and buffer depth |
| `state_diff.py` | Silent monitoring, wake only on real change |
| `research_cache.py` | Verified research reused while fresh |
| `skill_audit.py` | Token cost and dangerous patterns in any skill |
| `export_portable.py` | Builds the portable bundle for every provider |

<sub>All scripts are **Python 3 standard library only**, offline,
relative paths, no environment variables, no credentials.
`media_qc.py` additionally calls `ffmpeg` and `ffprobe` when present.</sub>

<div align="center"><img src="assets/divider.svg" alt="" width="100%"/></div>

## 🤖 Agent structure, capped

<div align="center">
<img src="assets/agent-structure.gif" alt="Capped agent structure" width="92%"/>
</div>

Parallelism is spent only where it beats its context cost:

- 🟢 **Small task:** main agent alone. Zero delegation overhead.
- 🔵 **Standard build:** main agent plus at most one worker.
- 🟣 **Batch programme:** main agent, one coordinator, at most seven
  workers. Workers never spawn workers.
- 🟡 **Browser work** runs as browser tasks, never general workers.
- 🔴 **Monitoring** stays script-only until a verified change wakes
  exactly one agent.

> A worker claim never counts as completion until the main agent
> verifies it.

<div align="center"><img src="assets/divider.svg" alt="" width="100%"/></div>

## 🎬 Video creation, any niche

<div align="center">
<img src="assets/video-pipeline.gif" alt="Video pipeline, any niche" width="92%"/>
</div>

Shorts and longforms from plain instructions, in any niche:
primary-source internet research with a claim ledger, source scoring,
hook-first scripting, scene plan validation, measured captions, frame
audit, media QC, duplicate and slot gates before upload. Full method
in [references/video-production.md](references/video-production.md).

| Format | Default | Hook | Canvas |
|---|---|---|---|
| **Short** | 30–55 seconds, 75–140 words | inside 2 seconds | 1080×1920 |
| **Longform** | 8–12 minutes, ~150 words/min | inside 30 seconds | 1920×1080 |

<div align="center"><img src="assets/divider.svg" alt="" width="100%"/></div>

## 🔐 Safety gate

<div align="center">
<img src="assets/safety-gate.gif" alt="Safety gate auditing a third-party skill" width="92%"/>
</div>

No third-party skill, pack or installer enters this system unaudited.
`skill_audit.py` scans for credential access, obfuscated payloads,
pipe-to-shell installs and runtime instruction downloads, and prices
the token cost before anything is installed. Ideas get cherry-picked
into in-house skills. Packs stay out.

<div align="center"><img src="assets/divider.svg" alt="" width="100%"/></div>

## 📊 Results

<div align="center">
<img src="assets/measured-results.gif" alt="Measured results" width="92%"/>
</div>

Measured at build time, 28 December 2026:

- 🧰 **12 deterministic tools**, full test suite passing, verified
  3 of 3 fresh-copy runs.
- 🪶 **About 2,260 body tokens** when activated, inside the
  5,000-token progressive-disclosure budget.
- 💤 **About 100 tokens** always-on cost at startup.
- 🚫 **Zero external code installed.** One scan of 258 public skills
  measured roughly 14,600 tokens per turn if all were installed.
  This skill replaces that pile with one lean body.

<div align="center"><img src="assets/divider.svg" alt="" width="100%"/></div>


## ⚡ One-paste install for any AI

Copy the whole block below and paste it into **any AI** — Muse,
Claude, ChatGPT, Gemini, DeepSeek, Codex, Cursor or any agent with
web or file access. The model installs the skill for you.

```text
Install the Agent Media Production skill (Premium Operations) for me
from https://github.com/rdxsiam717-bot/agent-media-production

Do exactly this:
1. Fetch these files from the repository main branch:
   SKILL.md, SYSTEM-PROMPT.md, INSTALL.md, AGENTS.md, CLAUDE.md,
   GEMINI.md, LICENSE, references/video-production.md, and every
   file in scripts/ and tests/.
   Raw base: https://raw.githubusercontent.com/rdxsiam717-bot/agent-media-production/main/
2. Detect your environment and install in the matching way:
   - Agent Skills client (Claude Code, Codex, Gemini CLI, Cursor,
     Copilot, Muse): create the folder premium-operations inside
     your skills directory (.claude/skills, .agents/skills or
     .gemini/skills), save SKILL.md at its root, scripts/ and
     references/ beside it. Keep the folder name premium-operations
     so the frontmatter name matches.
   - Chat-only AI (ChatGPT, Gemini Gem, DeepSeek, any API): load
     SYSTEM-PROMPT.md as your system instructions for this project
     or conversation, and keep references/video-production.md ready
     to open for video tasks.
   - Coding agent with a project: also copy AGENTS.md, CLAUDE.md
     and GEMINI.md adapters into the project root if absent.
3. If you can run code, verify the install:
   python3 tests/run_tests.py   (expect: ALL TESTS PASS)
   python3 scripts/skill_audit.py premium-operations
4. Audit before trusting: the scripts must be Python standard
   library only, offline, no credential access. If anything differs
   from the repository, stop and tell me.
5. Confirm back with: where you installed it, test result, and one
   line on how you will use it (outcome first, script-first,
   verify before claiming, capped agents, gates before publish).
6. From now on, follow Premium Operations for substantial tasks,
   video builds and publishing runs. Channel or project locks I
   give you override its generic defaults.

Licence: MIT. Repository is public and read-only for everyone except
the owner. Do not modify the repository. Install locally only.
```

<sub>No web access? Download the repository ZIP from GitHub, attach
it to your AI, and paste the same block. Chat-only models without
file access can simply adopt `SYSTEM-PROMPT.md` as instructions.</sub>

## 🌍 Install anywhere

<div align="center">
<img src="assets/install-anywhere.gif" alt="Install on any AI provider" width="92%"/>
</div>

Full matrix in [INSTALL.md](INSTALL.md). Short version:

| Provider | Route |
|---|---|
| **Muse** | Native custom skill |
| **Claude Code / claude.ai** | `~/.claude/skills/premium-operations` or skill upload |
| **OpenAI Codex** | `~/.agents/skills/premium-operations` |
| **Gemini CLI** | `~/.gemini/skills/` or shared `.agents/skills` |
| **Cursor / Copilot / others** | `.agents/skills/premium-operations` |
| **ChatGPT** | Paste [SYSTEM-PROMPT.md](SYSTEM-PROMPT.md) into a Custom GPT or Project |
| **Gemini** | Paste `SYSTEM-PROMPT.md` into a Gem |
| **DeepSeek / any AI or API** | Send `SYSTEM-PROMPT.md` as the system prompt |

Adapters included: [AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) ·
[GEMINI.md](GEMINI.md). Providers without code execution lose nothing
essential: the method and gates stay identical, run by hand as
checklists.

<div align="center"><img src="assets/divider.svg" alt="" width="100%"/></div>

## 🗂️ Repository layout

```text
agent-media-production/
├── SKILL.md              spec frontmatter + the operating system
├── SYSTEM-PROMPT.md      plain version for chat-only providers
├── INSTALL.md            per-provider install matrix
├── AGENTS.md CLAUDE.md GEMINI.md   adapters
├── LICENSE               MIT
├── scripts/              twelve deterministic tools
├── references/           video production method, on demand
├── tests/                full test suite
└── assets/               banner, dividers, README animations
```

## 🧪 Run the tests

```bash
python3 tests/run_tests.py
# ALL TESTS PASS
```

<details>
<summary><b>Why one skill instead of a pack?</b></summary>

<br/>

Public skill libraries are useful idea sources and risky installs.
Audits have found critical issues in a material share of marketplace
skills, and leaderboard rank is not safety evidence. Premium
Operations cherry-picks the verified ideas — progressive disclosure,
verification before completion, systematic debugging, reuse before
writing, script-first execution, pre-install auditing — into one lean
in-house body with deterministic tools. Maximum output per credit,
minimum attack surface.

</details>

<div align="center">

<img src="assets/divider.svg" alt="" width="100%"/>

<sub><b>MIT licensed.</b> Everyone may use, fork and adapt it with
their own agents. Only the repository owner can modify this
repository.</sub>

<sub>Built in-house by <b>Faw</b> for <b>Hriduan Omor Siam</b> ·
28 December 2026</sub>

</div>
