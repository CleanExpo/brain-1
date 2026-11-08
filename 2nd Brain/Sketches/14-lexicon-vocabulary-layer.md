---
type: sketch
component: lexicon-vocabulary-layer
status: fat-marker
created: 2026-09-01
---

# Sketch — the lexicon / vocabulary layer

## The founder's own words

> "my messages are snap shots of a thought in time"

> "build it" must resolve to *build what* (foundation / frontend / backend / connectors)
> and *it* (remaining tasks / to a paying customer / friction-tested)

## Why this is the parent of the other three gaps

The queue producer, the objection resolver and any 15-move lookahead all consume the
founder's shorthand. Plan Phase 2 in an undefined vocabulary and every downstream item
inherits the ambiguity. So this is grilled first, alone.

The other three gaps are decomposed OUT of this session and grilled separately:
`15-lookahead`, `16-role-split-guardrails`, `17-mission-control-visual-grade`.

## What is already true — measured 01/09/2026, not assumed

| Claim | Verdict | How |
|---|---|---|
| No CONTEXT.md or UBIQUITOUS_LANGUAGE.md defines `build` or `ship` as a scope word | **TRUE** | `grep -rniE '(build\|ship)\s*[:—\|]'` across every such file returned nothing |
| Delivery ladder `BUILT -> RELEASED_AWAITING_OUTCOME -> OUTCOME_PROVEN` exists in done-harness | **FALSE** | `RELEASED_AWAITING_OUTCOME` appears in **zero files estate-wide**. Positive control on `NOT_STARTED` returned hits from the same command shape, so the null is real. |
| `donectl.py` knows any delivery state besides `NOT_STARTED` | **FALSE** | it is the only value in the entire skill |
| `brain.js` can retrieve estate context by question | TRUE, with a caveat | nearest-match, **no "no match" verdict** — needs the relevance floor built into `resolve_objection.py` |

**The correction that reshapes this sketch.** My own earlier plan file asserted the three
delivery states "exist as machine-checkable states already". They do not exist at all. So
this layer cannot simply *bind to* an existing ladder — the ladder is part of what gets
built, or the binding target has to change.

## The fat-marker shape

```
   founder types a snapshot                    "build it"
            |
            v
   +--------------------+
   |   WHAT   (layer)   |   foundation | frontend | backend | connectors
   +--------------------+
            |
   +--------------------+
   |   WHICH  (finish)  |   remaining tasks | to a paying customer | friction-tested
   +--------------------+
            |
            v
   a queue item that already carries a proof command
            |
            v
   queue_refill.py  ->  resolve_objection.py  ->  keep-going.sh
```

## Rabbit holes / TBD — the leaves this grill must resolve

- **TBD** Does the delivery ladder get BUILT here, or does WHICH bind to something that
  already exists (a gate's exit code, a Linear state, an observable in production)?
- **TBD** Is the lexicon a **file the agent reads**, or a **script that rejects**? Prose
  cannot notice it has rotted; every other doc in this estate that stated a fact went
  stale. A resolver that exits non-zero on an unresolvable phrase can fail.
- **TBD** What happens on an AMBIGUOUS input — refuse, or resolve to a default and say so?
  Refusing puts the founder back in the loop, which is the thing being removed. Defaulting
  silently is the fake-as-real failure.
- **TBD** Who owns the WHAT list? Four layers is the founder's own decomposition. Whether
  a fifth ("content", "data") is needed is unknown.
- **TBD** Does WHICH apply per-item, per-session, or per-project?
- **TBD** Does this layer read the founder's message directly, or only queue items after
  the producer has written them?
- **NO-GO candidate** A general NLU layer. Not in scope; this is a fixed vocabulary with
  a finite set of terms.

## Appetite

Unset — decided in the grill. Sized in LANES, never in human hours.
