---
title: "Loop engineering: Getting started with loops"
slug: anthropic-loop-engineering-getting-started
domain: agent-engineering
subtopic: loops
source_type: documentation
institution: "Anthropic"
authors: ["Delba de Oliveira","Michael Segner"]
url: "https://claude.com/blog/getting-started-with-loops"
published: 2026-06-30
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [loops, loop-engineering, claude-code, goal, scheduled-tasks, anthropic]
status: verified
---

# Loop engineering: Getting started with loops

> **Source:** Anthropic · blog · [link](https://claude.com/blog/getting-started-with-loops) · retrieved 2026-08-15
> **Evidence grade:** A1 — Anthropic's own publication, by named Claude Code team authors, defining a term Anthropic subsequently uses in its SDK documentation.

## Why this matters
"Loop engineering" is the **only** one of the three "-engineering" disciplines circulating in mid-2026 agent discourse that Anthropic actually owns. It gives a four-way taxonomy that maps 1:1 onto Claude Code primitives, which makes it directly actionable when deciding how an autonomous CARSI pass should be driven.

## Key claims
- Definition, verbatim: loops are **"agents repeating cycles of work until a stop condition is met."**
- Four loop types, classified by trigger and stop condition:
  | Type | Trigger | Stops when | Best for |
  |---|---|---|---|
  | Turn-based | User prompt | Claude judges completion or needs context | Shorter, non-recurring tasks |
  | Goal-based (`/goal`) | Manual, real-time | Goal achieved or max turns reached | Tasks with verifiable exit criteria |
  | Time-based (`/loop`) | Specified intervals | Work completes or user cancels | Recurring work |
  | Proactive | Events/schedules, no human | Each task exits on goal completion | Bug triage, migrations |
- Anthropic's Agent SDK docs link this post by name, confirming it is sanctioned rather than incidental marketing — https://code.claude.com/docs/en/agent-sdk/agent-loop
- Corroborated by an official webinar, "Startup Builds: Getting Started with Loops", 24 July 2026, presented by Mark Nowicki (Anthropic Applied AI) — https://www.anthropic.com/webinars/startup-builds-getting-started-with-loops

## Mechanics worth knowing (from the docs, not the blog)
- `/goal` is implemented as a **session-scoped prompt-based Stop hook**. After each turn the condition plus conversation go to a small fast model returning *Not yet met / Met / Impossible*. **The evaluator cannot call tools** — it can only judge what Claude has already surfaced in the transcript. Condition limit 4,000 characters; one goal per session. — https://code.claude.com/docs/en/goal
- `/loop` (alias `/proactive`) is a bundled skill. Documented limits: 7-day auto-expiry on recurring tasks, 50 scheduled tasks per session, 1-minute minimum interval, no catch-up for missed fires, `loop.md` truncated beyond 25,000 bytes. — https://code.claude.com/docs/en/scheduled-tasks

## Caveats
- **Term origin is community, not Anthropic.** Coined by Addy Osmani on 7 June 2026, inspired by Boris Cherny's remark that he now "writes loops that prompt Claude"; Anthropic formalised it on 30 June. — https://www.codecentric.de/en/knowledge-hub/blog/loop-harness-context-engineering-explained (C3, third-party)
- The blog lists `/schedule` as a time-based primitive, but `/schedule` does **not** appear in the Claude Code slash-command reference. Cloud scheduling is documented as Routines (1-hour minimum). Treat `/schedule` as blog shorthand.

## Related
[[anthropic-dynamic-workflows-claude-code]] · [[graph-engineering-community-coinage]] · [[ailabs-channel-2026-08-scan]]
