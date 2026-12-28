# Premium Operations

**One lean operating system for AI agents. Maximum output per credit.**

A single Agent Skill that combines the best verified ideas from public
skill libraries into one disciplined system: outcome-first work,
script-first execution, verification before completion, capped agent
structure, any-niche Shorts and longform video creation with reliable
internet research, plus twelve deterministic tools. No external code.
Works with Muse, Claude, ChatGPT, Gemini, DeepSeek and every other AI
that supports Agent Skills or a system prompt.

![The Premium Operations loop](assets/workflow-loop.gif)

## How it works

Every task runs the same six-step loop:

1. **Outcome first.** Deliverable, scope, locks, stop condition and
   proof of done, stated before work begins.
2. **Evidence before action.** Read current state from files, tools or
   live checks. Never rebuild what a state file already proves.
3. **Cheapest correct route.** Deterministic script, then CLI, then
   browser, then model reasoning.
4. **Smallest sufficient change.** Reuse existing code, assets and
   workflows before writing anything new.
5. **Verify before claiming.** Run the check, view the output, measure
   the number. Weaknesses first.
6. **Close the loop.** Save state so the next run never pays to
   rediscover this result.

Credit discipline is built in: progressive disclosure keeps the
always-on cost near 100 tokens, reference detail loads only on demand,
tool outputs stay bounded, retries are budgeted, and monitoring wakes
the model only on a verified state change.

## Deterministic gates

Scripts measure. Models never guess what a script can check.

![Deterministic gates in action](assets/terminal-gates.gif)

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

All scripts are Python 3 standard library only, offline, relative
paths, no environment variables, no credentials. `media_qc.py`
additionally calls `ffmpeg` and `ffprobe` when present.

## Agent structure, capped

Parallelism is spent only where it beats its context cost:

- **Small task:** main agent alone. Zero delegation overhead.
- **Standard build:** main agent plus at most one worker.
- **Batch programme:** main agent, one coordinator, at most seven
  workers. Workers never spawn workers.
- **Browser work** runs as browser tasks, never general workers.
- **Monitoring** stays script-only until a verified change wakes
  exactly one agent.

A worker claim never counts as completion until the main agent
verifies it.

## Video creation, any niche

Shorts and longforms from plain instructions, in any niche:
primary-source internet research with a claim ledger, source scoring,
hook-first scripting, scene plan validation, measured captions, frame
audit, media QC, duplicate and slot gates before upload. Full method
in [references/video-production.md](references/video-production.md).

## Results

![Measured results](assets/measured-results.gif)

Measured at build time, 28 December 2026:

- **12 deterministic tools**, full test suite passing.
- **About 2,262 body tokens** when activated, inside the 5,000-token
  progressive-disclosure budget.
- **About 100 tokens** always-on cost at startup.
- **Zero external code installed.** Public packs were audited for
  ideas only. One scan of 258 public skills measured roughly 14,600
  tokens per turn if all were installed. This skill replaces that
  pile with one lean body.
- **Safety gate included.** Any third-party skill runs through
  `skill_audit.py` before it enters the system.

## Install on any AI

Full matrix in [INSTALL.md](INSTALL.md). Short version:

- **Muse, Claude Code, Codex, Gemini CLI, Cursor, Copilot** and other
  Agent Skills clients: copy this folder into the client's skills
  directory, for example `~/.agents/skills/premium-operations` or
  `.claude/skills/premium-operations`.
- **ChatGPT:** paste [SYSTEM-PROMPT.md](SYSTEM-PROMPT.md) into a
  Custom GPT or Project.
- **Gemini:** paste `SYSTEM-PROMPT.md` into a Gem.
- **DeepSeek and any other AI or API:** send `SYSTEM-PROMPT.md` as the
  system prompt. The method works without scripts. Gates become
  manual checklists.

Adapters included: [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md),
[GEMINI.md](GEMINI.md).

## Repository layout

```text
premium-agent-operations/
  SKILL.md              spec frontmatter plus the operating system
  SYSTEM-PROMPT.md      plain version for chat-only providers
  INSTALL.md            per-provider install matrix
  AGENTS.md CLAUDE.md GEMINI.md   adapters
  scripts/              twelve deterministic tools
  references/           video production method, loaded on demand
  tests/                full test suite, run_tests.py
  assets/               README animations
```

## Run the tests

```bash
python3 tests/run_tests.py
# ALL TESTS PASS
```

MIT licensed. Everyone may use, fork and adapt it with their own agents. Only the repository owner can modify this repository.

Built in-house by Faw for Hriduan Omor Siam, 28 December 2026.
