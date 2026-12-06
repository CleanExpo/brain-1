---
title: "Anthropic Platform, Nov 30–Dec 4 2026: Sonnet 4.5 Retired, Opus 4.8 Fast Mode Removed, Managed Agents on Bedrock, Terraform Provider Beta"
slug: anthropic-platform-dec-2026-sonnet-4-5-retirement-managed-agents-bedrock-terraform
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/api"
published: 2026-12-04
retrieved: 2026-12-06
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, claude, sonnet-4-5, opus-4-8, fast-mode, managed-agents, amazon-bedrock, terraform, inference-hooks, analytics-api, compliance-api]
status: verified
---

# Anthropic Platform, Nov 30–Dec 4 2026: Sonnet 4.5 Retired, Opus 4.8 Fast Mode Removed, Managed Agents on Bedrock, Terraform Provider Beta

> **Source:** Anthropic · Claude Platform release notes (direct-fetched) · [platform.claude.com/docs/en/release-notes/api](https://platform.claude.com/docs/en/release-notes/api) · retrieved 2026-12-06
> **Evidence grade:** A2 — official provider documentation, fetched directly. No entries were found for Nov 28, Nov 29, Dec 2, Dec 5, or Dec 6, 2026 on this page as of retrieval.

## Why this matters
Five dated items landed Nov 30–Dec 4, 2026: a hard model retirement (not just deprecation) with immediate effect, a fast-mode removal that changes which Claude Opus model to pin for premium-speed workloads, Claude Managed Agents' first expansion beyond the Claude Platform (to Amazon Bedrock), a Terraform provider for managing Claude Platform resources as code, and a new file-level security control for Claude Enterprise. No new Claude model shipped this window.

## Key claims
- **Claude Sonnet 4.5 retired (Nov 30, 2026).** `claude-sonnet-4-5-20250929` and the `claude-sonnet-4-5` alias are retired on the Claude API; all requests to this model now return an error. Anthropic recommends upgrading to Claude Sonnet 5.5 — Anthropic, Claude Platform release notes.
- **Fast mode removed for Claude Opus 4.8 (Nov 30, 2026).** Requests to `claude-opus-4-8` with `speed: "fast"` now return an error; Opus 4.8 itself remains available at standard speed (remove `speed` from requests to keep using it). To keep fast mode, migrate to Claude Opus 5.5 and retain `speed: "fast"` — Anthropic, Claude Platform release notes.
- **Claude Managed Agents launched in beta on Amazon Bedrock (Dec 1, 2026).** AWS operates the service and bills usage; AWS IAM controls access — Anthropic, Claude Platform release notes.
- **Terraform provider launched in beta (Dec 3, 2026).** Source address `anthropics/anthropic` on the Terraform Registry. Manages organization resources (workspaces, service accounts, Workload Identity Federation issuers, federation rules) and Claude Managed Agents resources (agents, environments, vaults, skills). Coverage varies by platform: on Claude Models on Google Cloud (Anthropic-managed) and Claude Platform on AWS it manages a subset of these resources; on Claude Managed Agents on Amazon Bedrock it manages agents, memory stores, and memories — Anthropic, Claude Platform release notes.
- **File checks for Inference hooks, beta (Dec 4, 2026).** For Claude Enterprise organizations: an organization's AI security server can allow or deny individual files that members upload on claude.ai before the file is stored — Anthropic, Claude Platform release notes.
- **Analytics and Compliance API coverage for the new projects experience (Nov 30, 2026).** The Claude Enterprise Analytics API gained `GET /v1/organizations/analytics/projects` (beta) for daily usage of the new, in-beta projects experience, distinct from the existing classic-projects-only endpoint. The Compliance API now also returns these new projects (flagged `is_coordinated: true`, IDs prefixed `chan_`) and their remote sessions, with a new `project_ids[]` filter on the remote session list — Anthropic, Claude Platform release notes.

## Durable principles (the teaching)
1. A "retired" entry (immediate `error` on every request) is a harder stop than a "deprecated" entry (future retirement date, e.g. Opus 4.5's Jan 22 2027): any pipeline pinned to a model name needs to distinguish these two release-note verbs and treat "retired" as already-broken, not as a future TODO.
2. Fast mode is being withdrawn from Claude Opus point releases one at a time as each is superseded (Opus 4.6 → Opus 4.8 → now Opus 4.8 itself) while the newest Opus (5.5) keeps it — track fast-mode availability per model version, not as a feature of the "Opus" model family in general.
3. Claude Managed Agents' expansion to a second cloud platform (Bedrock, after the native Claude Platform) with its own billing and IAM boundary is the same multi-cloud pattern already seen for the base Claude API (AWS Bedrock, Google Cloud, Microsoft Foundry) — expect agent-hosting features to lag model availability onto each cloud by a few months, and check platform-specific coverage (e.g. the Terraform provider's resource support differs per cloud) before assuming parity.
4. A vendor-authored infrastructure-as-code provider (here, Terraform) is a signal that the vendor now expects agent/workspace resources to be managed declaratively in CI, not just via console/API calls — worth evaluating for any fleet that provisions Managed Agents resources repeatedly.

## Key quotes (fair use — short)
> "We've retired the Claude Sonnet 4.5 model... All requests to this model on the Claude API will now return an error. We recommend upgrading to Claude Sonnet 5.5." — Anthropic, Claude Platform release notes, Nov 30 2026

> "We've launched Claude Managed Agents in beta on Amazon Bedrock. AWS operates it and bills your usage, and AWS IAM controls access." — Anthropic, Claude Platform release notes, Dec 1 2026

## Applicability
- **fleet-eng** — audit for any pipeline still calling `claude-sonnet-4-5-20250929`/`claude-sonnet-4-5` (now hard-failing) or sending `speed: "fast"` to `claude-opus-4-8` (now hard-failing); both need immediate remediation, not scheduled migration. If a fleet dashboard reads the Claude Enterprise Analytics API, note the new `/v1/organizations/analytics/projects` beta endpoint is additive (classic endpoint unchanged) rather than a replacement.
- **synthex** — the Terraform provider and Bedrock Managed Agents are relevant only if synthex (or a sibling product) provisions Claude Managed Agents resources or needs an AWS-billed deployment path; Inference-hooks file checks are relevant only for an Enterprise deployment with its own AI security server.

## Links & further reading
- [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/api)
- Related: [[anthropic-platform-nov-2026-opus-4-5-deprecation-efs-linked-billing]]
- Related: [[anthropic-platform-oct-2026-usage-cost-api-fast-mode-deprecation]]
- Related: [[anthropic-managed-agents-budgets-advisor-data-residency-aug-2026]]
