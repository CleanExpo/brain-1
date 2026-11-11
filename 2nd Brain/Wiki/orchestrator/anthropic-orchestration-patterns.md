# Anthropic orchestration patterns, caching and batches

Sources: https://www.anthropic.com/engineering/multi-agent-research-system · https://www.anthropic.com/engineering/building-effective-agents · https://platform.claude.com/docs/en/build-with-claude/prompt-caching · https://platform.claude.com/docs/en/build-with-claude/batch-processing · https://platform.claude.com/docs/en/managed-agents/overview · https://platform.claude.com/docs/en/api/rate-limits
Fetched: 23/10/2026
What this is for: design rules for one orchestrator fanning work out to workers, and the cost levers (cache, batch) that make fan-out affordable.

## Multi-agent research system (orchestrator-worker)
- Lead agent plans, saves the plan to memory (survives context truncation), spawns parallel subagents, a CitationAgent attributes sources.
- Token cost: agents "typically use about 4× more tokens than chat interactions"; multi-agent systems "about 15× more tokens than chats".
- Token usage alone explained "80% of the variance" in BrowseComp performance.
- Multi-agent "outperformed single-agent Claude Opus 4 by 90.2%" on internal research evals.
- Effort scaling encoded in the prompt: simple fact-finding "1 agent with 3-10 tool calls"; complex research "more than 10 subagents".
- Parallel subagents plus parallel tool calls "cut research time by up to 90%".
- Delegation brief must carry: objective, output format, tool/source guidance, clear task boundaries. Vague briefs caused duplicated work and gaps (this is the double-handling failure the orchestrator must prevent).
- Eval: start with about 20 real queries; a single LLM-judge call scoring 0.0-1.0 was most consistent; humans still needed for edge cases.
- Production: "Agents are stateful and errors compound": resume from checkpoints, not restart; rainbow deployments so running agents are not broken by a deploy; synchronous subagents are a bottleneck.

Implication for us: a swarm costs about 15x a chat. Reserve swarms for issues where breadth pays (research, multi-file audits). Default one issue -> one session.

## Building effective agents (patterns)
| Pattern | Use when |
|---|---|
| Prompt chaining | task splits into fixed steps |
| Routing | inputs fall into distinct classes (our security / clean-data / speed triage) |
| Parallelization (sectioning, voting) | independent subtasks, or confidence via multiple votes |
| Orchestrator-workers | subtasks not predictable up front |
| Evaluator-optimizer | clear criteria, iteration helps (builder + independent reviewer) |
| Agent | open-ended, step count unknown; higher cost, compounding errors |
Core line: "find the simplest solution possible, and only increasing complexity when needed." Tool design: document tools like a human API, poka-yoke inputs (for example absolute paths).

## Prompt caching (fan-out lever)
- TTL: 5 min default (refreshed free on each hit); 1 h via `"cache_control": {"type": "ephemeral", "ttl": "1h"}`. TTL measured from request start.
- Price multipliers on base input: 5m write 1.25x; 1h write 2x; read 0.1x, except 0.05x on Opus 5.5 and Sonnet 5.5, 0.025x on Fable 5.1 / Mythos 5.1.
- Minimum cacheable prompt: 512 tokens (Fable 5.1, Mythos 5.1, Opus 5.5, Opus 5, Sonnet 5.5, Fable 5, Mythos 5, Haiku 5.5); 1,024 (Opus 4.8, Sonnet 5, Sonnet 4.6/4.5/4, Opus 4.1/4); 2,048 (Opus 4.7, Haiku 3.5); 4,096 (Opus 4.6/4.5, Haiku 4.5). Shorter prompts silently not cached.
- Up to 4 breakpoints; automatic caching via top-level `cache_control` (uses one slot).
- Scope: never across organizations; per workspace on the Claude API.
- Usage fields: `cache_creation_input_tokens`, `cache_read_input_tokens`, `input_tokens` (after last breakpoint), `cache_creation.ephemeral_5m_input_tokens`, `cache_creation.ephemeral_1h_input_tokens`.
- Rate limits: for most models only `input_tokens` + `cache_creation_input_tokens` count toward ITPM; cache reads do not (Haiku 3.5 is the exception) (rate-limits page).
- Claude Code: on a subscription within included usage, your own turns get 1h TTL automatically; subagents/teammates default to 5m (`subagentPromptCacheTtl: "1h"` to extend). `--exclude-dynamic-system-prompt-sections` improves cache reuse across machines.
- Fan-out rule: put the shared brief (repo map, conventions, Linear context) first and identical across workers so every worker after the first reads from cache.

## Message Batches API
- 50% discount. A batch: max 100,000 requests or 256 MB, whichever first.
- "most batches completing within 1 hour"; results available when all done or after 24 h; requests not done in 24 h expire (not billed).
- Results downloadable for 29 days.
- Result types: `succeeded`, `errored`, `canceled`, `expired`.
- Queue limits (requests waiting): Start 200,000; Build 300,000; Scale 500,000; batch RPM 1,000 / 2,000 / 4,000.
- Caching works; use 1h TTL because batches outlast 5 min. `max_tokens: 0` pre-warm not allowed in batches.
- Fit: non-interactive bulk jobs (stale-issue classification across all Linear projects, summarising backlogs). Not for tool-using agent sessions.

## Managed Agents (beta)
- Beta header `managed-agents-2026-04-01`. Concepts: Agent (model, prompt, tools, MCP, skills), Environment (Anthropic cloud sandbox or self-hosted sandbox), Session (running instance), Events (SSE stream, history persisted server-side).
- Tools: Bash, file ops, web search/fetch, MCP. Scheduled deployments exist (cron).
- Pricing (via search of pricing page): tokens at model rates plus $0.08 per session-hour of running time; idle not billed; web search $10 / 1,000. Optional per-session budget as a hard ceiling.
- Rate limits: create endpoints 300 RPM, read endpoints 1,200 RPM per org.
- Requires an API key (metered), not a Max subscription. Not ZDR/HIPAA eligible.
- UNVERIFIED: max session duration and concurrent-session cap (overview page did not state them).
