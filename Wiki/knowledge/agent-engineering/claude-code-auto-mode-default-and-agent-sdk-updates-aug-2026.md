---
title: "Claude Code Aug 2026: Auto Mode Becomes Default, Subagent Forking On By Default, Cross-Session @Mentions, Todo Tools Removed From Default Surface"
slug: claude-code-auto-mode-default-and-agent-sdk-updates-aug-2026
domain: agent-engineering
subtopic: claude-code
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://claude.com/blog/auto-mode-default-in-claude-code"
published: 2026-08-07
retrieved: 2026-08-16
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [claude-code, claude-agent-sdk, auto-mode, permission-mode, subagent-forking, sendmessage, mcp, todo-tools, resume, changelog]
status: verified
---

# Claude Code Aug 2026: Auto Mode Becomes Default, Subagent Forking On By Default, Cross-Session @Mentions, Todo Tools Removed From Default Surface

> **Source:** Anthropic · official blog + Claude Code CHANGELOG + Claude Agent SDK CHANGELOGs (TypeScript & Python) · [Auto mode default announcement](https://claude.com/blog/auto-mode-default-in-claude-code) · [Claude Code CHANGELOG](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md) · [claude-agent-sdk-python CHANGELOG](https://github.com/anthropics/claude-agent-sdk-python/blob/main/CHANGELOG.md) · retrieved 2026-08-16
> **Evidence grade:** A2 — official first-party vendor blog and dated open-source CHANGELOG entries, cross-verified against npm/PyPI publish timestamps.

## Why this matters
Anthropic shipped a dense one-week release train (Aug 7–14) across Claude Code and the Claude Agent SDK that changes default agent behavior in ways directly load-bearing for this fleet: auto mode (least human-in-the-loop-by-default permission mode) became the Pro/Max/Team default, subagent forking (the mechanism behind the `Agent` tool's forked subagents) is now on by default, and cross-session `@mention` dispatch via `SendMessage` shipped as a first-class CLI feature — all three are patterns already in active use in this fleet's own tooling.

## Key claims
- **Auto mode is now the default permission mode for Pro/Max/Team, effective Aug 14, 2026.** "Starting on August 14, new sessions on Pro, Max, and Team plans will run in auto mode." Anthropic stopped charging these plans for the auto-mode classifier's token overhead as of the Aug 7 announcement date. Still opt-in for Enterprise, Claude API, Bedrock, Vertex, and Foundry, with Anthropic stating a plan to flip those "in the coming month" — Anthropic, official blog, Aug 7 2026.
- **Cited safety data for the default change.** A 1,053-tester study found human-approval-gated review caught only 13.6% of harmful actions versus 89% for auto mode; a third-party prompt-injection evaluation by Trajectory Labs found 0/720 attacks succeeded against Fable 5/Opus 5/Sonnet 5 running in auto mode, versus a 5.83% success rate against GPT-5.6 Sol/Codex running in Auto-review — Anthropic, official blog, citing Trajectory Labs.
- **Subagent forking on by default (v2.1.232, Aug 13).** "Subagent forking is now on by default: a `subagent_type: "fork"` subagent inherits the full conversation and prompt cache" — the mechanism underlying forked-context subagent dispatch no longer requires opt-in configuration.
- **Cross-session `@mention` dispatch (v2.1.232, Aug 13).** "Type `@` in the prompt to mention another Claude session by name; Claude then uses `SendMessage` to reach that session directly" — a first-class CLI UX for the same cross-session messaging primitive this fleet already relies on for sibling/subagent coordination.
- **Todo/task-tracking tools removed from the default tool surface on newest models (v2.1.233, Aug 14).** "Todo/task-tracking tools (TaskCreate/Get/Update/List, TodoWrite) are no longer available on Opus 4.8, Sonnet 5, Fable 5, Mythos 5, and newer models; set `CLAUDE_CODE_ENABLE_TODO_TOOLS=1` to bring them back." Mirrored in `@anthropic-ai/claude-agent-sdk` v0.3.233: SDK consumers must now explicitly name these tools in the `tools` option or `allowedTools` to keep them — a breaking default-surface change for any integration that assumed todo tools were always present.
- **MCP v2 stream-reopen fix (v2.1.233, Aug 14).** Fixed MCP v2 connections "endlessly reopening the subscriptions/listen stream" against servers with fixed stream timeouts.
- **MCP OAuth redirect-URI fix (v2.1.231, Aug 13).** Fixed MCP OAuth sign-in failing with a redirect URI mismatch for servers using a pre-registered OAuth client (e.g. Slack).
- **Gateway SSE keepalives (v2.1.229, Aug 12).** Added SSE keepalive pings to gateway streaming responses during long thinking pauses, preventing idle-timeout disconnects on Vertex and Bedrock upstreams.
- **Plugin marketplace `command` sources (v2.1.229, Aug 12).** A local command (e.g. an IDE) can now print a plugin directory that is re-resolved each session and applied without a restart.
- **Claude Agent SDK (Python) resume/message additions (v0.2.137, Aug 12).** The SDK now surfaces the CLI's `conversation_reset` frame as a `ConversationResetMessage` dataclass; adds an `origin: MessageOrigin | None` field on `UserMessage`/`ResultMessage`; `ClaudeAgentOptions` gains `resume_session_at` (fork a session at an earlier transcript entry) and `resume_drops_turn`.
- **Managed Agents Dreams API gains `output_behavior` (TS SDK v0.117.0 / Python SDK v0.122.0, Aug 13).** Dream creation now accepts `output_behavior` to choose between creating a new memory store or updating the input store in place — confirmed only in SDK changelogs, not yet reflected in the public Dreams prose docs as of Aug 16, 2026.

## Durable principles (the teaching)
1. A vendor moving its own agent CLI's default permission mode toward less human-in-the-loop review, backed by a cited empirical study showing human review underperforms automated gating, is a strong external signal that supervised-approval-by-default is not obviously the safer configuration for high-volume agentic work — worth weighing against this fleet's own permission-mode defaults, not adopting uncritically.
2. When a vendor removes a tool from a "default surface" for specific newer models (here, todo tools on Opus 4.8/Sonnet 5/Fable 5/Mythos 5+) rather than deprecating it outright, any integration or fleet convention that assumes tool availability by model family needs an explicit compatibility check rather than an assumption that "newer model = superset of tools."
3. A feature documented only in an SDK CHANGELOG (not yet in prose docs) is real and citable but should be flagged as such — prose docs lag SDK releases by days-to-weeks, and treating CHANGELOG-only features as fully stable/documented is premature.
4. Cross-session messaging (`@mention` → `SendMessage`) and forked-subagent dispatch reaching first-class, on-by-default status in the vendor's own CLI validates these as mainstream agent-orchestration primitives, not fleet-specific patterns — useful as an external reference point when explaining or defending this fleet's own orchestration design.

## Key quotes (fair use — short)
> "Starting on August 14, new sessions on Pro, Max, and Team plans will run in auto mode." — Anthropic, official blog, Aug 7 2026
> "Subagent forking is now on by default: a `subagent_type: "fork"` subagent inherits the full conversation and prompt cache." — Claude Code CHANGELOG, v2.1.232, Aug 13 2026
> "Todo/task-tracking tools (...) are no longer available on Opus 4.8, Sonnet 5, Fable 5, Mythos 5, and newer models." — Claude Code CHANGELOG, v2.1.233, Aug 14 2026

## Applicability
- **fleet-eng** — the auto-mode safety data is a direct external benchmark for evaluating this fleet's own permission-mode defaults; the todo-tools default-surface removal is an immediate compatibility check needed for any fleet session running on Opus 4.8/Sonnet 5/Fable 5/Mythos 5+ that depends on TaskCreate/TodoWrite being present by default; subagent-forking and cross-session `@mention`→`SendMessage` reaching vendor-default status validates the fleet's existing orchestration primitives against the reference implementation.
- **synthex** — the Dreams API `output_behavior` addition (new-store vs. update-in-place) is relevant if content-pipeline agents ever adopt Managed Agents' memory/Dreams feature for cross-session content-state persistence.

## Links & further reading
- [Auto mode default in Claude Code — official blog](https://claude.com/blog/auto-mode-default-in-claude-code)
- [Claude Code CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
- [claude-agent-sdk-python CHANGELOG](https://github.com/anthropics/claude-agent-sdk-python/blob/main/CHANGELOG.md)
- [claude-agent-sdk-typescript CHANGELOG](https://github.com/anthropics/claude-agent-sdk-typescript/blob/main/CHANGELOG.md)
- [anthropic-sdk-typescript CHANGELOG](https://github.com/anthropics/anthropic-sdk-typescript/blob/main/CHANGELOG.md)
- [anthropic-sdk-python CHANGELOG](https://github.com/anthropics/anthropic-sdk-python/blob/main/CHANGELOG.md)
- Related: [[knowledge/agent-engineering/anthropic-managed-agents-budgets-advisor-data-residency-aug-2026]]
- Related: [[knowledge/agent-engineering/claude-agent-sdk-hooks-lifecycle-docs]]
- Related: [[knowledge/ai-llm/anthropic-claude-platform-aug-2026-watermarking-pricing]]
