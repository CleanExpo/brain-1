---
title: "OpenAI Agents/Responses SDK, Dec 6–12 2026: Cyber Access Programs, Subagent Token Usage, Persistent Reasoning/Clock Tools, Healthcare Models, Watermarking Settings, Session Expiration"
slug: openai-agents-api-dec-2026-responses-healthcare-watermarking-cyber-access
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-12-12
retrieved: 2026-12-13
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [openai, responses-api, agents, tool-use, watermarking, healthcare-models, cyber-access, session-expiration, sdk-changelog]
status: verified
---

# OpenAI Agents/Responses SDK, Dec 6–12 2026: Cyber Access Programs, Subagent Token Usage, Persistent Reasoning/Clock Tools, Healthcare Models, Watermarking Settings, Session Expiration

> **Source:** OpenAI · `openai-python` CHANGELOG (direct-fetched) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) · retrieved 2026-12-13
> **Evidence grade:** A2 — official SDK changelog, direct-fetched. `openai.com`, `platform.openai.com`, `developers.openai.com` and `help.openai.com` were unreachable from this environment this cycle (DNS failure, the same recurring egress pattern noted in prior weeks' entries), so this page covers only what the changelog itself states; it does not independently corroborate wording, defaults or rollout scope.

## Why this matters
Four `openai-python` releases (v3.65.0–v3.68.0, Dec 5–12) landed in the same window as the [GPT-6.3 Astra launch](<knowledge/ai-llm/openai-gpt-6-3-astra-launch>) (Dec 11) and supply the supporting agent/tool-use surface for it: a named access-control primitive for cybersecurity-risk tool use, per-subagent cost accounting, long-running reasoning/clock tools, a third wave of gated healthcare model identifiers, and organization-level watermarking controls — none individually a new model, but together they are the API-contract surface a fleet integrating GPT-6.3 Astra or OpenAI's Agents/Responses stack needs to check.

## Key claims
- **Cyber access programs on agent sessions (v3.66.0, Dec 7).** The changelog lists "Added support for cyber access programs on agent sessions" with no further detail on scope, enrolment or defaults — OpenAI, SDK changelog (A2-equivalent for existence/date; mechanism UNVERIFIED). This is the most plausible same-week implementation of the access gating independent reporting attributes to GPT-6.3 Astra's "Critical" cybersecurity Preparedness Framework rating.
- **Subagent token usage (v3.66.0, Dec 7).** A new field/mechanism to report token usage broken out per subagent — OpenAI, SDK changelog (A2-equivalent for existence; exact schema UNVERIFIED, not detailed in the changelog entry itself).
- **Moderation options added to image edits (v3.66.0, Dec 7).**
- **Opt-in SDK errors on WebSocket connect (v3.66.0, Dec 7).**
- **Persistent reasoning and clock tools added to Responses (v3.67.0, Dec 11).** Ships same release as the GPT-6.3 Astra model identifier; plausibly the tool surface behind Astra's reported multi-hour persistent-mode sessions — OpenAI, SDK changelog (A2-equivalent for existence; integration detail UNVERIFIED).
- **Hosted and client-side video reads added to Responses (v3.67.0, Dec 11).**
- **Three Healthcare models added for Responses (v3.67.0, Dec 11).** Follows the Nov 24 addition of (unnamed, UNVERIFIED) "healthcare model identifiers" logged in the prior cycle's Nov 2026 page; this release names three specific models but the changelog gives no identifiers or further detail — flagged UNVERIFIED pending a reachable OpenAI docs page.
- **Organization- and project-level text watermarking settings added (v3.67.0, Dec 11).** No mechanism detail given in the changelog; parallels Anthropic's text-watermarking rollout tracked in this Academy's `anthropic-claude-platform-aug-2026-watermarking-pricing` page, but OpenAI's own scope/opt-in behaviour is UNVERIFIED from this source alone.
- **Image model IDs exposed in responses (v3.67.0, Dec 11).**
- **Agent session expiration support added (v3.68.0, Dec 12).** No default duration or configurability detail given — OpenAI, SDK changelog (A2-equivalent for existence; parameters UNVERIFIED).

## Durable principles (the teaching)
1. A frontier model's safety-classification disclosure (here, GPT-6.3 Astra's Critical-cyber rating) is often operationalised the same week as a named, separately-versioned API primitive ("cyber access programs") rather than a hidden model-level restriction — when a release note mentions a new gating/access-program name without detail, check the same week's model-launch reporting for the risk category it is likely implementing.
2. "Subagent token usage" as its own changelog line item signals OpenAI's Agents/Responses stack now expects multi-agent (orchestrator + subagent) topologies as a first-class accounting unit, not just a usage pattern layered on top of single-session usage — a cost dashboard reading only session-level usage will undercount or miscategorise subagent spend once this ships.
3. Healthcare-vertical model identifiers continue to arrive in waves (Nov 24 unnamed → Dec 11 "three" named) without an accompanying public docs page reachable from this environment; treat each wave as access-gated/beta until a primary OpenAI source can be fetched directly, and do not assume parity with the general-purpose Responses model set.

## Key quotes (fair use — short)
> "Added support for cyber access programs on agent sessions." — `openai-python` CHANGELOG, v3.66.0, 2026-12-07
> "Added subagent token usage." — `openai-python` CHANGELOG, v3.66.0, 2026-12-07
> "Added persistent reasoning and clock tools to Responses." — `openai-python` CHANGELOG, v3.67.0, 2026-12-11

## Applicability
- **fleet-eng** — if any pipeline reports cost/usage per orchestrator session only, re-check whether subagent-level token usage (v3.66.0) needs to be pulled into cost dashboards separately once rolled out; if a workload touches cybersecurity-adjacent tool use on an OpenAI agent session, check enrolment requirements for "cyber access programs" before assuming current access continues unchanged.
- **synthex** — healthcare model identifiers and watermarking settings are not relevant to general content workloads unless a healthcare-adjacent or compliance-sensitive product surface is added; re-verify exact model IDs against OpenAI's own docs once reachable before integrating.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- Related: [[knowledge/ai-llm/openai-gpt-6-3-astra-launch]]
- Related: [[knowledge/agent-engineering/openai-agents-api-dec-2026-agent-memory-external-storage-spend-limits]]
- Related: [[knowledge/ai-llm/anthropic-claude-platform-aug-2026-watermarking-pricing]]
