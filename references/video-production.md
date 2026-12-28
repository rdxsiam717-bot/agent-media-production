# Video Production Module

Create Shorts and longforms in any niche from user instructions, researched
on the internet from reliable sources, gated before expensive rendering.
Load this file only for video tasks. Domain locks for existing channels
still win over generic defaults here.

## Intake, from the user instruction

Capture before research: niche, topic, format (short or longform or both),
target duration, audience, language, voice, visual style, channel or
platform, deadline, and any must-include or must-avoid points. Fill gaps
from channel locks and memory. Ask only when a missing choice changes the
build materially. A resume or start instruction is never script approval
where approval is required.

Defaults when unspecified: Short 30-55 seconds, 1080x1920, hook inside
2 seconds, one idea, loopable close. Longform 8-12 minutes, 1920x1080,
hook inside 30 seconds, chapters, retention beats every 60-90 seconds.

## Internet research, reliable sources only

1. Check the research cache first. Reuse fresh verified notes.
2. Search the web for primary sources: official documentation, original
   studies, government and university pages, company filings, direct
   statements, reputable wire and newspaper reporting. Prefer the source
   closest to the fact.
3. Open sources, never trust snippets alone for a load-bearing claim.
   Record publisher, URL and date in the claim ledger as you go.
4. Corroborate every key claim across at least two distinct publisher
   domains. Run claim_ledger.py before scripting. Single-source claims
   get labelled reported or unconfirmed, or get cut.
5. Score the source set with research_sources.py. Weak tiers (forums,
   content farms, anonymous posts, AI summaries) can lead discovery,
   never carry a claim.
6. Separate confirmed, reported, unconfirmed and speculation in notes
   and narration. Dates and numbers come from sources, never memory.
7. Index the finished notes in the research cache with a validity window
   matched to how fast the niche moves: news days, history years.

Niche adaptation: history needs period accuracy per scene; tech needs
version and date precision; gaming needs confirmed versus leak separation;
finance needs dated figures plus no advice framing; health needs
institutional sources plus careful non-diagnostic language; motivation
needs truthful, gentle claims with no invented quotes or statistics.

## Script

- Hook first, true to what follows. Shorts: cold open, concrete promise
  or tension in the first line. Longform: open loop plus roadmap.
- Write for the ear: short sentences, one idea per sentence, numbers
  spoken naturally, names pronounced as written for the voice.
- Retention beats: pattern interrupt, open loop, payoff, re-hook. Mark
  beats in the script so scene planning can match visuals to them.
- Word budget from duration: about 150 words per minute narration.
  Short 75-140 words. Ten-minute longform about 1,500 words.
- Run hook_check and title_check from youtube_safe_helpers, plus
  caption_lint on every caption and description.
- Approval gate where the channel requires it: full script shown,
  explicit approval received, then build. Never stretch approval.

## Scene plan

One row per scene in scenes.csv: scene, narration, visual, seconds,
source. Validate with scene_plan_check.py before generating anything:
duration matches word count, no scene overruns, every factual scene
carries a source, visuals match narration beats, no repeated visual
without reason. Generate or source visuals scene by scene, audit each
frame against the narration and niche accuracy rules, replace failures
once with a diagnosed fix. Real licensed media where rights are verified;
labelled illustrative art otherwise; never present generated or leaked
material as real footage.

## Voice, captions, assembly

- Locked channel voice where one exists. Generic builds use the voice
  the user named, measured for pace before scene timing locks.
- Captions timed to measured narration, never estimates presented as
  exact. Shorts: large, few words per chunk, safe margins. Longform:
  readable chunks, correct names and dates.
- Sound follows channel locks. Generic default: narration clear above
  everything, ambience matched to scene, no music under factual claims
  where it could mislead tone.
- Assemble with the cheapest correct route: existing pipeline first,
  FFmpeg assembly, code-drawn motion for maps, dates and diagrams.

## Verification before delivery

1. media_qc.py with expected resolution and duration bounds.
2. Frame audit: hook frame, mid frames, closing frame viewed directly.
3. Caption spot-check against narration at start, middle and end.
4. Title, thumbnail text, description and chapters linted.
5. Duplicate guard checked before upload or scheduling.
6. Slot validator checked before scheduling.
7. Weaknesses reported first with measured numbers. Approval requested
   where the channel requires it. Nothing uploads on assumption.

## Package scaffold

video_package.py creates the project folder with brief, script template,
scene plan, claim ledger, source list and metadata checklist, sized to
the requested format and niche, so every build starts structured and
every later run resumes from files instead of memory.
