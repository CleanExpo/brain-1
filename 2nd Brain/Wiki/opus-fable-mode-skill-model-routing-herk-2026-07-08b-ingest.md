---
type: wiki
source: "How I Make Opus Think Like Fable (5 easy steps) — Nate Herk / AI Automation (YouTube: https://www.youtube.com/watch?v=XTBWVVcF3Pk, pub 2026-07-07)"
integrated: 2026-07-08
tags: [fable-5, opus, fable-mode-skill, model-routing, effort-levels, dynamic-workflows, process-not-intelligence]
updated: 2026-07-08
---

# "Make Opus Think Like Fable" — Keep the Process, Not the Intelligence

**Tier 3** — creator method. Nate Herk's argument (after spending several thousand dollars on Fable
5 usage): **the model isn't the moat.** Since Fable goes back behind subscriptions, extract its
*process* into a portable skill so cheaper models (Opus 4.8, Sonnet, even open-source) run at an
elevated level. Distinct from Herk's other page [[fable-5-karpathy-llm-wiki-build-herk-2026-07-08-ingest]]
(that's the LLM-wiki build); this is the Fable-mode-skill + routing method.

## Thesis: the moat is instruction + loops, not the weights

"Give a beginner Fable 5 and Karpathy a Sonnet 3.7 — Karpathy builds the better thing." You can't own
a model's intelligence, but you **can own its process** — the way you instruct it, the systems and
loops you build around it. Treat the frontier model as a **teacher/senior engineer packaging what it
knows to hand to a cohort of cheaper junior models**, not as a workhorse.

## The "Fable mode" skill — 5 gates

Extract Fable's working discipline into an installable skill (`Fable mode`) that any model can run.
Method to build it: when Fable produces a deliverable you loved but can't articulate why, **have the
model analyse its own session** — "what did you think about to get here, how did you prove it worked?"
— and turn that into the skill. The five gates:

1. **Scoping** before work — and critically, *not just planning the steps* but **playing devil's
   advocate**: what could go wrong, what are the unknowns. (This adversarial scoping is what Fable
   does well.)
2. **Evidence** before reasoning.
3. **Attacking** — reason adversarially.
4. **Verifying** before declaring done.
5. **Reporting / calibrating.**

Plus standing habits pulled from the **leaked Fable system prompt**: partial recognition from
training ≠ current knowledge (verify it exists); a prompt implying a file exists doesn't mean it
does (check); **address an ambiguous query first, then ask — one question max**; on error, own it,
stay on-problem, keep self-respect. Applied to Opus 4.8, "it feels like the model has been elevated."

## Effort levels are a real lever

From the Fable/Mythos 5 release blog cost-vs-score chart: **Fable-5-low ≈ Opus-4.8-high**. But
**higher effort is not always better** — on extra/max, models "go way longer, get more expensive,
overthink, second-guess, and produce something worse than high would have." Default recommendation:
run **high**, not max, unless the task genuinely needs deep research/comparison. (Effort budget from
the leaked prompt: ~1 for signal facts, 3–5 for medium tasks, 5–10 for deep research/comparison.)

## Model routing table + dynamic workflows

- Give Claude a **routing table** of the models in the toolkit scored on **cost / intelligence /
  taste** (taste = creativity, out-of-box thinking, UI/UX design), plus any workflow-specific columns.
  This is "what separates people getting a ton more for a ton less."
- **Key finding:** dynamic workflows with **Fable orchestrator + Sonnet (or Haiku) workers ≈ same
  result as Fable + Fable workers, at ~3× cheaper.** In one test an **Opus orchestrator delegating to
  Haiku scouts was ~3× cheaper with an identical result.** Fable/Opus plans adversarially and designs
  the steps; cheap workers execute and report back; the orchestrator keeps extending the plan.

## Why it matters to the estate

This is a near-verbatim external restatement of the estate's own [[nexus-prompt]] strategy (wrap any
task to lift Opus/Sonnet/Haiku toward Fable-grade behaviour) and the hybrid-orchestration doctrine —
**Fable/Opus plans + reviews, cheap models execute** — already logged in
[[fable-5-one-prompt-builds-puru-2026-07-08-ingest]] and
[[fable-5-usage-cost-cheat-codes-chase-2026-07-08-ingest]]. Concrete adoptions: (1) the 5-gate
Fable-mode structure maps onto our nexus-prompt gates; (2) the **cost/intelligence/taste routing
table** is a clean artifact to formalise for sub-agent delegation; (3) **default to `high`, not
`max`** to avoid overthink cost — a specific, testable tuning knob for our runners.

## Related

- [[nexus-prompt]]
- [[prompting-claude-fable-5]]
- [[fable-5-usage-cost-cheat-codes-chase-2026-07-08-ingest]]
- [[fable-5-one-prompt-builds-puru-2026-07-08-ingest]]
- [[model-stack-glm-minimax-2026-06]]
- [[claude-fable-5-launch-2026-06-10]]
