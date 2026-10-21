---
type: wiki
source: "Make Fable 5 80% Cheaper (& Other Usage Cheat Codes) — Chase AI (YouTube: https://www.youtube.com/watch?v=p8ypBeNXQ8E, pub 2026-07-04)"
integrated: 2026-07-08
tags: [fable-5, cost-optimization, effort-level, advisor-mode, hybrid-orchestration, ponytail, token-savings]
updated: 2026-07-08
---

# Fable 5 — Five Usage / Cost Cheat Codes (Chase AI)

**Tier 3** — creator tactics. Five ways to cut Fable 5 token cost/usage without losing what makes it
good. Directly actionable for the estate's Fable-on-the-hard-jobs-only budget discipline.

## Thesis

Fable is expensive and usage-capped (~50% of weekly limit on Pro/Max, then API prices after the free
window). Squeeze it: **lower the effort dial, and make Fable the architect/advisor while cheaper
models do the grunt work.**

## The five tricks

1. **Drop the effort level (highest leverage, easiest).** Default is High; many push extra-high/max
   for little gain. On the Deep Sweet long-horizon benchmark: **max effort ≈ $22/task; low ≈ $3.76 —
   an >80% cost cut — yet Fable-low (60% pass) still beats Opus-4.8-max (59%).** Medium ≈ 65%, high
   ≈ 69%, extra-high ≈ 70%. Anthropic's own frontier-code-vs-cost chart agrees: Fable-low matches
   Opus-4.8-max score at ~half the cost; Fable-medium beats Opus-4.8 while cheaper than extra-high.
   **For web design / non-complex work, sit on low or medium.** Change via `/effort`.
2. **Stop making Fable both plan and execute.** Make Fable the **architect**: it plans, then divvies
   work to the right model per sub-task (Opus / Sonnet / GPT-5.5 / local) — Fable can name the model
   per step in the plan. Simplest version: plan-mode → write a markdown plan → spin up a separate
   **Opus** session to execute it. Stops Fable burning tokens on low-level tasks. (Codex plugin /
   "codex rescue" is a good executor hook.)
3. **Bring in token-reducing skills (e.g. Ponytail).** Ponytail gives Claude guidelines to write
   *less* code for the same output. Author's own Fable-5 run (medium) with Ponytail came out **~22%
   cheaper** across the board — better than Ponytail's own Haiku-4.5 claim. `caveman` is a similar
   skill. Worth experimenting: 20% off a thousands-of-dollars model is real money.
4. **Have Opus plan *for* Fable (research offload).** Planning needs current-web research and
   Fable's knowledge is cutoff-bound. Use **`/deep-research`** (a dynamic workflow that spawns many
   sub-agents — his run spawned 109) on a **lower model like Opus/Sonnet**, not Fable — running
   deep-research with Fable as every sub-agent would torch your limits. Let the cheap models gather +
   adversarially-check context, then hand it to Fable to make the plan. (This is the inverse of trick
   2 — research goes *down* the ladder, architecture stays *up*.)
5. **Advisor mode (Fable as advisor, Opus/Sonnet as executive).** `/advisor` sets the advisor model;
   whatever model your session is set to is the **executive** that reads/writes/runs tools. So set
   your model to **Opus** and `/advisor fable` — Opus executes, and shares context back to Fable only
   when stuck. Anthropic's Opus+Sonnet-4.6 advisor-mode graph showed the executor "performed better
   for cheaper"; assume the same with Fable advising.

## The through-line

Tricks 2, 4, and 5 are the same idea at increasing sophistication: **Fable does the high-value
architecture/advising; dumber, cheaper models do the reading, researching, and writing.** Combine
with a lower effort dial and a token-reduction skill for compounding savings.

## Why it matters to the estate

This is the tactical playbook behind the estate's already-locked doctrine (Fable for hard one-shots
only; hybrid Fable-plan/Opus-execute — see [[fable-5-one-prompt-builds-puru-2026-07-08-ingest]] and
[[fable-5-three-use-cases-kochel-2026-07-03]]). Concrete adoptions: default our Fable sessions to
**low/medium effort** except on genuinely complex long-horizon jobs; wire **advisor mode**
(model=Opus, advisor=Fable) as a standing cheap-executor pattern; keep `/deep-research` on Opus/
Sonnet sub-agents, never Fable. Reinforces getting off a Fable-only substrate
([[fable-free-orchestration-2026-07-08]]).

## Related

- [[fable-5-one-prompt-builds-puru-2026-07-08-ingest]]
- [[fable-5-three-use-cases-kochel-2026-07-03]]
- [[fable-free-orchestration-2026-07-08]]
- [[prompting-claude-fable-5]]
- [[cheap-model-cost-strategy]]
