---
title: "SL-15 — Reputation and reviews"
type: service
service: "reputation-reviews"
captured: "2026-10-22"
tags: [service-library, reputation-reviews]
---

# SL-15 — Reputation and reviews

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-03-local-seo-gbp]] · [[sl-04-schema-structured-data]] · [[sl-07-eeat]] · [[sl-12-email-sms]] · [[sl-14-analytics-attribution]]

Reputation and reviews covers asking every real customer for an honest review, replying to every review, and showing ratings truthfully on the business's own site and listings. For DR, NRPG and CCW (local services), Google reviews feed the map pack and the phone. For CARSI and RestoreAssist, third-party reviews (Google, Trustpilot, ProductReview.com.au) are trust evidence that AI answers and buyers check. This is the service where an automated shortcut most easily becomes illegal: the ACCC has penalised Australian businesses for fake, edited and suppressed reviews. Candidate client metrics: phone calls and bookings (DR, NRPG, CCW via GBP), CARSI paid enrolments and RestoreAssist trial sign-ups (conversion rate on pages showing genuine third-party ratings). Vault lead (Tier 3): [[seo-google-june-spam-2026-06]] lists fake-review pages among the June 2026 spam update losers.

## What good looks like
- **Every review is genuine and independent.** ACCC: reviews "should be independent and reflect the genuine opinion" of the person, and it is against the law for a business to create fake or misleading reviews or arrange for others to — https://www.accc.gov.au/business/advertising-and-promotions/online-reviews-for-product-and-services [UNCONFIRMED]
- **No undisclosed connected reviewers.** Reviews by family, employees or anyone paid by the business mislead unless the connection is stated; ProductReview adds "Don't review a listing if you are affiliated with" it — https://www.productreview.com.au/i/posting-guidelines [VERIFIED]
- **Negative reviews are never suppressed or edited.** ACCC: a business may mislead if it "suppress or edit negative reviews" or removes genuine negative ones; HealthEngine paid A$2.9 million — https://www.accc.gov.au/business/advertising-and-promotions/online-reviews-for-product-and-services [UNCONFIRMED]
- **Google: no incentives at all.** Google's fake-engagement policy bans offering "payment, discounts, free goods and/or services" for a review, edit or removal — stricter than the ACL, so Google wins for Google reviews — https://support.google.com/contributionpolicy/answer/7400114 [VERIFIED]
- **Google: no review gating.** Merchants may not "selectively solicit positive reviews from customers" or "Discourage or prohibit negative reviews"; a "how did we do?" screen that routes only happy customers to Google is gating — https://support.google.com/contributionpolicy/answer/7400114 [VERIFIED]
- **Ask everyone, the same way.** Trustpilot requires "inviting everyone in the same way" and lists "Be selective with invitations" as a practice to avoid; it also states "We don't allow incentivized reviews" — https://corporate.trustpilot.com/legal/for-businesses/guidelines-for-businesses [VERIFIED]
- **Where incentives are lawful, they are unconditional and disclosed.** ACCC: incentives must apply regardless of a positive or negative review and be clearly disclosed; ProductReview requires them "offered equally to consumers" likely to be positive or critical. Synthex default: no incentives anywhere — https://www.productreview.com.au/i/posting-guidelines [VERIFIED]
- **Ratings shown with their count and context.** ACCC asks businesses to display the number of reviews a rating is based on, e.g. "3 stars – 24 reviews", and disclose commercial relationships with platforms — https://www.accc.gov.au/business/advertising-and-promotions/online-reviews-for-product-and-services [UNCONFIRMED]
- **Reply to every review, professionally, without promotion.** Google: "Show customers that their feedback matters"; keep replies polite and short, apologise where appropriate, no promotions; share a review link or QR code to "Remind customers to leave reviews" — https://support.google.com/business/answer/3474122 [VERIFIED]
- **No self-serving review stars in schema.** Google: `LocalBusiness`/`Organization` pages that control their own reviews "are ineligible for star review feature", including embedded Google review widgets; `aggregateRating` needs the average and `ratingCount` or `reviewCount` — https://developers.google.com/search/docs/appearance/structured-data/review-snippet [VERIFIED]
- **Testimonials are real, unaltered and attributable.** Citymove paid an infringement notice for publishing copied and changed testimonials as genuine — https://www.accc.gov.au/business/advertising-and-promotions/online-reviews-for-product-and-services [UNCONFIRMED]
- **Removal requests need a basis.** Ask a platform to remove a review only with an adequate basis that it is fake; otherwise reply to correct the record (ACCC, same page) — https://www.accc.gov.au/business/advertising-and-promotions/online-reviews-for-product-and-services [UNCONFIRMED]

