---
title: "Buzz — Block's signed-identity workspace for humans and agents"
slug: block-buzz-agent-workspace
domain: agent-engineering
subtopic: agent-infrastructure
source_type: documentation
institution: "Block"
authors: ["Block","Bradley Axen"]
url: "https://engineering.block.xyz/blog/buzz"
published: 2026-07-21
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [buzz, block, nostr, agent-identity, audit-trail, mcp, acp, apache-2]
status: verified
---

# Buzz — Block's signed-identity workspace for humans and agents

> **Source:** Block · announcement + engineering blog + repo · [announcement](https://block.xyz/inside/introducing-buzz-where-humans-and-agents-work-together) · [engineering](https://engineering.block.xyz/blog/buzz) · [repo](https://github.com/block/buzz) · retrieved 2026-08-15
> **Evidence grade:** A1 — first-party announcement and source repository.

## Why this matters
Buzz answers a question any team running multiple agents eventually has: **"which agent did this, and under whose authority?"** It is early and should not be deployed on production source, but its identity model is worth understanding now.

## Key claims
- Announced **21 July 2026**. Bradley Axen (Block's Head of AI Capabilities): "Every company is going to need a place where humans and agents work together."
- `block/buzz`, **Apache-2.0**, self-hostable, built on **Nostr** — "an open protocol for signed messages and portable identities." Explicitly "Not blockchain."
- **Identity model — the durable idea:** "An identity is a keypair. Every action is signed." Each agent gets **its own key** rather than borrowing human credentials; the owner "signs a narrowly scoped authorization. The agent then signs its own work with its own identity"; "**authorization does not erase authorship. The agent remains the author.**" A compromised agent key is revoked without replacing human identity.
- Connectivity: `buzz-acp` bridges **ACP ↔ MCP**; the harness supports **Claude Code, Codex and goose**; `buzz-cli` is "JSON in / JSON out, designed for LLM tool calls."

## Documented limitations (Block's own, unusually candid)
- README: **"Not finished. We will tell you what works and what doesn't."** Three tiers — *works today* (relay, channels, threads, DMs, canvases, search, audit log, desktop app, CLI, YAML workflows, NIP-34 git events); *being wired up* (mobile clients, **"Workflow approval gates (infra exists, glue still drying)"**, push notifications); *"strong opinions, pending code"*.
- Engineering blog: Buzz is "still very early"; Git/forge functionality is early-stage.
- Support page: messages and uploads in **Block-hosted communities are not end-to-end encrypted** — "Block can access that content when needed to operate, secure, or moderate"; accounts capped at three communities; **identity recovery depends entirely on having exported a backup**. — https://block.github.io/buzz/support.html

The most defensible reading of "serious flaw": cryptographic identity with **no recovery path if the key is lost**, combined with no E2E encryption on hosted communities and **approval gates that are not finished** — i.e. autonomous agents can act with signed authority before the human approval machinery exists.

## Verdict
Watch, don't deploy. The durable takeaway is the interoperability bet: if internal tooling standardises on **MCP servers**, it stays portable across Claude Code, Codex and goose regardless of what happens to Buzz.

## Related
[[nous-hermes-agent]] · [[anthropic-cross-session-messaging]]
