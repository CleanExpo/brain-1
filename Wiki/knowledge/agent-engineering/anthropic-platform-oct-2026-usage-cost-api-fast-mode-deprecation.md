---
title: "Anthropic Platform, Late Oct 2026: 128MB Request Limit, Usage & Cost Analytics API Beta, Opus 4.8 Fast Mode Deprecated"
slug: anthropic-platform-oct-2026-usage-cost-api-fast-mode-deprecation
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/overview"
published: 2026-10-30
retrieved: 2026-11-01
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, claude, api, usage-cost-api, fast-mode, opus-4-8, opus-5-5, deprecation, messages-api, token-counting-api]
status: verified
---

# Anthropic Platform, Late Oct 2026: 128MB Request Limit, Usage & Cost Analytics API Beta, Opus 4.8 Fast Mode Deprecated

> **Source:** Anthropic · Claude Platform release notes (direct-fetched) · [platform.claude.com/docs/en/release-notes/overview](https://platform.claude.com/docs/en/release-notes/overview) · [Usage and Cost Analytics API docs](https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api) · retrieved 2026-11-01
> **Evidence grade:** A2 — official provider documentation, fetched directly.

## Why this matters
Three distinct platform/API changes landed within three days (Oct 28–30, 2026), all serving-layer rather than new-model news: a quiet capacity increase for large requests, a new (beta) analytics surface aimed at finance/observability integrations, and a deprecation notice that fleet-eng needs to act on before Nov 30, 2026 to avoid a breaking change.

## Key claims
- **Oct 28, 2026 — Request size increase:** the maximum request size for the Messages API and the Token Counting API on the first-party Claude API rose from 32MB to 128MB — Anthropic, release notes.
- **Oct 29, 2026 — Usage and Cost Analytics API (beta):** new endpoints `GET /v1/organizations/analytics/usage` and `GET /v1/organizations/analytics/cost` report token usage and cost for Claude Console and Claude Enterprise organizations, filterable/groupable by model, workspace, API key, and the user or service account behind each request. Requires the beta header `anthropic-beta: analytics-usage-cost-2026-08-24` plus a standard `anthropic-version` header — Anthropic, release notes + API docs.
- **The older Usage and Cost (Admin) API** (`/v1/organizations/usage_report/messages`, `/v1/organizations/cost_report`) and the Claude Enterprise Analytics API's `usage_report`/`cost_report`/`user_usage_report`/`user_cost_report` endpoints are now **legacy** — they remain supported, but Anthropic is steering new integrations to the Analytics API and has published a migration guide — Anthropic, release notes.
- **Oct 30, 2026 — Fast mode deprecated for Claude Opus 4.8:** requests sending `claude-opus-4-8` with `speed: "fast"` will return an error after removal on **Nov 30, 2026**. Anthropic's guidance is to migrate fast-mode usage to Claude Opus 5.5 — Anthropic, release notes.

## Durable principles (the teaching)
1. A model-specific feature flag (here, `speed: "fast"` on Opus 4.8) is not guaranteed to carry forward to newer Opus generations — deprecation notices for feature/model combinations should be tracked per-model, not assumed to persist across a vendor's generation bumps.
2. When a vendor ships a new analytics/reporting API alongside a "legacy" label on the old one, the old endpoints staying "supported" (not yet shut down) is the signal to start planning the migration opportunistically rather than urgently — but the presence of a dedicated migration guide is itself a signal the vendor expects eventual sunset.
3. Infrastructure limits (request size caps) are the kind of change easy to miss because they ship with no model/pricing headline — worth a standing weekly check of the plain release-notes page even in weeks with no flagship launch.

## Key quotes (fair use — short)
> "Fast mode is deprecated for Claude Opus 4.8, with removal on November 30, 2026." — Claude Platform release notes, Oct 30, 2026

> "The Usage and Cost API... is a legacy API and remains supported. For new integrations, use the Usage and Cost Analytics API." — Claude Platform docs, Usage and Cost API page

## Applicability
- **fleet-eng** — audit any pipeline sending `speed: "fast"` to `claude-opus-4-8` and migrate it to `claude-opus-5-5` before Nov 30, 2026 to avoid a hard error; also update any usage/cost telemetry integration to prefer the new Analytics API endpoints and beta header over the legacy Admin API.
- **synthex** — the 128MB request-size increase removes a prior ceiling on large-document/batch Messages API calls; relevant if any content pipeline was chunking inputs specifically to stay under the old 32MB cap.

## Links & further reading
- [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview)
- [Usage and Cost Analytics API](https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api)
- [Usage and Cost API (legacy)](https://platform.claude.com/docs/en/manage-claude/usage-cost-api)
- [Fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode)
- Related: [[knowledge/ai-llm/anthropic-claude-5-5-family-launch]]
- Related: [[knowledge/agent-engineering/anthropic-api-version-2026-10-21-sdk-v2]]
