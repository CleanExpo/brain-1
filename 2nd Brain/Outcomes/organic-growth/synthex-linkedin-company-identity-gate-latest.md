---
type: outcome
status: retained-evidence-packet
project: synthex
cluster: organic-growth-company-page-identity
created: 2026-08-13
updated: 2026-08-13
owner: Synthex Platform
confidence: 0.99
external_use: prohibited-until-gates-pass
marker: UG-OG-20260813-SYNTHEX-LINKEDIN-IDENTITY-GATE-V1
---

# Synthex LinkedIn company-identity gate — fail closed before campaign release

**Unique receipt marker:** `UG-OG-20260813-SYNTHEX-LINKEDIN-IDENTITY-GATE-V1`

## Verified decision

Keep every LinkedIn item in the accepted CARSI/RestoreAssist batch blocked. Current production code does **not** deterministically enforce the packet's company-page-only rule: an active organisation-scoped LinkedIn connection with a member identifier and only `w_member_social` can pass the generic publish gates, after which the LinkedIn adapter deliberately selects a personal author URN. The accepted production connection evidence identifies exactly that personal-member state for both brands.

This is a release-control defect, not a copy problem. No campaign copy was regenerated, no queue row was created and no post was published.

## Rotation and one commercially material gap

- **Project selected:** Synthex — portfolio distribution and attribution engine.
- **Gap:** the LinkedIn release path can authorise a personal-member connection for a campaign whose accepted contract requires an owned company page.
- **Why this is a material revisit:** Synthex already received a visual-readiness packet in the prior 24 hours, but this tick adds new composed code/runtime evidence: the accepted connection state and current publish policy together can route an approved company campaign to Phill McGurk's personal feed. That is a materially different blocker state, not a repeat visual audit.
- **Commercial consequence:** a wrong-identity post breaks brand ownership, campaign attribution and durable proof; it cannot support repeatable demand generation or the Unite-Group platform narrative.
- **External research:** not used. The accepted first-party campaign receipt, canonical repository, targeted tests and production health receipt were authoritative.

## Verified facts — observed 13/08/2026 AEST

| Evidence | Observation | Exact status |
|---|---|---|
| Accepted campaign Outcome | SHA-256 `7ee5a090a403492153fb797cab7c1d3b444d089b202ab0b0c2a8cd9ab6b18a39` | Unchanged; copy dedup gate passed |
| Accepted machine manifest | SHA-256 `aad166491aec0dbf9e671d24a771da0d639884600a5cc00f0728afb37eb50884` | Unchanged; queue mutation and publishing remain unauthorised |
| Accepted production connection evidence | CARSI and RestoreAssist LinkedIn connections identify `Phillip McGurk` and carry `w_member_social`; neither has verified company-page identity or organisation scope | Personal-member state; both campaign lanes BLOCKED |
| Canonical Synthex upstream | `origin/main` = `f6795c990de05b8b076f8622eb0ce48d99f1533c`; relevant local files match that upstream tree | Current first-party code |
| Production runtime | `https://synthex.social/api/health` returned HTTP 200, `status=healthy`, build `f6795c9`, database connected | Confirms the audited canonical build is deployed; not campaign readiness proof |
| Generic owned-page gate | `evaluateOwnedConnectionPublishGate` auto-allows LinkedIn when the connection is active and organisation-scoped with any non-empty `profileId`; it does not require a numeric LinkedIn organisation ID or business account type on this path | Company identity is not enforced |
| LinkedIn scope gate | `checkPublishingScopes('linkedin', …)` accepts either `w_member_social` or `w_organization_social` | Member-feed scope passes the generic publish gate |
| OAuth callback fallback | If organisation resolution does not produce one numeric organisation ID, callback persistence falls back to the member `userInfo.id` while still assigning `accountType='business_page'` to LinkedIn as an ad-hoc platform | Business label can coexist with a member author ID |
| LinkedIn author selection | `LinkedInService.createPost` uses `urn:li:organization:<id>` only for a numeric stored ID; otherwise it fetches the member and uses `urn:li:person:<id>` | Personal-feed fallback is explicit |
| Manual remediation surface | `PATCH /api/auth/connections/[connectionId]/organization` requires an authenticated active-org connection and a numeric organisation ID, then records `accountType='business_page'` | Safe deterministic override exists; live use still requires verified company-page/admin evidence and normal authority |
| Targeted canonical tests | `3` suites passed; `28` tests passed; `0` failed | Existing unit behaviour is green, but the suite does not test the fail-closed composition required by this campaign |
| Production campaign receipts | Accepted packet records zero approved queue rows, zero Synthex platform-post receipts and zero ingested platform metrics for this batch | Nothing has been released or measured |

