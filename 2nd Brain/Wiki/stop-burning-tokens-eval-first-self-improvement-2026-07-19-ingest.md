---
type: wiki
updated: 2026-07-19
source: Sources/Completed/Stop Burning Tokens Why self-improvement needs domain expertise first - Annabell Schäfer, Langfuse
---

# Stop Burning Tokens — Self-Improvement Needs Domain Expertise First (Langfuse)

## Provenance

AI Engineer conference talk by Annabell Schäfer, Growth Engineer at Langfuse (open-source AI
observability + evaluation platform), published 2026-07-08. **Abstract-only capture** — the
clipping holds the talk abstract and speaker bio, not a transcript; claims below are the
talk's stated theses, not verified against the full session.

## Core claims

- Langfuse ran **auto-improvement loops** on a paper-classification task against a
  **ground-truth dataset** — deliberately chosen because it is "one of the few clear-cut
  target functions out there": real, narrow, precisely measurable.
- Auto-improvement only pays when **task specificity** and **target-function quality** clear a
  threshold. A loop optimising against a fuzzy or proxy metric burns tokens without compounding
  gains — hence the title.
- The most efficient path to a continuously improving agentic system is **not** full automation:
  it is domain experts and automation each knowing **when to hand off to the other**. Expertise
  defines the target function; automation grinds against it.

## Estate relevance

- Direct support for the [[self-improving-system]] design choice that `improve-system` runs with
  **auto-apply OFF** and graded review checkboxes — the human-expert handoff is the mechanism,
  not a training wheel.
- Same conclusion as [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]] from a
  different angle: the loop is not the system; deterministic, measurable gates (code > agents)
  are what make iteration converge.
- Test before trusting: any estate auto-improvement loop (training pipeline, wiki-growth,
  skill self-improvement) should first prove it has a Langfuse-grade target function — narrow
  task, ground truth, precise measure. If the metric is vibes, the loop is a token furnace.

## Grade

Reputable practitioner source (Langfuse is the largest OSS AI-observability platform); claims
are experience-backed but presented in abstract form without published numbers. Treat as strong
directional evidence, not benchmark data.
