---
type: outcome
status: retained-evidence-packet
project: restoreassist
cluster: organic-growth-activation-attribution
created: 2026-08-25
updated: 2026-08-25
owner: Margot
confidence: 0.99
external_use: internal-only
marker: UG-OG-20260825-RA-HEALTH-ATTRIBUTION-NO-DELTA-V1
supersedes: UG-OG-20260813-RA-ATTRIBUTION-GATE-V1
---

# RestoreAssist health + attribution — no-material-delta re-verification tick

**Unique receipt marker:** `UG-OG-20260825-RA-HEALTH-ATTRIBUTION-NO-DELTA-V1`

## Verified decision

RestoreAssist production health has shifted from `ok` to `degraded` (two missing env vars), but the database probe still passes and all public conversion surfaces remain reachable. The accepted `RA_FIELD_TO_REPORT_202608` batch attribution gap — no deterministic `campaign_id → signup → first job/report → settled subscription` chain — is **unchanged**. No new analytics, activation or attribution code has been committed to `CleanExpo/RestoreAssist` since the prior packet (`UG-OG-20260813-RA-ATTRIBUTION-GATE-V1`, 2026-08-13). The 21-day campaign clock does not start.

## Rotation rationale

| Priority | Project | Prior-24h packet? | Blocker changed? | Action |
|---|---|---|---|---|
| 1 | CCW-CRM | Yes (`UG-OG-20260824-CCW-PROOF-REVERIFY-V1`) | No — still `ProbeTimeout`, HTTP 503 | **Skipped** |
| 2 | Synthex SEO/AEO/GEO | Yes (`UG-OG-20260825-SYNTHEX-BRAND-AGNOSTIC-SEO-V1`) | No — brand-config integration gap unchanged | **Skipped** |
| 3 | **RestoreAssist** | No (prior packet 2026-08-13) | No — attribution chain gap unchanged | **Selected** |

## Live runtime evidence — observed 25/08/2026 ~12:20 UTC

| Evidence | Observation | Status |
|---|---|---|
| `https://restoreassist.app/api/health` | HTTP 200; `{"status":"degraded","database":{"status":"ok","latencyMs":1373},"env":{"status":"degraded","missing":["RESEND_API_KEY","GITHUB_WEBHOOK_SECRET"]}}` | Live first-party, 0.99 |
| `https://restoreassist.app/features` | HTTP 200 | Reachability confirmed |
| `https://restoreassist.app/pricing` | HTTP 200 | Reachability confirmed |
| `https://restoreassist.app/dashboard` | HTTP 307 (expected for unauthenticated) | Reachability confirmed |
| `CleanExpo/RestoreAssist` `origin/main` | `3ce38a874` — no commits touching `lib/analytics*`, `app/api/analytics*`, `lib/services/activation*` or `app/api/activation*` since 2026-08-13 | Internal primary, 0.99 |
| Prior packet `UG-OG-20260813-RA-ATTRIBUTION-GATE-V1` | Marker `UG-OG-20260813-RA-ATTRIBUTION-GATE-V1`, confidence 0.99 | Canonical, 0.99 |

## Delta vs. prior packet (2026-08-13)

| Item | 2026-08-13 | 2026-08-25 | Material? |
|---|---|---|---|
| Health status | `ok` | `degraded` (2 missing env vars) | **Minor** — database still healthy; no user-facing impact on the attribution chain |
| Database probe | `ok`, latency 2 ms | `ok`, latency 1373 ms | **Minor** — latency spike but still passing |
| Attribution code | No campaign_id/UTM capture | No change — no commits to analytics/activation paths | **None** |
| Public surfaces | All 200/307 | All 200/307 | **None** |
| Accepted campaign copy | Hash `7ee5a090…` | Hash `7ee5a090…` (unchanged) | **None** |

## Blocker state assessment

**No material change.** The attribution gap identified in `UG-OG-20260813-RA-ATTRIBUTION-GATE-V1` remains the binding constraint:

- No `campaign_id`, `draft_id`, `utm_*`, `anonymous_id` or `evidence_ref` is captured at any activation call-site
- The Stripe webhook path still has no `payment_settled` → `campaign_id` link
- The `/api/analytics/activation-funnel` route still groups by generic `eventName` only
- No new commits address any of these gaps

The health degradation (`RESEND_API_KEY`, `GITHUB_WEBHOOK_SECRET` missing) is an environment-config issue, not an attribution-chain issue. It does not affect the campaign-to-revenue measurement gap.

## Evidence classification and rights

- **Duplication:** This packet re-verifies the prior packet's primary blocker without duplicating its full analysis. The prior packet (`UG-OG-20260813-RA-ATTRIBUTION-GATE-V1`) remains authoritative for the complete evidence set, experiment contract, and stop/scale conditions.
- **Contradiction:** None new. The health degradation does not contradict the prior packet's findings — it is a separate, lower-severity environment issue.
- **Privacy:** No customer records or credentials were accessed. No PII is retained here.
- **Reference rights:** Unchanged from prior packet. No signed reference consent or attributable outcome receipt was recovered.
- **Evaluation/training:** Suitable as an internal testing fixture for "attribution-chain gap re-verification with health delta"; not a training candidate because customer/reference rights are unresolved.

## Next owned move

The blocker remains external to this tick's safe capacity (attribution engineering is a production code change, not a read-only audit surface). The next action is to escalate the attribution-chain gap to the Synthex Distribution/Analytics owner with the exact evidence: no campaign identity is captured at any activation call-site, and the Stripe path has no `payment_settled` → `campaign_id` link. The health degradation (`RESEND_API_KEY`, `GITHUB_WEBHOOK_SECRET`) should be raised separately as a non-blocking env-config item.

No new marketing content, no external contact, no publishing, and no production changes are authorised by this packet.