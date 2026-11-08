---
type: outcome
status: retained-evidence-packet
project: restoreassist
cluster: organic-growth-activation-attribution
created: 2026-08-13
updated: 2026-08-13
owner: Synthex Analytics
confidence: 0.99
external_use: internal-only
marker: UG-OG-20260813-RA-ATTRIBUTION-GATE-V1
---

# RestoreAssist campaign attribution gate — activation and settled revenue

**Unique receipt marker:** `UG-OG-20260813-RA-ATTRIBUTION-GATE-V1`

## Verified decision

RestoreAssist production and its core activation tracker are healthy enough to support an organic experiment, but the accepted `RA_FIELD_TO_REPORT_202608` batch is **not measurement-ready**. Current canonical code records generic signup and first-report events, but it does not capture or preserve the campaign/draft/UTM identity needed to connect an approved Synthex post to trial activation and settled subscription revenue. Do not start the 21-day campaign clock or claim campaign performance until that join is proven end to end.

## Rotation and one bounded gap

- **Project:** RestoreAssist.
- **Commercially material gap:** no deterministic `campaign_id → signup → first job/report → settled subscription` attribution chain for the accepted campaign.
- **Why selected:** CCW's verified blocker remains unchanged: upstream is still `7c92c9f5c5dd1e3214b0a4cd0d5fc6904af29af9`, live health is still HTTP 503/database `ProbeTimeout`, and `api.ccw-erp.com` still does not resolve. Synthex already received a verified visual-readiness packet within the prior 24 hours and its accepted batch files remain hash-identical. Rotation therefore advances RestoreAssist.
- **Named blocker advanced:** analytics/event coverage. The accepted copy was not regenerated or changed.
- **Exit consequence:** trial volume without activation and settled-revenue provenance does not prove repeatable ARR growth or support the platform narrative.

## Canonical evidence — observed 13/08/2026

| Evidence | Verified observation | Status |
|---|---|---|
| Accepted campaign Outcome | SHA-256 `7ee5a090a403492153fb797cab7c1d3b444d089b202ab0b0c2a8cd9ab6b18a39` | Unchanged; dedup gate passed |
| Synthex evidence manifest | SHA-256 `aad166491aec0dbf9e671d24a771da0d639884600a5cc00f0728afb37eb50884` | Unchanged; publishing and queue mutation remain unauthorised |
| RestoreAssist canonical upstream | `origin/main` = `e684d17d4df539949cfa67ae31c08d7fa437d920` | No upstream commit since the accepted batch was produced |
| Production health | `https://restoreassist.app/api/health` returned HTTP 200 with `status=ok`, database `status=ok`, measured latency 2 ms | Healthy runtime receipt; contradicts the stale Wiki claim that production `DATABASE_URL` was empty |
| Public conversion surfaces | `/features`, `/pricing`, and the RA-03 UTM signup URL returned HTTP 200; `/dashboard` returned HTTP 307 as expected for an unauthenticated request | Reachability verified, not conversion attribution |
| Production smoke | GitHub Actions run `31648329432` succeeded on canonical commit `e684d17d…` | Current first-party runtime test receipt |
| Activation storage | `ActivationEvent` stores `userId`, `eventName`, optional JSON `properties`, and `createdAt`; indexes exist on user/event and date | Suitable foundation, but campaign fields are not first-class or required |
| Implemented activation events | `signup_completed`, `first_report_started`, `first_report_saved`, `first_interview_completed`, `first_integration_connected` | Partial activation coverage |
| Event call-sites | Signup writes only `hasOrganization`; report-start writes no properties; report-save writes `reportId`; interview/integration write operational IDs | No campaign ID, draft ID, UTM set, landing anonymous ID or attribution evidence reference is captured at these call-sites |
| Admin funnel | `/api/analytics/activation-funnel` is live and returned HTTP 401 without authentication; canonical code groups 30-day counts only by generic `eventName` | Access control verified; no campaign/draft cohort dimension in the route |
| Revenue path | Canonical Stripe webhook handles checkout/subscription lifecycle and updates subscription state | Revenue fulfilment exists, but canonical searches found no `payment_settled`, `campaign_id`, UTM or anonymous-to-user attribution link in the Stripe path |
| General analytics | Root layout includes Vercel Analytics; PostHog mirroring is optional when `POSTHOG_API_KEY` is configured | Page telemetry capability is not proof of campaign-to-revenue attribution; production PostHog configuration was not inspected |

