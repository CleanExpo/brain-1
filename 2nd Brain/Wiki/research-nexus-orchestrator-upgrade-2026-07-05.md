---
type: wiki
updated: 2026-07-05
---

# Research: /nexus Master-Orchestrator Upgrade (overnight Fable-5 ultracode build, 2026-07-05)

Founder commission (going to bed): give a specialised skill the Fable-5 superpower — think many
moves ahead, orchestrate senior + sub agents + specialist skills per task, deep-research the
non-obvious 1%, injected doctrine every invocation, deployed estate-wide + surfaced in Mission
Control. Target corrected mid-build from `/spm` → **`/nexus`** (the dispatch skill — a better fit).
Ships to founder review as Pi-Dev-Ops **PR #519**. Full spec + audit trail: `.spm/nexus-prime-upgrade.md`.

## What shipped
`/nexus <goal>` becomes a **default-lean master orchestrator**. The wrapper body
(`NEXUS_PROMPT.md`, the fleet SSOT) is byte-unchanged; the upgrade is the skill layer on top.
- **Deterministic fence:** `disable-model-invocation: true` — the fleet can never auto-fire the
  heavy path; only a human-typed `/nexus` reaches it. (The fleet reads the wrapper body directly,
  so it's unaffected.)
- **Seven decline-by-default gates:** appetite → frame & mine → deep research → specialist bench →
  lookahead/pre-mortem → adversarial verify → Executive Read. Each states when to SKIP; skipping
  is the default.
- **No quota:** default fan-out ZERO; the specialist bench is a *menu* (cap ≤3), deployed only
  against a stated need. The baseline it must beat is a bare Fable-5 run with the playbook in context.
- **Research integrity:** credibility tiers + corroboration bar (≥1 Tier-1 or ≥2 independent
  Tier-2) + gap-mining (name a defended divergence from consensus or honestly report none).
- **Founder-first:** every answer leads with an Executive Read (Decision · Why · Risk · Next ·
  Consensus-vs-us), jargon below the fold — legible to a marketing/design founder.
- **Doctrine is a pointer** to FABLE_PLAYBOOK (single SSOT), not a third re-injection.

## Why this shape — the process caught its own slop
The v1 design was itself sent through a 5-critic adversarial judge panel and scored **41/100,
REDUCE-SCOPE**. The critics found v1 committed the exact anti-patterns it named: an "8-10 skills
per task" *quota* is volume-scaling; model-inferred mode detection isn't deterministic; a doctrine
block was a third copy of what's already injected. v2 closed all 8 blockers; a 4-auditor
battle-test then verified restraint (small ask → zero machinery), integrity, founder-legibility,
and that all 8 blockers were closed with `NEXUS_PROMPT.md` untouched. This is the anti-slop rigor
the founder asked for, turned on the build itself. Method: [[research-anthropic-engineers-prompting-2026-07-05]]
(right-altitude specs, loop-engineering with a separate verifier, 1%-insight gap-mining).

## SOTA grounding (fetched sources, 2026)
Right-altitude specs (Anthropic effective-context-engineering: over-prescription creates
fragility); separate-verifier loop-engineering; Shape-Up appetite; 1%-insight mining (gap-mining,
flip-rate, source-quality-over-SEO-rank); orchestrator + parallel-subagents-with-contracts;
native frontier lookahead over external MCTS. Anti-patterns actively guarded: consensus-without-
flip-test, volume-scaling, citation-decoration (14-95% hallucination), single-pass "deep" research.

## Deferred (grounded follow-up ticket, NOT done)
Mission Control surface — lives in CleanExpo/Unite-Group apps/web (`skill-evolution.ts` + a
`cc_tools` Supabase row needing a migration + end-to-end render verification), a different repo
with dual dirty checkouts. Split out per the panel to avoid shipping a dead record.
