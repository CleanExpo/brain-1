---
type: wiki
updated: 2026-07-14
source_url: https://x.com/ajitcodes/status/2076501882319810994
---

# What Makes Claude Act Dumber on Your Code (Anthropic Course, Ch. 2)

## Why this matters

Anthropic's own engineers say the most common agent failure they see — internally and with customers — is not a model problem but a context problem: capability bolted on over months until the system prompt, tool list, and sub-agent sprawl actively degrade performance. This chapter demos the degradation live (evals dropping from ~83%, hallucinated values traced to contradictory prompt sections) and then walks the exact refactor that restores it. The pattern applies directly to every agent in the estate: strip the harness back to primitives + skills before blaming the model.

## The degradation pattern: bolt-on complexity

- StockPilot case study (inventory agent): each new business requirement got appended to the system prompt or added as another tool/sub-agent, never redesigned. End state: 400-line system prompt, 12 tools (3 of them wrappers around sub-agents), evals dipping.
- **Contradictory policies in a long prompt cause silent hallucination.** Eval R8: agent pulled the correct forecast baseline (12/day) and promo multiplier (3.1x), then used 1.35 in the calculation — two policies in distant parts of the 400-line prompt contradicted each other. Diagnosis: "this isn't a model problem, it's an issue with the information surrounding the model."
- **Orchestrator↔sub-agent communication breakdown** is the most common failure in sub-agent-heavy systems (evals F1/F2): the sub-agent gets the task right, but its output structure doesn't match what the orchestrator expects, so the whole task fails on a winding path.
- Model doing reasoning it should have tools for (e.g. arithmetic across data in-context instead of running code) is another recurring failure theme.

## Fix 1 — system prompt → skills (progressive disclosure)

- System prompt is ONLY for information Claude needs in mind regardless of task. Everything task-conditional (policies, procedures, forecasting guidelines, brand/UI packages, test processes) moves into skills Claude pulls in when it recognises it needs them.
- Result in the demo: 400-line prompt → ~15 lines + skills; confusion-driven failures cleared.
- Stuffing task-specific info into the prompt pollutes the context window on every task, including the ones that never needed it.

## Fix 2 — human-like primitives before custom tools

- Anthropic's default when building any agent: start with the primitives a human has — file system (read/write), bash/code execution, web search, a to-do list — and add custom tools only when a gap is proven. Remove primitives you don't need; don't start bespoke.
- Document/data analysis rule: never upload a whole CSV into context — give Claude bash so it writes a quick Python script and reasons over the results. Demo result: >200k tokens per task → dramatic drop, cost and execution time down (turn count similar; higher turns are acceptable when tokens/cost fall).
- Primitives also future-proof: each new model drops in and uses the same tools better.
- Tool ladder: (1) Claude Code primitives → (2) custom local tools for this agent only → (3) MCP only when multiple clients need the same standardized, governed tool set. Running MCP-first breeds a chaotic ecosystem. Code execution / CLI invocation is an increasingly common MCP alternative (watch its context cost).

## Fix 3 — scrap most sub-agents

- Only two justified uses: (1) parallelization — many minds on one problem (e.g. codebase exploration); (2) a fresh, isolated context — e.g. a reviewer that didn't write the code, or the forecasting sub-agent kept so nothing in the customer-facing context distorts the forecast.
- Frontier models now manage enough information in one context that many sub-agents should fold back into the orchestrator.
- If sub-agents must coordinate, the simple thing that works: have them write shared state to a markdown file (ticket.md pattern — "another developer left this note for you") rather than inventing a message bus.
- Don't expose sub-agents as hand-rolled tool wrappers; native/managed sub-agent capability (Claude Managed Agents "callable agents") gives observability and logging that wrappers lose.

## Fix 4 — hill-climb on evals, never refactor blind

- Loop: run eval suite for a baseline → change one architectural thing → rerun → keep what climbs. The demo's suite: 12 tasks — regression (single-turn) + failure-mode (multi-turn), graded deterministically (turn count, latency, tokens) and via LLM-as-judge.
- 83% pass sounds fine until the domain makes 17% failure expensive; know your threshold.
- Evals must be updated as product capability expands, or they stop encompassing what you care about.

## Claude Code operating habits (first segment)

- **CLAUDE.md**: project-checked-in + home-dir; contents = how to run tests, project layout, style guide. Only the cwd + home files auto-load — sub-directory CLAUDE.mds are discovered during search, not on startup (monorepo context blow-up protection); `@` references pull other files in explicitly. Re-audit CLAUDE.md on every model upgrade — old workaround instructions (e.g. anti-comment nagging for 3.7) go stale.
- **Permissions**: auto-approve safe repeated commands (e.g. `npm run test`) in settings; shift+tab auto-accept mode.
- **CLI over MCP** when a well-known, documented CLI exists — install it and tell Claude (via CLAUDE.md) about internal CLIs too.
- **Context**: `/clear` resets everything except CLAUDE.md; `/compact` summarises and seeds the next session — pick per situation.
- **Steering**: watch the to-do list and Escape early when it's off-path; double-Escape rewinds the conversation. Commit regularly so off-the-rails runs can be rolled back; typecheck + lint before commit.
- **Leverage**: paste screenshots/mocks (multimodal), add "think hard" (models since Claude 4 think between tool calls — where it matters most), run multiple Claudes in parallel (tmux/tabs), graduate to headless automation (GitHub Actions), and check the claude-code changelog weekly.

## Related

- [[anthropic-prompting-course-notes-2026-07-14-ingest]] — chapter 1 of the same course
- [[building-great-agent-skills]] — how to package the skills this chapter says to extract
- [[claude-skills-patterns-2026-06]] — skill design patterns in practice
- [[claude-code-guide]] — broader Claude Code operating reference
