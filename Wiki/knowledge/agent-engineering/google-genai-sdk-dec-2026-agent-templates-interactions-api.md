---
title: "Google python-genai SDK v3.7.0 (Dec 2 2026): Agent Templates, Interactions API SystemInputStep, Server-Side Tool Invocations"
slug: google-genai-sdk-dec-2026-agent-templates-interactions-api
domain: agent-engineering
subtopic: inference-and-serving
source_type: documentation
institution: "Google DeepMind"
authors: ["Google DeepMind"]
url: "https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md"
published: 2026-12-02
retrieved: 2026-12-06
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [google-genai-sdk, python-genai, agent-templates, interactions-api, server-side-tools, sdk-changelog]
status: verified
---

# Google python-genai SDK v3.7.0 (Dec 2 2026): Agent Templates, Interactions API SystemInputStep, Server-Side Tool Invocations

> **Source:** Google DeepMind · official `python-genai` SDK changelog, direct-fetched · [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md) · retrieved 2026-12-06. `ai.google.dev`, `blog.google`, and `deepmind.google` were unreachable from this environment this cycle (DNS failure) — the same recurring pattern logged every prior week since this Academy's weekly sweep began — so this page relies solely on the SDK changelog; no Google blog wording is quoted. No version entries were found dated between v3.6.1 (Nov 18, 2026) and v3.7.0 (Dec 2, 2026) — v3.7.0 is the only release in this cycle's Nov 28–Dec 6 window.
> **Evidence grade:** A2-equivalent — direct-fetched SDK changelog, treated as authoritative for version numbers, dates, and feature names.

## Why this matters
A single release, v3.7.0, adds Agent Templates as a new first-class SDK surface and extends the Interactions API (the SDK's renamed successor to the old session/chat naming, logged in this Academy on Nov 22, 2026) with a new input-step type and server-side tool invocation support — plus several reliability fixes relevant to anyone running the SDK's async or MCP-tool paths.

## Key claims
- **Agent Templates added (`client.agents.templates`, `agents.update`).** The SDK gains a dedicated client surface for agent templates, plus an `update` operation for existing agents — Google DeepMind, `python-genai` CHANGELOG.
- **`SystemInputStep` added to the Interactions API.** A new step type for system-level input within an Interactions-API conversation — Google DeepMind, `python-genai` CHANGELOG.
- **Server-side tool invocations supported on the Gemini platform.** Tool calls can now be invoked server-side rather than requiring the client to execute and return each tool call — Google DeepMind, `python-genai` CHANGELOG.
- **`stream_function_call_arguments` added to `GenerationConfig`; `text_normalization` added to `SpeechConfig`.** The first streams function-call arguments incrementally; the second configures text normalization for the Gemini API's speech features — Google DeepMind, `python-genai` CHANGELOG.
- **`Client.is_default_api_version` added**, to detect whether a client is running on an unconfigured (default) API version — Google DeepMind, `python-genai` CHANGELOG.
- **Reliability fixes:** automatic function calling now correctly passes the function-call id to the function response; async `generate_content` no longer deep-copies MCP session tools (previously a performance/correctness issue); deferred Pydantic model builds are now serialized to fix a multithreaded first-use race; aiohttp timeouts and wrapped `google-auth` transport errors now retry under `HttpRetryOptions` — Google DeepMind, `python-genai` CHANGELOG.

## Durable principles (the teaching)
1. "Agent Templates" as a dedicated client namespace (`client.agents.templates`) is Google's version of the reusable-agent-configuration pattern already seen in Anthropic's Claude Managed Agents (versioned agents, environments, skills) and OpenAI's Agents API — expect each major provider's agent-hosting surface to converge toward templated, updatable agent definitions rather than one-off per-call configuration.
2. Server-side tool invocation (the platform executing a tool call itself, rather than round-tripping to the client) shifts latency and trust boundaries: a tool defined for server-side execution needs its own access/credential model on the provider's infrastructure, distinct from a client-side tool that only ever runs in the caller's own environment.
3. The deep-copy-of-MCP-session-tools fix in async `generate_content` is a reminder that MCP tool objects carrying live session state can be expensive or incorrect to copy — any integration passing MCP tools into an async code path should re-test against this fixed version rather than assuming the old copy-based behavior.

## Key quotes (fair use — short)
> "Add Agent Templates (`client.agents.templates`) and `agents.update` to the GenAI SDKs" — Google DeepMind, `python-genai` CHANGELOG, v3.7.0, Dec 2 2026

> "Support server-side tool invocations on the Gemini platform" — Google DeepMind, `python-genai` CHANGELOG, v3.7.0, Dec 2 2026

## Applicability
- **fleet-eng** — if any pipeline passes MCP session tools into async `generate_content`, confirm it is pinned to v3.7.0 or later to pick up the deep-copy fix; evaluate `client.agents.templates` as a replacement for any ad hoc agent-configuration scaffolding.
- **synthex** — Agent Templates and server-side tool invocations are relevant only if synthex (or a sibling product) hosts agent configurations on Google's Gemini platform rather than orchestrating tool calls entirely client-side.

## Links & further reading
- [`python-genai` CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md)
- Related: [[google-genai-sdk-nov-2026-byos-interactions-rename]]
- Related: [[google-genai-sdk-v3-nov-2026-breaking-changes]]
- Related: [[google-gemini-decisions-api-nov-2026]]
