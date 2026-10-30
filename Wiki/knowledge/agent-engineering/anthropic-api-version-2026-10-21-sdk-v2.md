---
title: "Anthropic API Version 2026-10-21: Sampling Params Removed, SDK Majors Bump, MIT → Apache 2.0"
slug: anthropic-api-version-2026-10-21-sdk-v2
domain: agent-engineering
subtopic: sdk-and-api-contracts
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/overview.md"
published: 2026-10-21
retrieved: 2026-10-25
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, api-version, breaking-change, sdk, licensing, claude-on-google-cloud, managed-agents]
status: verified
---

# Anthropic API Version 2026-10-21: Sampling Params Removed, SDK Majors Bump, MIT → Apache 2.0

> **Source:** Anthropic · official release notes · [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview.md) · migration guide at `platform.claude.com/docs/en/api/migration-2026-10-21` · retrieved 2026-10-25
> **Evidence grade:** A2 — official first-party release notes, direct-fetched.

## Why this matters
Anthropic shipped a new dated API version that removes `temperature`/`top_p`/`top_k` sampling controls across every current Claude model and forced a simultaneous major-version bump across all seven official SDKs plus the `ant` CLI — the kind of API-contract change that silently breaks any harness still passing explicit sampling parameters, and it lands alongside a license change (MIT → Apache 2.0) worth flagging for any fork or vendoring of the SDKs.

## Key claims
- **New API version `2026-10-21`, released Oct 21, 2026.** Sampling parameters `temperature`, `top_p`, and `top_k` now return a 400 error on every model when sent under this version — a hard breaking change, not a deprecation warning — Anthropic, release notes.
- **Simultaneous major-version SDK releases, all defaulting to the new API version:** Python SDK 2.0.0, TypeScript SDK 1.0.0, C# SDK 13.0.0, Go SDK 2.0.0, Java SDK 3.0.0, PHP SDK 1.0.0, Ruby SDK 2.0.0, and `ant` CLI 2.0.0 — Anthropic, release notes.
- **License change: MIT → Apache 2.0** across the SDK releases bundled with this version — a change worth checking against any internal fork, vendored copy, or redistribution of Anthropic's official client libraries — Anthropic, release notes.
- **Breaking changes are independent of API version.** Anthropic's own notes flag that some of the bundled breaking changes apply "regardless of the API version sent" — i.e. pinning an older dated API version does not fully insulate a caller from every change in this release train — Anthropic, release notes.
- **Context from the same release window (agent-engineering relevant):**
  - **Oct 20, 2026** — Claude Tag API (beta, Enterprise-only), Inference Hooks reach GA (Enterprise) letting an external AI-security server gate inference itself, `/v1/user_profiles` endpoints launch, and organization webhooks (beta) ship; admins can now disable `web_fetch` org-wide (400 if a session tries to use it afterward) — Anthropic, release notes.
  - **Oct 14, 2026** — OpenTelemetry trace export (beta, spans across Python/TS/C#/Go/Java/PHP/Ruby) and scheduled deployments reach Claude Platform on AWS — Anthropic, release notes.
  - **Oct 9, 2026** — "Dynamic workflows" beta for Claude Managed Agents (`multiagent_20261001`, header `managed-agents-2026-04-01`) — Anthropic, release notes.
  - **Oct 22, 2026** — Claude Models on Google Cloud (Anthropic-managed) launches, with GCP IAM access control and GCP Marketplace billing; Opus 5.5 fast mode is available there from launch — Anthropic, release notes.

## Durable principles (the teaching)
1. A dated API-version bump that removes classic sampling controls (`temperature`/`top_p`/`top_k`) in favor of a coarser reasoning-effort/thinking-mode control is the same direction every frontier vendor is converging on (compare Claude 5.5's mandatory-thinking changes, logged separately) — treat fine-grained sampling parameters as a legacy surface likely to shrink across vendors, not just Anthropic's.
2. When a vendor says a breaking change applies "regardless of API version," pinning the dated version header is necessary but not sufficient insurance — some breaking changes ship at the SDK/runtime layer and bite every caller on the next SDK upgrade.
3. A simultaneous major-version bump across every official SDK (seven languages + a CLI) is a strong signal the underlying API contract shifted meaningfully — it is a better trigger for "go read the migration guide now" than any single language's changelog in isolation.
4. A license change bundled into a routine-looking SDK release note (MIT → Apache 2.0 here) is easy to miss in a skim-read changelog; any team vendoring or forking a vendor SDK should diff the license file on every major bump, not just the code.

## Key quotes (fair use — short)
> "These releases also include breaking changes that don't depend on the API version, and they moved from MIT to Apache 2.0." — Anthropic, Claude Platform release notes, Oct 21 2026

## Applicability
- **fleet-eng** — audit every Pi-CEO/Pi-Dev-Ops harness call for explicit `temperature`/`top_p`/`top_k` on Claude models before any SDK upgrade touches this release train; the inference-hooks GA and org-wide `web_fetch` disable are relevant reference points for Nexus's own tool-gating design.
- **synthex** — the Apache 2.0 relicense matters if any internal tooling vendors or forks the official SDKs rather than depending on the published package.

## Links & further reading
- [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview.md)
- [API migration guide — 2026-10-21](https://platform.claude.com/docs/en/api/migration-2026-10-21)
- Related: [[knowledge/ai-llm/anthropic-claude-5-5-family-launch]]
- Related: [[knowledge/agent-engineering/anthropic-managed-agents-budgets-advisor-data-residency-aug-2026]]
- Related: [[knowledge/agent-engineering/anthropic-tool-use-ga-browser-tool-python-sdk-v1-aug-2026]]
