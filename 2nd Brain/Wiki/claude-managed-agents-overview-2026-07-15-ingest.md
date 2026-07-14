---
type: wiki
updated: 2026-07-15
---

# Claude Managed Agents — official platform overview (beta)

Source: official Anthropic docs, platform.claude.com/docs/en/managed-agents/overview (clipped 2026-07-15). This supersedes the May snapshot in [[tech-drops-q2-2026]] §Managed Agents: the platform lists Managed Agents as **beta**, not GA — all endpoints require the `managed-agents-2026-04-01` beta header (SDK sets it automatically); access is enabled by default for all API accounts.

## Positioning

Two ways to build with Claude:

| | Messages API | Claude Managed Agents |
|---|---|---|
| What | Direct model prompting | Pre-built, configurable agent harness on managed infrastructure |
| Best for | Custom agent loops, fine-grained control | Long-running tasks, asynchronous work |

Managed Agents = the agent loop, tool execution, and sandboxed runtime as a service — Claude reads files, runs commands, browses the web, executes code; prompt caching + compaction built in. Also available on Claude Platform on AWS (feature/session differences apply).

## Four core concepts

- **Agent** — model + system prompt + tools + MCP servers + skills. Created once, referenced by ID across sessions.
- **Environment** — where sessions run: Anthropic-managed cloud sandbox OR a self-hosted sandbox on your own infra (compliance / data residency).
- **Session** — a running agent instance in an environment; stateful, resumes after pauses; persistent filesystem + conversation history stored server-side.
- **Events** — messages between app and agent (user turns, tool results, status updates), streamed via SSE; full history fetchable; send more user events to steer or interrupt mid-execution.

## When to use it

Long-running execution (minutes–hours, many tool calls) · cloud sandboxes with pre-installed packages + network · self-hosted sandboxes for compliance · no agent-loop/sandbox infra to build · stateful sessions · **scheduled deployments** (recurring cron runs).

Built-in tools: Bash, file ops (read/write/edit/glob/grep), web search + fetch, MCP servers.

## Beta caveats (decision-relevant)

- **MCP tunnels and dreaming are a more limited research preview** within the beta — request-access form required. (Dreaming = the memory-consolidation harness from [[anthropic-course-ch4-loop-fix-2026-07-14-ingest]].)
- **Not eligible for Zero Data Retention or HIPAA BAA** — stateful by design (server-side sessions, sandbox state, outputs). Sessions and uploaded files are deletable via API. Rules out Managed Agents for any client workload promised ZDR.

## Estate relevance

- This is the substrate the Wave 6 "replace Railway + cron with Managed Agents" evaluation ([[pi-ceo-architecture]], [[tech-drops-q2-2026]]) would target: scheduled deployments map to the Hermes/Railway cron pattern, sessions+events map to the orchestrator loop.
- Beta status + ZDR/HIPAA exclusion are the two gating facts for that evaluation — beta header churn ("behaviors may be refined between releases") argues for the 30-day parallel-run rule already recorded in [[tech-drops-q2-2026]].
