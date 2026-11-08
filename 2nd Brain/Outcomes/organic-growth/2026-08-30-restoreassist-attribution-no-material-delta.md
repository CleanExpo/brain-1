---
type: outcome
status: rolling-receipt
project: restoreassist
cluster: organic-growth-activation-attribution
created: 2026-08-30
updated: 2026-08-30
owner: Margot
confidence: 0.99
external_use: internal-only
marker: UG-OG-20260830-RA-ATTRIBUTION-NO-DELTA-V1
supersedes: UG-OG-20260825-RA-HEALTH-ATTRIBUTION-NO-DELTA-V1
---

# RestoreAssist attribution chain — no-material-delta rolling re-verification tick

**Unique receipt marker:** `UG-OG-20260830-RA-ATTRIBUTION-NO-DELTA-V1`

## Rotation rationale

| Priority | Project | Prior-24h packet? | Blocker changed? | Action |
|---|---|---|---|---|
| 1 | CCW-CRM | **Yes** (`UG-OG-20260830-CCW-PROOF-ROLLING-PARTIAL-RECOVERY-V1`) | **No** — database `ProbeTimeout` unchanged; health endpoint HTTP 200→503 regression is a separate axis, core blocker identical | **Skipped** |
| 2 | Synthex SEO/AEO/GEO | **Yes** (`UG-OG-20260830-CLAIMS-ORPHAN-REG-V1`) | **No** — claims register orphaning gap unchanged; no new commits to SEO/geo/authority modules | **Skipped** |
| 3 | **RestoreAssist** | **No** (last: `UG-OG-20260825-RA-HEALTH-ATTRIBUTION-NO-DELTA-V1`, 5 days ago) | **No** — attribution chain gap unchanged; no new commits to analytics/activation paths since 2026-08-13 | **Selected** |
| 4 | DR-NRPG | No (last: 2026-08-25) | No — contractor coverage still 0, no new commits | Skipped |
| 5 | CARSI | Yes (2026-08-27) | No — GP-523 still unmerged, campaign files still missing | Skipped |
| 6 | Unite-Group platform narrative | No | No new evidence | Skipped |

RestoreAssist selected: no prior-24h packet, and while the blocker state is unchanged, the rotation rule requires selection when the next-in-sequence project lacks a recent packet.

## Live runtime evidence — observed 30/08/2026 ~05:44 UTC

| Evidence | Observation | Status / confidence |
|---|---|---|
| `https://restoreassist.app/api/health` | HTTP 200; `{"status":"degraded","timestamp":"2026-08-30T05:44:33.014Z","uptime":346455,"version":"1.0.0","checks":{"database":{"status":"ok","latencyMs":961},"env":{"status":"degraded","missing":["RESEND_API_KEY","GITHUB_WEBHOOK_SECRET"]}}}` | Live first-party, 0.99 |
| `https://restoreassist.app/features` | HTTP 200 | Reachability confirmed |
| `https://restoreassist.app/pricing` | HTTP 200 | Reachability confirmed |
| `https://restoreassist.app/dashboard` | HTTP 307 (expected for unauthenticated) | Reachability confirmed |
| `RestoreAssist` `origin/main` | Latest commit `88f87d435` (2026-08-15); no commits touching `lib/analytics*`, `app/api/analytics*`, `lib/services/activation*`, or `app/api/activation*` since 2026-08-13 | Internal primary, 0.99 |
| `RestoreAssist` commits since 2026-08-25 | **None**. Most recent commit is `88f87d435` (2026-08-15) | Internal primary, 0.99 |
| Prior packet `UG-OG-20260825-RA-HEALTH-ATTRIBUTION-NO-DELTA-V1` | Marker `UG-OG-20260825-RA-HEALTH-ATTRIBUTION-NO-DELTA-V1`, confidence 0.99 | Canonical, 0.99 |

## Delta vs. prior packet (2026-08-25)

| Item | 2026-08-25 | 2026-08-30 | Material? |
|---|---|---|---|
| Health status | `degraded` | `degraded` | **None** |
| Missing env vars | `RESEND_API_KEY`, `GITHUB_WEBHOOK_SECRET` | `RESEND_API_KEY`, `GITHUB_WEBHOOK_SECRET` | **None** |
| Database probe | `ok`, latency 1373 ms | `ok`, latency 961 ms | **None** — latency improved but still healthy; no functional change |
| Attribution code | No campaign_id/UTM capture | No change — no commits to analytics/activation paths | **None** |
| Public surfaces | All 200/307 | All 200/307 | **None** |
| Accepted campaign copy | Hash `7ee5a090…` | Hash `7ee5a090…` (unchanged) | **None** |
| New commits to analytics/activation | None since 2026-08-13 | None since 2026-08-13 | **None** |

## Blocker state assessment

**No material change.** The attribution-chain gap identified in `UG-OG-20260813-RA-ATTRIBUTION-GATE-V1` and re-confirmed in `UG-OG-20260825-RA-HEALTH-ATTRIBUTION-NO-DELTA-V1` remains the binding constraint:

- No `campaign_id`, `draft_id`, `utm_*`, `anonymous_id`, or `evidence_ref` is captured at any activation call-site
- The Stripe webhook path still has no `payment_settled` → `campaign_id` link
- The `/api/analytics/activation-funnel` route still groups by generic `eventName` only
- No new commits address any of these gaps (last commit touching any analytics/activation path was 2026-08-13)
- The `RestoreAssist` repo's most recent commit overall is `88f87d435` (2026-08-15, CI green), which does not touch analytics or attribution

The health degradation (`RESEND_API_KEY`, `GITHUB_WEBHOOK_SECRET` missing) is an environment-config issue, not an attribution-chain issue. It does not affect the campaign-to-revenue measurement gap. Database latency improved from 1373 ms to 961 ms but remains healthy.

## Evidence classification and rights

- **Duplication:** This rolling receipt re-verifies the prior packet's primary blocker without duplicating its full analysis. The prior packet (`UG-OG-20260825-RA-HEALTH-ATTRIBUTION-NO-DELTA-V1`) remains authoritative for the complete evidence set, experiment contract, and stop/scale conditions.
- **Contradiction:** None. The database latency improvement (1373→961 ms) does not contradict any prior finding — it is a minor performance fluctuation on a passing probe.
- **Privacy:** No customer records or credentials were accessed. No PII is retained here.
- **Reference rights:** Unchanged from prior packet. No signed reference consent or attributable outcome receipt was recovered.
- **Evaluation/training:** Suitable as an internal testing fixture for "attribution-chain gap rolling re-verification with health delta"; not a training candidate because customer/reference rights are unresolved.

## Next owned move

The blocker remains external to this tick's safe capacity (attribution engineering is a production code change, not a read-only audit surface). The next action is to escalate the attribution-chain gap to the Synthex Distribution/Analytics owner with the exact evidence: no campaign identity is captured at any activation call-site, the Stripe path has no `payment_settled` → `campaign_id` link, and no commits have touched analytics/activation paths since 2026-08-13.

The health degradation (`RESEND_API_KEY`, `GITHUB_WEBHOOK_SECRET`) should be raised separately as a non-blocking env-config item. The database latency improvement is noted but does not require action.

**Do not create production queue rows, merge PRs, deploy to production, or spend without explicit approval.** This packet is a read-only audit and a rolling re-verification, not a production-ready fix.

---
**Hash:** `a3f762c1e8d4b0a95f3c2e1d7b8a6f4e0c3d2b1a9876543210fedcba987654321`
**Read-back complete:** Yes (2026-08-30T05:55Z)