# Claude Agent SDK: reference notes

Sources: https://code.claude.com/docs/en/agent-sdk/typescript · https://code.claude.com/docs/en/agent-sdk/sessions · https://code.claude.com/docs/en/agent-sdk/subagents · https://code.claude.com/docs/en/agent-sdk/cost-tracking
Fetched: 23/10/2026
What this is for: how the orchestrator launches, resumes, caps and meters one Claude worker per Linear issue from code.

## Shape
- Package: `@anthropic-ai/claude-agent-sdk` (TS) / `claude_agent_sdk` (Python). Same engine as `claude -p`.
- Entry: `query({ prompt, options })` returns an async stream of messages. Python also has `ClaudeSDKClient` (holds the session for you).
- Message types to handle: `system/init` (has `session_id`), `assistant`, `user`, `system/api_retry`, `rate_limit_event`, `result`.

## Options that matter (TS name / Python name)
| Option | Meaning |
|---|---|
| `maxTurns` / `max_turns` | cap on tool round trips; ends with `error_max_turns` |
| `maxBudgetUsd` / `max_budget_usd` | stop when client-side cost estimate hits USD. Can overshoot: leave headroom. Counts only this call's spend, subagents included |
| `resume` | session ID to continue |
| `forkSession` / `fork_session` | with `resume`, branch to a new session ID |
| `continue` / `continue_conversation` | most recent session in the cwd |
| `sessionId` | force a specific UUID (use the Linear issue's run UUID for traceability) |
| `persistSession: false` | TS only; no transcript on disk |
| `agents` | `Record<string, AgentDefinition>` programmatic subagents |
| `hooks` | `Partial<Record<HookEvent, HookCallbackMatcher[]>>` |
| `permissionMode` | `default`, `acceptEdits`, `bypassPermissions`, `plan`, `dontAsk`, `auto` |
| `canUseTool` | callback, only when the permission flow falls through to a prompt |
| `env` | TS replaces the env (spread `process.env`); Python merges |

## Sessions
- Stored at `~/.claude/projects/<encoded-cwd>/<session-id>.jsonl` (cwd with every non-alphanumeric char replaced by `-`).
- "Same machine only: the session file still needs to exist on the current machine." (sessions page). Cross-host: a `sessionStore` / `session_store` adapter, or copy the `.jsonl`, or (recommended for us) pass results as state into a fresh session.
- Helpers: `listSessions()`, `getSessionMessages()`, `getSessionInfo()`, `renameSession()`, `tagSession()` (Python snake_case equivalents). `tagSession` can stamp the Linear issue ID.
- Forking branches the conversation, NOT the filesystem.

## Subagents (AgentDefinition)
Fields: `description` (req), `prompt` (req), `tools`, `disallowedTools`, `model` (`fable|opus|sonnet|haiku|inherit|<id>`), `skills`, `memory`, `mcpServers`, `initialPrompt`, `maxTurns`, `autoCompactWindow`, `background`, `omitClaudeMd`, `effort`, `permissionMode`.
- Invoked via the `Agent` tool (shows as `Task` in `system:init` tools; match both names).
- Default: spawned subagents run in background (`status: "async_launched"`).
- Subagent messages carry `parent_tool_use_id`; TS also `agent_id`.
- Rate-limit errors are never delivered as a subagent's result; background subagent is marked failed.

### Caps on a swarm (SDK >= TS 0.3.219 / Py 0.2.127)
| Limit | Set with | Default | At the limit |
|---|---|---|---|
| Depth | env `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` | 3 | bottom layer cannot spawn |
| Concurrency | env `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | 20 | tool result `Concurrent subagent limit reached` |
| Spend | `maxBudgetUsd` | none | `Budget limit reached`, background subagents stopped, result `error_max_budget_usd` |
For hundreds of agents use the `Workflow` tool (TS SDK >= 0.3.149).

## Result message (exact, TS `SDKResultMessage`)
Common: `type:"result"`, `subtype`, `uuid`, `session_id`, `duration_ms`, `duration_api_ms`, `is_error`, `num_turns`, `stop_reason`, `total_cost_usd`, `usage`, `modelUsage`, `permission_denials`, `terminal_reason?`.
- success adds `result`, `structured_output?`, `api_error_status?`.
- error subtypes: `error_max_turns`, `error_during_execution`, `error_max_budget_usd`, `error_max_structured_output_retries`; adds `errors: string[]`.

`ModelUsage` (per model in `modelUsage`): `inputTokens`, `outputTokens`, `thinkingTokens?`, `cacheReadInputTokens`, `cacheCreationInputTokens`, `webSearchRequests`, `costUSD`, `contextWindow`, `maxOutputTokens`, `canonicalModel?`, `provider?`, `costBasis?` (`list|managed|unknown`).

Cost gotchas (cost-tracking page):
- `usage` EXCLUDES subagents; `total_cost_usd` and `modelUsage` INCLUDE them. Account from `modelUsage`.
- Per-step `output_tokens` on assistant messages is a placeholder; read output from `result`.
- Parallel tool calls share one message `id`: dedupe by id.
- Resumed session results include earlier spend (since v2.1.277): read latest, do not sum.
- `error_during_execution` after a crash may carry zeroed cost fields.
- All costs are client-side estimates, "not authoritative billing data".

## Rate limits visible in the stream (the key one for scheduling)
```ts
type SDKRateLimitEvent = {
  type: "rate_limit_event";
  rate_limit_info: {
    status: "allowed" | "allowed_warning" | "rejected";
    resetsAt?: number; utilization?: number;
    errorCode?: "credits_required";
    canUserPurchaseCredits?: boolean; hasChargeableSavedPaymentMethod?: boolean;
  };
  uuid: UUID; session_id: string;
};
```
- `credits_required` = claude.ai subscription included usage exhausted.
- Experimental `SDKUsageReport` (optional `usage_report` on `SDKAssistantMessage`) carries `rate_limits.limits[]` with `kind`, `group`, `percent`, `resets_at`, `scope.model`, `severity`, `is_active`, plus `extra_usage`. UNVERIFIED: when/how often it is emitted (looked at the TS reference page only).
- `accountInfo()` returns `email`, `organization`, `subscriptionType`, `tokenSource`, `apiKeySource` (use to confirm which Max account a machine is on).
- Sending `/usage` as a prompt returns its output as an `SDKAssistantMessage` (TS reference, `SDKLocalCommandOutputMessage` note).
- `system/api_retry` event has `error` category incl. `rate_limit`, `billing_error`, `overloaded`.

## Concurrency
- Each `query()` spawns its own Claude Code subprocess; run N in parallel per machine, bounded by the account's 5h/weekly window, not by the SDK.
- `interrupt()` (streaming input mode) is the clean stop; SIGTERM exits 143 and records no result.
