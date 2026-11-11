# Claude Code multi-agent, headless and usage signals

Sources: https://code.claude.com/docs/en/statusline · https://code.claude.com/docs/en/headless · https://code.claude.com/docs/en/cli-reference · https://code.claude.com/docs/en/hooks · https://code.claude.com/docs/en/sub-agents · https://code.claude.com/docs/en/agent-teams · https://code.claude.com/docs/en/cross-session-messaging · https://code.claude.com/docs/en/routines · https://support.claude.com/en/articles/11049741-what-is-the-max-plan
Fetched: 23/10/2026
What this is for: the knobs a scheduler uses to start, watch, cap and route Claude Code sessions, and how it reads each account's remaining budget.

## 1. Detecting an account's remaining 5-hour / weekly budget (most important)
| Signal | Where | Fields |
|---|---|---|
| Statusline stdin JSON | `statusLine` command in settings, interactive sessions | `rate_limits.five_hour.used_percentage`, `rate_limits.five_hour.resets_at`, `rate_limits.seven_day.used_percentage`, `rate_limits.seven_day.resets_at` (epoch seconds, 0-100) |
| stream-json / SDK | `claude -p --output-format stream-json --verbose` | `{"type":"rate_limit_event","rate_limit_info":{"status":"allowed"\|"allowed_warning"\|"rejected","resetsAt","utilization","errorCode":"credits_required"}}` |
| Retry event | stream-json | `system/api_retry` with `error:"rate_limit"`, `retry_delay_ms`, `error_status` |
| Failed turn hook | `StopFailure` hook, matcher `rate_limit` (also `overloaded`, `billing_error`) | exit code ignored |
| Auto-resume hook | `Notification` matchers `quota_auto_resume_fired`, `quota_auto_resume_stale`, `quota_auto_resume_disabled` (v2.1.234+) | |
| `/usage` | send as prompt in `-p`/SDK; output arrives as an assistant message | text, not a schema |

Statusline caveats (quoted, statusline page): "`rate_limits`: appears only for claude.ai Pro and Max subscribers ... and only after the first API response in the session. Each window ... may be independently absent, and Claude Code drops a window once its `resets_at` time passes."

Practical pattern: a tiny statusline script on each machine that writes the `rate_limits` object plus `session_id` and account to a shared file/DB on every render. That is the only documented source of percentages; stream-json gives status and `utilization` only when an event fires. NOT FOUND: a documented HTTP/CLI endpoint that returns 5h/weekly percentages without running a session (looked at cli-reference, headless, statusline).

Plan facts (from a web-search summary of the support article, not a direct fetch): 5-hour session window plus a weekly limit across all models; Max 5x $100/mo, Max 20x $200/mo; limits shared between claude.ai and Claude Code; Fable can use up to 50% of weekly. Exact token quotas: NOT FOUND (Anthropic does not publish them).

## 2. Headless `claude -p`
| Flag | Use |
|---|---|
| `--output-format text\|json\|stream-json` | json has `result`, `session_id`, `total_cost_usd`, per-model cost, `usage` |
| `--input-format stream-json` | multi-turn over stdin |
| `--verbose --include-partial-messages` | token streaming (stream-json) |
| `--resume <id\|name\|path.jsonl>` / `--continue` / `--fork-session` | resume; ID lookup searches every project on this machine (v2.1.223+) |
| `--session-id <uuid>` | pin the ID up front (stamp it on the Linear issue) |
| `--max-turns N` | exits with error at N |
| `--max-budget-usd X` | client-side estimate cap, subagents count, stops background subagents |
| `--model`, `--fallback-model sonnet,haiku` | routing and overload fallback |
| `--permission-mode auto\|dontAsk\|acceptEdits\|plan\|bypassPermissions` | `-p` starts in Manual mode (v2.1.302+) unless set |
| `--permission-prompts none` | unattended: deny instead of waiting (v2.1.259+) |
| `--allowedTools` / `--disallowedTools` / `--tools` | permission rules |
| `--agents '<json>'` / `--agent <name>` | define/select subagents |
| `-w, --worktree <name>` | isolated git worktree at `<repo>/.claude/worktrees/<name>` |
| `--bare` | skip hooks, skills, plugins, MCP, CLAUDE.md; requires `ANTHROPIC_API_KEY` (does not use subscription login) |
| `--no-session-persistence` | do not write transcript |
| `--json-schema` | `structured_output` field |
| `--bg` | background agent (cannot combine with `-p`); manage with `claude agents --json`, `claude logs`, `claude stop`, `claude attach` |
Exit: 0 success, non-zero failure; SIGTERM exits 143 and records no result. Background work at exit waits up to 10 min (`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`).

