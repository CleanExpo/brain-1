---
type: sketch
component: capability-evaluation-harness
status: draft
appetite: 1w
created: 2026-07-24
rabbit_holes:
  - "What exactly is the unit being scored — one skill invocation, one agent task, or one end-to-end governed handoff?"
  - "Deterministic graders, LLM-judge, or both — and how to avoid repeating the llm_as_judge_stub failure."
  - "Where a score is recorded such that it CANNOT be fabricated, given the registry gate only proves a cited file exists."
  - "Whether tools/harness-pilot is the runtime or a separate thing that happens to look similar."
  - "What 'clean run' means precisely, given three existing specs say 5 runs / 7 days / 3 loops."
  - "Who ratifies a promotion, and whether Board sign-off is per-capability or per-class."
  - "Cost ceiling if any grading involves model calls."
no_gos:
  - "No promotion of any capability past EXPERIMENTAL as part of building this."
  - "No new vendor, platform, or large dependency."
  - "No production DB writes, deploys, secrets, provider or schema changes."
  - "No editing the 36 apps/web/.claude/agents definitions as part of this work."
  - "No second registry, control plane, or evidence store — extend what exists."
  - "No scores rendered to a founder surface before they are computed by running code."
links:
  - "[[05-nexus-skills-os]]"
  - "[[capability-layer-unexecutable]]"
evidence_paths:
  - "/Users/phillmcgurk/Unite-Group/scripts/capability-registry.mjs"
  - "/Users/phillmcgurk/Unite-Group/config/capability-registry.baseline.json"
  - "/Users/phillmcgurk/Unite-Group/tools/harness-pilot/"
  - "/Users/phillmcgurk/Unite-Group/apps/web/scripts/skill-eval-runner.mjs"
  - "/Users/phillmcgurk/Unite-Group/apps/web/src/lib/operator-gateway/skill-evolution.ts"
  - "/Users/phillmcgurk/Unite-Group/apps/web/docs/operator-gateway/self-evolving/skill_evolution_registry.jsonl"
  - "/Users/phillmcgurk/Unite-Group/docs/constitution/CHAPTER-6-authority-delegation-and-agent-autonomy-v0.1.md"
---

# Sketch 08 — Capability evaluation harness

## Why this exists

The capability registry gate (shipped 24/07/2026) proves a capability is **named**
and that a cited evidence path **resolves to a real file**. It cannot tell you
whether the capability is any **good**. That is the floor, and this sketch is the
next storey.

Verified state it is built on:

- All ten scores in `skill_evolution_registry.jsonl` cite evidence files that do
  not exist; the runtime source is a hardcoded array (`skill-evolution.ts:94`).
- The only real skill eval is structural — does `SKILL.md` parse, is it within a
  line budget. Document hygiene, not capability.
- "N clean runs before promotion" exists in three specs with three different
  numbers and zero implementation.
- `tools/harness-pilot/` already runs a task through a model ladder, validates
  output against a JSON schema, and is offline-deterministic with 25 tests.

## The shape

```text
capability registry (exists)
        -> fixture set per capability        [WHO WRITES THESE?]
        -> harness runs capability on fixture [REUSE harness-pilot?]
        -> grader scores the output           [DETERMINISTIC? JUDGE? BOTH?]
        -> run record written, append-only    [WHERE, SUCH THAT IT CANNOT BE FAKED?]
        -> clean-run streak accumulates       [WHAT COUNTS AS CLEAN?]
        -> promotion proposed at threshold
        -> Board/founder ratifies             [PER CAPABILITY OR PER CLASS?]
        -> registry status moves off EXPERIMENTAL
```

## Boxes

**Fixture set** — inputs plus expected properties for one capability. Positive,
negative, ambiguous, stale-source, injection, boundary. Lives beside the
capability, not in a central pile.

**Runner** — takes capability + fixture, produces an output artefact. Must be
reproducible offline or the score is not evidence.

**Grader** — turns an output into a pass/fail plus a reason. The estate has
already shipped `llm_as_judge_stub`; whatever this is, it must not be that.

**Run record** — append-only, content-addressed, and the thing the registry gate
already checks for. The binding between "score" and "record" is the whole point.

**Promotion rule** — streak length, what resets it, and who signs.

## Connection lines without a protocol yet

- registry → fixtures: how does the harness know which fixtures belong to a capability?
- runner → record: what makes the record unforgeable rather than merely present?
- record → registry gate: the gate currently proves a file exists; what makes it prove the file was *produced by a real run*?
- streak → promotion: does a failed run reset to zero, or decrement?

## Fidelity note

This is a fat-marker sketch on purpose. Every bracketed capital in the shape is a
grill leaf. If it reads as specifiable, it has been over-drawn and should be cut
back before the grill starts.
