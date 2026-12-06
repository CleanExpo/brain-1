---
title: "OpenAI Agents/Platform SDK, Nov 30–Dec 5 2026: Agent Memory & History, Custom External-Storage Providers, Project Key Spend Limits, Evals Deprecated"
slug: openai-agents-api-dec-2026-agent-memory-external-storage-spend-limits
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-12-05
retrieved: 2026-12-06
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [openai, agents-api, agent-memory, external-storage, project-api-keys, spend-limits, evals-deprecation, breaking-change]
status: verified
---

# OpenAI Agents/Platform SDK, Nov 30–Dec 5 2026: Agent Memory & History, Custom External-Storage Providers, Project Key Spend Limits, Evals Deprecated

> **Source:** OpenAI · official `openai-python` SDK changelog (direct-fetched) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) · retrieved 2026-12-06. `platform.openai.com`, `openai.com`, `developers.openai.com`, and `help.openai.com` were unreachable from this environment this cycle (DNS failure) — the same recurring pattern logged every prior week since this Academy's weekly sweep began — so detail below is A2-equivalent for identifiers/dates (direct SDK changelog) only; no OpenAI blog/release-notes wording is quoted.
> **Evidence grade:** A2-equivalent — direct-fetched SDK changelog, treated as authoritative for version numbers, dates, and feature names; no secondary/press sourcing used in this page.

## Why this matters
Seven `openai-python` releases (v3.61.0–v3.65.0) shipped across six days, adding persistent memory to beta Agents, a pluggable external-storage mechanism, and account-level spend controls — plus a breaking change to a provider attribute and the start of the Evals API's wind-down.

## Key claims
- **Evals and saved prompt references deprecated (v3.61.0, Nov 30, 2026).** The SDK marks the Evals API and saved-prompt-reference features as deprecated, ahead of a future removal — OpenAI, `openai-python` CHANGELOG.
- **Health alert rules and notification retrieval added (v3.62.0, Dec 1, 2026).** New API surface for configuring health alert rules and retrieving notifications; SDK examples were updated to use `gpt-6.2-sol` — OpenAI, `openai-python` CHANGELOG.
- **Monthly spend limits on project API keys (v3.63.0, Dec 3, 2026).** Project API keys can now carry a monthly spend limit, alongside clarified docs for blocking agent context compaction and environment file uploads — OpenAI, `openai-python` CHANGELOG.
- **Memory and history for beta Agents; custom HTTPS external-storage providers (v3.64.0, Dec 5, 2026).** Beta Agents gain memory/history support. Separately, the API now supports custom HTTPS providers for external storage, plus model/token-category breakdowns on organization cost reporting and status filters for project API keys — OpenAI, `openai-python` CHANGELOG.
- **Breaking change: `provider.region` (v3.64.0, Dec 5, 2026).** Reading `provider.region` directly on a custom storage endpoint now raises `AttributeError` at runtime, even for callers that only use buckets; callers must check `provider.type` before accessing region-specific fields. Static type checkers may also newly flag direct `provider.region` access — OpenAI, `openai-python` CHANGELOG.
- **Completions usage/cost grouping by completion window (v3.65.0, Dec 5, 2026).** Usage and cost reporting for the Completions API can now be grouped by completion window — OpenAI, `openai-python` CHANGELOG.

## Durable principles (the teaching)
1. Beta Agents gaining "memory and history" as a named, versioned feature (not an application-level workaround) is the same maturation step already tracked for OpenAI's session vaults and Anthropic's Claude Managed Agents memory stores — persistent agent state is converging into a first-class platform primitive across providers, not a pattern each integrator has to build themselves.
2. A provider adding "custom HTTPS providers for external storage" in the same release that it introduces a breaking `AttributeError` on `provider.region` is a sign the storage-provider abstraction itself changed shape — any code reading provider attributes directly (rather than through an accessor that checks `provider.type` first) is now fragile across provider types, not just across SDK versions.
3. Deprecating the Evals API alongside saved-prompt references in the same release (v3.61.0) suggests these two features are being wound down together — treat any pipeline still depending on saved prompt references as carrying the same migration risk as one depending on Evals, even though only Evals has had removal timelines in prior OpenAI communications.
4. Spend controls are being added at increasing granularity (agent-session limits, Nov; spend alerts, Nov; now monthly limits on individual project API keys, Dec) — each is a separate, additive control, not a superset of the others, so a cost-governance review needs to check all three rather than assuming the newest one covers the earlier ones.

## Key quotes (fair use — short)
> "api: add memory and history to beta agents" — OpenAI, `openai-python` CHANGELOG, v3.64.0, Dec 5 2026

> "api: support custom HTTPS providers for external storage" — OpenAI, `openai-python` CHANGELOG, v3.64.0, Dec 5 2026

## Applicability
- **fleet-eng** — if any pipeline reads `provider.region` directly on a custom storage endpoint, add a `provider.type` check before upgrading past v3.64.0; if any pipeline depends on the Evals API or saved prompt references, begin planning a migration ahead of eventual removal.
- **synthex** — the new project-API-key monthly spend limits and beta-agent memory/history are relevant if synthex issues its own scoped OpenAI project keys or runs OpenAI beta Agents that need state across turns/sessions.

## Links & further reading
- [`openai-python` CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- Related: [[openai-agents-api-nov-2026-spend-alerts-session-vaults-healthcare-models]]
- Related: [[openai-agents-api-nov-2026-live-mcp-budget-controls-background-windows]]
- Related: [[openai-agents-api-nov-2026-residency-caching-identity-delegation]]
