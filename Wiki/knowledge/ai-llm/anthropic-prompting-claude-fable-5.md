---
title: "Prompting Claude Fable 5 — migration guidance"
slug: anthropic-prompting-claude-fable-5
domain: ai-llm
subtopic: models
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5"
published: 2026-06-09
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [fable-5, claude, prompting, effort, refusals, migration, anthropic]
status: verified
---

# Prompting Claude Fable 5 — migration guidance

> **Source:** Anthropic · platform documentation + launch + redeployment notice · [prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5) · [launch](https://www.anthropic.com/news/claude-fable-5-mythos-5) · [redeploy](https://www.anthropic.com/news/redeploying-fable-5) · retrieved 2026-08-15
> **Evidence grade:** A1 — first-party model documentation.

## Key claims
- **Claude Fable 5 (`claude-fable-5`) announced 9 June 2026**, alongside Claude Mythos 5. Anthropic: capabilities "exceed those of any model we've ever made generally available." Sits **above Opus 5** as flagship. 1M-token context, 128k max output. Pricing $10/$50 per MTok (vs Opus 5 at $5/$25, Sonnet 5 at $2/$10).
- **Operational history worth knowing:** US export controls applied 12 June 2026 after a reported safeguard bypass; access suspended for all users; controls lifted 30 June; access restored globally **1 July 2026** with an improved classifier.
- **Design is its standout strength:** it "won head-to-head against every model we tested. It was significantly stronger on the hardest tasks in the set — **UI design and game coding**." Also state-of-the-art on vision tasks (rebuilding web apps from screenshots). — https://www.anthropic.com/claude/fable

## Behaviour changes you must design around
1. **Longer turns by default** — minutes at high effort, hours autonomously. *Raise client timeouts and add progress UI before migrating.*
2. **Strong instruction following** — brief instructions suffice; enumerate-every-behaviour prompts written for earlier models are now **counterproductive**.
3. **Takes unrequested actions** — may draft, back up, or add features. Constrain explicitly.
4. **Occasional early stopping** — may end a turn on "I'll now run X" without the call; "continue" resolves it.
5. Adaptive thinking is **always on**; `thinking: {"type": "disabled"}` is not supported. Control depth with `effort` — default **`high`**, `xhigh` only for capability-sensitive work. "Lower effort settings on Fable 5 often exceed `xhigh` performance on prior models."

## The gotcha most likely to bite an existing prompt library
Prompts instructing the model to **echo, transcribe, or explain its internal reasoning** trigger the `reasoning_extraction` refusal category and cause elevated fallbacks to Opus 4.8. **Grep every system prompt and skill for "reflect", "show your thinking", "explain your reasoning"** and remove them — read structured `thinking` blocks instead.

Refusals return **HTTP 200 with `stop_reason: "refusal"`, not an error** (documented on the separate refusals page, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback, which the prompting guide deep-links) — naive clients treat this as a successful empty response. Configure a `fallbacks` parameter or SDK middleware to Opus 4.8. Refused requests are not billed.

## Anthropic's own anti-scope-creep clause (ships verbatim in the guide)
> "Don't add features, refactor, or introduce abstractions beyond what the task requires… Don't add error handling, fallbacks, or validation for scenarios that cannot happen."

And for autonomous runs: *"Before reporting progress, audit each claim against a tool result from this session."*

## Related
[[openai-gpt-5-6-sol]] · [[agent-skills-open-standard]]
