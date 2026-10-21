---
type: spec
component: nexus-mission-control
status: design-draft
covers: M1, M2, M3
pitch: ../Pitches/13-nexus-mission-control.md
epic_spec: NEXUS_MISSION_CONTROL_LINEAR_EPIC.md
created: 2026-07-27
---

# Substrate design — M1–M3

Design-only addendum to [[NEXUS_MISSION_CONTROL_LINEAR_EPIC]]. No code authorised. This exists
because the epic spec raised a sizing flag against B2: slice 1 carries fourteen issues and M1–M3
are the substrate most likely to overrun. This converts that prose into a reviewable contract.

**It changes M1's shape.** The pitch describes M1 as widening a union type. Read-only inspection
of `apps/web` shows the real work is consolidating five duplicated client-state classifiers (a
sixth is carved out). Recorded here as a
scope finding for founder review — the pitch remains authoritative until amended.

---

## Finding — `sourceMode` is duplicated six times, and the copies disagree

`SourceBadge` is imported by 24 files, but the *decision* of which mode to render is
reimplemented independently at six sites, with inconsistent signatures:

| Site | Signature |
|---|---|
| `components/command-centre/work-packets/WorkPacketLane.tsx:79` | `(loaded, loading, error)` |
| `components/command-centre/provider-usage/ProviderUsageCockpit.tsx:55` | `(payload, loading, error)` |
| `components/command-centre/mesh-fleet/MeshFleetTile.tsx:46` | `(loading, data, fetchError)` |
| `components/command-centre/live-agent-operations/LiveAgentOperationsMap.tsx:31` | `(payload, loading, error)` |
| `components/command-centre/portfolio-health/PortfolioHealthTile.tsx:62` | `(loading, data, fetchError)` |
| `components/founder/dashboard/CoachBriefs.tsx:77` | `sourceModeFromReport(report) → SourceMode \| null` |

Note the argument **order** differs between otherwise-identical variants. There is no shared
export; `grep "export function sourceMode"` returns nothing.

### Correction to an earlier claim in this document

An earlier revision said "six divergent classifiers" after reading only three of the six. All six
have since been read. The accurate position is narrower: **six implementations, of which two are
effectively identical duplicates and three carry meaningful behavioural divergence; the sixth
solves a different problem.** The corrected breakdown is below. Duplication and divergence are
separate problems and are treated separately.

### What each of the six actually does (all read 27/07/2026)

```
ProviderUsageCockpit:55   if (loading) 'loading'; if (error || !payload) 'degraded'; else 'live'
LiveAgentOperationsMap:31 if (loading) 'loading'; if (error || !payload) 'degraded'; else 'live'
                          ^^ identical to the above except the payload type — pure duplication

PortfolioHealthTile:62    if (loading && !data) 'loading'   ← keeps value on refetch
MeshFleetTile:46          if (loading)          'loading'   ← DROPS value on refetch
                          ^^ otherwise the same shape: !configured → degraded, error sentinel → degraded

WorkPacketLane:79         if (loading && !loaded) 'loading'; if (error) 'degraded'; else 'live'
                          ^^ no data-missing check at all

CoachBriefs:77            reads report.raw_data.source and maps live→live, mock→seed, error→degraded
                          ^^ returns SourceMode | null — a DIFFERENT KIND of function
```

### Is the divergence intentional? — interrogated, not assumed

Tested rather than presumed, because a per-tile tradeoff would be a legitimate reason to leave
these alone:

- **`ProviderUsageCockpit` vs `LiveAgentOperationsMap`** — identical logic. No tradeoff exists to
  defend; this is copy-paste.
- **`MeshFleetTile` vs `PortfolioHealthTile`** — a defensible intent is imaginable: mesh liveness
  is time-critical, so dropping to a spinner rather than showing an ageing fleet value could be
  deliberate. Evidence against: `grep` finds **no test** in either `__tests__` directory pinning
  the loading behaviour, and **no comment** at either function. The bodies are otherwise
  structurally identical, including argument order and the `configured` check — consistent with one
  being copied and a guard dropped. *Honest limit: undefended is not the same as unintentional.
  This is evidence of drift, not proof of it.* Either way the behaviour fails the ratified Q4
  contract, because a spinner is less honest than a timestamped value, not more.
- **`WorkPacketLane:79`** — its signature takes `loaded: boolean`, not the data, so it is
  structurally incapable of checking for missing data. A limitation of the reduced signature
  rather than a considered choice.
