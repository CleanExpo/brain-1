---
type: adoption-decision
system: pi-ceo
decision: compound-development-loop
date: 2026-06-16
status: active
---

# Adopt Compound Development Loop

Decision: use `compound-development-loop` as the named operating layer for
Pi-CEO development work.

Rationale: the operator is not an engineer, so the system must not wait for an
engineer-complete prompt. The agentic layer should expand raw ideas, research
adjacent advances, plan the full path, build safely, review with specialist
auditors, and compound the learning into the 2nd brain and CRM.

Implementation state:

- Skill added: `skills/compound-development-loop/SKILL.md`
- Ops runbook added: `docs/ops/compound-development-loop.md`
- TAO skill routing updated: feature, spec, plan, and spike intents receive the
  loop first.
- Regression test added: `tests/test_compound_development_loop_skill.py`

Boundary:

The loop increases structure by design. Expansion is not permission to
auto-build every adjacent idea; adjacent ideas become approval tasks or research
lanes unless explicitly approved for the current build.
