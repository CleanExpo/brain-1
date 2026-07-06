---
title: "Fable Unknowns Field Guide"
source: "A Field Guide to Fable: Finding Your Unknowns — Thariq (@trq212), 2026-07-04"
original_url: "https://x.com/trq212/article/2073100352921215386"
integrated: 2026-07-06
applied_to: "/nexus skill (orchestration-playbook.md G2 + G7)"
tags:
  - fable
  - prompting
  - agentic-engineering
  - nexus
---

# Fable Unknowns Field Guide

The map is not the territory. The map is your prompts, skills, and context — what you give
Claude. The territory is the codebase, the real world, its actual constraints. The gap
between them is **unknowns**. Fable is the first model where output quality is bottlenecked
by the operator's ability to clarify its unknowns — not the model's ability to execute.

## The four quadrants

| Quadrant | What it is | How to recognise it |
|---|---|---|
| **Known Knowns** | What's in your prompt | You stated it; it's constrained |
| **Known Unknowns** | Gaps you're aware of | "I haven't figured out X yet" |
| **Unknown Knowns** | Obvious criteria you'd recognise but wouldn't write down | "I'll know it when I see it" |
| **Unknown Unknowns** | What you haven't considered at all | New domain, unfamiliar codebase, no idea what "good" looks like |

The best agentic operators have few unknowns — they know the codebase and the model
behaviour in detail. But you can improve by working iteratively: discover unknowns before,
during, and after implementation.

## Pre-implementation techniques

### Blind Spot Pass (Unknown Unknowns)
Ask Claude to help you find your Unknown Unknowns before committing to an approach. Give
context on who you are and what you know.

> "I know nothing about the auth modules in this codebase. Can you do a blindspot pass to
> help me figure out my relevant Unknown Unknowns and help me prompt you better."

### Brainstorm & Prototype (Unknown Knowns — design/UX)
When criteria only emerge on seeing options, ask for multiple divergent approaches before
touching real code. Identifying Unknown Knowns during prototyping is cheap; finding them
mid-implementation is expensive.

> "Make me an HTML page with 4 wildly different design directions so I can react to them."
> "Before wiring anything up, make a single HTML file mocking the new editor toolbar with
> fake data. I want to react to the layout before you touch the real app."

### Interview (Known Unknowns)
Ask Claude to interview you one question at a time. Prioritise questions whose answers would
change the architecture, data model, or user flow — not surface questions.

> "Interview me one question at a time about anything ambiguous; prioritise questions where
> my answer would change the architecture."

### References (Unknown Knowns — can't describe but will recognise)
When you can't articulate the output, point Claude at a codebase, design, or component that
does what you want — even in a different language. Claude reads the underlying code, not just
screenshots, giving richer implementation signal.

> "This Rust crate in vendor/rate-limiter implements the exact backoff behaviour I want.
> Read it and reimplement the same semantics in our TypeScript API client."

### Implementation Plan review (before locking)
Before executing, ask for an implementation plan focused on the parts most likely to change —
data models, type interfaces, UX flows. Bury mechanical refactoring at the bottom.

> "Write an implementation plan in HTML, but lead with the decisions I'm most likely to tweak:
> data model changes, new type interfaces, and anything user-facing."

## During implementation

### Implementation Notes (deviation log)
No matter how much planning you do, Unknown Unknowns appear mid-execution. Ask Claude to
maintain a temporary `implementation-notes.md` file. When it hits an edge case that forces
deviation from the plan, it picks the conservative option, logs it under "Deviations", and
continues.

> "Keep an implementation-notes.md file. If you hit an edge case that forces you to deviate
> from the plan, pick the conservative option, log it under 'Deviations', and keep going."

## Post-implementation

### Pitches & Explainers
Package the prototype, spec, and implementation notes into a single artefact for approvals.
Reviewers start with the same unknowns you did — a pitch accelerates their understanding.

> "Package the prototype, the spec, and the implementation notes into a single doc I can
> drop in Slack to get buy-in. Lead with the demo GIF."

### Quizzes (understanding gate)
After a long session, ask Claude to quiz you on the changes. Only merge after passing perfectly.

> "Give me an HTML report on the changes with context, intuition, what was done — and a quiz
> at the bottom that I must pass."

## The principle

Every explainer, brainstorm, interview, prototype, and reference is a cheap way to find out
what you didn't know before it gets expensive to fix. Start every project by asking Claude to
help you find your unknowns.

## Integration with /nexus

This framework is embedded in the `/nexus` orchestration gate G2 (Frame & mine) and G7
(implementation notes for long-horizon tasks). See:
`~/.claude/skills/nexus/references/orchestration-playbook.md` → G2 Unknowns scan section.
