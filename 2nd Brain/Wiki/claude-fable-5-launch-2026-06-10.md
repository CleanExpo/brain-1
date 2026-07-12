---
type: wiki
updated: 2026-06-10
tags: [research, model-routing, anthropic, skills]
---

# Claude Fable 5 launch — engineering learnings (2026-06-10)

Anthropic GA'd **Claude Fable 5** (`claude-fable-5`) and **Claude Mythos 5** (Glasswing-gated) on 2026-06-09. Fable 5 is the first generally-available Mythos-class model — same weights as Mythos 5, with safety classifiers active. Resolves the access question left open in [[research-mythos-opensource-2026-05-14]]. Phill set Fable 5 as his Claude Code default the same day.

## Model facts

- $10/$50 per MTok (input/output), 1M context, 128K max output. Tier above Opus 4.8 ($5/$25).
- GA on Claude API, Claude Platform on AWS, Bedrock, Vertex, Microsoft Foundry.
- Covered Model: 30-day data retention mandatory, no zero-retention option — material for any client engagement with data-residency commitments.
- Capability deltas vs Opus 4.8: multi-day autonomous runs, first-shot correctness on well-specified problems, state-of-the-art vision, dependable parallel-subagent orchestration, higher bug-finding recall.

## API surface (Opus 4.7/4.8 surface plus one tightening)

- Adaptive thinking always on; `thinking: {type: "disabled"}` 400s (omit the param instead). `budget_tokens`, `temperature`, `top_p`, `top_k`, last-assistant-turn prefills all 400.
- Raw chain of thought never returned. `thinking.display` defaults `"omitted"`; set `"summarized"` for readable thinking blocks.
- Effort is the primary lever: default `high`, `xhigh` for capability-critical, `low`/`medium` on Fable still ≈ beats prior models at `xhigh` — routine routes can run cheaper.
- Prompt-cache minimum prefix 2048 tokens (Opus 4.8 needs 4096).

## Refusal / fallback wiring (the new integration requirement)

Three classifiers — `cyber`, `bio`, `reasoning_extraction` — decline in <5% of sessions. A decline is **HTTP 200 with `stop_reason: "refusal"`**, invisible to error-rate monitoring.

- Branch on `stop_reason`, never on `stop_details` (legitimately null). Refusal before output is free.
- Server-side fallback: `fallbacks: [{model: "claude-opus-4-8"}]` + beta header `server-side-fallback-2026-06-01` (date exact). Or SDK middleware `BetaRefusalFallbackMiddleware` (TS/Py/Go/Java/C#) — handles fallback-credit billing and thinking-block stripping.
- Sub-agent model calls need their own fallback config — the parameter does not propagate into tool execution.
- Sticky routing pins a fallen-back conversation to the fallback model for ~1h.
- Never instruct the model to reproduce its reasoning in response text — that is the `reasoning_extraction` trigger. Affects prompt/skill authorship, not just API calls.
- **Shipped to main 2026-06-10** (PR #305 → `64cf3cf`; smoke-probe correction PR #306 → `c04bca9`; main e2e 49/49): all 6 dynamic-model Anthropic call sites guarded — `refusalFallback()` helper in `dashboard/lib/models.ts` wired at the 4 TS SDK sites; inline `extra_body`/`extra_headers` guards in `delegate.py` (TAO_MID_MODEL) and `pii_classify.py` (PII_CLASSIFY_MODEL). Conditional on Mythos-class prefixes — no-op today (defaults are Sonnet/Haiku), safe to flip any model env var to `claude-fable-5`. Note: `claude_agent_sdk` paths (sessions, board, orchestrator) don't take the `fallbacks` param — covered by the harness, not this guard. Model-routing policy (RA-1099) still pins planner/orchestrator to Opus — Fable adoption there is a Board-level substrate question per [[decision-anthropic-stay-through-q2-2027]].

## Prompting levers (from the official Fable 5 prompting guide)

- Turns run long by default (minutes per request, hours per autonomous run). Raise client timeouts; design harnesses to check asynchronously.
- One brief instruction beats enumerated behavior lists — instruction-following is strong enough that over-prescriptive prompts [[now]] *degrade* output.
- Grounded progress: "audit each claim against a tool result from this session" nearly eliminates fabricated status reports. Candidate addition for pm-core and cron-driven agents.
- Dispatches parallel subagents readily; prefer async orchestrator↔subagent comms and long-lived subagents (cache reads, no slowest-agent bottleneck).
- File-based memory (one lesson per markdown file) is exceptionally well used — aligns with existing [[agent-memory-patterns]].
- Give the reason behind the request and the full spec in the first turn.
- Two failure modes: rare early stopping deep in long sessions (counter with autonomy instruction — the Decision-Rights hook already does this) and context-budget anxiety if a remaining-token countdown is visible (avoid surfacing counts).
- `send_to_user` client-tool pattern delivers verbatim mid-run messages in long async agents — directly applicable to the Hermes/Telegram bridge.

## Skills prune pass (2026-06-10, done)

Per the Fable guidance that prior-model skills are often too prescriptive, the 76-skill `~/.claude/skills/` library was audited. **Verdict: already well-calibrated** — zero reasoning-echo instructions, zero forced-progress scaffolding. Fixes shipped:

- Phantom `claude-sonnet-4-7` model ID (never existed) in pm-core / margot-align / production-gate frontmatter → `claude-sonnet-4-6`.
- Stale model-identity assumptions in opus-adversary + design-pressure-test ("Sonnet 4.6 writes, Opus 4.7 reviews") → model-agnostic; index.md and remotion-composition-builder de-pinned (Pi-Dev-Ops commit `8215791`).
- seo skill Phase 0 triple-emphasis softened to one sentence with the reason.
- Kept: 5-D critique gates (fresh-context Opus verifier subagents — the pattern Fable docs recommend), all legal/safety/technical "non-negotiable" constraints, the >200-line reference-style SKILL.md files (Phase 2 consolidation scope per [[skills-architecture-audit-2026-05-15]]).