## Reconciliation with the Wiki and accepted campaign contract

- **Verified current fact:** Synthex production is healthy and contains the LinkedIn organisation-resolution and numeric-ID override capability shipped in PR #637.
- **Verified contradiction:** the accepted campaign says personal LinkedIn identity must never be used as fallback, while the generic production gate accepts member scope and the adapter supports personal-author fallback.
- **Verified distinction:** having company-page support in code does not prove that either brand's current connection targets an owned company page.
- **Unknown:** whether Phill is an approved CARSI or RestoreAssist company-page administrator, whether the LinkedIn app currently has Community Management approval, and the correct numeric organisation ID for each owned page. These were not guessed.
- **Unknown:** whether production has a later connection row than the accepted 13/08/2026 evidence; no credential or production database access was available or attempted in this cron.
- **Hypothesis:** enforcing a company-campaign identity predicate before release will prevent wrong-feed incidents and preserve attributable brand demand. This is a risk-control hypothesis; conversion lift is not claimed.

## Deterministic company-campaign release predicate

For a LinkedIn item whose target is `linkedin_company`, release must return **BLOCKED** unless all conditions are true:

1. connection is active and scoped to the campaign organisation;
2. `accountType` is `business`, `business_page` or `company`;
3. `profileId` is a numeric LinkedIn organisation ID;
4. granted scopes include `w_organization_social` — `w_member_social` alone is insufficient;
5. retained admin/ownership evidence binds that numeric ID to the named brand page;
6. preflight author URN is exactly `urn:li:organization:<profileId>`;
7. explicit batch approval exists for the campaign and draft;
8. the platform returns a post ID and public URL, and public read-back shows the named company page;
9. Synthex retains campaign/draft/organisation/target identity and analytics receipts.

A member ID, personal-profile name, generic `business_page` label, active database row, successful URL fetch or healthy Synthex runtime must never satisfy this predicate by itself.

## Commercial experiment contract

