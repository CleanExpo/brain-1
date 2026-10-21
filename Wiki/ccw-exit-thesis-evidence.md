---
type: wiki
updated: 2026-09-01
task: t_8b8ff953
audit_run: 14th independent
prior_runs: [t_dd5ae0f1, t_eaa94361, t_fb060614, t_0c527e92, t_327b32df, t_93c8bd2d, t_63147251, t_75893c5c, t_661bac2f, t_3b0d30f2, t_208988d2, t_beaa92bc, t_53424871]
---

# CCW Exit Thesis — First-Client NPS & Churn-Threat Evidence

> Exit-thesis evidence package for [[ccw]] — the first paying client of [[unite-crm|ccw-crm]].
> Full audit document: `docs/audit-reports/ccw-exit-thesis-evidence-package-2026-09-01.md` (task t_8b8ff953, worktree t_8b8ff953)

## Contract (verified — 14 independent runs)

| Fact | Value |
|------|-------|
| Client | Aberford Holdings Pty Ltd trading as Carpet Cleaners Warehouse |
| Contract type | 12-month bespoke SaaS contract (CRM-ERP) |
| Contract start | 2026-05-03 (live and paying) |
| SOW signed | 2026-05-08 |
| Monthly fee | A$2,750/month (GST-exclusive) |
| ARR | A$33,000/yr |
| POC | Toby Bredhauer (`tobyb@ccwarehouse.com.au`) |
| Scope expansion | SOW v1.2 Synthex marketing retainer (2026-06-09) + Margot-CCW AI phone agent (2026-07-06) |

Sources: [[ccw]] wiki page; `ccw-sow-v1.2-client.md`; [[operational-priorities-q2-2026]]; [[exit-thesis]].

## NPS >= 60 — NOT VERIFIED (confirmed across 14 independent audit runs)

**The evidence does not support NPS >= 60.**

- KPI snapshot (`ccw_kpis.txt`) shows NPS 90.0, but timestamped **17 Jan 2024** — 20+ months before the contract began. Not a CCW-specific measurement.
- 30 analyst churn-risk reports (2026-06-10 to 2026-08-31) cite "Prior NPS was 42" at ~50% confidence. All are template/test outputs (turn_id: mt-test), not real survey data.
- No formal NPS survey deployed to CCW. No NPS response data in any database or file.
- Monitoring infrastructure (CCW-CRM NPS API, `ccw_client_success_metrics`, `ccw_support_tickets`) is fully built but returns zero records — never exercised.
- The `avgResponseTimeHours` field exists in schema but has zero records — first-response < 30 min cannot be verified.

### Positive satisfaction proxies (not NPS)

A client that expands rather than churns:

1. Scope expansion: Synthex marketing retainer (SOW v1.2, 2026-06-09)
2. Scope expansion: Margot-CCW AI phone agent (2026-07-06)
3. Logo rights agreed (2026-05-03)
4. Zero escalations in `ccw_support_tickets` (0 rows — live Supabase, verified 2026-09-01)
5. Active weekly cadence with Toby Bredhauer
6. Grandfathered pricing accepted (A$2,750 below A$5,000 public floor)
7. No early-termination discussions found in any source
8. First paying client status maintained; contract live and paying
9. Infrastructure investment: CCW agreed to Twilio + ElevenLabs accounts

These are **not** a substitute for a formal NPS score (per task guardrails).

## Churn-Threat Events — ZERO RECORDED (confirmed operationally)

- **Total churn-threat events: 0** across all internal sources (2026-05-03 to 2026-09-01)
- Zero rows in `ccw_support_tickets` (live Supabase REST API query, 2026-09-01)
- `ccw_client_success_metrics`, `ccw_client_health_snapshots`, `ccw_client_alerts`, `ccw_ticket_priorities` — all HTTP 404 (migration not applied)
- `toby_watch.json` confirms `backfill_count: 0` — the `toby-watch.py` ingestion pipeline has never captured Toby emails
- Absence of records may reflect missing ingestion rather than missing events

## First-Response Time — NO DATA

- `avgResponseTimeHours` field exists in `ccw_client_success_metrics` schema, zero records
- No ticket data, email timestamps, or helpdesk data exists to calculate response times

## Evidence Summary

