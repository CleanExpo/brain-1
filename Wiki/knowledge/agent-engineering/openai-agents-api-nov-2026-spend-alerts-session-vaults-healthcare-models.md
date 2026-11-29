---
title: "OpenAI Agents/Responses SDK, Nov 23–26 2026: Agent Session Spending Limits, Spend Alerts, Session Vaults, Healthcare Model IDs"
slug: openai-agents-api-nov-2026-spend-alerts-session-vaults-healthcare-models
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-11-26
retrieved: 2026-11-29
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [openai, agents-api, responses-api, spend-alerts, session-vaults, healthcare-models, webhooks, realtime, agent-session]
status: verified
---

# OpenAI Agents/Responses SDK, Nov 23–26 2026: Agent Session Spending Limits, Spend Alerts, Session Vaults, Healthcare Model IDs

> **Source:** OpenAI · official `openai-python` SDK changelog (direct-fetched) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) · retrieved 2026-11-29. `platform.openai.com`, `openai.com`, `developers.openai.com`, and `help.openai.com` were unreachable from this environment this cycle (DNS failure), the same recurring pattern logged every prior week since this Academy's weekly sweep began — so detail below is A2-equivalent for identifiers/dates (direct SDK changelog) only; no OpenAI blog/release-notes wording is quoted.
> **Evidence grade:** A2 — for the dated SDK facts below. No B2 secondary-sourced claims are included in this page.

## Why this matters
Three SDK releases over four days (v3.58.0–v3.60.0) continue OpenAI's weekly build-out of cost-governance and durable-session primitives for Agents/Responses, plus a first model-identifier signal for a healthcare-specific Responses configuration — none of these are a new flagship model, but together they are the kind of fleet-eng-relevant infrastructure drift this Academy exists to catch between launches.

## Key claims
- **v3.58.0 (Nov 23, 2026).** Added the ability to set and read spending limits on an agent session; clarified when to omit the completion `choice` count — OpenAI, `openai-python` CHANGELOG, Features.
- **v3.59.0 (Nov 24, 2026).** Added healthcare model identifiers for the Responses API (no further detail published in the changelog itself — treat the healthcare-specific model configuration as confirmed to exist, with its exact identifier(s) and scope UNVERIFIED pending a reachable `platform.openai.com`). Bug fixes: checks the agent upload directory after path resolution (path-traversal-adjacent hardening); redacts credential headers on API error requests; rejects empty webhook signing keys; rejects non-finite numbers (`NaN`/`Infinity`) in agent tool arguments; switches beta Realtime sessions to bearer-token authentication. Docs: explains how to skip duplicate webhook events — OpenAI, `openai-python` CHANGELOG.
- **v3.60.0 (Nov 26, 2026).** Added spend-alert fields and response-compaction fields; added support for updating session vaults. Chores: clarified message-retry and Batch-endpoint semantics; clarified Realtime audio noise-reduction behaviour; corrected metadata documentation; documented inline-skill upload limits — OpenAI, `openai-python` CHANGELOG.

## Durable principles (the teaching)
1. "Spending limits" (v3.58.0, settable/readable per agent session) and "spend alerts" (v3.60.0, three days later) are two different primitives shipped in close succession — a limit is enforced, an alert is advisory; a fleet-eng cost-control design should check which one a given SDK surface actually exposes rather than assuming either implies the other.
2. Three distinct security-hardening fixes landed in one release (v3.59.0: upload-path check, credential-header redaction on errors, rejecting empty webhook signing keys, rejecting non-finite tool-argument numbers) — this is the kind of defensive patch worth diffing against any existing error-logging or webhook-verification code that might have been built around the pre-fix behaviour (e.g. code that logged full error responses before header redaction existed).
3. "Session vaults" (v3.60.0) joins "session spending limits" (v3.58.0) as a second durable, mutable piece of state now attached to an agent session beyond the conversation itself — the Agents/Responses session object is accumulating stateful sub-resources (budgets, vaults, and, per prior weeks, scheduled-pause reasons and session errors as stream events) that a long-running-agent architecture should model explicitly rather than treat the session as a single opaque conversation handle.
4. A changelog line with no further detail ("added healthcare model identifiers for Responses") is exactly the shape of entry this Academy flags `UNVERIFIED` rather than invents detail for — re-check next cycle once `platform.openai.com` is reachable or independent reporting corroborates the specific model identifier(s).

## Key quotes (fair use — short)
> "Added the ability to set and read agent session spending limits." — `openai-python` CHANGELOG, v3.58.0, 2026-11-23

> "Added healthcare model IDs for Responses." — `openai-python` CHANGELOG, v3.59.0, 2026-11-24

> "Added spend alerts and response compaction fields. Added support for updating session vaults." — `openai-python` CHANGELOG, v3.60.0, 2026-11-26

## Applicability
- **fleet-eng** — any OpenAI-backed agent deployment with runaway-cost risk is a direct candidate for the new session spending limits (hard enforcement) plus spend alerts (early warning); review the three v3.59.0 security fixes against existing webhook-verification and error-logging code for a workload still on an older SDK pin.
- **synthex** — the healthcare model-identifier entry is worth a watch-item if any content pipeline ever needs a regulated/vertical-specific model configuration, but nothing is actionable yet pending the identifier itself.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- Related: [[knowledge/agent-engineering/openai-agents-api-nov-2026-live-mcp-budget-controls-background-windows]]
- Related: [[knowledge/agent-engineering/openai-agents-api-nov-2026-residency-caching-identity-delegation]]
- Related: [[knowledge/ai-llm/openai-gpt-6-2-astra-sol-launch]]
