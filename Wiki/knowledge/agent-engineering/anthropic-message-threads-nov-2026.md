---
title: "Anthropic Message Threads (Beta): Server-Side Conversation State for the Messages API"
slug: anthropic-message-threads-nov-2026
domain: agent-engineering
subtopic: agent-tooling
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/build-with-claude/message-threads"
published: 2026-11-02
retrieved: 2026-11-08
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, messages-api, message-threads, agent-loops, latency, server-side-state, aws, google-cloud, microsoft-foundry]
status: verified
---

# Anthropic Message Threads (Beta): Server-Side Conversation State for the Messages API

> **Source:** Anthropic · Claude Platform release notes (API changelog) · [Nov 2, 2026 entry](https://platform.claude.com/docs/en/release-notes/api) · [Message threads docs](https://platform.claude.com/docs/en/build-with-claude/message-threads) · retrieved 2026-11-08 (direct fetch)
> **Evidence grade:** A2 — official first-party API/platform documentation, dated changelog entry, direct-fetched.

## Why this matters
Long conversations and agent loops on the Messages API have always required resending the full message history on every request, growing request size and time-to-first-token (TTFT) as a conversation lengthens. Message threads let the API hold that history server-side instead, so a fleet-eng agent loop can send only new messages per turn — directly relevant to any system running multi-turn Claude conversations or agent loops that currently re-sends growing context on each call.

## Key claims
- **Smaller requests, lower TTFT (Nov 2, beta).** "Long conversations and agent loops on the Messages API can now send smaller requests and get a lower time to first token with message threads," gated behind the `message-threads-2026-08-12` beta header — Anthropic, Claude Platform release notes, Nov 2 2026.
- **Server-side state, not client-side history.** "The API keeps the conversation on the server, so each later request sends only the new messages" — Anthropic, Claude Platform release notes, Nov 2 2026.
- **Deliberately short-lived.** A thread expires 5 minutes after its last request and is deleted no more than 1 hour after its last use — this is a performance optimisation, not a durable memory or long-term storage feature — Anthropic, Claude Platform release notes, Nov 2 2026.
- **Cross-platform from beta.** Available on the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic-managed), and Claude in Microsoft Foundry simultaneously at beta launch — Anthropic, Claude Platform release notes, Nov 2 2026.

## Durable principles (the teaching)
1. Server-side conversation state that trims per-request payload size and improves TTFT is a distinct capability from durable memory/storage — the 5-minute/1-hour expiry window means message threads solve a request-shaping/latency problem for active sessions, not a "remember this conversation tomorrow" problem. Don't conflate the two when evaluating whether this replaces an existing memory-store integration.
2. Shipping a beta simultaneously across the first-party API and three managed-cloud surfaces (AWS, Google Cloud, Microsoft Foundry) signals Anthropic now treats multi-cloud parity as a day-one beta requirement, not a GA-only concern — useful precedent when deciding whether to wait for GA before adopting a new Claude Platform beta on a non-Anthropic-hosted surface.
3. This lands the same week OpenAI shipped 12-hour Responses caching (see the companion OpenAI agent-infrastructure page, Nov 1–5 2026) — both vendors are independently converging on server-side request-shaping primitives for long-running agent sessions, worth tracking as an industry pattern rather than a single-vendor feature.

## Key quotes (fair use — short)
> "The API keeps the conversation on the server, so each later request sends only the new messages." — Anthropic, Claude Platform release notes, Nov 2 2026

## Applicability
- **fleet-eng** — any multi-turn Claude agent loop that currently resends full history each call is a candidate to pilot message threads (beta) once the `message-threads-2026-08-12` header is adopted, to cut request size/TTFT; do not use it as a substitute for a durable session-memory store given the 5-minute/1-hour expiry.
- **synthex** — the same beta is usable unmodified on AWS- or Google-Cloud-hosted Claude deployments, relevant if any client workload runs Claude outside Anthropic's own API.

## Links & further reading
- [Claude Platform release notes (API)](https://platform.claude.com/docs/en/release-notes/api)
- [Message threads — docs](https://platform.claude.com/docs/en/build-with-claude/message-threads)
- Related: [[knowledge/agent-engineering/openai-agents-api-nov-2026-residency-caching-identity-delegation]]
- Related: [[knowledge/agent-engineering/anthropic-managed-agents-budgets-advisor-data-residency-aug-2026]]
