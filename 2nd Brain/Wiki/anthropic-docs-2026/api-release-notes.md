---
type: wiki
updated: 2026-10-24
sources: [https://platform.claude.com/docs/en/release-notes/overview, https://platform.claude.com/docs/en/release-notes/api]
---

# Claude Platform / API release notes, 2026-06-01 to 2026-10-24

Own-words digest of the official Claude Platform release notes (docs.claude.com redirects here). Newest first. Each bullet carries its date; the single source for all bullets is https://platform.claude.com/docs/en/release-notes/overview unless a deeper URL is shown. Model launches and prices are in [[models-and-pricing]]. Claude Code items are in [[claude-code-changelog]].

## October 2026

- 2026-10-22: Claude models on Google Cloud, run by Anthropic (billed through Google Cloud Marketplace, access via Google IAM). Fast mode for Opus 5.5 added there.
- 2026-10-21: New API version `2026-10-21`. New major SDK versions send it by default: Python 2.0.0, TypeScript 1.0.0, C# 13.0.0, Go 2.0.0, Java 3.0.0, PHP 1.0.0, Ruby 2.0.0, `ant` CLI 2.0.0. They carry breaking changes and move from MIT to Apache 2.0. Migration page: https://platform.claude.com/docs/en/api/migration-2026-10-21
- 2026-10-21: User profiles gain `enforcement_status` and `enforcement_actions`, so a platform operator can see if Anthropic restricted one of its end customers.
- 2026-10-20: User profiles launched (`/v1/user_profiles`): tell Anthropic which of your end customers each request is for, so a safety action can hit one customer instead of your whole organisation.
- 2026-10-20: Organisation webhooks (beta, `webhooks-2026-10-07`) for restriction/ban events. Claude Tag API beta (Enterprise, Slack settings). Inference hooks out of beta for Enterprise. Admins can switch web fetch off org-wide and set allowed/blocked domains; Managed Agents `web_fetch`/`web_search` now obey those org settings.
- 2026-10-15: Fast mode for Opus 5.5 is out of research preview, no beta header needed, default rate limits on Start/Build/Scale tiers. Fast mode also on Microsoft Foundry. Models API now reports `capabilities.thinking.types.between_tools`.
- 2026-10-14: OpenTelemetry export (beta): trace Messages API requests and Managed Agents sessions in your observability tool; SDKs emit spans in 7 languages. Managed Agents scheduled deployments reach Claude Platform on AWS.
- 2026-10-09: Managed Agents "dynamic workflows" (beta, `managed-agents-2026-04-01`): an agent can write a program that runs many sub-agents in phases and merges results. Set `multiagent` to `multiagent_20261001` with workflows enabled.
- 2026-10-08: Compliance API additions (unified chats, Claude Docs as Word files).
- 2026-10-07: Sonnet 5.5 cache reads cut from $0.20 to $0.10 per million tokens (5% of base input). Claude Haiku 5.5 launched. Python/TypeScript SDKs gain beta classes for the browser-use and computer-use tools. Claude Max and Team plans now include monthly API credits (claim steps: https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers). Managed Agents `web_fetch` now only fetches URLs already seen in the session (exfiltration guard).
- 2026-10-06 / 10-05 / 10-01: Models API gains `capabilities.server_tools`, `capabilities.thinking.types.disabled`, and a `line` field (group models without parsing IDs). Dreams (research preview) now supports Opus 5.5, Fable 5.1, Sonnet 5.5.

## September 2026

- 2026-09-30: Admin API org/member/key/workspace methods leave beta (use `client.organization`). Sonnet 4.5 (`claude-sonnet-4-5-20250929`) deprecated, retires 2026-11-30; replacement Sonnet 5.5.
- 2026-09-28: Claude Sonnet 5.5 (`claude-sonnet-5-5`) launched. Breaking vs Sonnet 5: to turn off up-front thinking use `thinking: {"type":"between_tools"}`; forced tool use (`tool_choice` any/tool) returns 400; thinking blocks are account-bound; `computer_20251124` not accepted on the API.
- 2026-09-24: Billing resumes for pre-output refusals in the `bio`, `frontier_llm` and `reasoning_extraction` categories. Compliance API tweaks.
- 2026-09-23: Cache diagnostics out of beta: add a `diagnostics` object to a Messages request and the response says why a cache missed. Docs: https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics
- 2026-09-22: Claude Opus 5.5 (`claude-opus-5-5`) launched at $4/$20, 1M context, thinking always on, default effort medium; forced tool use 400s. Fast mode research preview for it. Tools can be defined inside a mid-conversation system message (beta `inline-tools-2026-09-15`), so tools change without breaking the prompt cache.
- 2026-09-14: Compaction on demand (beta `compact-2026-09-04`): API returns a signed `compaction` block summarising a conversation; you choose when, and can keep recent turns verbatim. Thinking-binding controls get a `thinking_mismatch_allowed` log entry.
- 2026-09-10: Managed Agents permission policy `auto` (server judges each tool call: run, deny or ask). `ant beta:sessions connect` attaches a terminal to a Managed Agents session.
- 2026-09-03: `ant apply` (CLI 1.30.0): define agents, environments, skills, memory stores and deployments as files in a repo, review a plan, commit a `claude-lock.json`. Per-message effort changes available on Google Cloud too.
- 2026-09-01: Claude Fable 5.1 and Mythos 5.1 launched; cache reads for them cost 2.5% of base input ($0.25). Per-message effort changes (beta `mid-conversation-output-config-2026-07-01`), turn-scoped system messages (`clear_at: next_user_message`), and `thinking.display: "updates"` (progress notes between tool calls) in beta. Text watermark on Fable 5.1 / Mythos 5.1 output; C2PA credentials on generated media.

## August 2026

- 2026-08-27: SDKs stop sending the Files and Skills beta headers; `client.beta.skills.delete()` now deletes a skill with all versions. Personal keys and service-account keys in the Console.
- 2026-08-26: Admin API in the CLI and all SDKs (beta namespace). Compliance API sessions for Cowork and Claude Code out of beta.
- 2026-08-20: Python SDK 1.0 (HTTP layer moves to httpx2, drops Text Completions and sampling params on Messages). Computer/browser toolsets on Google Cloud.
- 2026-08-19: Computer use tool out of beta as `computer_toolset_20260801` (batch actions, zoom). New browser use tool `browser_toolset_20260801`. Files API out of beta (file expiry via `expires_in_seconds`). Agent Skills and the `/v1/skills` API out of beta. Managed Agents can restrict `web_search`/`web_fetch` domains; self-hosted sandboxes can attach memory stores; Console session viewer redesigned.
- 2026-08-18: Workbench renamed "playground" in the Console.
- 2026-08-11: `anthropic-workspace-id` response header added. Compliance API returns local Claude Code and Cowork session transcripts (Enterprise beta).
- 2026-08-10: Sonnet 5's intro price ($2/$10) becomes the standard price; the planned rise to $3/$15 will not happen.
- 2026-08-07: Managed Agents: hard session budget (`budget_reached`), advisor model in the multiagent roster, `inference_geo` pinning, skills loaded from a mounted GitHub repo.
- 2026-08-05: Inference hooks beta (Enterprise). Claude Opus 4.1 retired.
- 2026-08-03 / 08-01: Compliance API Cowork remote sessions. Dreams supports Opus 5.

## July 2026

- 2026-07-24: Claude Opus 5 (`claude-opus-5`) launched at $5/$25, 1M context. Thinking can only be disabled at effort high or below. Full effort ladder low to max. Mid-conversation tool changes (beta). `fallbacks: "default"` server-side fallback mode (beta `server-side-fallback-2026-07-01`). Fast mode removed for Opus 4.7.
- 2026-07-22: Managed Agents: `effort` on the agent model config, webhooks for environment and memory-store events, seed a session with `initial_events`, optional `version` on agent update, event deltas on thread streams.
- 2026-07-17: Legacy Workbench and the experimental prompt-tool APIs (`generate_prompt`, `improve_prompt`, `templatize_prompt`) to be retired 2026-08-17.
- 2026-07-15: Mid-conversation system messages available on Fable 5, Mythos 5, Opus 4.8 with no beta header.
- 2026-07-14: Admin API user management for Claude Enterprise (beta).
- 2026-07-08: API keys can be given an expiry date.
- 2026-07-02: `agent-memory-2026-07-22` beta header changes how memory lists are ordered and filtered; SDKs send it automatically.
- 2026-07-01: Access to Claude Fable 5 and Mythos 5 restored (see [[research-and-engineering-posts]]).

## June 2026

- 2026-06-30: Claude Sonnet 5 launched at $2/$10. Managed Agents: event deltas, per-session agent overrides, backward pagination, webhooks for agent/deployment lifecycle, vault `injection_location`.
- 2026-06-29: Fast mode removed for Opus 4.6 (silently runs at standard speed).
- 2026-06-26: Rate limits raised across the API; Sonnet and Haiku now match Opus per tier; tiers consolidated to Start, Build, Scale.
- 2026-06-25: Fast mode for Opus 4.7 deprecated (removed 07-24).
- 2026-06-22: MCP tunnels management API moved to `/v1/tunnels` (research preview).
- 2026-06-18: SDK support for `code_execution_20260120` (REPL state, needed for programmatic tool calling).
- 2026-06-15: Claude Sonnet 4 and Opus 4 (May 2025 snapshots) retired.
- 2026-06-11: Code execution `20260521` (discloses the 90 s per-cell limit); web search/fetch `20260318` with `response_inclusion` to drop consumed result blocks.
- 2026-06-09: Claude Fable 5 and Mythos 5 launched (1M context, adaptive thinking only, 30-day retention, new tokenizer ~30% more tokens). Opt-in `fallbacks` parameter (beta). Managed Agents scheduled deployments and env-var vault credentials. Swift package for Apple Foundation Models.
- 2026-06-05: Opus 4.1 deprecation announced (retired 08-05).
- 2026-06-02: Advisor tool gets `max_tokens`. Pre-output refusals no longer billed.
