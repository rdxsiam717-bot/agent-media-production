# Install Premium Operations on any AI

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