Gotcha: `--bare` cannot ride a Max subscription. For Max-funded workers do NOT use `--bare`; use `--setting-sources` and `--strict-mcp-config` to control what loads.

## 3. Subagent files `.claude/agents/*.md`
Frontmatter: `name`, `description` (required); `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `autoCompactWindow`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `omitClaudeMd`, `effort`, `isolation: worktree`, `color`, `initialPrompt`, `experimental.cacheTtl`.
Priority: managed > `--agents` > `.claude/agents/` > `~/.claude/agents/` > plugin.
Default: spawned subagents run in background. Caps: `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (default 20), `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` (default 3).

## 4. Agent teams and cross-session messaging
- Agent teams: experimental, `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`; interactive only ("In non-interactive mode with the `-p` flag ... Claude doesn't spawn teammates"). One team per session, no nesting, lead fixed, same machine. Shared task list at `~/.claude/tasks/{team-name}/`, claiming "uses file locking". Hooks `TeammateIdle`, `TaskCreated`, `TaskCompleted` (exit 2 = block + feedback). Not a cross-machine coordinator.
- Cross-session messaging (v2.1.224+ mac/Linux, v2.1.234+ Windows): `ListAgents` + `SendMessage`. Same machine via Unix socket / named pipe (`CLAUDE_CODE_MESSAGING_SOCKET`, `CLAUDE_CODE_MESSAGING_TOKEN`); other machines and cloud via Remote Control (claude.ai sign-in). `-p` sessions bind an inbox; `--bare` does not. Settings: `crossSessionInbound` (`accept|hold|refuse`), `isolatePeerMachines`, `dialogExpiry`. Plain text, about 1M char cap, max 50 queued, 100 held. Messages can never approve permissions.

## 5. Hooks
Events include `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PermissionRequest`, `SubagentStart`, `SubagentStop`, `Stop`, `StopFailure`, `PreCompact`, `PostCompact`, `SessionEnd`, `Notification`, `Setup`, `TeammateIdle`, `TaskCreated`, `TaskCompleted`.
- Common input: `session_id`, `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`, `prompt_id`, `scratchpad_dir`, `effort`, in subagents `agent_id`, `agent_type`.
- `SessionStart`: `source` (`startup|resume|clear|compact|fork`), `model?`, `agent_type?`, `session_title?`.
- `PreToolUse`: `tool_name`, `tool_input`, `tool_use_id`.
- `Stop`: `stop_hook_active`, `last_assistant_message`, `background_tasks`, `session_crons`.
- `SubagentStop`: `stop_hook_active`, `agent_id`, `agent_type`, `agent_transcript_path`, `last_assistant_message`, ...
- Exit codes: 0 ok (stdout parsed if single JSON object); 2 = block, stderr is the reason; other = non-blocking error. "Exit 1 is not a block."
- JSON out: `continue`, `stopReason`, `systemMessage`, `decision:"block"`, `hookSpecificOutput{hookEventName, permissionDecision: allow|deny|ask|defer, permissionDecisionReason, additionalContext}`.
- UNVERIFIED: `StopFailure` input field names (page truncated before that section).

Use for the orchestrator: `SessionStart` writes the claim heartbeat; `Stop`/`SessionEnd` releases it; `PreToolUse` deny-lists `git push --force`, prod hosts, Linear delete mutations.

## 6. Scheduled / cloud routines
- Routines run in Anthropic cloud, count against subscription usage. Min interval 1 hour. Research preview.
- Limits seen (scheduled-tasks page via search): scheduled runs 100/hour/account; run-now/API 30/hour/task; also a daily per-account run cap shown at claude.ai/code/routines. Sources conflict on hourly vs daily: UNVERIFIED exact daily number.
- Local: `/loop`, `CronCreate` (durable jobs in `.claude/scheduled_tasks.json`), `ScheduleWakeup` (60-3600 s).