## How Synthex produces it
1. **Audit ([[cj-05-analysis-initial-review]]):** pull GBP reviews (count, average, reply rate, median reply time, last 90 days velocity), Trustpilot/ProductReview presence, on-site testimonials and any `aggregateRating` markup. Flag gating flows, incentive wording, self-serving stars. `seo-gbp-audit` (~/.claude/skills) and Synthex `google-business-profile` skill cover GBP; `seo-schema` covers markup.
2. **Request flow ([[cj-09-production]]):** trigger on a completed job (CCW order shipped, DR/NRPG job closed, CARSI course completed, RestoreAssist trial day N). One message to every customer with the same wording and a direct GBP review link; no rating pre-screen, no incentive. Email via [[sl-12-email-sms]] (Spam Act: transactional/consented only).
3. **Replies:** agent drafts a reply per review from the approved facts and brand voice (`brand-voice-enforce`, `senior-copywriter`); Synthex code `lib/google/business-profile.ts` (getReviews) and `lib/external-apis/gbp-client.ts` (`replyToReview`) are the API path.
4. **On-site display:** show real third-party reviews with count and source; no `aggregateRating` on the business's own `LocalBusiness`/`Organization` page; `Product`/`Course` reviews only where Google's eligibility allows (see [[sl-04-schema-structured-data]]).
5. **Insights ([[cj-13-reporting-retention]]):** cluster review themes into service fixes and content ideas for [[sl-07-eeat]] and [[sl-08-content-marketing]].

## Automation and agents
- **Unattended:** review monitoring, sentiment and theme clustering, reply drafts, request sends to every completed customer (same template), schema lint, compliance lint on request wording.
- **Human:** publishing replies in the client's name until a track record exists (then auto-post 4–5 star replies, human for 1–3 star); any negative-review response that mentions facts of the job; any removal request; any incentive scheme (default: none; legal review if proposed); handling suspected fake reviews about the business.
- **Cadence:** reviews polled every few hours (quota allows); replies within 48 hours; weekly digest; monthly theme report.

## Tools and APIs
- **Google Business Profile API (reviews)** — list, get, batch-get reviews; PUT a reply; delete a reply; OAuth 2.0 and approved API access — https://developers.google.com/my-business/content/review-data [VERIFIED]
- **Business Profile API limits** — most APIs 300 queries per minute; Business Information edits 10/minute per profile; 429 over limit — https://developers.google.com/my-business/content/limits [VERIFIED]
- **Google review link / QR** — free share link from the profile, used in every request — https://support.google.com/business/answer/3474122 [VERIFIED]
- **Trustpilot** — invitation programme with an equal-invitation rule; useful for CARSI/RestoreAssist trust signals; pricing not checked — https://corporate.trustpilot.com/legal/for-businesses/guidelines-for-businesses [VERIFIED]
- **ProductReview.com.au** — the main Australian review platform; audits incentive campaigns and refers non-compliant brands to the ACCC; pricing not checked — https://www.productreview.com.au/i/posting-guidelines [VERIFIED]

## Open-source candidates
- **knadh/listmonk** — self-hosted mailing manager for review-request emails — AGPL-3.0, 23,902 stars, pushed 2026-10-21 — https://github.com/knadh/listmonk [VERIFIED]
- **n8n-io/n8n** — workflow automation for "job closed → send request → log" — GitHub SPDX NOASSERTION; describes itself as "Fair-code", i.e. not OSI open source (licence text not read this run) — 208,246 stars, pushed 2026-10-21 — https://github.com/n8n-io/n8n [VERIFIED]
- **chatwoot/chatwoot** — omni-channel inbox to route 1–3 star reviewers to a human follow-up — GitHub SPDX NOASSERTION (licence text not read this run; check before deploying) — 38,070 stars, pushed 2026-10-21 — https://github.com/chatwoot/chatwoot [VERIFIED]

No maintained open-source review-management suite was found in a GitHub search for "review request reputation" (0 results this run); Synthex's own GBP client is the base.

