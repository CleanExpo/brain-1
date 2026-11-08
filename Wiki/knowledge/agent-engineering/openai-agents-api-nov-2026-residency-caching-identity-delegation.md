---
title: "OpenAI Agents/Responses API, Nov 1–5 2026: Data Residency, 12-Hour Response Caching, Workload-Identity Federation, Live Response Delegation"
slug: openai-agents-api-nov-2026-residency-caching-identity-delegation
domain: agent-engineering
subtopic: agent-tooling
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-11-05
retrieved: 2026-11-08
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [openai, agents-api, responses-api, data-residency, prompt-caching, workload-identity, delegation, websocket, service-tier]
status: verified
---

# OpenAI Agents/Responses API, Nov 1–5 2026: Data Residency, 12-Hour Response Caching, Workload-Identity Federation, Live Response Delegation

> **Source:** OpenAI · official SDK changelog, direct-fetched · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) (versions 3.42.1–3.47.0) · retrieved 2026-11-08
> **Evidence grade:** A2 — direct-fetched official SDK changelog. `platform.openai.com`, `developers.openai.com`, `openai.com`, and `help.openai.com` were unreachable from this environment (DNS failure, same pattern as prior weeks); no secondary/announcement-level detail (rollout scope, pricing, docs prose) could be cross-checked, so treat the feature *names* below as confirmed and any usage detail as inferred from the API-field names alone.

## Why this matters
Six SDK releases in five days add data-residency controls, longer-lived response caching, workload-identity federation, and delegation/WebSocket improvements for Live Responses — a cluster of enterprise-infrastructure and long-running-agent-session primitives, continuing the same build-out pattern logged for Oct 25–31 2026 (delegation controls, context compaction, session review, time awareness).

## Key claims
- **v3.42.1 (2026-11-01):** bug fixes only — preserved Responses WebSocket connection behaviour; validated beta WebSocket authentication profiles for Realtime; added SDK-owned policy helpers for Responses WebSockets. Non-material (bug fix/refactor), noted for completeness.
- **v3.43.0 (2026-11-03):** expanded delegation tools for Live Responses; added richer progress accumulation for WebSocket Responses; added lane overflow isolation for WebSocket Responses — `openai-python` changelog, Features.
- **v3.44.0 (2026-11-03):** added workload identity providers and federation rules — `openai-python` changelog, Features.
- **v3.45.0 (2026-11-03):** added 12-hour Responses caching with cache-write usage reporting; added project service-tier settings — `openai-python` changelog, Features.
- **v3.46.0 (2026-11-05):** added residency options for Australia, India, and Japan; added image complexity controls and GIF/SVG output options; expanded agent turn error reporting and image/audio options. (This release also added the `gpt-6-rosalind` model identifier — see the companion ai-llm page for model-level detail.) — `openai-python` changelog, Features.
- **v3.47.0 (2026-11-05):** added a model option for the Responses API (changelog entry gives no further detail on which option or model) — `openai-python` changelog, Features.

## Durable principles (the teaching)
1. A jump from (implicitly) shorter-lived response caching to an explicit 12-hour window, paired with cache-write usage reporting, mirrors the industry-wide trend of exposing prompt/response cache economics as a first-class, billable, inspectable dimension — compare to Anthropic's own prompt-cache-breakpoint-TTL work logged in the Oct 25–31 cycle.
2. Workload-identity providers and federation rules, plus new data-residency options (AU/India/Japan), are enterprise-compliance primitives arriving alongside agent-session features rather than as a separate release train — when evaluating an OpenAI-backed agent deployment for a regulated customer, check the current SDK changelog for residency/identity options rather than assuming only the previously-logged regions are supported.
3. As in the Oct 25–31 cycle, a flurry of narrowly-named features lands across consecutive patch/minor SDK versions days apart — the SDK changelog remains the fastest way to catch these before any docs page or blog post describes them in prose.

## Key quotes (fair use — short)
> "Added residency options for Australia, India, and Japan" / "Added 12-hour Responses caching and cache-write usage reporting" / "Added workload identity providers and federation rules" — `openai-python` CHANGELOG, v3.46.0 / v3.45.0 / v3.44.0, 2026-11-05 / 2026-11-03 / 2026-11-03

## Applicability
- **fleet-eng** — if any OpenAI-backed workload needs AU data residency, the Nov 5 residency options are a direct reference point to evaluate once OpenAI publishes usage docs; the 12-hour Responses caching window is relevant to any cost-optimisation pass on repeated-prompt workloads.
- **synthex** — workload-identity federation is relevant to any cross-account/cross-org OpenAI integration that currently relies on static API keys rather than federated identity.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- Related: [[knowledge/ai-llm/openai-gpt-rosalind-launch]]
- Related: [[knowledge/agent-engineering/openai-agents-api-oct-2026-delegation-context-compaction-time-awareness]]
- Related: [[knowledge/agent-engineering/anthropic-message-threads-nov-2026]]