No external research was used. Repository, CI and live runtime evidence are authoritative for this internal measurement gap.

## Wiki reconciliation

- **Verified current fact:** RestoreAssist is live, production health is green and the database health probe passes.
- **Stale historical Wiki claim:** `[[restore-assist]]` says the production `DATABASE_URL` was empty and needed a separate fix. That was true in the May incident record but is not current runtime state.
- **Still valid Wiki fact:** RestoreAssist is the portfolio's restoration workflow and has a real activation path from signup into reports and integrations.
- **Unknown:** actual 30-day signups, activated users, paid subscriptions, settled revenue, campaign sessions and conversion rates. No production customer or financial rows were queried in this read-only tick.

## Required attribution contract

An approved implementation must preserve one privacy-safe attribution envelope from the first campaign landing through settled revenue:

- `campaign_id` — fixed to `RA_FIELD_TO_REPORT_202608` for this batch;
- `draft_id` — `RA-01`, `RA-02` or `RA-03`;
- `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`;
- `anonymous_id` on pre-auth events, rotated/linked to `user_id` only after signup under the product privacy policy;
- `first_touch_at`, `signup_at` and activation/revenue event timestamps in UTC;
- `source_asset_id` or public platform receipt reference;
- `evidence_ref` pointing to the durable Synthex publication receipt;
- `organisation_id` after organisation creation;
- revenue fields sourced from the Stripe webhook: Stripe event ID, subscription ID, currency, gross amount, refund state and net settled amount.

Required campaign events are:

1. `landing_view`
2. `pricing_view`
3. `signup_started`
4. `trial_started` — map only after account and trial state persist successfully
5. `first_inspection_created`
6. `first_evidence_capture`
7. `first_report_generated` — may map from the existing durable `first_report_saved`, but the semantic choice must be explicit
8. `subscription_started`
9. `payment_settled` — emit only from a verified successful Stripe lifecycle event; never from checkout initiation or a client redirect

Existing generic activation events should remain for historical continuity. Add the campaign envelope without rewriting old rows or fabricating backfill attribution.

## Commercial experiment contract

