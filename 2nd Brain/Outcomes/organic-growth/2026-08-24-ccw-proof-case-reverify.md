---
type: outcome
status: retained-evidence-packet
project: ccw-crm
cluster: organic-growth-proof-case
created: 2026-08-24
updated: 2026-08-24
owner: Margot
confidence: 0.99
external_use: prohibited-until-gates-pass
marker: UG-OG-20260824-CCW-PROOF-REVERIFY-V1
supersedes: UG-OG-20260812-CCW-PROOF-GATE-V1
---

# CCW proof-case revenue gate — re-verification tick

**Unique receipt marker:** `UG-OG-20260824-CCW-PROOF-REVERIFY-V1`

## Verified decision

CCW remains the highest-value Unite-Group growth target and remains **not prospect-reference ready**. The database probe timeout blocking the authenticated deployment is persistent — re-verified at `2026-08-24T23:32:59Z` — and no material change has occurred since the prior evidence packet (`UG-OG-20260812-CCW-PROOF-GATE-V1`, 2026-08-14). The revenue gate is unchanged: keep the marketing surface internal/draft-only until the authenticated deployment is healthy and CCW reference/outcome rights are source-bound.

## One project and one gap

- **Project:** CCW-CRM / CCW Online ERP.
- **Commercial gap:** persistent database probe timeout (`ProbeTimeout`) preventing the authenticated deployment from serving health checks, which blocks the proof chain connecting a live ERP deployment to an attributable CCW outcome and approved reference right.

## Re-verification evidence — observed 24/08/2026

| Evidence | Exact observation | Status / confidence |
|---|---|---|
| `https://ccw-crm-web.vercel.app/api/health` | HTTP 503; JSON `{"status":"unhealthy","database":{"configured":true,"reachable":false,"error":"ProbeTimeout"}}` at `2026-08-24T23:32:59.511Z` | Live first-party runtime, 0.99 |
| `CleanExpo/CCW-CRM` `origin/main` | Current upstream commit `b60172f` (2026-08-20); health route at `src/app/api/health/route.ts` unchanged since `2fd5220` | Internal primary, 0.99 |
| `src/lib/db/database-env.ts` at upstream main | `hasDatabaseConfig()` returns true (env vars present) but `getDatabaseConnectionString()` produces a URL that the Prisma probe cannot reach | Internal primary, 0.99 |
| `src/lib/db/prisma.ts` at upstream main | Prisma client configured with `connectionTimeoutMillis: 30_000`; probe uses `Promise.race` with `DB_PROBE_TIMEOUT_MS = 5_000` | Internal primary, 0.99 |
| `https://api.ccw-erp.com/` | DNS does not resolve (HTTP 000) | Live network observation, 0.99 |
| Prior evidence packet `UG-OG-20260812-CCW-PROOF-GATE-V1` | Marker `UG-OG-20260812-CCW-PROOF-GATE-V1`, updated 2026-08-14, confidence 0.99 | Canonical, 0.99 |

## Blocker state change assessment

**No material change.** The database probe timeout is the same failure mode identified in the prior packet. The health route code, Prisma configuration, and database-env logic are all unchanged at upstream main. The `api.ccw-erp.com` DNS failure persists. No new commits to `src/app/api/health/`, `src/lib/db/`, or `src/lib/db/prisma.ts` since `2fd5220` (2026-08-20).

## Evidence classification and rights

- **Duplication:** this packet re-verifies the prior packet's primary blocker without duplicating its full analysis. The prior packet (`UG-OG-20260812-CCW-PROOF-GATE-V1`) remains the authoritative reference for the complete evidence set, experiment contract, and stop/scale conditions.
- **Contradiction:** none new. Green CI does not equal a healthy deployment — this contradiction was identified in the prior packet and is re-confirmed by live runtime evidence.
- **Privacy:** no customer records or credentials were accessed. No PII is retained here.
- **Reference rights:** unchanged from prior packet. No signed reference consent or attributable outcome receipt was recovered. Do not infer testimonial/case-study permission.
- **Evaluation/training:** suitable as an internal testing fixture for "persistent deployment blocker re-verification"; not a training candidate because customer/reference rights are unresolved.

## Next owned move

The blocker is external to this tick's safe capacity (database connectivity is a production/infrastructure concern, not a read-only audit surface). The next action is to escalate the `ProbeTimeout` to the deployment owner with the exact evidence: health endpoint JSON, timestamp, and the fact that `hasDatabaseConfig()` returns true while the Prisma probe times out at 5s. No new marketing content, no external contact, no publishing, and no production changes are authorised by this packet.