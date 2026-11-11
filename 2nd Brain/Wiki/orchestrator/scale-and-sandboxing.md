# Scale, sandboxing, routing, cost tracking and kill switches

Sources: https://code.claude.com/docs/en/sandboxing · https://code.claude.com/docs/en/cli-reference · https://code.claude.com/docs/en/agent-sdk/subagents · https://code.claude.com/docs/en/agent-sdk/cost-tracking · https://code.claude.com/docs/en/monitoring-usage · https://code.claude.com/docs/en/statusline · https://platform.claude.com/docs/en/about-claude/pricing · https://platform.claude.com/docs/en/about-claude/models/overview · https://platform.claude.com/docs/en/api/rate-limits · https://platform.claude.com/docs/en/managed-agents/overview · https://vercel.com/docs/vercel-sandbox/pricing · https://e2b.dev/pricing · https://www.daytona.io/pricing
Fetched: 23/10/2026
What this is for: running about 1,000 agent runs over time (not at once) safely, cheaply and stoppably across 3 machines and 2 Max accounts.

## 1. Sandboxing options
| Option | Isolation | Cost | Startup | Fits for |
|---|---|---|---|---|
| Claude Code Bash sandbox (`/sandbox`, `sandbox.enabled`) | OS-level on shell commands only: Seatbelt (macOS), bubblewrap+socat (Linux/WSL2). Writes limited to cwd, temp, added dirs; network via local proxy, allowed domains start empty. File tools, MCP, hooks run OUTSIDE it. Native Windows: unsandboxed | free | none | default for every local worker on Mac/Linux |
| Permission modes + allow/deny rules | policy, not isolation (`dontAsk`, `auto`, `acceptEdits`, `--permission-prompts none`) | free | none | unattended `-p` runs; pair with sandbox |
| Git worktree (`claude -w <name>`, subagent `isolation: worktree`) | separate checkout/branch only; same user, same network | free (disk) | seconds | one issue per worktree, parallel on one machine |
| Dev container / Docker | process + fs isolation; bubblewrap may fail inside containers | free locally | seconds-minutes | Windows box (run Claude in WSL2 or container); risky repos |
| Vercel Sandbox (Firecracker microVM) | VM-level | Pro: $0.128/active-CPU-h, $0.0212/GB-h memory, $0.60 per 1M creations; Hobby free tier 5 CPU-h/mo | not stated | burst capacity off the fleet; Pro max 24 h session, 10,000 concurrent, 8 vCPU/16 GB; Hobby 45 min, 10 concurrent |
| Managed Agents (Anthropic) | Anthropic cloud sandbox or self-hosted | tokens at API rates + $0.08/session-hour running (via search) | not stated | API-funded work only; cannot use Max subscription |
| E2B | microVM sandboxes | $0.000014/vCPU-s, $0.0000045/GiB-s; Hobby $0 (20 concurrent, 1 h); Pro $150/mo (100 concurrent, 24 h) | not stated on pricing page | third-party fallback |
| Daytona | sandboxes | about $0.0504/vCPU-h, $0.0162/GiB-h (search summary) | "milliseconds" (vendor claim) | third-party fallback |
| Modal | sandboxes | about $0.00003942/physical-core-s (third-party source; UNVERIFIED) | UNVERIFIED | not recommended without verifying |
Recommendation from the evidence: local worktree + Claude Code sandbox on the two Macs; WSL2 on Windows (native Windows has no sandbox). Cloud sandboxes add cost and need API keys, which breaks the "Max subscription funds the work" model.

Settings: `sandbox.enabled`, `sandbox.allowUnsandboxedCommands: false`, `sandbox.failIfUnavailable` (exit instead of silently running unsandboxed; default is to run unsandboxed), `excludedCommands`, `sandbox.network.allowUnixSockets` (needed for cross-session messaging socket).

