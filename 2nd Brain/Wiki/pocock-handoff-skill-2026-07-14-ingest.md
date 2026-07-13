---
type: wiki
updated: 2026-07-14
creator: Matt Pocock
source_url: https://www.youtube.com/watch?v=dtAJ2dOd3ko
---

# Pocock's /handoff Skill — Fork Context Into a Fresh Session Instead of Compacting

## Why this matters
Pocock's /handoff compresses just the relevant slice of a session's context into a disposable markdown file that a fresh agent (any harness) can continue from — solving the "I noticed an out-of-scope task mid-session" problem that compaction can't. The estate's own `session-handoff` skill covers the stop/resume case; Pocock's version adds the mid-session *fork* and the boomerang-back-to-parent pattern, both worth adopting.

## What /handoff is
- A deliberately tiny skill (lives in his ~100k-star skills repo under productivity/handoff): "write a handoff document summarizing the current conversation so a fresh agent can continue the work."
- Output goes to the OS temp directory, NOT the workspace — handoff files are disposable, never left to rot in repo docs.
- Born from repeatedly hand-typing "write me a handoff.md so I can pass this to another agent"; frequency justified the skill.

## Smart zone vs dumb zone (why not just keep going)
- Claude Code advertises a 1M-token window, but attention diffuses as tokens accumulate; Pocock feels the "dumb zone" from ~120k tokens — that's the real budget for smart work.
- /compact recovers a long session by summarizing back into the smart zone (files referenced, user statements, conversation tone), but repeated compaction leaves a "sediment" of prior-session summaries.
- Compact = one long-running session (good for debugging: compact away tried options, keep barreling on the same problem). It cannot fork, and compacting to switch tasks clobbers current-session progress.

## When to fire /handoff instead
- Mid-session you spot an out-of-scope task (refactor, bug, future feature): extending the session dilutes context; compacting loses progress. Handoff extracts just that slice into a new session and keeps the current session pure.
- During grilling (his grill-me / grill-with-docs — estate has an adapted `grill-me` skill): saying "hand that off" both sharpens the current grill (question collapses as explicitly out-of-scope) and spawns the side-track.
- Grill → prototype → boomerang: hand off to prototype the unknowns you can't answer verbally (UI, tricky logic — his example ran 169k tokens, far more than the grill could absorb), then have the prototype session write a handoff *back* to the planner capturing non-obvious learnings. A "DIY sub-agent": dedicated context window per task, learnings compressed back to the parent.

## Mechanics baked into the skill
- **Suggested-skills section** in the doc: names skills the next session should invoke (grill-with-docs, diagnose, prototype), so pasting the handoff auto-flavors the new session.
- **Pointers, not duplication**: never restate content already in other markdown files or GitHub issues — docs were ballooning otherwise.
- **Redact secrets/PII** — these files land in random temp locations.
- **Arguments are the purpose**: user-passed args describe what the next session will focus on; Pocock always dictates the handoff's purpose because a good handoff can't be written without knowing the consumer. Same discipline as writing a good sub-agent prompt.
- Plain markdown = harness-agnostic: a Claude Code session can hand off to Codex or Copilot CLI — the cheapest cross-agent / adversarial-review transport.

## vs the estate's session-handoff
- **Confirms**: durable handoff doc with purpose, changed state, and exact pickup point; write for a defined consumer.
- **Differs**: estate skill is a *terminal* gate (green-gate the tree, classify SHIPPED/READY/WIP before stopping); Pocock's is a *mid-session fork* — no gating, fires while work continues, output is deliberately disposable (temp dir, not a kept report). The suggested-skills section and the prototype-boomerang return-handoff are patterns the estate skill lacks.

Related: [[research-mattpocock-code-patterns-2026-05-15]] · [[claude-skills-patterns-2026-06]] · [[building-great-agent-skills]] · [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]]