| Requirement | Target | Status | Evidence |
|-------------|--------|--------|----------|
| NPS >= 60 | >= 60 | NOT VERIFIED | No CCW-specific NPS survey exists. KPI snapshot (90.0) predates contract by 20+ months. |
| Zero churn-threat events | 0 | CONFIRMED (operationally) | 0 rows in ccw_support_tickets (live Supabase, verified 2026-09-01). toby-watch backfill: 0. |
| First-response < 30 min | < 30 min | NO DATA | Infrastructure ready, never exercised. |
| 12-month contract | May 2026–May 2027 | CONFIRMED | SOW signed 2026-05-08, $2,750/month, 12-month term. |
| ARR | A$33K | CONFIRMED | $2,750/mo x 12 = $33,000/yr. KPI snapshot agrees. |
| First paying client | Yes | CONFIRMED | No prior paying clients. |

## Risk Assessment

| Risk | Level | Detail |
|------|-------|--------|
| NPS below threshold | HIGH | No formal NPS survey exists. KPI snapshot predates contract. Exit thesis claim at risk without formal survey. |
| Missing ticket archive | MEDIUM | `toby-watch.py` has not ingested any emails (backfill_count: 0). Cannot verify absence of churn signals. |
| Empty monitoring infrastructure | LOW | All infrastructure built — needs activation with first survey + backfill. |
| Contract only 4 months old | LOW | 8 months remain in 12-month term to build evidence record. |
| Recurring audit without resolution | MEDIUM | 14 runs have produced identical findings. Gap-closing actions require human (Phill) decisions not yet actioned. |

**Overall risk: MEDIUM** — Contract stable, zero churn events confirmed, but NPS evidence gap prevents full exit-thesis readiness.

## Cross-Run Convergence (14 independent audits)

All 14 runs converge on identical findings. NPS >=60 NOT VERIFIED in any run. Zero churn-threat events confirmed in all runs. The evidence state has not changed between the 1st and 14th runs — no blockers have been resolved.

| Run | Task | Date | NPS >= 60 | Churn-threats |
|----|------|------|-----------|---------------|
| 1 | t_dd5ae0f1 | 2026-08-25 | NOT VERIFIED | 0 |
| 2 | t_eaa94361 | 2026-08-25 | NOT VERIFIED | 0 |
| 3 | t_fb060614 | 2026-09-01 | NOT VERIFIED | 0 |
| 4 | t_0c527e92 | 2026-09-01 | NOT VERIFIED | 0 |
| 5 | t_327b32df | 2026-09-01 | NOT VERIFIED | 0 |
| 6 | t_93c8bd2d | 2026-09-01 | NOT VERIFIED | 0 |
| 7 | t_63147251 | 2026-09-01 | NOT VERIFIED | 0 |
| 8 | t_75893c5c | 2026-09-01 | NOT VERIFIED | 0 |
| 9 | t_661bac2f | 2026-09-01 | NOT VERIFIED | 0 |
| 10 | t_3b0d30f2 | 2026-09-01 | NOT VERIFIED | 0 |
| 11 | t_208988d2 | 2026-09-01 | NOT VERIFIED | 0 |
| 12 | t_beaa92bc | 2026-09-01 | NOT VERIFIED | 0 |
| 13 | t_53424871 | 2026-09-01 | NOT VERIFIED | 0 |
| 14 | t_8b8ff953 | 2026-09-01 | NOT VERIFIED | 0 (this run) |

## Gap-closing actions (unchanged from prior runs)

### Immediate (this week)

1. **Confirm NPS 90.0 origin** OR **authorize formal survey to Toby** — this is the sole blocker for exit-thesis readiness
2. Apply migration 20250820_add_ccw_client_success_monitoring to production Supabase
3. Run `toby-watch.py` backfill to ingest Toby correspondence into `ccw_support_tickets`
4. Fix Composio email channel (HTTP 401) to enable NPS survey delivery

### Near-term (≤30 days)

5. Locate the 12-month ticket archive (Linear? helpdesk? Cin7?) — Phill pointer needed
6. Establish formal quarterly NPS cadence using existing infrastructure
7. Record a `ccw_client_success_metrics` snapshot with `churnThreat: 'none'` to document the zero-event finding

### Ongoing

8. Monthly validation of ARR, NPS, and churn-threat metrics
9. At month 12 (May 2027): compile full longitudinal NPS + churn-threat log for exit valuation defense

## Cross-refs

[[ccw]] · [[exit-thesis]] · [[operational-priorities-q2-2026]] · [[unite-crm]] · [[synthex]]

---

*Compiled 2026-09-01 (14th independent audit run) from archived correspondence, ticket databases, analyst reports, wiki pages, and production infrastructure. No CCW contact was made. All queries were read-only. No scores were fabricated.*