## 2. Concurrency and budget caps
Subscriptions (Max): rolling 5-hour window + weekly limit, shared across claude.ai and Claude Code, Fable up to 50% of weekly (search summary of support article). Exact token/message quotas NOT published. Read live percentages from statusline `rate_limits.five_hour|seven_day.used_percentage` and `resets_at` (Pro/Max only, after first response). In stream-json: `rate_limit_event` with `status` `allowed|allowed_warning|rejected`.
Per-run caps (Claude Code): `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` default 20, `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` default 3.
Routines (cloud): 100 scheduled runs/hour/account, 30 run-now/hour/task, plus a daily cap (number UNVERIFIED).
API (if ever used): spend caps Start $500, Build $1,000, Scale $200,000 per month; at cap HTTP 429 with `error.details.error_code: "enforced_spend_limit_reached"` and no `retry-after`. Own limits return 400 `invalid_request_error`. Opus 5.5 / Sonnet 5.5 / Haiku 5.5 each: Start 1,000 RPM, 2M ITPM, 400K OTPM; Build 5,000 / 5M / 1M; Scale 10,000 / 10M / 2M. Fable 5.x: Start 1,000 / 500K / 100K. Cache reads do not count toward ITPM (most models). Workspace-level spend and rate limits available (not on default workspace). Headers `anthropic-ratelimit-{requests,tokens,input-tokens,output-tokens}-{limit,remaining,reset}`, `retry-after`.

Scheduler rule: treat each Max account as a token bucket with two windows; stop dispatching new runs to an account at, say, 85% of either window; requeue with `not_before = resets_at`.

## 3. Model routing (official ids and list prices per MTok)
| Model | API id | Input | Output | Cache hit | Use for |
|---|---|---|---|---|---|
| Fable 5.1 | `claude-fable-5-1` | $10 | $50 | $0.25 | hardest reasoning, long-horizon; burns weekly quota fastest |
| Opus 5.5 | `claude-opus-5-5` | $4 | $20 | $0.20 | default builder (docs: "start with Claude Opus 5.5 for most workloads") |
| Sonnet 5.5 | `claude-sonnet-5-5` | $2 | $10 | $0.10 | reviewers, routine fixes, subagent workers |
| Haiku 5.5 | `claude-haiku-5-5` | $0.10 ($0.50 over 100K prompt) | $0.50 ($2.50) | $0.01 | triage, ranking, stale-issue classification, routing |
All four: 1M context, 128K max output. Batch API 50% off. 5m cache write 1.25x, 1h 2x. Claude Code aliases: `fable`, `opus`, `sonnet`, `haiku`; `--fallback-model sonnet,haiku` for overload.

## 4. Per-run cost tracking
- Result JSON: `total_cost_usd` (includes subagents), `modelUsage[model].{inputTokens, outputTokens, cacheReadInputTokens, cacheCreationInputTokens, costUSD, costBasis}`, `usage` (excludes subagents), `num_turns`, `duration_ms`, `session_id`.
- These are client-side list-price estimates. On Max they measure quota consumption, not dollars billed.
- OpenTelemetry: `CLAUDE_CODE_ENABLE_TELEMETRY=1`, `OTEL_METRICS_EXPORTER=otlp`, `OTEL_LOGS_EXPORTER=otlp`, `OTEL_EXPORTER_OTLP_PROTOCOL`, `OTEL_EXPORTER_OTLP_ENDPOINT`. Metrics `claude_code.cost.usage`, `claude_code.token.usage`, `claude_code.session.count`, `claude_code.active_time.total`; event `claude_code.api_request` (`cost_usd`, `duration_ms`, tokens); attributes `session.id`, `user.account_uuid`, `organization.id`. Rate-limit metric: NOT FOUND (page truncated at 100K chars).
- ccusage-type tools: NOT VERIFIED this session (did not fetch). They parse `~/.claude/projects/**/*.jsonl` locally.
- Store per run: issue_id, machine, account, session_id, model, total_cost_usd, modelUsage, num_turns, subtype, start/end, rate_limits snapshot.

## 5. Kill switches
| Switch | Effect |
|---|---|
| `--max-turns N` / `maxTurns` | ends with `error_max_turns` |
| `--max-budget-usd X` / `maxBudgetUsd` | `error_max_budget_usd`; blocks new subagents (`Budget limit reached`), stops background ones; can overshoot |
| Subagent `maxTurns` frontmatter | partial output, resumable |
| `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`, `..._SPAWN_DEPTH` | caps swarm width/depth |
| PreToolUse hook exit 2 / `permissionDecision: "deny"` | blocks a tool call (force-push, prod, Linear delete) |
| Stop hook `decision: "block"` / `continue: false` | control whether the session may end / force stop |
| SIGINT or SDK `interrupt()` | ends the turn cleanly |
| SIGTERM | exit 143, kills Bash process tree, runs SessionEnd, records no result |
| `claude stop <id>` / `claude daemon stop --any` | stop background sessions |
| `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` | caps wait for background work at exit (default 10 min) |
| Linear `AgentActivitySignal.stop` | human stop request from Linear; map to `interrupt()` |
| Wall-clock timeout in the orchestrator | the only hard time cap; NOT FOUND as a Claude Code flag |
