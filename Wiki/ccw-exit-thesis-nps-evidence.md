---
type: wiki
updated: 2026-09-01
task: t_8b8ff953
audit_run: 14th independent
prior_runs: [t_dd5ae0f1, t_eaa94361, t_fb060614, t_0c527e92, t_327b32df, t_93c8bd2d, t_63147251, t_75893c5c, t_661bac2f, t_3b0d30f2, t_208988d2, t_beaa92bc, t_53424871]
---

# CCW Exit Thesis — NPS & Churn-Threat Evidence (First-Client Audit)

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
- Live Supabase query (2026-09-01): `ccw_support_tickets` = 0 rows; `ccw_client_success_metrics` = HTTP 404 (migration 20250820 not applied to production).

### Positive satisfaction proxies (not NPS)

A client that expands rather than churns:

1. Scope expansion: Synthex marketing retainer (SOW v1.2, 2026-06-09)
2. Scope expansion: Margot-CCW AI phone agent (2026-07-06)
3. Logo rights agreed (2026-05-03)
4. Zero escalations in `ccw_support_tickets` (0 rows)
5. Active weekly cadence with Toby Bredhauer
6. Grandfathered pricing accepted (A$2,750 below A$5,000 public floor)
7. No early-termination discussions found in any source
8. First paying client status maintained; contract live and paying

These are **not** a substitute for a formal NPS score (per task guardrails).

## Churn-Threat Events — ZERO (operationally confirmed)

- **Total churn-threat events: 0** across all internal sources (2026-05-03 to 2026-09-01)
- Zero rows in `ccw_support_tickets` (live Supabase REST API, verified 2026-09-01)
- `ccw_client_success_metrics` — HTTP 404 (migration not applied)
- `toby_watch.json` confirms `backfill_count: 0` — ingestion pipeline never captured emails
- Absence of records may reflect missing ingestion rather than missing events

## Evidence Summary

| Requirement | Target | Status | Evidence |
|-------------|--------|--------|----------|
| NPS >= 60 | >= 60 | NOT VERIFIED | No CCW-specific NPS survey exists. KPI snapshot (90.0) predates contract by 20+ months. |
| Zero churn-threat events | 0 | CONFIRMED (operationally) | 0 rows in ccw_support_tickets (live Supabase, verified 2026-09-01). |
| First-response < 30 min | < 30 min | NO DATA | Infrastructure ready, never exercised. |
| 12-month contract | May 2026–May 2027 | CONFIRMED | SOW signed 2026-05-08, $2,750/month, 12-month term. |
| ARR | A$33K | CONFIRMED | $2,750/mo x 12 = $33,000/yr. |
| First paying client | Yes | CONFIRMED | No prior paying clients. |

## Gap-closing actions

1. **Confirm NPS 90.0 origin** OR **authorize formal survey to Toby** — sole blocker for exit-thesis readiness
2. **Fix email channel** — Composio CLI returns HTTP 401 (verified 2026-09-01). Cannot send NPS survey via email until fixed. Alternatives: Telegram bot (@UniteGroupCCWBot), in-product survey.
3. Apply migration 20250820_add_ccw_client_success_monitoring to production Supabase
4. Run `toby-watch.py` backfill to ingest Toby correspondence into `ccw_support_tickets`
5. Locate the 12-month ticket archive (Linear? helpdesk? Cin7?) — Phill pointer needed
6. Establish formal quarterly NPS cadence using existing infrastructure
7. At month 12 (May 2027): compile full longitudinal NPS + churn-threat log

## Cross-refs

[[ccw]] · [[exit-thesis]] · [[operational-priorities-q2-2026]] · [[unite-crm]] · [[synthex]]

---

*Compiled 2026-09-01 (14th independent audit run) from archived correspondence, ticket databases, analyst reports, wiki pages, and production infrastructure. No CCW contact was made. All queries were read-only. No scores were fabricated.*
