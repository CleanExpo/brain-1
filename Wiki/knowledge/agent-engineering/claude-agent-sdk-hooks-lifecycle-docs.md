---
title: "Intercept and Control Agent Behavior with Hooks — Claude Agent SDK"
slug: claude-agent-sdk-hooks-lifecycle-docs
domain: agent-engineering
subtopic: hooks
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://code.claude.com/docs/en/agent-sdk/hooks"
published: 2025
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [hooks, lifecycle, control-flow, claude-agent-sdk, official-docs]
status: verified
---

# Intercept and Control Agent Behavior with Hooks — Claude Agent SDK

> **Source:** Anthropic · official documentation · [link](https://code.claude.com/docs/en/agent-sdk/hooks) · retrieved 2026-07-12
> **Evidence grade:** B2 — official, actively-maintained primary-source vendor documentation with runnable code examples; usually reliable, reflects current SDK behavior at time of retrieval.

## Why this matters
This is the canonical reference for agent lifecycle/control-flow interception — the mechanism that turns a non-deterministic LLM loop into a governable system with deterministic checkpoints (block, approve, modify, inject context), which is the exact substrate Pi-CEO's own hooks-system, audit-emit, and merge-gate skills are built on top of.

## Key claims
- **Hooks are callback functions bound to lifecycle events**, firing on events such as a tool being called (`PreToolUse`/`PostToolUse`), a subagent starting/stopping (`SubagentStart`/`SubagentStop`), session start/end, idle, or execution stop — full event table documented.
- **Hooks can block, modify, or approve operations before they execute** — a `PreToolUse` hook returns a `permissionDecision` of `allow`, `deny`, `ask`, or `defer`, and can rewrite tool input via `updatedInput` before the tool runs.
- **Matchers scope hooks to specific tools/agents** using exact-string or regex patterns (e.g. `Write|Edit`, `^mcp__`), so control logic can target narrow slices of agent behavior rather than every event.
- **Multiple hooks run in parallel per event, with `deny` as the most restrictive outcome** — if any registered hook denies an operation, it is blocked regardless of what other hooks return, and hooks must act independently since completion order is non-deterministic.
- **Async hooks decouple side effects from control decisions** — a hook can return `{"async": true}` to let the agent proceed immediately while a logging/webhook/notification side effect completes in the background, but async hooks cannot block or modify the operation.
- **Subagent-aware fields (`agent_id`, `agent_type`) let hooks distinguish top-level vs. sub-agent activity**, and `SubagentStop` hooks are the documented mechanism for aggregating results from parallel subagent fan-out.

## Durable principles (the teaching)
1. Separate "decision" hooks (synchronous, can block/modify) from "side-effect" hooks (async, logging/notification only) — conflating them either slows the agent unnecessarily or lets an unblockable side effect silently gate behavior.
2. Scope control logic with matchers rather than global hooks wherever possible, to keep governance auditable and avoid unintended blocking of unrelated tools.
3. Design for parallel, independent hook evaluation with "most restrictive wins" as the composition rule — never assume hook execution order.
4. Subagent lifecycle events (`SubagentStart`/`SubagentStop`) are the correct place to implement fan-out tracking and result aggregation, not ad hoc polling.

## Key quotes
> "If any hook returns deny, the operation is blocked regardless of what the other hooks return." — Register multiple hooks, Notes section.

## Applicability
- **Fleet engineering (Pi-CEO/Pi-Dev-Ops)** — This is the literal mechanism underlying Pi-CEO's `hooks-system`, `audit-emit`, and `merge-gate` skills (PreToolUse deny/ask for irreversible actions, PostToolUse audit logging, SubagentStop aggregation for parallel dispatch); use this doc as the ground truth when extending or debugging those skills.
- **Synthex** — Applicable to gating publish-time actions (e.g. blocking a social-post tool call until claim-verifier passes) and to auditing every content-pipeline tool call via PostToolUse logging without adding latency, via async hooks.

## Links & further reading
- [Intercept and control agent behavior with hooks (Claude Agent SDK docs)](https://code.claude.com/docs/en/agent-sdk/hooks)
- [Claude Code hooks reference (full JSON schema)](https://code.claude.com/docs/en/hooks)
