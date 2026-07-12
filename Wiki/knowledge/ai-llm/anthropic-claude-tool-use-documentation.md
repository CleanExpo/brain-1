---
title: "Tool Use with Claude (Function Calling / Structured Tool Use)"
slug: anthropic-claude-tool-use-documentation
domain: ai-llm
subtopic: agents
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview"
published: 2024
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex, restoreassist]
tags: [function-calling, tool-use, structured-output, agents, anthropic, schema]
status: verified
---

# Tool Use with Claude (Function Calling / Structured Tool Use)

> **Source:** Anthropic · documentation · [link](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) · retrieved 2026-07-12
> **Evidence grade:** B2 — authoritative first-party API reference and engineering guidance from the model vendor; canonical description of how structured tool use/function calling actually executes for Claude models.

## Why this matters
This is the ground-truth mechanical description of how every tool call this fleet agent makes actually works under the hood — the `tool_use`/`tool_result` block cycle, client vs. server tool execution location, and schema-conformance guarantees (`strict: true`). It underwrites correct expectations about tool-call reliability, cost, and failure modes.

## Key claims
- **Tools are functions Claude decides to call.** Claude determines when to call a tool based on the user's request and the tool's description, then returns a structured call your application (or Anthropic) executes — *"Tool use with Claude" overview*.
- **Client tools vs. server tools split by execution location.** Client tools (user-defined, plus Anthropic-schema tools like `bash`/`text_editor`) run in the caller's application; server tools (`web_search`, `web_fetch`, `code_execution`, `tool_search`) run on Anthropic's infrastructure and return results directly — *"How tool use works"*.
- **The round trip is `tool_use` → execute → `tool_result`.** Claude responds with `stop_reason: "tool_use"` and one or more `tool_use` blocks; the caller executes and sends back a `tool_result` block to continue the conversation — *"How tool use works"*.
- **`tool_choice` steers triggering behavior.** Default `auto` lets Claude decide; prompting or `tool_choice` settings can force, discourage, or require tool calls — *"When Claude uses tools"*.
- **`strict: true` guarantees schema conformance.** Custom tool definitions can opt into strict mode so tool calls always match the declared `input_schema` exactly — *"Strict tool use" tip*.
- **Missing required parameters can be inferred, not guaranteed asked-for.** More capable models (Opus) are more likely to ask for a missing required parameter; less capable models may silently infer a plausible value — *"When required parameters are missing"*.
- **Tool definitions consume tokens.** Tool schemas, `tool_use` blocks, and `tool_result` blocks are all billed as input/output tokens, with a per-model base system-prompt token cost for enabling tool use at all — *"Pricing"*.
- **MCP connector builds on this same tool-use mechanism.** Remote MCP servers are exposed to Claude through the same tool-use interface via the MCP connector, unifying custom tools and MCP-provided tools under one calling convention — *"How tool use works", cross-reference*.

## Durable principles (the teaching)
1. Structured tool use is fundamentally a schema-constrained function call negotiated through explicit protocol blocks (`tool_use`/`tool_result`), not free-text parsing — reliability comes from the schema, not the prompt.
2. Where a tool executes (client vs. server) is an architectural choice with cost, latency, and control implications, and should be chosen deliberately per tool.
3. Ambiguous or underspecified user requests can produce silently-inferred tool arguments — do not assume Claude will always ask before guessing a parameter value.
4. Every additional tool exposed to a model has a real token cost even before it's called — supporting the fleet's deferred-tool-loading pattern (ToolSearch) as a genuine efficiency measure, not just an interface convenience.

## Key quotes (fair use — short)
> "Tool use lets Claude call functions that you define or that Anthropic provides... It then returns a structured call that your application executes (client tools) or that Anthropic executes (server tools)." — "Tool use with Claude" overview

## Applicability
- **Fleet engineering** — Grounds correct mental models for every custom and MCP tool call this agent makes: expect a `tool_use`/`tool_result` cycle, prefer `strict: true`-equivalent schema discipline when designing new tools, and account for the per-tool token overhead when deciding how many tools to keep loaded at once.
- **RestoreAssist / Synthex** — Directly applicable when building Claude-backed features (report drafting, scope tools, Margot's tool suite) that call structured functions — informs schema design, required-parameter handling, and cost estimation for tool-heavy request flows.

## Links & further reading
- [Tool use with Claude — overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector)
