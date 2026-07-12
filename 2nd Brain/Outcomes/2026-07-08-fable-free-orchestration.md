---
type: outcome
component: fable-free-orchestration
status: shipped
created: 2026-07-08
---

# Outcome — Fable Free: estate off a Fable-only substrate (2026-07-08)

## What was done
1. **Ingested** the CMUX multi-agent orchestration source (IndyDevDan) into the wiki as
   [[../Wiki/cmux-multi-agent-orchestration-2026-07-06]] (distilled, not raw); removed the raw
   file from `Sources/`.
2. **Ran `/nexus`** (inline — it's `disable-model-invocation`) to evaluate using the CMUX pattern
   as a "Fable Free" layer in the Fable Updates cluster. One adversarial design pass challenged the
   design and returned **RECONSIDER**; the design was re-shaped accordingly.
3. **Shipped the one real action:** flipped the estate default model
   `~/.claude/settings.json:12` `claude-fable-5[1m]` → `claude-opus-4-8[1m]` (JSON re-validated).
   This is the founder-directed "stop using the Fable 5 Model as we currently."
4. **Wrote** [[../Wiki/fable-free-orchestration-2026-07-08]] (the shaped design) + fixed a recurring
   tooling bug (see below).

## The decision (why the design shrank)
The founder framed this as "three-layer fallback." The adversarial pass showed that framing is a
category error:
- The ratified risk is a **provider rug-pull** ("closed models pulled overnight, as happened with
  Fable"). A default flip to Opus 4.8 and Anthropic's `fallbacks`/`fallback-credit` **never leave
  Anthropic** — they share the exact failure domain the thesis exists to escape. They defend
  *nothing* against an Anthropic outage.
- Anthropic's `fallbacks` param triggers on **refusals only**; overloads/outages are returned
  as-is and never fall back. So "refusal handling" and "outage survival" are **different axes** and
  can't be glued into one ladder.
- CMUX **race-and-notify** optimizes solution-diversity/latency, not availability. As a resilience
  default it is N× compute forever, needs a correctness oracle the estate lacks, and breaches the
  ~$15/day ceiling (RA-2026). An **ordered chain** is the right primitive.

**Verdict adopted:** ship the default flip now (it also halves cost — Opus $5/$25 vs Fable $10/$50 —
and cuts refusal exposure, since the bio/cyber classifiers are Fable-specific). Treat provider-
outage failover as a *separate* pitch, built as a client-side ordered chain across genuinely
independent providers, with three gaps closed first.

## Fable carve-out allowlist (Fable stays only here)
Nightshift long-horizon executor · SOTA-vision routes · operator-flagged capability-critical
one-shots. Everything else runs Opus/Sonnet. Requested per-route via `/model` or per-agent
override, never as the ambient default.

## Evidence
- `~/.claude/settings.json:12` now `"claude-opus-4-8[1m]"` (verified: `json.load` parses, model
  string confirmed).
- Wiki: `cmux-multi-agent-orchestration-2026-07-06.md`, `fable-free-orchestration-2026-07-08.md`,
  `index.md` (+2 lines), `log.md` (+2 entries).
- `Sources/SEE CMUX SOLVE…md` removed (verified absent).
- Adversarial review: RECONSIDER, 6 ranked findings (Anthropic-boundary category error, refusal≠
  availability, race-vs-chain, OpenRouter SPOF + Codex/OAuth roster gaps, right-sizing, undefined
  carve-out).

## Still missing / next action
- **Provider-outage failover pitch** (the separate project) — not built. Blockers to close first:
  1. OpenRouter SPOF → add a direct vendor path or local-weights floor; honor per-consumer keys.
  2. Drop Codex from any autonomous-fallback roster (precision-only per feedback_anthropic_first).
  3. Provision the long-lived Anthropic service token (anthropic_api_key_state) before claiming
     unattended overnight resilience.
- **Verify the flip in a fresh session** — confirm Claude Code boots on `claude-opus-4-8[1m]` and
  that the `[1m]` context tier is honored on Opus (one-line revert if not).

## Approval required
The default-model flip was founder-directed in the task, so shipped. The provider-outage failover
project is a strategic substrate change → **escalate to Board** before building (not started).