- **`CoachBriefs:77`** — genuinely different in kind. It maps a **server-declared** `source` field
  instead of inferring state from client fetch status. That is arguably the more correct pattern,
  and it is a different problem from the other five. **Carve-out below.**

### Consequences under the Q4 contract

1. **Refetch inconsistency.** `MeshFleetTile` discards a perfectly good value the moment a refresh
   starts; `PortfolioHealthTile` retains it. Same user action, different honesty.
2. **Latent false-live in `WorkPacketLane:79`.** With `loaded=true`, no data and no error, it
   returns `'live'`. That is a live claim over absent data — the precise failure Q4 forbids.
   *(Reported as a finding, not fixed here — no code is authorised.)*
3. **Three distinct realities collapse into `'degraded'`** — never configured, fetch failed, and
   upstream error sentinel. `SourceBadge`'s own documentation defines `'degraded'` as *"request
   attempted, fetch failed; rendering a fallback seed"*, so all three render an invented number.

**None of the six can express `stale`** — a real value with an honest age. There is nowhere for it
to sit today. This is the one finding that holds uniformly across all six, and it alone justifies
M1 regardless of how the duplication question is resolved.

### Carve-out — `CoachBriefs:77` is not consolidated by M1

It reads a server-declared source field rather than inferring from client fetch state, returns
`SourceMode | null`, and has no `checkedAt`/`verifiedAt` dimension to migrate. Folding it into a
client-state resolver would force a square peg and would discard the better pattern. M1 leaves it
in place; it is migrated only when its server contract grows the timestamp fields, which is not in
this epic. **M1 therefore retires five copies, not six** — the acceptance criteria below say five.

### What this means for M1

M1 is not a type widening. It is: **introduce the resolver that never existed, and retire six
drifting copies.** The union change is the small part. Acceptance criteria are revised accordingly
in the last section.

---

## The resolver contract

One exported function, one decision, one place to audit.

```ts
type SourceState = 'fresh' | 'stale' | 'unavailable' | 'loading'

interface SourceReading<T> {
  value: T | null              // null whenever state is 'unavailable' or 'loading'
  state: SourceState
  checkedAt: string            // ALWAYS present — when we last tried
  verifiedAt: string | null    // null = never verified; renders "never verified"
  reason?: UnavailableReason   // only when state === 'unavailable'
  citation: { source: string; href?: string }
}

type UnavailableReason =
  | 'never-configured'   // no credential / no bridge (Brain, Pi-CEO)
  | 'fetch-failed'       // request attempted, failed
  | 'upstream-error'     // reached it; it returned an error sentinel
  | 'expired'            // verified once, past hard expiry
```

`expired` is a **reason**, not a fourth state — per the grill's closed state machine.

### Resolution order (single implementation, total function)

```
1. no successful verification ever            → unavailable(never-configured), verifiedAt = null
2. fetch attempted and failed                 → unavailable(fetch-failed),   keep prior verifiedAt
3. upstream error sentinel                    → unavailable(upstream-error), keep prior verifiedAt
4. verifiedAt older than hard expiry          → unavailable(expired),        keep prior verifiedAt
5. verifiedAt older than SLO window           → stale,   value retained, true age rendered
6. otherwise                                  → fresh
```

Loading is a **transport concern, not a source state**. It never replaces a value: a refresh in
flight over an existing value keeps rendering that value at its true age. This resolves the
`MeshFleetTile` / `PortfolioHealthTile` disagreement in favour of retaining the value, which is
the only option consistent with "snapshot-first, never block on the network".

### Windows (from the Q12 charter — reproduced, not re-decided)

| Class | SLO → `stale` | Hard expiry → `unavailable` |
|---|---|---|
| CCW / production | 15m | 2h |
| Delivery | 1h | 24h |
| Finance / wiki | 24h | 7d |

### Invariants a test must pin

- `checkedAt` is non-null in **every** state, including `unavailable`.
- `state === 'unavailable'` ⟹ `value === null`. No seed may occupy a live slot.
- `verifiedAt === null` ⟹ the badge renders **never verified**, never a timestamp derived from
  row creation, `checkedAt`, or `now()`.
- The resolver is total: every input maps to exactly one state. No fallthrough returns `fresh`.

---

## M2 — snapshot table

Generalises `dashboard_health` (`apps/web/supabase/migrations/20260708130000_dashboard_health.sql`),
whose header already states the target contract: *"reported_at driving the staleness disclosure (an
old row renders as 'stale', never silently green)"*. Same RLS shape: authenticated read,
service-role write, no user write policy.

