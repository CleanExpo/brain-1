# SPM Spec + Judge Report — Fake-Data Cleanse to Shipit-Ready (2026-07-13)

**Status: SPEC + GATE (read-only).** Founder goal: cleanse fake/seed/placeholder data so REAL data surfaces "with as little resistance as possible," without catastrophic breakage, to get the applications Shipit-ready. Founder answers (2026-07-13): fake data spans **all 3 layers** (agent/automation + app DBs + app content), across **all projects**, is **deterministically markable**, and **real data already exists underneath** (cleanse = *reveal*).

## 1. Problem (evidence-backed)
Fake/stale/generated data is drowning real data and steering the system off-goal. **Measured** in the one reachable layer (brain nexus queue `Decisions/continuous-work-queue.jsonl`):
- 13,337 items over 7 weeks; **1,457 cite evidence paths that don't exist on disk (hallucinated grounding)**; 8,035 (60%) are `carry_forward`/`blocked`/`skipped` sediment; 1,789 have no evidence; 4,251 stuck awaiting approval.
App-DB/content layers assert the same pattern but are NOT YET CHECKED here (DBs unreachable from this Mac; RA/Synthex Supabase reachable read-only, CARSI real Postgres not).

## 2. The prime directive (anti-catastrophe)
**The safe cleanse NEVER deletes first — it QUARANTINES.** You cannot cause catastrophic failure by *hiding* data behind a reversible flag; you can by deleting it. Delete only after quarantine proves the app is healthy AND a backup exists. Seven rules:
1. **Distinguishability gate** — only act on data a *deterministic marker* separates as fake. No marker → no action.
2. **Backup first** — full export/snapshot (or git tag) = the undo anchor, before one row changes.
3. **Quarantine, not delete** — flip to `status='quarantined'` / hide behind a flag; ship with fake hidden, recoverable in one flip.
4. **Verify real data flows** — app healthy with only real data visible; no broken foreign keys; empty-states OK.
5. **Referential integrity** — deleting fake rows can orphan real ones; check FKs every time.
6. **Per-app, per-layer, one at a time** — NEVER a simultaneous estate-wide data purge (that's the catastrophe path the founder fears).
7. **Runs where the data lives** — brain queue = local/git-reversible (agent can do now); app DBs = Supabase console/deploy env (RA/Synthex read-reachable, CARSI founder-gated).

## 3. Deterministic markers (the classifier — per layer)
| Layer | FAKE/DEAD marker | REAL/LIVE marker |
|---|---|---|
| **Agent queue** | evidence_paths all missing on disk · OR status ∈ {carry_forward, blocked, skipped} & stale · OR no-evidence + approval_required + stale | status ∈ {new, READY_FOR_DRAFT, CONTENT_CANDIDATE} with an existing evidence file |
| **App DB** (per app) | seed-origin flag · demo-org id · WP-import provenance tag · `is_test`/`is_seed` column · known fixture emails/domains | rows without any seed marker, referenced by real user activity |
| **App content** | lorem/placeholder/sample copy · demo images · fixture testimonials | founder/real-sourced copy + owned assets |
*(Markers per the founder's "Yes — clear marker." Each app's exact marker is confirmed read-only before any write.)*

## 4. Judge verdict (convergence)
- **Agent-layer queue cleanse = APPROVE (reversible core).** Evidence complete + measured; git-reversible; directly kills the hallucination driver. This is the smallest safe version and it earns a real pass.
- **App-DB / content cleanse = APPROVE EXPERIMENT — founder-gated.** Same pipeline, but capped below 100 until (a) each app's marker is confirmed read-only and (b) DB access is available (CARSI real DB unreachable from here). **Honesty rail:** cannot claim 100 for an estate-wide data purge I can't fully reach — so scope splits into the reversible core (do now) + per-app gated remainder.

## 5. Recommended sequence (safe, phased — one lever at a time)
- **Phase 0 (now, zero-risk, reversible): Agent-layer queue cleanse.** Tag/backup the current queue → quarantine the ~1,457 hallucinated-evidence + ~8,035 dead-sediment items into a dated archive file → keep only LIVE items → verify the nexus reads a clean queue → commit (git-reversible). Stops the drift immediately.
- **Phase 1 (per app, read-only IDENTIFY): classify fake vs real** in each reachable app DB (RA + Synthex Supabase read-only) by its marker; produce an exact fake-row inventory. CARSI = founder runs the read query. No writes.
- **Phase 2 (per app, QUARANTINE): flag fake rows hidden** (reversible), verify app healthy with only real data. Founder-gated (runs in deploy env).
- **Phase 3 (per app, DELETE): hard-delete after backup + quarantine-verified**, FK-checked, in a maintenance window.
- **Phase 4: content sweep** — replace placeholder copy/assets with real, per app.

## 6. Verification (per phase)
Agent queue: nexus run reads N_live items, 0 missing-evidence, 0 stale-sediment; original preserved in git + archive. App: `SELECT count(*)` fake→0 visible, real count unchanged, app smoke passes, FK integrity intact, backup restorable.

## 7. Goal command (Phase 0, when authorised)
`/goal Cleanse the brain nexus decision queue safely and reversibly: back up Decisions/continuous-work-queue.jsonl (git tag + dated copy), classify each item by the deterministic marker (evidence_paths-missing OR dead-status-and-stale = quarantine; new/ready/candidate with existing evidence = keep), move quarantined items to Decisions/_archive/continuous-work-queue-quarantined-2026-07-13.jsonl, rewrite the live queue with only real items, verify counts + that the nexus reads the clean queue, commit. Do NOT delete the archive; do NOT touch app DBs.`

## 7b. Phase-1 IDENTIFY results (read-only, executed 2026-07-13)

**Phase 0 (agent queue) DONE:** 13,338 → 4,673 live; 8,665 quarantined to `Decisions/_archive/` (reversible: FULL backup + git tag `pre-queue-cleanse-2026-07-13`). Driver = 1,457 hallucinated-evidence + dead-status sediment.

**RestoreAssist** (`udooysjajglluvuxkijp`) — HEAVILY POLLUTED; real data drowning:
| Table | Total | Fake | Note |
|---|---|---|---|
| User | 106 | **96 (90%)** | only 5 clearly-real (gmail/unite/carsi) |
| Organization | 90 | **57 (63%)** | test/demo/acme/default names |
| UserInvite | 51 | **51 (100%)** | all seed |
| Report | 17 | 1 | ✅ core deliverable is REAL |
| products/customers/orders/quotes (lowercase) | 15/8/5/3 | suspect | leaked CRM-template schema (not restoration domain) |

**Synthex** (`znyjoyjsvjotlzjppzal`) — MOSTLY CLEAN:
| Table | Total | Fake | Note |
|---|---|---|---|
| users | 23 | **16 (70%)** | test/demo/+ emails; ~7 real |
| subscriptions | 11 | **11 (100%)** | phantom billing on a NO-billing internal product |
| organizations | 7 | 0 | ✅ real |
| campaigns | 51 | 0 | ✅ not name-marked fake |
| posts | 230 | ~real | sources: hermes / synthex-live-* (real automation); 25 already soft-deleted |

**Quarantine mechanism per app:** Synthex has `deleted_at` soft-delete on users/posts/campaigns → quarantine = `SET deleted_at=now()` (fully reversible). RA needs a quarantine flag/filter decision (Prisma models; verify soft-delete support before Phase 2).

## 8. Final recommendation
Start with **Phase 0 (agent-queue cleanse)** — reachable, reversible, and it directly removes the measured hallucination driver, so the fleet stops "tracking in a direction that doesn't satisfy the end goal." Then per-app IDENTIFY (read-only) to size the DB/content fake data before any write. Hold the line: **per-app, quarantine-before-delete, backup-first** — that is what makes this safe rather than catastrophic.