## What we have
- `lib/reviews/review-request-service.ts` (file exists) with the `review-follow-up` cron (present); GBP review reply/auto-reply routes; mention fetching and sentiment via the `fetch-mentions` cron (present). [VERIFIED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Review requests and replies exist; missing is an ACCC-compliance guard (no gating, no incentives, no suppression) on every request flow. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
KPIs:
- **Review velocity** — new Google reviews per 30 days per location (GBP API, weekly).
- **Average rating with count** (GBP API, weekly) — always reported with the count.
- **Reply rate and median reply time** (GBP API, weekly); target 100% and under 48 hours.
- **Request coverage** — requests sent / completed jobs (Synthex job log, monthly); target 100%, which is also the anti-gating proof.
- **Theme-to-fix count** — review themes turned into service or content changes (monthly).

Automated QA tests (pass/fail):
1. **No gating:** request flow sends the same link to every recipient; FAIL if any branch depends on a rating or sentiment answer (Google policy).
2. **No incentive wording:** request templates contain no discount, prize, voucher or entry wording; FAIL on match (Google policy, Trustpilot).
3. **Coverage:** requests sent / completed jobs ≥ 95%; FAIL below (Trustpilot equal-invitation rule).
4. **Schema:** no `aggregateRating` or `Review` on the business's own `LocalBusiness`/`Organization` entity; FAIL if present (Google review snippet doc).
5. **Display:** every on-site star rating shows count and source; FAIL if count missing (ACCC).
6. **Reply quality:** reply drafts contain no promotion, no customer personal details, no admission-of-liability phrases; FAIL on match (Google reply guidance).
7. **No deletions:** audit log shows zero reply/review removals without a recorded reason; FAIL otherwise (ACCC suppression rule).

## Where it plugs into the journey
- [[cj-05-analysis-initial-review]] scans review volume, rating, reply rate and compliance risks.
- [[cj-08-creative-direction]] sets reply tone with the brand persona.
- [[cj-09-production]] builds the request trigger and reply drafts.
- [[cj-10-quality-assurance]] runs tests 1–7.
- [[cj-11-client-review-revisions]] has the client approve reply templates and any sensitive reply.
- [[cj-12-delivery-publishing]] posts approved replies through the GBP API.
- [[cj-13-reporting-retention]] reports velocity, rating with count and themes.
- [[cj-x4-privacy-consent-cost]] covers Spam Act consent for request messages.

## Compliance and risks
- **ACL (Tier 1):** fake reviews, undisclosed connected reviewers, edited or suppressed negative reviews, undisclosed incentives and undisclosed platform relationships can all be misleading conduct; penalties so far include A$600,000 (Service Seeking) and A$2.9 million (HealthEngine) — https://www.accc.gov.au/business/advertising-and-promotions/online-reviews-for-product-and-services
- **Google policy:** incentives and gating get reviews removed and can restrict the profile; Google's ban on incentives is stricter than the ACL's disclosure route — https://support.google.com/contributionpolicy/answer/7400114
- **AI-written reviews:** an agent must never write a review, star rating or testimonial for a customer, or "help" a customer by drafting one.
- **Spam Act:** review requests by email/SMS need consent or an existing relationship plus sender identification and an unsubscribe (see [[sl-12-email-sms]]).
- **Privacy:** replies must not reveal job details or health/insurance information (RestoreAssist/DR claims).
- **Schema:** self-serving stars are ineligible and can be treated as spammy markup — https://developers.google.com/search/docs/appearance/structured-data/review-snippet
- **Real images only:** any review-highlight graphic uses owned brand assets, never stock faces implying customers.

## Sources
1. https://www.accc.gov.au/business/advertising-and-promotions/online-reviews-for-product-and-services
2. https://support.google.com/contributionpolicy/answer/7400114
3. https://corporate.trustpilot.com/legal/for-businesses/guidelines-for-businesses
4. https://www.productreview.com.au/i/posting-guidelines
5. https://support.google.com/business/answer/3474122
6. https://developers.google.com/search/docs/appearance/structured-data/review-snippet
7. https://developers.google.com/my-business/content/review-data
8. https://developers.google.com/my-business/content/limits
9. https://github.com/knadh/listmonk
10. https://github.com/n8n-io/n8n
11. https://github.com/chatwoot/chatwoot
