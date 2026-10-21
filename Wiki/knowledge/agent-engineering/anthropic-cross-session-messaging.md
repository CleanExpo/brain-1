---
title: "Cross-session messaging in Claude Code"
slug: anthropic-cross-session-messaging
domain: agent-engineering
subtopic: orchestration
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://code.claude.com/docs/en/cross-session-messaging"
published: 2026-08-05
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [cross-session-messaging, claude-code, orchestration, security, prompt-injection]
status: verified
---

# Cross-session messaging in Claude Code

> **Source:** Anthropic · product documentation · [link](https://code.claude.com/docs/en/cross-session-messaging) · retrieved 2026-08-15
> **Evidence grade:** A1 — first-party documentation for a shipped feature (v2.1.224+).

## Why this matters
This is the structural change that lets independent Claude Code sessions talk **sideways** rather than only reporting up to a spawner. It is also the feature with the most carefully documented **untrusted-input** model, which is the part worth copying into any multi-agent design.

## Key claims
- `ListAgents` + `SendMessage` let independent sessions discover and message each other; `@`-mention another session by name (v2.1.232+).
- **Security envelope, verbatim in effect:** messages are **plain text only** (no history, no files). The receiving Claude is told the message came from another session, so it **cannot approve permissions, cannot change `CLAUDE.md` or config, and slash commands arrive as inert text**.
- Loop protection: rate-limited per sender, identical repeats dropped, max 50 queued, max 100 held.
- Lockdown settings: `crossSessionInbound: "refuse"`, deny rules on `SendMessage`/`ListAgents`, `isolatePeerMachines: true` to require approval before any message leaves the machine.
- **Availability limits:** requires v2.1.224+; **macOS/Linux only, not native Windows**; **not available on Bedrock, Claude Platform on AWS, Google Cloud Agent Platform, or Microsoft Foundry**.

## The transferable principle
**A message from another agent never counts as your consent.** Anthropic's design treats inter-agent messages exactly as it treats web content: as untrusted input that can inform but never authorise. Any internal multi-agent system should adopt the same rule explicitly.

Related: subagent output scanning shipped in v2.1.210 — Claude Code scans returned subagent text for instruction-shaped patterns and credential-like text and neutralises imitations. — https://code.claude.com/docs/en/sub-agents

## Related
[[graph-engineering-community-coinage]] · [[anthropic-dynamic-workflows-claude-code]]