- **ICP:** CARSI — Australian restoration, facilities and cleaning operators seeking sector training; RestoreAssist — Australian restoration owners, assessors, project managers and field technicians seeking field-to-report workflow continuity.
- **Funnel stage:** owned company-page discovery → qualified landing visit → course enrolment or RestoreAssist trial → activation → settled payment.
- **Hypothesis:** if every approved LinkedIn item is provably released from the correct owned company page and preserves campaign identity, Synthex can measure brand-level demand without contaminating results or Phill's personal feed.
- **Baseline needed:** current owned-page administrator proof; numeric organisation ID; granted scopes; connection expiry/refreshability; a read-only identity preflight; zero approved queue rows for this batch; and pre-release counts of qualified visits, course/trial starts, activations and settled payments. Current commercial counts remain unknown.
- **Leading metric:** percentage of LinkedIn company-target drafts with a complete identity preflight (`active org scope + business account type + numeric org ID + w_organization_social + admin/ownership receipt + exact organisation author URN`). Required readiness baseline is 100%; current accepted state is 0/2 brand connections verified.
- **Revenue metric:** net settled CARSI course revenue and RestoreAssist subscription revenue attributable to a durable company-page post receipt, campaign ID and draft ID. Impressions, likes, clicks and personal-profile activity do not count as revenue.
- **Experiment duration:** 21 days from the first explicitly approved company-page publication with public read-back and complete attribution. The clock has not started.
- **Stop condition:** block immediately for member-only scope, non-numeric profile ID, personal author URN, unverified page ownership/admin right, wrong brand identity, expired/non-refreshable token, missing approval, missing platform/public receipt, broken UTM/event join or unsupported claim.
- **Scale condition:** both brands pass the deterministic identity predicate; a sandbox/composed regression proves member state is blocked and company state is allowed; every released item has a company-page public receipt; then each campaign records at least one attributable activation and one reconciled settled-payment path during the 21-day window. Do not scale on reach alone.
- **Owner:** Synthex Platform owns the fail-closed route predicate and connection preflight. Synthex Distribution owns owned-page/admin evidence and target-identity read-back. Synthex Analytics owns campaign-to-revenue receipts. Phill retains connection, campaign and external-release approval.
- **Next action:** create a draft PR behind the normal release gate that composes the LinkedIn company predicate at the canonical `/api/social/post` boundary and in `social-launch-readiness`: block `linkedin_company` for `w_member_social`-only, non-numeric profile IDs or personal author identity; add regression fixtures for the current CARSI/RestoreAssist member state and the valid numeric-organisation state. After CI, the authorised operator must reconnect or apply the existing numeric-ID override only from verified owned-page/admin evidence, then perform a read-only identity preflight. Do not create queue rows or publish as part of that repair.

## Evidence classification, rights and verification

- **Source tier:** first-party Wiki/Outcome contract, canonical Git repository, canonical unit tests and live first-party health endpoint.
- **Confidence:** 0.99 for hashes, commit/build identity, code behaviour and test output; 0.70 for the prospective commercial hypothesis.
- **Duplication:** this advances the accepted batch's named `owned company-page OAuth identity and scopes` blocker. It does not regenerate copy or repeat the prior visual audit.
- **Privacy/secrets:** no token, credential, customer row or production database record was read or retained. The accepted packet's non-secret identity/scope summary was used.
- **Permitted use:** internal reference, retrieval, implementation specification and deterministic regression fixture.
- **Training use:** not approved; no customer or credential evidence may be promoted to training.
- **Remote Wiki note:** Supabase service credentials were unavailable to this cron, so the local canonical Second Brain mirror was used. Outcomes are not part of the current `wiki_pages` synchroniser; no remote-row claim is made.
- **Integrity baseline:** five pre-existing unrelated unindexed analyst files were present before this write. This tick must not increase that count.

## Evidence paths and URLs

- Accepted campaign: `../2026-08-13-nexus-carsi-restoreassist-first-publishing-lane.md`
- Accepted manifest: `/Users/phillmcgurk/Synthex/docs/marketing-agency/campaigns/nexus-carsi-restoreassist-2026-08/evidence-manifest.json`
- Canonical repository: `https://github.com/CleanExpo/Synthex/tree/f6795c990de05b8b076f8622eb0ce48d99f1533c`
- Production health: `https://synthex.social/api/health`
- Generic release gate: `app/api/social/post/route.ts`
- Owned-page policy: `lib/social/owned-page-policy.ts`
- Scope policy: `lib/social/publishing-scope-policy.ts`
- OAuth callback: `app/api/auth/callback/[platform]/route.ts`
- Organisation resolver: `lib/social/linkedin-organization.ts`
- Numeric-ID override: `app/api/auth/connections/[connectionId]/organization/route.ts`
- LinkedIn author selection: `lib/social/linkedin-service.ts`
- Canonical business page: `[[synthex]]`
- Exit filter: `[[exit-thesis]]`
- Current priorities: `[[operational-priorities-q2-2026]]`

## Guardrails

No paid ads, publishing, customer contact, queue mutation, spending, credential access/change, production or database mutation, merge or deployment occurred. Phill McGurk's personal LinkedIn identity remains prohibited as a fallback.
