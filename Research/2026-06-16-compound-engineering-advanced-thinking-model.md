---
type: research-note
topic: compound-engineering
source_repo: https://github.com/EveryInc/compound-engineering-plugin
date: 2026-06-16
status: researched
---

# Compound Engineering Advanced Thinking Model

## Executive Read

EveryInc's Compound Engineering plugin is not mainly a code generator. It is an
operating model for agentic development: strategy anchors the product, ideation
expands options, brainstorming defines what should exist, planning defines how
to build it, work executes, review catches defects through specialist lenses,
and compound captures reusable lessons so future work starts smarter.

The transferable idea for Pi-CEO and Unite-Group is to turn every development
cycle into an evidence-backed loop:

1. Ground the request in strategy, project context, history, and external
   research.
2. Expand the idea beyond the literal prompt.
3. Produce a durable requirements or decision artifact before implementation.
4. Produce a plan with confidence gates, risks, tests, and boundaries.
5. Execute in small units with verification.
6. Run multi-agent specialist review.
7. Capture the learning back into the 2nd brain, skills, CRM, and future
   planning context.

## Source Findings

- The plugin README frames the philosophy as making each unit of engineering
  work easier than the last.
- The core loop is strategy, ideate, brainstorm, plan, work, review, compound,
  with product pulse as the read-side feedback loop.
- `ce-ideate` is the closest match to the user's current gap: it generates and
  critiques multiple grounded ideas before selecting one for deeper definition.
- `ce-brainstorm` separates WHAT from HOW and keeps product decisions out of
  implementation planning.
- `ce-plan` separates planning from execution and includes confidence checks,
  research, requirements traceability, risks, and test scenarios.
- `ce-code-review` uses specialist reviewer personas, confidence anchors, and
  deduplication before merge.
- `ce-compound` creates structured solution documents and updates vocabulary so
  future agents can retrieve and reuse knowledge.

## Adoption Shape For Pi-CEO

Recommended name: `compound-development-loop`.

Initial integration should not install the plugin blindly into production. The
safer move is to absorb the workflow primitives into Pi-CEO's existing system:

- Strategy anchor: maintain `STRATEGY.md` or a 2nd-brain equivalent per project.
- Idea expansion: use the new `scripts/idea_expansion.py` before work creation.
- Requirements artifact: create a lightweight brainstorm/decision brief before
  implementation for anything ambiguous or strategic.
- Plan artifact: require plan fields for scope, affected files, tests, risks,
  acceptance checks, and confidence.
- Multi-agent review: map review pillars to Pi-CEO specialist auditors and the
  Senior PM ledger pattern already requested by the operator.
- Compound capture: after implementation, write a solution note and update
  reusable skills or AGENTS guidance only when the learning is repeated and
  bounded.
- Product pulse: feed usage, errors, CRM approvals, and operator decisions back
  into the next strategy and ideation pass.

## First Implementation Candidate

Add an approval-gated workflow:

`operator idea -> idea expansion -> research lanes -> requirements brief ->
implementation plan -> work -> review -> compound note -> CRM/2nd-brain update`

The first production-grade version should be a callable command or route, not a
silent cron. Cron can discover candidate capabilities, but idea expansion needs
the operator's raw intent and should preserve human approval.

## Risks

- Process bloat: too many mandatory documents will slow small fixes.
- Over-expansion: the agent can turn every prompt into a bigger program than the
  operator intended.
- Memory pollution: bad lessons are worse than no lessons if they become future
  defaults.
- Unverified plugin adoption: installing the full external plugin into the
  operational environment creates unknown behavior and agent-routing drift.

## Recommendation

Adopt the model, not the package, first.

Use EveryInc's plugin as design inspiration and benchmark source. Implement the
loop natively in Pi-CEO around the existing 2nd-brain, Unite-Group CRM, Hermes
lanes, capability scout, and Senior PM audit flow. Treat direct plugin install as
a sandbox experiment after the native workflow is working and measurable.
