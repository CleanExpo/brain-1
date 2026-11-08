---
type: wiki
updated: 2026-07-20
description: "Portfolio operating thesis + shared engineering structure. Every restoration job emits signal about the work AND the worker; close the loop so it compounds into the restorer and back up into standards, pricing, and training. Spans RestoreAssist, DR-NRPG, CARSI, Unite-Group/Synthex/Nexus. Design only — no build."
---

# Improve the Job, Improve the Restorer

> **Status:** design / thesis. No code, no schema migration committed. This page is the
> canonical, pullable artifact — RA-anchored engineering structure lives at
> `RestoreAssist/docs/specs/2026-07-20-improve-the-job-improve-the-restorer.md` and links back here.
> **Provenance:** founder brief (2026-07-20), shaped in a parallel Codex phone session that
> did not sync to this workstation. Where that discussion holds detail I could not pull, it is
> flagged under [Open questions](#open-questions) rather than invented.
> Related: [[master-plan-2b-by-2028-v3]] · [[decisions/2026-05-10-empire-overview]] · [[exit-thesis]] · [[intelligence-flywheel-note]]

## The thesis in one line

Every restoration job emits two kinds of signal — about the **work** (quality, compliance,
price) and about the **worker** (competency, gaps, growth). Today the work-signal improves the
job *in the moment* and then evaporates; the worker-signal is barely captured at all. The thesis
closes that loop so both **compound**: into the restorer, and back up into the standards, pricing,
and training that shape the next job.

"Improve the Job" and "Improve the Restorer" are not two goals — they are the same flywheel seen
from two ends.

## Why this is a portfolio thesis, not a RestoreAssist feature

Each Unite-Group business is already one stage of this flywheel. The thesis is to *wire the stages
together* rather than run them as separate products.

| Business | Role in the flywheel | Flywheel verb |
|---|---|---|
| **RestoreAssist** | Where the job happens — field inspection → scope → report, Live Teacher coaching, safety/gate engine | **Sense + act** (emits worker signal, delivers in-the-moment coaching) |
| **DR-NRPG** | The standards + national restoration pricing backbone the job is measured against | **The rulebook** (defines "correct"; receives pricing-variance signal) |
| **CARSI** | Formal S500/S520 education + Southern-Hemisphere designations that close identified gaps | **The school** (a competency gap becomes a recommended course) |
| **Unite-Group / Synthex / Nexus** | Intelligence, data bus, and distribution substrate | **The nervous system** (moves signal between stages; anonymised aggregate → curriculum/pricing tuning) |

The loop:

```
   ┌───────────────────────────────────────────────────────────────┐
   │                                                               │
   ▼                                                               │
[1] Job executed            [2] Signals emitted        [3] Restorer competency
    RestoreAssist field         overrides, gate-gaps,       updated (per-restorer
    workflow, priced/            completion deltas,          mastery profile —
    standardised by DR-NRPG      report rework, safety,      the missing keystone)
                                 pricing variance                    │
   ▲                                                                 ▼
   │                                                          [4] Gaps → learning
[6] Aggregate data →                                              CARSI course /
    better standards & pricing                                    designation closes
    (NRPG bands, CARSI curriculum;                                the specific gap
    Unite-Group/Synthex distributes)                                  │
   │                                                                  ▼
   └──────────────────────────  [5] Better restorer → better job ◄───┘
                                     personalised Live Teacher +
                                     closed skill gap raise the
                                     next job's quality
```

## What already exists (verified in the RestoreAssist codebase, 2026-07-20)

The substrate is largely built. The signals are captured; nothing rolls them into the restorer.

- **The job workflow** — `Inspection` → `Scope`/`ScopeItem` → `Report` → `EquipmentDeployment`,
  with `MoistureReading`, `InspectionPhoto`, `MakeSafeAction` (RA-1136a safety gate).
- **In-the-moment coaching** — Live Teacher (RA-1132): `LiveTeacherSession`, `TeacherUtterance`,
  `TeacherToolCall`; code in `lib/live-teacher/` (`context-engine.ts`, `build-teacher-context.ts`,
  `citation-validity.ts`, `gate-metrics.ts`, `router.ts`). Surface: `app/dashboard/learn`,
  `app/api/live-teacher`.
- **The rulebook, in-app** — `StandardsChunk` (S500/S520/AS-NZS, pgvector RAG), citation validity
  against an in-repo S500 section map.
- **The progress spine** — `ClaimProgress` → `ProgressTransition` (append-only, integrity-hashed,
  subpoena-grade) with `softGaps`/`auditGaps` (RA-1389) already recording where a restorer
  advanced despite a gate gap. `lib/progress/` (`gate-policy.ts`, `guards/`, `service.ts`).
- **Latent worker-signal already written but never aggregated:**
  - `TeacherUtterance.userOverride` / `overrideReason` / `clauseRefs` / `confidence`
  - `LiveTeacherSession.startCompletionPct` / `finalCompletionPct` (RA-7052)
  - `ProgressTransition.softGaps` / `auditGaps`
  - `ReportApproval` edits + `Feedback`
  - `MakeSafeAction` completions

**The gap:** there is no per-restorer competency aggregate anywhere. That single missing model is
the keystone of this thesis.

## Shared engineering structure (design)

Five layers. Layers 0–2 are the new shared substrate; Layer 3 is feedback edges into surfaces that
mostly already exist.

### Layer 0 — Competency taxonomy (the shared contract)

A registry of competency **dimensions** grounded in IICRC S500/S520 domains: water category & class,
moisture mapping, drying strategy, equipment sizing, containment & mould, safety/PPE, documentation,
scope accuracy, pricing/estimating. This taxonomy is the *vocabulary every product speaks*. It is the
real cross-product engineering artifact — RA emits against it, CARSI maps courses to it, NRPG maps
pricing/clauses to it.

- **SSOT home (open):** DR-NRPG standards repo, a new shared package, or Unite-Group Nexus. See
  [Open questions](#open-questions).

### Layer 1 — Signal layer: `CompetencySignal` (append-only)

A normalized, product-agnostic event. **No new capture points** — a single emitter reads what RA
already writes (the latent signals above) and normalises them:

```
CompetencySignal {
  id, orgId, userId,
  dimension,          // Layer-0 taxonomy key
  source,             // "teacher_override" | "gate_gap" | "completion_delta"
                      // | "report_rework" | "safety_adherence" | "pricing_variance"
  valence,            // +/- (did this evidence raise or lower confidence in the dimension?)
  weight,             // signal strength
  evidenceRef,        // {entityType, entityId} — points back at the immutable source row
  occurredAt          // DB-default; never caller-provided (matches ProgressTransition discipline)
}
```

Append-only, immutable, org-scoped. Mirrors `ProgressTransition`'s audit posture.

### Layer 2 — Competency aggregate: `RestorerCompetency` (per user × dimension)

A rolling **EWMA-decayed mastery** score (0–1), plus evidence count, trend, last-signal-at. Computed
by a **pure deterministic reducer** over the `CompetencySignal` log (fully testable; no ML). Keyed to
the Layer-0 taxonomy, scoped by `getEffectiveOrganizationId`.

### Layer 3 — Feedback edges (what makes it a flywheel, not a report)

- **→ RestoreAssist Live Teacher:** `context-engine.ts` / `build-teacher-context.ts` read the
  restorer's profile and personalise coaching — emphasise weak dimensions, relax verbosity where
  mastered, tune confidence thresholds. This is the edge that turns the loop.
- **→ CARSI:** competency gap → recommended course / designation. Contract: `dimension → CARSI course id`.
- **→ DR-NRPG:** anonymised, aggregated competency + job-outcome data → refine pricing bands and
  standards guidance. Contract: `dimension → NRPG pricing band / clause`.
- **→ Restorer dashboard** (`app/dashboard/learn`, exists): mastery map, trend, "next teachable
  moment," targeted micro-lessons drawn from `StandardsChunk` RAG.
- **→ Manager/Org:** team competency heatmap (opt-in — see governance).

### Cross-product data contracts (the actual engineering work)

1. `CompetencyTaxonomy` — shared registry, SSOT for dimensions.
2. `CompetencySignal` envelope — product-agnostic event schema.
3. `dimension → CARSI course` mapping.
4. `dimension → NRPG pricing/standard clause` mapping.
5. **Transport:** the existing Nexus bus (git + Supabase, per [[nexus-mesh-note]]). Raw signals stay
   org-scoped; only **anonymised aggregates** cross to NRPG pricing / CARSI curriculum tuning.

## Governance & invariants (must hold)

- **A0 provenance firewall unaffected.** Competency is *derived*; it never mutates
  `operator_measured` or `underlay_reference` geometry.
- **Append-only audit.** `CompetencySignal` is immutable, matching `ProgressTransition`.
- **Coaching, not surveillance.** Default visibility: the **restorer owns their profile**.
  Manager/org visibility is opt-in and config-gated. This is a deliberate ethical line — flagged for
  **founder/Board ratification** before any build.
- **No raw cross-org pooling.** Only anonymised aggregates feed NRPG/CARSI.
- Org-scoped everywhere; no new PII egress.

## Explicitly out of scope (this is design)

No ML training, no automated performance-management or discipline, no build, no schema migration.
The deliverable is the structure and the contracts.

## Open questions

Detail likely resolved in the founder↔Codex phone discussion that did not reach this workstation:

1. **Taxonomy granularity** — how many dimensions, and does it mirror the CARSI course map 1:1?
2. **Decay half-life** — how fast does unpractised mastery fade?
3. **Is `completionPct` a competency signal** or only an engagement metric? (Risk: rewards
   finishing, not correctness.)
4. **Where does the shared taxonomy + signal package physically live** — DR-NRPG, a new shared
   package, or Unite-Group Nexus?
5. **Default visibility line** — restorer-owned vs org-owned (the surveillance boundary).

## Next actions (when we resume)

- Resolve the five open questions (needs the phone-session detail or a founder call).
- Ratify the "coaching not surveillance" default at Board.
- Draft Layer-0 taxonomy v0 as the first concrete contract (still design, reviewable by Codex).
