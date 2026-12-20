---
title: "Anthropic Platform & Claude Code, Dec 14–18 2026: Rust SDK Public Beta, Plugins API GA, MCP Connector Images, TLS P-384 Requirement, Terraform Breaking Changes, Auto-Compact Cut to 500K on Sonnet 5.5/Haiku 5.5, Opus 4.1 Retirement Dates"
slug: anthropic-platform-dec-2026-rust-sdk-plugins-ga-mcp-images-tls
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/api"
published: 2026-12-14
retrieved: 2026-12-20
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, claude-api, rust-sdk, plugins-api, mcp, tls, terraform, auto-compact, context-window, model-retirement, claude-code]
status: verified
---

# Anthropic Platform & Claude Code, Dec 14–18 2026: Rust SDK Public Beta, Plugins API GA, MCP Connector Images, TLS P-384 Requirement, Terraform Breaking Changes, Auto-Compact Cut to 500K on Sonnet 5.5/Haiku 5.5, Opus 4.1 Retirement Dates

> **Source:** Anthropic · official API release notes (direct-fetched) + Claude Code changelog (direct-fetched) · [Claude API release notes](https://platform.claude.com/docs/en/release-notes/api) · [Claude Code changelog](https://code.claude.com/docs/en/changelog) · retrieved 2026-12-20
> **Evidence grade:** A2 — both sources are official Anthropic documentation, direct-fetched; no independent reporting was needed to corroborate existence or dates.

## Why this matters
This cycle's Anthropic release notes (Dec 14–18) add a new official first-party SDK (Rust), move two beta APIs to general availability (Plugins API, OpenTelemetry export), and change two client-facing operational requirements (TLS certificate algorithm, Terraform provider argument types) that can break existing integrations. The same window's Claude Code changelog separately cuts the effective context-management window for third-party-provider Claude Desktop sessions on Sonnet 5.5/Haiku 5.5 and sets firm retirement dates for Claude Opus 4.1 — both relevant to any fleet still pinning to that model or relying on the prior auto-compact size.

## Key claims
### Anthropic API / platform (platform.claude.com/docs/en/release-notes/api)
- **Rust SDK launched in public beta (Dec 16).** Typed requests/responses, streaming, structured outputs, retries, pagination and OpenTelemetry tracing; installable via `cargo add anthropic` from crates.io. Works with Bedrock, Claude Platform on AWS, Claude Models on Google Cloud, and Microsoft Foundry. **Pre-1.0: minor releases can include breaking changes** — Anthropic, official docs (A2).
- **Plugins API out of beta (Dec 14).** No longer requires the `ce-plugins-2026-09-01` beta header; a request without the header must include a valid `anthropic-version` header. `content_scan.reason` values now use underscores instead of hyphens (e.g. `credential_exposure`) — a breaking format change for code that parses this field — Anthropic, official docs (A2).
- **OpenTelemetry export out of beta (Dec 16);** the telemetry-destinations API no longer requires the `telemetry-destinations-2026-08-11` beta header — Anthropic, official docs (A2).
- **MCP connector images launched in beta (Dec 18), `mcp-client-2026-11-21` beta header.** Claude can now receive images that an MCP tool returns, surfaced in the `mcp_tool_result` block — Anthropic, official docs (A2).
- **TLS certificates for the Claude API, Console and claude.ai are moving to P-384 keys (Dec 18).** Clients pinning certificates must check their pins; TLS 1.2-without-P-384 clients should enable TLS 1.3; **the Claude API will require TLS 1.3 in the future** — Anthropic, official docs (A2).
- **Terraform provider breaking changes (Dec 15):** some arguments/attributes changed from strings to objects. Setting one as a string now stops `terraform plan`; comparing one against a string silently gives no error and can cause unintended resource changes — Anthropic, official docs (A2).
- **Sign-in with Claude launched in beta (Dec 16);** Console apps can be created for it without requesting access, testable with up to 10 users before publish review — Anthropic, official docs (A2).
- **Enterprise Frontier Safeguards (EFS) can now be offered by approved platforms to their own customers, in beta (Dec 17)** — Anthropic, official docs (A2).
- **API tracing expanded (Dec 15–16)** to cover: the advisor tool's model calls, Managed Agents session compactions (model/token usage now on the compaction span, not elsewhere), Claude Models on Google Cloud, the OpenAI-compatible `/v1/chat/completions` endpoint, and MCP server requests/notifications (`initialize`, `tools/list`, `tools/call`) — Anthropic, official docs (A2).
- **Usage and Cost Analytics API can break down spend by custom tag (e.g. cost code) across projects and sessions, beta for eligible Enterprise orgs (Dec 16)** — Anthropic, official docs (A2).
- **Claude API started rejecting more calls from Managed Agents sandboxes with `limited` network access (Dec 15),** e.g. calls using another organization's API key/token, rolling out in stages — Anthropic, official docs (A2).
- **Git-synced plugin updates can now wait for content scan while members keep their current version, rolling out gradually (Dec 18)** — Anthropic, official docs (A2).
- **MCP tunnels reached general availability on Claude Enterprise (Dec 16),** letting Claude reach MCP servers inside a private network with no inbound firewall ports opened; access is still requested through an Anthropic account team, an org's own infrastructure team runs the tunnel software, and the feature is not available to HIPAA-ready organizations. Research-preview tunnels (from a May 19, 2026 beta) continue to work but do not migrate automatically — Anthropic, official changelog (A2, direct-fetched).

### Claude Code (code.claude.com/docs/en/changelog, versions 2.1.347–2.1.353)
- **Auto-compact window on Claude Desktop's Claude tab (third-party providers) cut to 500K tokens on Sonnet 5.5 and Haiku 5.5, down from 1M (2.1.352, Dec 17);** admins can restore a different size via `autoCompactWindow` — Anthropic, official docs (A2). This changes effective usable context before auto-compaction fires, not the underlying model's context window.
- **Fast mode (`/fast`) added for Claude Models on Google Cloud (Anthropic managed), for Opus 5.5 and the newest Fable, except in Claude Desktop (2.1.352, Dec 17);** falls back to standard speed if refused — Anthropic, official docs (A2).
- **Claude Opus 4.1 retirement dates confirmed: retires on Bedrock Jan 8, 2027; already retired on Vertex Sept 14, 2026 (2.1.353, Dec 18)** — Anthropic, official docs (A2).
- **Skills from MCP servers reached general availability (2.1.353, Dec 18),** after beta status noted in the 2.1.347 (Dec 14) entry — Anthropic, official docs (A2).
- **Default concurrent-subagent limit raised from 20 to 64 (or 32 on ≤4GB memory) (2.1.349, Dec 16);** configurable via `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` — Anthropic, official docs (A2).

## Durable principles (the teaching)
1. Anthropic's effective context-management window (auto-compact threshold) for a given model is a Claude Code/client-side setting, not a fixed property of the model's published context window — the same model (Sonnet 5.5, Haiku 5.5) can have different auto-compact thresholds depending on provider surface (here, 500K specifically for third-party-provider Claude Desktop sessions), and that threshold can change independently of the model's API context-window spec.
2. A model's retirement is typically staggered by platform (Vertex before Bedrock, as seen for Opus 4.1) rather than simultaneous across all hosting platforms — check the specific platform's retirement date before assuming a model is still available there.
3. When an API moves a capability out of beta, check the field-format change alongside the beta-header removal: the Plugins API GA (Dec 14) changed `content_scan.reason` value formatting (hyphens → underscores) in the same release that dropped the beta-header requirement, a breaking change easy to miss if only the header requirement is checked.
4. A client certificate/TLS-algorithm migration (P-384, Dec 18) that is framed as "most clients need no changes" still carries a forward-looking breaking requirement ("will require TLS 1.3 in the future") — treat such notices as a deadline to schedule, not just informational.

## Key quotes (fair use — short)
> "MCP tunnels ... generally available on Claude Enterprise." — Claude changelog, 2026-12-16
> "We've launched the Rust SDK in public beta. ... Until version 1.0, minor releases can include breaking changes." — Claude API release notes, 2026-12-16
> "The TLS certificates for the Claude API, Claude Console, and claude.ai are changing to P-384 keys. ... The Claude API will require TLS 1.3 in the future." — Claude API release notes, 2026-12-18
> "Added retirement warnings for Claude Opus 4.1, which retires on Bedrock on January 8, 2027 and was retired on Vertex on September 14, 2026." — Claude Code changelog, 2.1.353, 2026-12-18

## Applicability
- **fleet-eng** — audit any pipeline that pins certificates against the Claude API/Console/claude.ai before the P-384 migration completes; check Terraform provider state for any argument recently changed from string to object before the next `terraform plan`; if any workload still targets Opus 4.1 on Bedrock, migrate before Jan 8, 2027; if a Claude Desktop session on a third-party provider runs Sonnet 5.5/Haiku 5.5 with long context, confirm whether the 500K auto-compact cut affects it and set `autoCompactWindow` if not.
- **synthex** — MCP connector images (beta) are relevant to any tool-use workflow where an MCP tool returns images; Rust SDK public beta is relevant only if a Rust-based integration is planned, and should be treated as pre-1.0/breaking-change-prone until it stabilises.

## Links & further reading
- [Claude API release notes](https://platform.claude.com/docs/en/release-notes/api)
- [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- [MCP tunnels — now generally available on Claude Enterprise](https://claude.com/changelog/mcp-tunnels-is-generally-available)
- Related: [[knowledge/agent-engineering/anthropic-platform-dec-2026-async-tools-permission-policies-workload-auth]]
- Related: [[knowledge/agent-engineering/claude-code-auto-mode-default-and-agent-sdk-updates-aug-2026]]
