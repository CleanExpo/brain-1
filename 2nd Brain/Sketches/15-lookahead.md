---
type: sketch
component: lookahead
sketch_of: 15-20 moves ahead, not whack-a-mole
status: fat-marker
created: 2026-09-01
---

# Sketch — lookahead

## The founder's own words

> think 15-20 moves ahead, run grill sessions for Phase 2 while Phase 1 builds — "not a
> wack-a-mole process"

## The finding that reshapes this sketch

**The horizon already exists and is already 15.** `queue_refill.py --horizon` defaults to 15
(line 398). It is not the constraint and never was.

**Every source reports CURRENT state. None projects forward.**

| Source | What it measures | Direction |
|---|---|---|
| `source_wired` | `check-wired.py` right now | present |
| `source_enforcement` | `check-enforcement-wiring.py` right now | present |
| `source_unpushed` | `git rev-list --count` right now | present |
| `source_last_gate_run` | the newest `.handoff-logs/*.log` | **past** |

So the queue can only ever be as deep as today's defects. Tonight that was three items, then
zero. **That is the whack-a-mole mechanism, stated mechanically** — not a discipline failure,
and not something a bigger horizon fixes. A reactive source with a 15-deep horizon still
produces a 3-deep queue.

## What already exists and must not be rebuilt

- `wayfinder` — "chart a foggy, bigger-than-one-session effort as a shared map of decision
  tickets on Linear, then work the map one decision per session". This is *exactly* the
  lookahead shape, and it already exists.
- **But `linear-server` is scoped to `/Users/phillmcgurk/RestoreAssist` ONLY.** Measured in
  `~/.claude.json`: top-level `mcpServers` holds railway, exa, x-docs, xapi, second_brain —
  no Linear. The single Linear entry sits under that one project. So wayfinder charts
  RestoreAssist and nothing else in the estate.
- `lexicon.py` — every queue item now resolves to a layer and an earned finish line. A
  projected move can be typed the same way, so the vocabulary for a plan already exists.
- The grill controller takes `--state <path>`, one file per session, so **parallel grills are
  already possible mechanically**. Nothing has ever run two at once.

## The fat-marker shape

```
   TODAY (reactive)                    WANTED (projected)

   check-wired      ---.                  NORTH_STAR goal
   check-enforcement --->  queue              |
   unpushed         ---'   (3 deep)      what must be true before it
   last gate log    ---'                      |
                                         ... 15 moves of that ...
   horizon=15, never filled                   |
                                         queue, actually 15 deep
```

## Rabbit holes / TBD — the leaves this grill must resolve

- **TBD** Where does a *forward* move come from? A projecting source in the producer, a
  wayfinder map, or the Board?
- **TBD** A move 15 deep is a guess. How is confidence marked so a distant move is never
  mistaken for a measured one? This estate's whole failure mode is a guess rendered as a
  fact.
- **TBD** What actually triggers a re-plan? Every completed item, a failed gate, a founder
  message, a schedule?
- **TBD** "Grill Phase 2 while Phase 1 builds" — is that two concurrent controller sessions,
  or one session that emits a Phase 2 sketch as an artefact?
- **TBD** What test proves this is no longer whack-a-mole? Without one, "we plan ahead now"
  is exactly the unfalsifiable claim the lexicon grill just declared a NO-GO.
- **NO-GO candidate** Making Linear the estate-wide task store. It is scoped to one project,
  has already failed in production once, and moving it is a founder-only OAuth grant.

## Appetite

Unset — decided in the grill. Sized in LANES, never in human hours.
