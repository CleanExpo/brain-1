---
type: wiki
updated: 2026-10-24
sources: [https://github.com/anthropics/claude-agent-sdk-python/blob/main/CHANGELOG.md, https://github.com/anthropics/claude-agent-sdk-typescript/blob/main/CHANGELOG.md, https://code.claude.com/docs/en/agent-sdk/overview]
---

# Agent SDK release notes, 2026-06-01 to 2026-10-24

The Agent SDK (Python 0.2.174, TypeScript 0.3.310 at 2026-10-24) bundles the Claude Code CLI, so most releases only say "updated to CLI 2.1.xxx". Real SDK-level additions below. Dates come from GitHub releases. Docs map (from https://code.claude.com/docs/llms.txt): overview, sessions, session storage, structured outputs, custom tools, MCP, tool search, subagents, skills, plugins, permissions, hooks, file checkpointing, cost tracking, OpenTelemetry observability, hosting, secure deployment. Companion: [[claude-code-changelog]].

## Python (https://github.com/anthropics/claude-agent-sdk-python/blob/main/CHANGELOG.md)

- 0.2.166 (2026-10-14): typed hook output classes and missing hook input fields.
- 0.2.158 (2026-09-23): `verbatim_prompts` option delivers prompts exactly as written (no `@path` expansion, no slash dispatch).
- 0.2.153 (2026-09-15): `snapshot` field on system prompt presets and a custom system prompt type (stable system prompt for cache hits).
- 0.2.140 (2026-08-18): `forward_subagent_text` forwards sub-agent text and thinking as messages.
- 0.2.137 (2026-08-12): `origin` field on user and result messages says why a turn ran.
- 0.2.111 (2026-07-06): runtime warning when `can_use_tool` is shadowed by `allowed_tools` or bypass permissions.
- Earlier but relevant, version dates not exposed by the changelog: `exclude_dynamic_sections` (cross-user prompt cache hits), `task_budget`, `max_budget_usd`, `effort`, `fallback model`, session store and session forking helpers, file checkpointing and `rewind_files`.

## TypeScript (https://github.com/anthropics/claude-agent-sdk-typescript/blob/main/CHANGELOG.md)

- 0.3.307 (2026-10-21): scheduled-wakeup lifecycle fields; browser SDK dialog kinds.
- 0.3.305 (2026-10-20): `get_usage` returns recommendations and fixes.
- 0.3.301 (2026-10-15): per-tool permission policies (`always_ask` / `always_deny`) on in-process MCP servers; `addPlugins` to a running session.
- 0.3.296 (2026-10-09): `autoCompactWindow` per sub-agent definition.
- 0.3.292 (2026-10-06): sub-agent ids, parent task ids, and run ids on task events so hosts can draw agent trees.
- 0.3.290 (2026-10-05): WebFetch `offset` for long pages.
- 0.3.285 (2026-09-29): `allowedProviders` setting.
- 0.3.282 (2026-09-24): smaller `@anthropic-ai/claude-agent-sdk/core` entry point; `prewarm()` starts a Claude process before the session is known.
- 0.3.280 (2026-09-22): `verbatimPrompts`; MCP Apps `ui://` resources readable.
- 0.3.273 (2026-09-15): `usage_report` on assistant messages (session totals, plan usage rows).
- 0.3.259 (2026-09-02): `permissionPrompts: 'none'` auto-denies prompts when nobody can answer.
- 0.3.257 (2026-09-01): `thinkingTokens` in model usage; lighter `getContextUsage({detail:'summary'})`.
- 0.3.246 (2026-08-25): `modelUsage[*].costBasis` and `perTaskStopAffordance` (interrupt only the current turn).
- 0.3.224 (2026-08-07): cross-session message settings; plugin install from a zip archive; sandbox credential-masking fields.
- 0.3.219 (2026-07-24): `fast_mode_disabled_reason`, `DirectoryAdded` hook, `sandbox.network.strictAllowlist`.
- 0.3.206 (2026-07-10): `command_lifecycle` frames report each message's state (queued, started, completed).
- 0.3.204 (2026-07-08): new `terminal_reason` values (`api_error`, `budget_exhausted`, `structured_output_retry_exhausted`) so failures are classified.
- 0.3.199 (2026-07-02): `mode:"mask"` credential injection into sandboxed commands.

## Platform side (Agent SDK adjacent)

Managed Agents (server-hosted agents) moved fast: scheduled deployments, dynamic workflows, advisor, session budgets, `auto` permission policy, `ant apply`. See [[api-release-notes]] and the older [[claude-managed-agents-overview-2026-07-15-ingest]].
