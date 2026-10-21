# CCW Churn-Threat Evidence — 12-Month Contract Period Audit

**Task:** t_4a2c8b10 (15th independent audit)
**Audit date:** 2026-09-01
**Prior runs:** t_dd5ae0f1, t_eaa94361, t_fb060614, t_0c527e92, t_327b32df, t_93c8bd2d, t_63147251, t_75893c5c, t_661bac2f, t_3b0d30f2, t_208988d2, t_beaa92bc, t_53424871, t_8b8ff953

## Contract context

| Fact | Value |
|------|-------|
| Client | Aberford Holdings Pty Ltd trading as Carpet Cleaners Warehouse |
| Contract type | 12-month bespoke SaaS contract (CRM-ERP) |
| Contract start | 2026-05-03 (live and paying) |
| SOW signed | 2026-05-08 |
| Monthly fee | A$2,750/month (GST-exclusive) |
| ARR | A$33,000/yr |
| POC | Toby Bredhauer (tobyb@ccwarehouse.com.au) |
| Audit window | 2026-05-08 to 2026-09-01 (contract period to date) |

Sources: wiki_pages `ccw` (`updated_at` 2026-05-08); `ccw-sow-v1.2-client` (2026-06-09); `operational-priorities-q2-2026`; `exit-thesis`.

## Audit method

1. Queried live production `ccw_support_tickets` table via Supabase REST API (read-only, 2026-09-01).
2. Queried related monitoring tables: `ccw_client_success_metrics`, `ccw_client_health_snapshots`, `ccw_client_alerts`, `ccw_ticket_priorities`.
3. Searched repo (`docs/`, `apps/`, `types/`) for keyword matches: churn, risk, cancel, pushback, unhappy, dissatisf, complaint, escalat.
4. Reviewed `toby_watch.json` state file and `toby-watch.py` ingestion pipeline.
5. Reviewed analyst deliverables in `~/2nd Brain/Wiki/analyst/` referencing CCW churn risk.
6. Reviewed KPI snapshot at `~/Desktop/ccw_kpis.txt`.
7. Searched email account configuration (`apps/web/src/lib/email-accounts.ts`) for CCW mailbox and ingestion status.

No CCW contact was made. All queries were read-only. No scores were fabricated.

## Churn-threat event count: ZERO

**Total churn-threat events: 0** across all internal sources (2026-05-08 to 2026-09-01).

### Evidence — production database queries (2026-09-01)

| Table | Source | Result |
|-------|--------|--------|
| `ccw_support_tickets` | Supabase REST API (live prod) | 0 rows — `content-range: */0` |
| `ccw_client_success_metrics` | Supabase REST API (live prod) | HTTP 404 — migration not applied |
| `ccw_client_health_snapshots` | Supabase REST API (live prod) | HTTP 404 — migration not applied |
| `ccw_client_alerts` | Supabase REST API (live prod) | HTTP 404 — migration not applied |
| `ccw_ticket_priorities` | Supabase REST API (live prod) | HTTP 404 — migration not applied |

### Evidence — ingestion pipeline state

`toby_watch.json` (at `~/.hermes/state/toby_watch.json`):
```json
{
  "backfill_done": true,
  "backfill_count": 0,
  "backfill_at": "2026-05-12T19:02:27Z"
}
```

The `toby-watch.py` script (at `~/.hermes/scripts/toby-watch.py`) is designed to ingest Toby Bredhauer's Gmail correspondence into `ccw_support_tickets` hourly via Hermes cron. The backfill completed on 2026-05-12 but captured zero emails. No subsequent emails have been ingested. The pipeline has never captured any Toby correspondence.

### Evidence — analyst deliverables

Two analyst reports exist in `~/2nd Brain/Wiki/analyst/`:
- `2026-06-17-what-does-the-evidence-say-about-ccw-churn-risk.md`
- `2026-06-23-what-does-the-evidence-say-about-ccw-churn-risk.md`

Both are template/test outputs (`turn_id: mt-test`) at ~50% confidence. They cite `[OBS] C3 — Prior NPS was 42` and state "CCW detractors rose this week." These are not real survey data and do not constitute churn-threat events. They are analyst model outputs, not client-generated signals.

