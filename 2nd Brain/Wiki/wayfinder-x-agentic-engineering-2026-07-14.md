---
type: wiki
updated: 2026-07-14
---

# Wayfinder × Agentic Engineering — planning layer meets software factory

## Why this matters

Phill's thesis (2026-07-14): IndyDevDan's agentic-engineering doctrine ([[agentic-engineering-over-loop-engineering-2026-07-14-ingest]]) and Matt Pocock's `/wayfinder` skill work hand in hand. They attack the same problem from opposite ends — Pocock charts the way when the destination is foggy; IndyDevDan industrialises execution once the way is clear. Together they cover the two human constraints IndyDevDan names (planning at the start, review at the end) with a tracker-native workflow the estate can run on Linear today.

## What wayfinder is (Matt Pocock, skills v1.1)

- Plans "a huge chunk of work — more than one agent session can hold" as a **shared map of decision tickets** on the repo's issue tracker; it "plans, it doesn't do." Source: [mattpocock/skills wayfinder SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md), [aihero.dev/skills-wayfinder](https://www.aihero.dev/skills-wayfinder).
- The map is one issue labelled `wayfinder:map` holding the destination, decisions-so-far index, the **fog** ("not yet specified"), and out-of-scope; child issues are the tickets; blocking uses the tracker's native dependencies; the **frontier** = open unblocked tickets.
- Four ticket types: **Research** (AFK — agent alone, fired in parallel), **Prototype** (HITL), **Grilling** (HITL — only resolves through a live exchange; the agent never answers its own questions), **Task** (either).
- Discipline: one ticket per session (research excepted); claim before working; record answers as resolution comments; refer to tickets by name, never number; only ticket a question once it's sharp enough to phrase precisely.
- Position in Pocock's pipeline: wayfinder sits **upstream** of `/to-spec` and `/to-tickets` — run it when there's too much fog to spec directly; skip it when scope is already specifiable. See [[pocock-skills-v11-wayfinder-pipeline-2026-07-14-ingest]].

## Why they mesh

| Constraint | Wayfinder (Pocock) | Software factory (IndyDevDan) |
|---|---|---|
| Unit of work | Decision ticket | AI developer workflow (ADW) |
| When it applies | Destination foggy, work > one session | Route known, work repeatable |
| Human role | HITL grilling/prototype tickets | Plan prompt at start, review at end |
| Agent role | AFK research on parallel branches | Scout/plan/build/test agents in sandboxes |
| Shared state | Tracker map + blocking | Kanban queue; code moves tickets between states |

- Both are **tracker-centric**: tickets are the shared memory between humans and agents, which is exactly how the factory's router agent picks up work. A resolved wayfinder map emits precisely the spec'd, sliced tickets ("to-spec → to-tickets") that a factory ADW can execute without an engineer translating tickets into prompts.
- Wayfinder's one-decision-per-session discipline is the planning-side complement to the factory's parallelism: parallelise AFK research and execution, **never decisions**.
- IndyDevDan's "engineers show up at the two constraints" = wayfinder's HITL/AFK split, formalised as ticket types.

## Combined estate flow (Linear-native)

1. Foggy, multi-session effort lands → chart a wayfinder-style map as a Linear project: one `wayfinder:map` issue (destination, decisions index, fog, out-of-scope) + named child tickets with native blocking.
2. HITL grilling tickets run through the estate's `grill-me` (already adapted from Pocock; grill transcripts land in vault `Grills/`); prototype tickets follow the Sketches → fat-marker discipline.
3. AFK research tickets fan out to parallel subagents immediately at charting time.
4. When the way is clear: decisions → Pitch (Shape Up) → spec'd atomic tickets → the factory side executes (`pm-core` claim → branch → CI → PR), with code gates routing failures back to build agents per the ADW ladder.
5. Review stays human until the ADW earns ZTE trust — the second constraint.

## Tension to respect

Wayfinder refuses execution; the factory refuses fog. The failure mode each prevents: factory ADWs pointed at an uncharted destination produce confident slop; wayfinder maps that never hand off to ADWs produce planning theatre. The handoff moment — "the way is clear" — is the estate's go/no-go gate between them.

## Related

- [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]] — the execution-side doctrine
- [[pocock-skills-v11-wayfinder-pipeline-2026-07-14-ingest]] — wayfinder in Pocock's own skill pipeline
- [[pocock-afk-software-factory-2026-07-14-ingest]] — Pocock's own factory (the two creators converge)
- [[autonomous-sdlc]] — the estate's plan→build→test→ship implementation
- [[indydevdan-video-catalog-2026-07-14]] / [[mattpocock-video-catalog-2026-07-14]] — full source catalogs
