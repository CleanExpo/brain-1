---
type: wiki
status: shaped
updated: 2026-07-08
tags:
  - fable
  - fable-free
  - orchestration
  - model-routing
  - resilience
---

# Fable Free — get the estate off a Fable-only substrate

**Fable Free** means the estate no longer *defaults* to the Fable 5 model. It is the resilience
companion to [[claude-fable-5-launch-2026-06-10]] (which documents what Fable is + its
refusal/fallback wiring) and the operational instantiation of the ratified thesis in
[[model-stack-glm-minimax-2026-06]]: "closed models can be rug-pulled overnight, as happened with
Fable — de-leverage so no single closed-model rug-pull kills autonomous loops."

This page was **re-shaped after an adversarial pass** (2026-07-08). The first draft framed a neat
"three-layer resilience ladder"; the review showed two of the three layers never leave Anthropic
and so defend nothing against the actual risk, and that the flashy CMUX "race" primitive is wrong
for resilience. What survives is smaller, truer, and split into a shipped part and a separate
pitch. Decision + evidence: [[../Outcomes/2026-07-08-fable-free-orchestration]].

## The two axes people conflate

Resilience here is **two unrelated failure modes**, not one ladder:

| Axis | Trigger | Stays inside Anthropic? | The fix |
|---|---|---|---|
| **Content refusal** | Fable's safety classifiers decline → `stop_reason:"refusal"` (HTTP 200) | Yes — retry targets another *Claude* model | Correctness handling on any Fable call |
| **Provider availability** | Anthropic overload/outage → 429/529/5xx, Max-plan pull | No — must reach a *non-Anthropic* provider | Client-side ordered failover chain |

Anthropic's server-side `fallbacks` param and `fallback-credit` only address the **refusal** axis —
the docs are explicit that rate-limits/overloads/server-errors are returned as-is and *never* fall
back. So Anthropic's own fallback machinery does **nothing** for an availability outage. Any design
that treats "we have fallbacks configured" as outage protection is wrong.

## What shipped now — the default flip (this is "Fable Free")

The minimum that satisfies "stop depending on Fable 5" is **one line**:
`~/.claude/settings.json` `"model": "claude-fable-5[1m]"` → **`"claude-opus-4-8[1m]"`** (done
2026-07-08). Opus 4.8 is the standing orchestrator ("one of the best orchestrator models in the
game until Fable supersedes it" — CMUX source). This alone:

- Removes the hard dependency — the estate boots on Opus, not Fable.
- **Halves model cost** — Opus $5/$25 vs Fable $10/$50 per MTok.
- **Reduces refusal exposure** — the aggressive bio/cyber classifiers are *Fable-specific*; Opus
  4.8 doesn't carry them, so the whole refusal axis largely disappears for default work.

### Fable carve-out allowlist (where Fable 5 is still worth it)
Flipping the default is *not* a ban. Fable 5's real edge (multi-day autonomy, first-shot
correctness on hard specs, SOTA vision) is requested **explicitly per-route** via `/model` or a
per-agent model override — never as the ambient default. Keep Fable only for:

1. **Nightshift long-horizon executor** ([[nightshift_autonomous_run]] class) — multi-hour
   autonomous coding where first-shot correctness compounds.
2. **SOTA-vision tasks** — floor-plan / image-reasoning routes that Opus underperforms.
3. **Explicitly capability-critical one-shots** the operator flags at dispatch.

If a route isn't on this list, it runs on Opus/Sonnet. An empty or hand-wavy carve-out means the
flip is a full retreat from Fable — which is fine, but decide it on purpose.

## What is a SEPARATE pitch — provider-outage failover (the real L2)

Surviving an Anthropic outage is a different project from "stop defaulting to Fable," and must not
be bundled under this page's name. Its shape, when built:

- **Ordered fallback chain, not a race.** Try Opus → on unavailability GLM-5.2 → MiniMax-M3. 1×
  compute in the happy path. Racing a heterogeneous fleet (the [[cmux-multi-agent-orchestration-2026-07-06]]
  pattern) is N× cost forever and presupposes a correctness oracle the estate doesn't have for
  open-ended agentic work — it breaches the ~$15/day ceiling ([[RA-2026]] decisions). Reserve
  racing for a narrow, explicitly-flagged class with a cheap deterministic verifier + real latency
  pressure (e.g. a hot-fix). Adopt CMUX's *access primitive* (send/read/open/close via tmux/nexus),
  not its "race" default.
- **Gaps that must close first** (else "overnight resilience" is a false claim per
  [[feedback_no_false_capability_yes]]):
  - **OpenRouter is itself a SPOF** — GLM + MiniMax both route through it; one outage/billing lapse
    removes the entire non-Anthropic tier. Needs a direct vendor path (Zhipu/MiniMax direct) or a
    second router or a local-weights floor (Gemma/Qwen). Honor per-consumer keys
    ([[reference_openrouter_keys]]).
  - **Codex is barred from autonomous loops** ([[feedback_anthropic_first]]: precision-only) — drop
    it from any autonomous-fallback roster.
  - **Anthropic auth is interactive OAuth; the long-lived service token isn't provisioned**
    ([[anthropic_api_key_state]]) — an auth SPOF that kills overnight loops independent of model
    availability. Provision the service token before claiming unattended resilience.

## OpenRouter MoA / Fusion — evaluated as a Max-outage fallback (2026-07-08)

Considered when Max (Anthropic OAuth) is unavailable. **OpenRouter Fusion** (`model:
openrouter/fusion`) is the productised Mixture-of-Agents: fan the prompt to a panel, a judge
extracts consensus, an aggregator synthesises one answer. Reported: the Budget preset (Gemini 3
Flash + Kimi K2.6 + DeepSeek V4-Pro) lands within ~1% of Fable 5 quality at ~half Fable price;
full-MoA framings cost up to ~80× a single Opus call.

**Verdict: a RESERVED quality hop, not the default failover.** Two reasons it isn't the resilience
answer: (1) it *is* the N×-compute panel/"race" pattern this page already rejected for resilience —
an ordered chain is 1× in the happy path, MoA is 2–3× (Fusion) to ~80× (full) every call, which
breaks the ~$15/day ceiling if routine; (2) it routes **through OpenRouter**, the exact SPOF flagged
below — so it survives an *Anthropic* outage but not an *OpenRouter* one. Where it genuinely fits:
a quality-preserving hop for the **high-stakes synthesis/orchestrator seat** when Max is gone —
**not** for the binary Prove-It judge (Sonnet already calibrated at 0% disagreement; MoA there is
pure cost for a solved problem). Adopting Fusion as a *primary* substrate is a Board call
(strategic-substrate change); as one cost-capped fallback hop it's within the ordered-chain design.

## Residual single points of failure (honest)
- The default flip de-risks the *model*, not the *provider* — Opus is still Anthropic. Only the
  separate outage-failover pitch addresses an Anthropic-wide outage.
- The orchestrator/harness (Claude Code, Hermes) is shared by every path — Fable Free doesn't touch it.

## Related
- [[cmux-multi-agent-orchestration-2026-07-06]] — source of the (rejected-as-default) race pattern; access primitive is the keeper
- [[claude-fable-5-launch-2026-06-10]] — Fable facts + refusal/fallback wiring
- [[model-stack-glm-minimax-2026-06]] — ratified de-leverage thesis + workhorse models
- [[fable-unknowns-field-guide]] · [[prompting-claude-fable-5]] · [[research-fable-estate-audit-2026-07-05]] — rest of the Fable Updates cluster