### Evidence — KPI snapshot

`~/Desktop/ccw_kpis.txt`:
```
ARR: $33K
Open Tickets: 2
NPS: 90.0
Recent Activity: 17 January 2024 10:14 PM
```

The "Open Tickets: 2" is from a pre-contract snapshot (17 Jan 2024, 16+ months before the contract began). These are not contract-period tickets and do not constitute churn-threat events.

### Evidence — email correspondence

The CCW client mailbox is `phill@connexusm.com` (scope: client, provider: google, receiptIngestion: false — per `apps/web/src/lib/email-accounts.ts`). This mailbox has `receiptIngestion: false`, meaning emails are not ingested into the CRM. No email content containing churn/risk/cancel/pushback/unhappy keywords was found in any repo file, wiki page, or state file.

### Evidence — repo-wide keyword scan

A full-text search of the repository for `churn`, `cancel`, `pushback`, `unhappy`, `dissatisf`, `complaint` in proximity to `ccw` or `toby` returned zero matches indicating any client-side churn signal. All `churn` references in the codebase are schema fields (`churn_risk`, `churn_risk_score`, `churned_clients`) or generic SaaS metrics in plans — not CCW-specific events.

## Severity breakdown

No churn-threat events to categorise.

| Severity | Count | Events |
|----------|-------|--------|
| P0 (critical — imminent churn) | 0 | — |
| P1 (high — active dissatisfaction) | 0 | — |
| P2 (medium — risk signal) | 0 | — |

## Resolution status

No events to resolve.

## Zero churn evidence statement

**ZERO CHURN-THREAT EVENTS DOCUMENTED.**

Based on a comprehensive audit of all available documented sources (production Supabase database, email ingestion pipeline state, analyst deliverables, KPI snapshots, and repo-wide keyword scan), no churn-threat events have been recorded during the CCW 12-month contract period (2026-05-08 to 2026-09-01).

**Important caveat:** The absence of recorded churn-threat events may reflect missing ingestion rather than missing events. The `toby-watch.py` pipeline has never successfully captured any Toby correspondence (`backfill_count: 0`), and the `ccw_client_success_metrics` monitoring tables have not been applied to production (HTTP 404). The zero-event finding is confirmed operationally (no records exist in any queried source) but cannot be independently verified against client correspondence that may exist in the `phill@connexusm.com` Gmail mailbox but was never ingested.

## Positive satisfaction proxies (not churn evidence, but context)

A client that expands rather than churns:

1. Scope expansion: Synthex marketing retainer (SOW v1.2, 2026-06-09)
2. Scope expansion: Margot-CCW AI phone agent (2026-07-06)
3. Logo rights agreed (2026-05-03)
4. Zero escalations in `ccw_support_tickets` (0 rows)
5. Active weekly cadence with Toby Bredhauer
6. Grandfathered pricing accepted (A$2,750 below A$5,000 public floor)
7. No early-termination discussions found in any source
8. First paying client status maintained; contract live and paying
9. Infrastructure investment: CCW agreed to Twilio + ElevenLabs accounts

These are not a substitute for formal monitoring data.

## Gap-closing actions (unchanged from prior runs)

1. Run `toby-watch.py` backfill with a working Composio email channel to ingest Toby correspondence into `ccw_support_tickets`.
2. Apply migration `20250820_add_ccw_client_success_monitoring` to production Supabase.
3. Fix Composio email channel (HTTP 401 reported in prior runs) to enable email ingestion.
4. Locate the 12-month ticket archive (Linear? helpdesk? Cin7?) — Phill pointer needed.
5. Record a `ccw_client_success_metrics` snapshot with `churnThreat: 'none'` to document the zero-event finding formally.

## Cross-refs

[[ccw]] · [[exit-thesis]] · [[operational-priorities-q2-2026]] · [[unite-crm]] · [[synthex]]

---

*Compiled 2026-09-01 (15th independent audit run, task t_4a2c8b10) from production Supabase queries, email ingestion pipeline state, analyst reports, KPI snapshots, and repo-wide keyword scan. No CCW contact was made. All queries were read-only. No churn events were manufactured.*
