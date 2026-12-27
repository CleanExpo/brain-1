---
title: "Anthropic Platform & Claude Code, Dec 18–24 2026: Resumable Messages Beta, Claude Tag API Credentials, Usage/Cost Reports Can Return null, Claude Code 2.1.354 Ships sandbox.filesystem.ask & Connector File Transfer"
slug: anthropic-platform-dec-2026-claude-tag-resumable-messages-2-1-354
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/api"
published: 2026-12-22
retrieved: 2026-12-27
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, claude-api, claude-code, resumable-messages, claude-tag, usage-analytics, sandbox, connectors, thinking-titles, model-defaults]
status: verified
---

# Anthropic Platform & Claude Code, Dec 18–24 2026: Resumable Messages Beta, Claude Tag API Credentials, Usage/Cost Reports Can Return null, Claude Code 2.1.354 Ships sandbox.filesystem.ask & Connector File Transfer

> **Source:** Anthropic · official API release notes + Claude Code changelog, direct-fetched · [Claude API release notes](https://platform.claude.com/docs/en/release-notes/api) · [Claude Code changelog](https://code.claude.com/docs/en/changelog) · retrieved 2026-12-27
> **Evidence grade:** A2 — both sources are official Anthropic documentation, direct-fetched.

## Why this matters
In the same week as the Opus 5.6/Sonnet 5.6 model launch (covered separately), Anthropic's API release notes add a long-requested capability (Resumable Messages beta — continuing a response that stopped at `max_tokens` or timeout) and a billing-integrity warning (enterprise usage/cost reports can now return `null` for `model`/`product`/`context_window` on historical data, and show costs that rise mid-month before settling). Claude Code 2.1.354, shipped the same day as the model launch, is the release that actually rolls Opus/Sonnet 5.6 out as the new Claude Code defaults and adds a sandboxed-filesystem permission primitive.

## Key claims
### Claude API / platform (platform.claude.com/docs/en/release-notes/api)
- **Resumable Messages reached beta (Dec 22), header `resumption-2026-10-08`.** A response that stops at `max_tokens`, at the server timeout, or with `pause_turn` can return a resumption token; the client sends the completed blocks back with that token and Claude continues the same response instead of starting over — Anthropic, official docs (A2).
- **Claude Tag API can manage credentials and allowed/blocked domains (beta, Dec 22),** header `experimental-claude-tag-2026-10-21`, for Enterprise organizations; Enterprise Admin API keys need the `write:claude_tag` scope — Anthropic, official docs (A2).
- **Enterprise cost/usage reports can now return `null` for `model`, `product`, and `context_window` (Dec 22)** on data from Nov 1, 2026 (UTC) onward, in both the Usage and Cost Analytics API and the Claude Enterprise Analytics API — any integration that assumes these fields are always populated must be updated to accept `null` — Anthropic, official docs (A2).
- **The same reports now show costs appearing during the month, before it closes (Dec 22).** These aren't new charges, but Anthropic warns that previously-saved November/December 2026 totals may read lower than the true figure — any saved report for those months should be re-requested and replaced, not trusted as final — Anthropic, official docs (A2).
- **Thinking titles reached beta (Dec 21)** on Claude 4 and later models: set `thinking.display` to `"titles"` on a streaming request with header `thinking-display-titles-2026-12-01` to get short labels for a thinking block instead of (or alongside) the full summary — Anthropic, official docs (A2).
- **Claude Academy enrollment data exposed via Admin API (Dec 21).** Enterprise organizations can read course enrollments and completion status/dates through the Admin API with an Enterprise Admin API key holding the `read:academy` scope; not available with HIPAA readiness enabled — Anthropic, official docs (A2).
- **Fast mode extended to Opus 5.6 on Claude Models on Google Cloud (Dec 21),** both Anthropic-managed and Google-managed modes; set `speed: "fast"` for faster output at premium pricing — Anthropic, official docs (A2).

### Claude Code (code.claude.com/docs/en/changelog)
- **2.1.354 (Dec 21) — same-day release as the Opus 5.6/Sonnet 5.6 model launch.** Made Opus 5.6 and Sonnet 5.6 the default Opus/Sonnet models on most plans and providers; moved existing Opus 5.5/Sonnet 5.5 account picks to 5.6 and set default `effort` to `medium` on the 5.6 models; changed the default Opus to one that requires data retention unless the org is confirmed for zero data retention; updated `sonnet` on Vertex/Bedrock regions and several cloud-provider defaults to the 5.6 models — Anthropic, official docs (A2).
- **2.1.354 added sending local files to connectors that support it, and saving files that connectors offer**, with connector-saved files landing in `~/.claude/projects/connector-downloads` — Anthropic, official docs (A2).
- **2.1.354 added `sandbox.filesystem.ask`**, a new permission primitive for paths that a sandboxed command cannot open until the user explicitly allows them — Anthropic, official docs (A2).
- **2.1.354 reverted the `SubagentStop` hook change shipped in 2.1.353** back to its prior behavior; teams that need the 2.1.353 behavior are directed to use a `PreToolUse` hook on `StructuredOutput` instead — Anthropic, official docs (A2). This is a direct reversal within one release cycle and should be treated as a signal to re-test any `SubagentStop`-hook-dependent automation after upgrading.
- **2.1.353 (Dec 18) added retirement warnings for Claude Opus 4.1** and moved MCP-server-hosted Skills to general availability — both already noted in last week's Academy page on the Dec 14–18 Anthropic release window; not re-detailed here.
- **2.1.355–2.1.357 (Dec 22–23) and 2.1.358 (Dec 24) were maintenance releases** (bug fixes/reliability improvements), except 2.1.358 which also changed Windows auto mode to inspect an `rm -rf` target on Git Bash directly (e.g. `cd out && rm -rf *`) rather than asking or refusing outright — Anthropic, official docs (A2).

## Durable principles (the teaching)
1. A usage/cost analytics field going from "always populated" to "sometimes `null`" on historical data is a silent breaking change for any downstream dashboard or billing reconciliation job — this class of change (adding nullability to a previously-guaranteed field) needs the same defensive-parsing treatment as a type change, and vendors may not flag it as "breaking" even though consumers must.
2. "Costs may appear and then be revised during the billing period" means any automated cost-tracking pipeline must treat mid-month analytics reads as provisional and re-pull before treating a month's total as final — caching a mid-month total as though it were closed-period data will systematically understate spend.
3. A hook-behavior change reverted in the very next release (here, `SubagentStop` in 2.1.353 → reverted in 2.1.354) is evidence that hook-dependent automation should pin a tested Claude Code version range rather than auto-upgrading on every release, and should include a smoke test for hook firing/ordering in CI.
4. When a model launch (Opus/Sonnet 5.6) and the client that defaults to it (Claude Code 2.1.354) ship the same day, check the client changelog as carefully as the model's own announcement — the client release is where default-model migration behavior, retention-requirement propagation, and effort-level defaults for existing users actually land.

## Key quotes (fair use — short)
> "With a response that stops because it hits the max_tokens limit, hits the server's timeout, or ends with the pause_turn stop reason, you can now get a token to resume it." — Claude API release notes, Resumable Messages, 2026-12-22
> "model, product, and context_window can now be null for data from November 1, 2026 (UTC) onward." — Claude API release notes, 2026-12-22
> "Reverted the SubagentStop hook change from 2.1.353. Use a PreToolUse hook on StructuredOutput instead." — Claude Code changelog, 2.1.354, 2026-12-21

## Applicability
- **fleet-eng** — update any Usage/Cost Analytics or Claude Enterprise Analytics consumer to tolerate `null` on `model`/`product`/`context_window`, and re-pull (don't trust cached) any November/December 2026 monthly total; re-test `SubagentStop`-hook automation after upgrading past Claude Code 2.1.353, and migrate to the `PreToolUse`/`StructuredOutput` pattern if relying on the old behavior; audit any sandboxed command pipeline for paths that now need `sandbox.filesystem.ask` approval.
- **synthex** — Resumable Messages (beta) is directly relevant to any long-running generation workflow that previously had to restart from scratch on a `max_tokens`/timeout cutoff; evaluate adopting the `resumption-2026-10-08` beta header where long completions are common.

## Links & further reading
- [Claude API release notes](https://platform.claude.com/docs/en/release-notes/api)
- [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- Related: [[knowledge/ai-llm/anthropic-claude-opus-5-6-sonnet-5-6-launch]]
- Related: [[knowledge/agent-engineering/anthropic-platform-dec-2026-rust-sdk-plugins-ga-mcp-images-tls]]