- **ICP:** Australian restoration business owners, project managers, assessors and field technicians who need evidence capture and field-to-report workflow continuity.
- **Funnel stage:** organic discovery → qualified landing visit → trial signup → first inspection/evidence/report activation → subscription → settled payment.
- **Hypothesis:** if approved Synthex content sends qualified restoration operators to a tracked RestoreAssist workflow and attribution persists through first-job activation, the team can identify which evidence, offline-work or real-job-trial angle produces activated trials and settled subscription revenue rather than optimising for clicks.
- **Baseline needed:** prior 30-day counts for qualified landing sessions, signup starts, persisted trials, first inspections, first evidence captures, first saved/generated reports, subscription starts, settled payments, refunds and net settled revenue. Segment by channel/campaign/draft where provenance exists; mark legacy traffic `unattributed` rather than guessing.
- **Current exact evidence status:** runtime **GREEN**; public CTA reachability **GREEN**; generic activation storage/call-sites **PARTIAL**; campaign/UTM persistence **ABSENT IN CANONICAL CODE**; first-inspection/evidence canonical campaign events **ABSENT**; Stripe campaign-to-settled-revenue join **ABSENT**; campaign release **BLOCKED** by identity, approval, visual and attribution gates.
- **Leading metric:** attributable activated-trial rate = distinct trial users reaching `first_report_generated` within 7 days ÷ distinct persisted `trial_started` users, reported by `campaign_id` and `draft_id`; instrumentation readiness is 9 required events with a passing sandbox trace and zero missing envelope fields.
- **Revenue metric:** net attributable AUD settled subscription revenue after refunds, plus attributable trial-to-paid conversion. Checkout starts and subscription state without a settled payment receipt do not count as revenue.
- **Experiment duration:** 21 days from the first approved publication with an owned target identity, durable platform receipt and passing attribution trace. The clock has not started.
- **Stop condition:** stop immediately for lost campaign identity, wrong company identity, missing consent/privacy control, exposed customer/job PII, duplicate revenue events, an unjoined Stripe payment, unsupported product claim or absent public publication receipt. Pause an angle after three attributable approved posts and zero activated trials only when event coverage is proven.
- **Scale condition:** a sandbox trace proves all nine events and the anonymous-to-user/revenue join; each live post has a durable Synthex/platform receipt; then at least one activated trial and one net settled payment are attributable during the 21-day window. Do not scale on impressions, clicks or unactivated signups alone.
- **Owner:** Synthex Analytics owns the attribution envelope, cohort view and publication-receipt join. RestoreAssist Product Analytics owns the in-product event call-sites. RestoreAssist Billing owns idempotent Stripe settlement/refund mapping. Phill retains campaign and external-release approval.
- **Next action:** create a draft-only implementation ticket/spec for a single campaign-attribution envelope using the existing `ActivationEvent.properties` foundation, then prove in sandbox with a synthetic UTM journey from landing through a test-mode Stripe settlement and refund. Retain the event trace and query receipt before any batch release. Do not read or change credentials, production data or production configuration in that work.

## Evidence classification and rights

- **Source tier:** first-party Wiki, canonical repository, live first-party runtime and GitHub Actions.
- **Confidence:** 0.99 for hashes, commit, HTTP/CI status and code coverage; 0.70 for the prospective conversion hypothesis.
- **Duplication:** this packet does not duplicate the accepted campaign or Synthex visual audit. It isolates the next project in rotation and adds the missing campaign-to-revenue contract.
- **Contradiction:** healthy production/runtime and a generic activation tracker do not establish campaign measurement readiness.
- **Privacy:** no customer, analytics, Stripe, credential or production database records were accessed. Future event properties must exclude report text, job addresses, evidence media and other customer/job PII.
- **Permitted use:** internal reference, retrieval, implementation specification and deterministic regression fixture.
- **Training use:** not approved; no customer or event data may be promoted to training without rights, consent, privacy, provenance and leakage review.

## Evidence paths and URLs

- Canonical repo: `https://github.com/CleanExpo/RestoreAssist/tree/e684d17d4df539949cfa67ae31c08d7fa437d920`
- Production smoke: `https://github.com/CleanExpo/RestoreAssist/actions/runs/31648329432`
- Production health: `https://restoreassist.app/api/health`
- Activation tracker: `lib/analytics/track.ts` at canonical upstream
- Activation funnel: `app/api/analytics/activation-funnel/route.ts` at canonical upstream
- Stripe revenue path: `app/api/webhooks/stripe/route.ts` at canonical upstream
- Accepted campaign: `../2026-08-13-nexus-carsi-restoreassist-first-publishing-lane.md`
- Synthex manifest: `/Users/phillmcgurk/Synthex/docs/marketing-agency/campaigns/nexus-carsi-restoreassist-2026-08/evidence-manifest.json`
- Canonical business page: `[[restore-assist]]`
- Exit filter: `[[exit-thesis]]`
- Priorities: `[[operational-priorities-q2-2026]]`

## Guardrails

No publishing, queue mutation, customer contact, paid spend, credential access/change, production or database mutation, code change, merge or deployment occurred. Personal LinkedIn identity remains prohibited as a fallback.
