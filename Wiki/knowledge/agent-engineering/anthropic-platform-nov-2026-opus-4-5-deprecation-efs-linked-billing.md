---
title: "Anthropic Platform, Nov 16–23 2026: Opus 4.5 Deprecation, Enterprise Frontier Safeguards Beta, Linked Billing, Analytics Session-Counting Change"
slug: anthropic-platform-nov-2026-opus-4-5-deprecation-efs-linked-billing
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/overview"
published: 2026-11-23
retrieved: 2026-11-29
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, claude, deprecation, opus-4-5, opus-5-5, enterprise-frontier-safeguards, zero-data-retention, linked-billing, analytics-api, session-counting]
status: verified
---

# Anthropic Platform, Nov 16–23 2026: Opus 4.5 Deprecation, Enterprise Frontier Safeguards Beta, Linked Billing, Analytics Session-Counting Change

> **Source:** Anthropic · Claude Platform release notes (direct-fetched) · [platform.claude.com/docs/en/release-notes/overview](https://platform.claude.com/docs/en/release-notes/overview) · retrieved 2026-11-29
> **Evidence grade:** A2 — official provider documentation, fetched directly.

## Why this matters
Four platform/API-contract changes landed Nov 16–23, 2026: a model deprecation with a hard retirement date fleet-eng needs to track, a new enterprise data-retention mode, a new billing primitive for anyone building a paid product on top of the Claude API, and a quiet redefinition of what counts as a "session" in the Claude Enterprise Analytics API (the same API logged as new-in-beta in this Academy on Oct 29, 2026). No new model shipped this window.

## Key claims
- **Claude Opus 4.5 deprecated (Nov 23, 2026).** `claude-opus-4-5-20251101` and the `claude-opus-4-5` alias are deprecated on the Claude API, with retirement scheduled for **January 22, 2027**; Anthropic recommends migrating to Claude Opus 5.5 — Anthropic, Claude Platform release notes.
- **Enterprise Frontier Safeguards, beta (Nov 23, 2026).** A new Zero Data Retention mode for eligible organizations, available on Claude Platform, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic-managed); a workspace on Anthropic-managed storage is explicitly excluded from EFS — Anthropic, Claude Platform release notes.
- **Linked billing, beta (Nov 17, 2026).** Shipped under beta header `user-profiles-billing-2026-10-01`: a platform's own customers can now pay for that platform's Claude usage directly through their own Claude organization. Once a customer links their organization, the platform sets a `billing_policy` field on each `/v1/messages` or `/v1/chat/completions` request to choose who is billed — Anthropic, Claude Platform release notes.
- **Claude Enterprise Analytics API session-counting rule changed (Nov 20, 2026).** New rule: a session now starts "the first time on a UTC day that Claude successfully runs a Bash command, creates a file, or edits a file" in a unified Chat/Cowork conversation, and ends when that UTC day ends. The previous rule counted a chat as a session only once it moved into a Cowork cloud session. The rollout is gradual (existing chats can pick up the new rule later than new ones), and it can shift session, message, chat, tool-action, connector, and artifact counts returned by the List User Activity endpoint up or down for historical data — Anthropic, Claude Platform release notes.
- **Two Analytics API undercount fixes, also Nov 23, 2026** (same release-notes entry as the items above, narrower scope): a web-search undercount fix in `web_search_count` (applies to data from Nov 17, 2026 UTC onward) and a connector-usage undercount fix affecting `individual_auth_distinct_user_count`/`managed_auth_distinct_user_count` (applies to data from Nov 19, 2026 UTC onward); a third fix for undercounted project activity was scheduled to go live Nov 24, 2026 — Anthropic, Claude Platform release notes.

## Durable principles (the teaching)
1. A deprecation notice with a named retirement date (here, Jan 22, 2027 for Opus 4.5) is the signal to audit and migrate, not merely log — the same pattern already tracked in this Academy for Opus 4.8 fast mode (removal Nov 30, 2026): track every dated Claude-model deprecation as an actionable item with its own deadline, not as a one-line historical note.
2. "Zero Data Retention" as a named, beta-gated product (Enterprise Frontier Safeguards) is a different claim from "we don't retain your data by default" — it is scoped to eligible organizations and explicitly does not cover workspaces on Anthropic-managed storage, so any compliance claim built on it must check which storage mode a given workspace actually uses.
3. A vendor's own usage/analytics API can silently redefine the unit it measures (here, what counts as a "session") well after that API shipped — any dashboard or cost model built on a vendor's analytics endpoint needs to treat the endpoint's semantics as versioned, not fixed, and re-validate historical comparisons after a rule-change notice like this one.
4. Analytics-undercount bug fixes that are retroactively scoped to "data from date X onward" (not a full historical recount) are a recurring shape for this kind of fix — don't assume a fix notice means your earlier pulled data is now accurate; re-pull data for the stated affected window specifically.

## Key quotes (fair use — short)
> "We announced the deprecation of the Claude Opus 4.5 model... with retirement on the Claude API scheduled for January 22, 2027. We recommend migrating to Claude Opus 5.5." — Anthropic, Claude Platform release notes, Nov 23 2026

> "A session starts the first time on a UTC day that Claude successfully runs a Bash command, creates a file, or edits a file in the chat. It ends when that day ends." — Anthropic, Claude Platform release notes, Nov 20 2026

## Applicability
- **fleet-eng** — audit any pipeline still pinned to `claude-opus-4-5-20251101`/`claude-opus-4-5` and plan the Opus 5.5 migration ahead of Jan 22, 2027; if any fleet dashboard consumes the Claude Enterprise Analytics API's session/message/connector counts, re-baseline comparisons made before Nov 20, 2026 against the new session-counting rule rather than assuming continuity.
- **synthex** — Enterprise Frontier Safeguards is relevant only if a future enterprise/compliance-sensitive deployment needs a documented Zero Data Retention mode; Linked billing is relevant only if synthex (or a sibling product) ever bills end-customers through their own Claude organization rather than a single shared API key.

## Links & further reading
- [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview)
- Related: [[knowledge/agent-engineering/anthropic-platform-oct-2026-usage-cost-api-fast-mode-deprecation]]
- Related: [[knowledge/ai-llm/anthropic-claude-platform-aug-2026-watermarking-pricing]]
- Related: [[knowledge/ai-llm/anthropic-claude-5-5-family-launch]]
