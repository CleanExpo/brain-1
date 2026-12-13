---
title: "Anthropic Platform, Dec 8–11 2026: Async Tools on the Messages API & Managed Agents, Permission Policies for Custom Tools, Workload Authorization Grants"
slug: anthropic-platform-dec-2026-async-tools-permission-policies-workload-auth
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/api"
published: 2026-12-09
retrieved: 2026-12-13
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, claude, async-tools, messages-api, managed-agents, permission-policies, workload-authorization, mcp, tool-use]
status: verified
---

# Anthropic Platform, Dec 8–11 2026: Async Tools on the Messages API & Managed Agents, Permission Policies for Custom Tools, Workload Authorization Grants

> **Source:** Anthropic · Claude Platform release notes (direct-fetched) · [platform.claude.com/docs/en/release-notes/api](https://platform.claude.com/docs/en/release-notes/api) · retrieved 2026-12-13
> **Evidence grade:** A2 — official provider documentation, fetched directly. No entries were found for Dec 6, 7, 12 or 13, 2026 on this page as of retrieval. Several same-window items (Centralized Management GA, Security center GA, IP allowlist/Connectors-API Admin API access, Microsoft Purview labels, OpenTelemetry batch spans, Compliance API project deletion, Admin API project tags) are Enterprise/compliance console plumbing, not model/inference/tokenization/pricing or general-purpose API/SDK changes, and are out of scope for this page — same bar as prior weeks' entries.

## Why this matters
This is the first window in this Academy's tracking where Anthropic ships a genuinely new tool-use execution pattern — async tools, where Claude can keep working while a slow tool call runs in the background rather than blocking the turn on it — alongside two access-control primitives (custom-tool permission policies, workload authorization grants) that change how a fleet should gate and identify agent tool calls, both for the direct Messages API and for Claude Managed Agents.

## Key claims
- **Async tools on the Messages API (Dec 9, beta).** An application can respond to a slow tool call immediately with a `tool_result` block whose `status` is `"running"`; Claude continues working and the application sends the real result once ready. A new wait-tool type, declared in `tools`, is what Claude calls when it has nothing else to do until a pending result arrives. Support is queryable via `capabilities.async_tools.supported` on the Models API; the latest SDK is needed for the new types — Anthropic, Claude Platform release notes (A2).
- **Async tools in Claude Managed Agents (Dec 9, beta).** Enabled per-session by setting `async_tools` to `{"type": "enabled"}` at session creation; lets the agent keep working and keep responding to messages while its own tool calls run, which changes how a client must answer tool calls — Anthropic, Claude Platform release notes (A2).
- **Permission policies for custom tools in Claude Managed Agents (Dec 9, beta).** Custom tools now take a permission policy: `auto` has the server check each call automatically; `always_ask` requires approval of each call. API responses now surface `always_allow` on custom tools that carry no explicit policy — a behavioural default that existing integrations should check, and Anthropic flags updating the `ant` CLI before the next `ant apply` — Anthropic, Claude Platform release notes (A2).
- **Workload authorization grants, self-hosted Managed Agents (Dec 9, beta).** A server can obtain an OAuth access token per agent as part of that agent's identity, instead of supplying a token itself, letting agents call MCP servers protected by an authorization server — Anthropic, Claude Platform release notes (A2).
- **Workload authorization grants, Claude Managed Agents (Dec 8, beta).** The hosted equivalent: an agent can call an OAuth-protected MCP server as itself with no secret the operator must store; access is by request only — Anthropic, Claude Platform release notes (A2).
- **Pause an agent, self-hosted Managed Agents (Dec 9).** One request interrupts an agent's running sessions and refuses new work until unpaused; some in-flight work can continue during a pause — Anthropic, Claude Platform release notes (A2).

## Durable principles (the teaching)
1. Async tools formalise a third tool-result state (`"running"`, alongside the implicit immediate-result and error paths) with a dedicated wait-tool type for the model to call when blocked — any client-side tool-execution loop built assuming a tool call always resolves synchronously within the turn needs an explicit `status` branch before relying on this, and should check `capabilities.async_tools.supported` rather than assuming availability.
2. Permission policies on custom tools (`auto` vs `always_ask`) default to `always_allow` when unset, which is a looser default than either explicit policy — any fleet creating custom tools on Managed Agents before this policy field existed should explicitly set a policy rather than rely on the implicit default once it starts appearing in API responses.
3. Workload authorization grants decouple "the agent has an identity an OAuth-protected MCP server can authenticate" from "the operator holds and injects a bearer token" — this is the same identity-delegation direction already seen in OpenAI's workload-identity-federation and delegation features tracked elsewhere in this Academy; expect MCP-server-side auth configuration, not client-side secret storage, to become the norm for agent-to-MCP calls on both platforms.

## Key quotes (fair use — short)
> "Your application can answer a slow tool call immediately with a tool_result block whose status is 'running'. Claude keeps working, and you send the real result when it is ready." — Anthropic, Claude Platform release notes, Dec 9 2026
> "`auto` has the server check each call, and `always_ask` has you approve each one." — Anthropic, Claude Platform release notes, Dec 9 2026

## Applicability
- **fleet-eng** — before adopting async tools, confirm `capabilities.async_tools.supported` for the target model and update the SDK; any Managed Agents fleet exposing custom tools should set an explicit permission policy now rather than depend on the `always_allow` default. If any self-hosted or hosted Managed Agents workflow currently injects its own MCP bearer tokens, evaluate migrating to workload authorization grants to remove that stored secret.
- **synthex** — relevant only where synthex (or a sibling product) runs long-latency tool calls inside an agent turn (async tools) or calls MCP servers from a Managed Agents session (workload authorization grants); not applicable to a workflow using only synchronous, immediate-result tools.

## Links & further reading
- [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/api)
- [API support for async tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools#availability-feature-support)
- [Custom tools — permission policies](https://platform.claude.com/docs/en/managed-agents/permission-policies#custom-tools)
- [Workload authorization grants (self-hosted)](https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants)
- Related: [[knowledge/agent-engineering/anthropic-platform-dec-2026-sonnet-4-5-retirement-managed-agents-bedrock-terraform]]
- Related: [[knowledge/agent-engineering/openai-agents-api-dec-2026-responses-healthcare-watermarking-cyber-access]]
