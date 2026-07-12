# Hermes Delegation Provider Routing + Cost Plan — 2026-06-10 17:00 AEST

## What I verified

- Current Hermes delegation docs confirm `delegate_task` uses isolated child agents and only returns final summaries to the parent context.
- Subagents know nothing unless the parent passes exact `goal` + `context`; concise contexts are the biggest token saver.
- Config supports global subagent model override via `delegation.model`, `delegation.provider`, `base_url`, and optional `api_mode`.
- `delegate_task` itself does **not** expose per-call provider/model routing today; per-task routing needs either config profiles, spawned Hermes processes, cron model overrides, or future wrapper logic.
- Current config already routes delegation + most auxiliary work to `openai-codex / gpt-5.4-mini` with `reasoning_effort: low`.
- Current auth list shows `openai-codex` and `minimax-oauth` wired. `anthropic` did not appear in `hermes auth list`, so Anthropic Max Plan needs auth verification before routing work there.

## Provider/function routing map

| Function / lane | Best provider | Why | Token/cost rule |
|---|---|---|---|
| Parent orchestrator | OpenAI Max / `openai-codex:gpt-5.5` | Strong coordination, tool calling, existing auth | Keep parent lean; delegate only independent tasks |
| Cheap leaf subagents | OpenAI Max / `openai-codex:gpt-5.4-mini` | Already configured; good for routine file checks, focused implementation, summaries | Default delegation model; low reasoning; short context |
| Mechanical gathering | No model: `execute_code` | Cheapest: scripts call tools and return reduced stdout only | Use for loops, file scans, JSON shaping, counts, grep-like work |
| Long-context compression / bulk summaries | MiniMax OAuth | Good candidate for long docs and summarization using existing OAuth | Use only after explicit routing approval; do not route cron blindly |
| Deep architecture / policy / final critic | Anthropic Max / Claude | Best fit for nuanced planning, risk, code review, safety critique | Use sparingly as reviewer, not every leaf task |
| Web research fanout | OpenAI mini or MiniMax | Research can be parallel but noisy | First gather mechanically; delegate only synthesis |
| Kanban decomposer / title / triage | Cheap model | Small classification tasks | Keep on mini-class model; max 1-2 paragraphs context |

## Practical routing functions

### 1. `mechanical_first(input) -> execute_code`

Use when the work is a loop, file scan, JSON transform, status inventory, or repeated shell calls.

Rules:

- Do not spawn an LLM child for pure data collection.
- Use `execute_code` with terminal/read/search wrappers.
- Print only a compact JSON/table summary.
- Then give the reduced artifact to one reasoning model if needed.

### 2. `cheap_leaf(task) -> delegate_task(OpenAI mini)`

Use for:

- file-specific code review,
- small implementation slices,
- docs cleanup,
- test failure diagnosis,
- concise plan validation.

Rules:

- Toolsets: `['file']` for review, `['terminal','file']` for implementation.
- Context cap: file paths + exact command + exact acceptance criteria only.
- Avoid `web` unless needed.
- Leaf role only.

### 3. `bulk_summary(task) -> MiniMax`

Use for:

- long markdown/docs summarization,
- meeting/digest condensation,
- multi-project status rollups,
- raw transcript/article distillation.

Rules:

- Input should be pre-trimmed by `execute_code`/file ranges.
- Output should be structured JSON or 5-10 bullets.
- Requires explicit approval before changing config/cron routing.

### 4. `deep_critic(task) -> Anthropic`

Use for:

- final architecture review,
- safety/risk critique,
- PRD/ADR judgement,
- “what are we missing?” reviews.

Rules:

- One critic per batch, not one per task.
- No broad toolsets by default; prefer `['file']` and exact line ranges.
- Anthropic auth must be wired first; it is not visible in `hermes auth list` right now.

### 5. `orchestrator_parent(task) -> OpenAI gpt-5.5`

Use only for:

- deciding lanes,
- verifying subagent outputs,
- final synthesis,
- user-facing answer.

Rules:

- Parent should not read full child logs.
- Parent verifies with targeted file reads/tests only.
- Parent should avoid doing bulk mechanical scanning manually.

## Recommended safe config shape

This reduces runaway trees and token burn while keeping existing OpenAI Max routing:

```yaml
delegation:
  provider: openai-codex
  model: gpt-5.4-mini
  reasoning_effort: low
  max_iterations: 30
  child_timeout_seconds: 600
  max_concurrent_children: 3
  max_spawn_depth: 1
  orchestrator_enabled: false
```

Why:

- Current config has `max_concurrent_children: 5` and `max_spawn_depth: 2`; that can multiply spend quickly.
- Depth 1 + orchestrator off keeps delegation flat and predictable.
- Concurrency 3 keeps speed without accidental 5-way context/tool explosions.
- `gpt-5.4-mini` is already the configured cheap delegate model.

## Optional phase 2 config after approval

Only after Anthropic auth is verified and MiniMax routing is explicitly approved:

1. Keep default delegation on `openai-codex:gpt-5.4-mini`.
2. Add a MiniMax summary/profile path for compression-like tasks.
3. Add Anthropic as a manually selected critic lane, not the default delegate.
4. Add Mission Control UI labels showing lane/provider/model so spend is visible.
5. Add a local router spec so cron jobs declare their lane before execution.

## Applied decision

Phill approved `R1` on 2026-06-10 17:03 AEST.

Applied to `/Users/phillmcgurk/.hermes/config.yaml` with backup:

`/Users/phillmcgurk/.hermes/config.yaml.bak-R1-20260610-170354`

Verified with `hermes config check` and `hermes status`:

- Config version current: `28 / 28`.
- Delegation provider/model: `openai-codex / gpt-5.4-mini`.
- Delegation reasoning: `low`.
- Delegation iterations: `30`.
- Delegation concurrency/depth: `3` children, depth `1`.
- Orchestrator children disabled: `false` for `orchestrator_enabled`.
- Gateway still running under launchd, PID `90772`.

Next optional decisions remain:

- `R2`: add Mission Control provider-lane labels.
- `R3`: wire Anthropic auth first, then use Anthropic as final critic lane.
- `R4`: approve MiniMax for summary/compression lanes only, not cron/agents yet.