Shape (design sketch — DDL is written under M2, not here):

| Column | Purpose |
|---|---|
| `source` | one of the five; part of the key |
| `snapshot_version` | immutable; what rows and confirm sheets bind to (M7) |
| `checked_at` | **NOT NULL** — every attempt stamps it |
| `verified_at` | **NULLABLE, no default** — never-verified must be representable |
| `state` | resolver output, persisted so the read path does no recomputation |
| `reason` | nullable; set only when state is `unavailable` |
| `payload` | jsonb; **NULL when state is `unavailable`** |
| `citation` | jsonb — source + href |

Two constraints that make the contract structural rather than conventional:

```
CHECK (state <> 'unavailable' OR payload IS NULL)   -- unavailable cannot carry a value
CHECK (verified_at IS NULL OR verified_at <= checked_at)
```

`verified_at` must have **no `DEFAULT now()`**. A default is what silently converts "never
verified" into a fabricated timestamp — it is the single most likely way this contract gets
defeated in implementation, and the migration review should look for it specifically.

Writer boundary, per the Q12 charter: only the trusted server-side ingest/snapshot writer holds
service-role, after signed machine authentication. Never a browser, agent, collector or local
bridge. Sandbox-first — the migration is validated on a Supabase branch, never applied to prod
(`lksfwktwtmyznckodsau`) directly.

---

## M3 — adapters

Three reachable sources (CRM, Linear, GitHub), each independently timeboxed, each returning
`SourceReading<T>`. Brain and Pi-CEO are not adapters in slice 1: they are constants returning
`unavailable(never-configured)` with `verifiedAt: null` (M13).

- A timeout is `unavailable(fetch-failed)` — **never** a seed. This is M3's headline test.
- An adapter never decides its own display state; it reports facts and the resolver classifies.
  One classifier, six retired copies, no drift.
- No adapter may import `fs` or `execFile` — enforced by the static check in M13.

---

## M1 acceptance criteria (RATIFIED 27/07/2026 — supersedes the pitch's)

The pitch's M1 acceptance is *"unit tests cover fresh/stale/unavailable, never-verified and
hard-expiry reasons; all 24 existing call sites still compile."* That is necessary but does not
capture the consolidation. Ratified additions:

1. Exactly **one** exported resolver exists; `grep -rn "function sourceMode"` returns one
   definition, in the shared module.
2. **Five** client-state copies are deleted — `WorkPacketLane:79`, `ProviderUsageCockpit:55`,
   `MeshFleetTile:46`, `LiveAgentOperationsMap:31`, `PortfolioHealthTile:62` — and each call site
   resolves identically to the shared implementation under a shared fixture matrix.
   `CoachBriefs:77` is explicitly out of scope per the carve-out above.
3. The `WorkPacketLane:79` false-live path (`loaded && !data && !error → 'live'`) is covered by a
   regression test asserting `unavailable`.
4. Refetch-over-existing-value renders the retained value at its true age, not `loading` — pinning
   the `MeshFleetTile` behaviour change.
5. A fixture with `verified_at = NULL` renders **never verified** and cannot produce a timestamp.

### Sizing impact

This makes M1 larger than the pitch implies — six call-site migrations plus a behaviour change at
two of them, not a union widening. It also makes M6, M7 and M13 cheaper, since they inherit one
classifier instead of negotiating six. **Net effect on the 2w appetite is judged neutral, but the
risk moves earlier**, which is the desired direction: it surfaces at M1 where there is appetite to
absorb it, rather than at B1 where the proof gate would fail.

The B2 sizing flag stands unchanged.

---

## Founder decisions — both DECIDED 27/07/2026

1. **M1 absorbs the consolidation.** No M1a/M1b split. Splitting would create an intermediate
   state with two classifiers coexisting, which is strictly worse than either endpoint. M1 lands
   the shared resolver, the union widening, and all six call-site migrations as one change.
2. **The `WorkPacketLane:79` false-live is fixed inside M1.** It sits in code M1 already rewrites,
   and shipping an honesty contract around a known false-live is incoherent. It does not become a
   separate bug ticket.

**Consequence for the epic spec:** M1's scope and acceptance criteria in
[[NEXUS_MISSION_CONTROL_LINEAR_EPIC]] are amended to match — the revised criteria in the section
above are now M1's criteria, not a proposal. The pitch's one-line M1 description
(*"Widen the honesty primitive"*) is superseded on scope; every other pitch move is untouched.
