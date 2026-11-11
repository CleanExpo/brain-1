---
title: "Living Card research 3 — replying to Google reviews and the Business Profile API"
type: wiki
updated: 2026-10-23
tags: [living-card, google-reviews, gbp-api, local-seo, research]
---

# Living Card research 3 — replying to Google reviews and the Business Profile API

Researched 23/10/2026 for the Living Card reply-desk backend (draft every Google review reply, owner approves, then post). Lens: white hat only, play the game Google sets.
Tags: `[VERIFIED: URL]` = fetched this session and the page says it. `[INFERENCE]` = conclusion from named verified items. `[UNCONFIRMED]` = not verified this session.

## Summary

- Google tells owners to reply to reviews, keep replies short, specific, honest and non-promotional, and never share a reviewer's private information [VERIFIED: https://support.google.com/business/answer/3474122?hl=en].
- Google does not say replying improves local ranking. It says more reviews and positive ratings can help ranking, and replies show you value feedback [VERIFIED: https://support.google.com/business/answer/7091?hl=en].
- Expert surveys (Whitespark 2026) rate owner responses weakly for ranking (Local Pack rank 122) but strongly for conversion (rank 17); "Keywords in Owner Responses" is listed as a local SEO myth [VERIFIED: https://whitespark.ca/local-search-ranking-factors/].
- BrightLocal's Local Consumer Review Survey 2026 (1,002 US adults): 89% expect owners to respond; 80% likely to use a business that responds to all reviews; 50% put off by generic/templated replies [VERIFIED: https://www.brightlocal.com/research/local-consumer-review-survey/].
- API: reviews live on the v4 surface `mybusiness.googleapis.com/v4/.../reviews` with `list`, `get`, `updateReply` (PUT) and `deleteReply` (DELETE); scope `https://www.googleapis.com/auth/business.manage`; access needs an approved request (0 QPM until approved, 300 QPM after) [VERIFIED: https://developers.google.com/my-business/content/review-data; https://developers.google.com/my-business/content/prereqs].
- New-review push: My Business Notifications API v1 + Pub/Sub, notification type `NEW_REVIEW` [VERIFIED: https://developers.google.com/my-business/reference/notifications/rest/v1/NotificationSetting].
- Biggest launch risk: developers report since 23/07/2026 that `business.manage` shows as non-sensitive yet external users are blocked at consent with no path to verification; no Google answer in the thread [VERIFIED (that the reports exist, not that the bug is real): https://discuss.google.dev/t/oauth-business-manage-shown-as-non-sensitive-in-auth-platform-but-backend-blocks-all-external-users-with-error-403-access-denied-no-submit-for-verification-path-exists/384175].
- Australian privacy: the OAIC found a real estate agency breached APP 6 by naming a tenant and his finances in a Google review reply [VERIFIED: https://www.oaic.gov.au/news/blog/exercise-caution-when-responding-to-negative-reviews].

## Google's reply guidance

From "Tips to write better review replies" [VERIFIED: https://support.google.com/business/answer/3474122?hl=en]:
- Reply as best practice: "As best practice, reply to reviews and share your perspective."
- Keep it short: "If a reply is too long, people might stop reading".
- Don't send the same thank-you: "Instead of sending the same "thank you" to everyone" focus on reviews where you can add an update or answer.
- Not promotional: "Be conversational, not promotional." and avoid offering "deals or promotions."
- Personalise: "Address the reviewer by name and acknowledge their specific feedback."
- Honesty on negatives: "Acknowledge if any mistakes were made" without taking responsibility for things outside your control; "A genuine apology can go a long way".
- Privacy: "Never share a reviewer's private information or engage in personal attacks."
- Speed: "Respond in a timely manner" — no number of hours/days is given.

From "Manage customer reviews" [VERIFIED: https://support.google.com/business/answer/3474050?hl=en]:
- Replies are moderated against content policies; if not approved "you'll be asked to edit it."
- Moderation time: "usually take up to 10 minutes to review, but sometimes ... up to 30 days."
- Replies appear as the business, not the person; the reviewer is notified; the customer can still change their review after reading the reply.

Maps user-contributed content policy [VERIFIED: https://support.google.com/contributionpolicy/answer/7400114?hl=en]: incentivised reviews, review gating ("selectively solicit positive reviews") and conflict-of-interest content are prohibited; "Do not distribute or post personal information without consent." The fetched excerpt did not cover owner replies specifically.

- Reply character limit: [UNCONFIRMED] — neither the help pages nor the `updateReply` reference fetched this session state one. Third-party sources often cite 4,096 characters/bytes; treat as unknown and test.

## Speed/tone playbook for positive, mixed, negative (sourced)

| Review type | Speed | Tone and content | Source |
|---|---|---|---|
| Positive (4–5★) | Same or next day | Name the reviewer, mention the specific job they praised, add something useful (care tip, what happens next). Avoid a copy-paste "thank you". No offers. | Google tips [VERIFIED: https://support.google.com/business/answer/3474122?hl=en]; timing from BrightLocal 2026: 19% expect same day, 32% by next day [VERIFIED: https://www.brightlocal.com/research/local-consumer-review-survey/] |
| Mixed (3★) | Same or next day | Thank them, acknowledge the specific shortfall, explain what you can and cannot do, state what changes. | Google "Be honest and explain limitations" [VERIFIED: https://support.google.com/business/answer/3474122?hl=en] |
| Negative (1–2★) | Same day draft, owner approval before posting | Calm, apologise genuinely where at fault, don't argue or disclose job/customer details, invite offline contact via the business phone/email. | Google "Acknowledge if any mistakes were made" and "Never share a reviewer's private information" [VERIFIED: https://support.google.com/business/answer/3474122?hl=en]; OAIC APP 6 case [VERIFIED: https://www.oaic.gov.au/news/blog/exercise-caution-when-responding-to-negative-reviews]; "invite offline" is [INFERENCE] from Google's no-private-info rule plus OAIC case (resolution needs private details, so move it off the public page) |

81% of consumers expect a response within a week [VERIFIED: https://www.brightlocal.com/research/local-consumer-review-survey/]. A practical SLA of under 24 hours is [INFERENCE] from the 19% same-day / 32% next-day figures.

## Ranking & conversion evidence (Whitespark, BrightLocal, Google)

**Google (primary).** Ranking factors are relevance, distance and prominence; "More reviews and positive ratings can help your business's local ranking." On replies it only says they show "you value their feedback" [VERIFIED: https://support.google.com/business/answer/7091?hl=en]. Google makes no claim that replying moves ranking [VERIFIED, same page — the fetched page has no such statement].

**Whitespark Local Search Ranking Factors 2026** (published 06/11/2025; an expert-opinion survey, not measured data) [VERIFIED: https://whitespark.ca/local-search-ranking-factors/]:
- "Presence of Owner Responses to Most Reviews": Local Pack/Maps rank 122 (score 70); conversion factors rank 17 (score 136).
- "No Owner Responses to Any Reviews": negative ranking factor rank 36 (score 51); suspension-risk list rank 40 (score 7).
- "Keywords in Owner Responses to Reviews": Pack rank 182 (score 28); listed in local SEO myths at rank 6.
- "Keywords in Native Google Reviews" (the customer's words, not the owner's): Pack rank 36 (score 117).
- Headline: "increased importance of review signals and behavioural signals" for 2026.
- Darren Shaw lists AI use for "Drafting review responses (but reviewing/editing before submitting)".

**BrightLocal Local Consumer Review Survey 2026** (published 11/02/2026; 1,002 US adults via SurveyMonkey; US, not Australian) [VERIFIED: https://www.brightlocal.com/research/local-consumer-review-survey/]:
- 89% expect business owners to respond to reviews.
- 80% likely to use a business that responds to all reviews, vs 45% (positive only) and 47% (negative only).
- 42% unlikely to use a business that never replies.
- 19% expect a same-day response (6% last year); 32% by next day (18% in 2025); 81% within a week.
- 50% put off by generic or templated replies.
- No figure was found on consumers reading owner responses, or on attitudes to AI-written replies.

[INFERENCE] Replies are a conversion lever (Whitespark conversion rank 17, BrightLocal 80%/42%) with weak or unproven direct ranking effect (Google silent; Whitespark Pack rank 122). Australian consumer behaviour is not measured by either source [UNCONFIRMED for AU].

## E-E-A-T relevance

Search Quality Rater Guidelines, edition 11/09/2025 [VERIFIED: https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf]:
- §3.3: "reputation research is required for all PQ rating tasks."
- §3.3.2 Customer Reviews as Reputation Information: a large number of "detailed, trustworthy, positive user reviews" is evidence of positive reputation; "Be skeptical of both positive and negative reviews"; "Any store or business can get a few negative reviews—this is completely normal".
- Raters judge content of reviews, "not just the number or star rating".
- Ratings are not a ranking lever: "No single rating can directly impact how a particular webpage ... appears".
- The guidelines contain no instruction about owner responses [VERIFIED by text search of the PDF this session for "respon" near review/owner; no matches].

[INFERENCE] Reviews feed the reputation picture raters are told to research; owner replies matter only indirectly (they shape what a reader sees). Do not sell replies as an "E-E-A-T boost".

## GBP API: endpoints, scope, access approval, quotas, notifications, verification

**Endpoints (v4, still current)** [VERIFIED: https://developers.google.com/my-business/content/review-data]:
- `GET https://mybusiness.googleapis.com/v4/accounts/{accountId}/locations/{locationId}/reviews` — accounts.locations.reviews.list
- `GET .../reviews/{reviewId}` — reviews.get
- `PUT .../reviews/{reviewId}/reply` — reviews.updateReply
- `DELETE .../reviews/{reviewId}/reply` — reviews.deleteReply
- `POST .../v4/accounts/{accountId}/locations:batchGetReviews` — multiple locations
- Replies need Google Search and/or Google Maps enabled as services for the account (same page).
- `updateReply` reference shows no deprecation notice and no reply length limit [VERIFIED: https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews/updateReply].

**Scope.** `updateReply` "Requires one of the following OAuth scopes": `plus.business.manage` or `business.manage` [VERIFIED: https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews/updateReply]. The setup guide names `https://www.googleapis.com/auth/business.manage` [VERIFIED: https://developers.google.com/my-business/content/basic-setup]. That `plus.business.manage` is deprecated is [UNCONFIRMED] (search snippet only) — use `business.manage`.

**Access approval** [VERIFIED: https://developers.google.com/my-business/content/prereqs]:
- Eligibility: a GBP "verified and active for 60+ days" and a website representing the business listed on the GBP.
- Form: choose "Application for Basic API Access"; use an email listed as owner/manager on the GBP.
- "A follow-up email will be sent to you after your request has been reviewed." No turnaround time stated.
- Seven APIs must be enabled in Cloud console (page summary says eight — Google's own inconsistency) [VERIFIED: https://developers.google.com/my-business/content/basic-setup].

**Quotas** [VERIFIED: https://developers.google.com/my-business/content/prereqs; https://developers.google.com/my-business/content/limits]:
- 0 QPM = not yet approved; 300 QPM = approved.
- Business Information API default 300 QPM; "Edits: 10 per minute per Google Business Profile (cannot be increased)".
- Account Management, Performance, Verifications, Lodging, Place Actions and Notifications APIs each 300 QPM.
- No review/reply-specific limits listed on the limits page. [INFERENCE] the v4 reviews calls count against the project's approved quota; confirm in Cloud console once approved.

**Notifications** [VERIFIED: https://developers.google.com/my-business/content/notification-setup]:
- Create a Pub/Sub topic; grant `pubsub.topics.publish` to `mybusiness-api-pubsub@system.gserviceaccount.com`; set up push or pull subscriber; call `accounts.updateNotificationSetting` on the My Business Notifications API (`https://mybusinessnotifications.googleapis.com/v1/`).
- Types include `NEW_REVIEW` ("A new review has been added to the location.") and `UPDATED_REVIEW`; Q&A types are deprecated — "The Q&A API was discontinued on November 3, 2025." [VERIFIED: https://developers.google.com/my-business/reference/notifications/rest/v1/NotificationSetting].

**OAuth app verification**
- Google's Business Profile docs fetched this session do not state whether `business.manage` is sensitive [VERIFIED by absence on https://developers.google.com/my-business/content/basic-setup; scope of search: basic-setup, prereqs, review-data, updateReply pages only].
- Forum thread: `business.manage` shows under non-sensitive permissions, yet external non-test users get Error 403 access_denied, with no submit-for-verification path; posts dated 23/07/2026, 17/08/2026 and 21/10/2026; no Google staff reply [VERIFIED (reports exist): https://discuss.google.dev/t/oauth-business-manage-shown-as-non-sensitive-in-auth-platform-but-backend-blocks-all-external-users-with-error-403-access-denied-no-submit-for-verification-path-exists/384175]. Whether this affects all apps is [UNCONFIRMED].
- General sensitive-scope verification (from vault source [[sfc-v1-google-oauth-gsc-ga4-verification-2026-10-22]], not refetched): typically 3–5 business days; needs a YouTube "Unlisted" demo video; Testing status issues refresh tokens expiring in 7 days; unverified apps capped at 100 new users.
- [INFERENCE] Plan the pilot with clients added as OAuth test users (weekly reconnects), apply for GBP API access now, and treat external-user OAuth as BLOCKED until a real non-test client completes consent.

## Backend design implications for draft-then-approve (each sourced)

1. **Trigger on Pub/Sub `NEW_REVIEW` / `UPDATED_REVIEW`, with a periodic `reviews.list` sweep as backstop** — notifications exist [VERIFIED: NotificationSetting URL above]; the sweep is [INFERENCE] so a missed message never looks like "no reviews".
2. **Draft within minutes, push to owner for approval same day** — 19% expect same day, 32% next day [VERIFIED: BrightLocal 2026].
3. **Owner approval is mandatory before `updateReply`** — Google: "manually factcheck and review all AI-generated content" [VERIFIED: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content, updated 01/10/2026]; Whitespark's Darren Shaw drafts but reviews/edits before submitting [VERIFIED: Whitespark 2026].
4. **Specific, not templated** — draft must cite the job/praise in the review; block near-duplicate drafts — 50% put off by generic replies [VERIFIED: BrightLocal 2026]; Google warns against the same "thank you" to everyone [VERIFIED: 3474122].
5. **PII filter before approval** — strip customer surnames, addresses, job/insurance/health/financial details not already in the review — Google "Never share a reviewer's private information" [VERIFIED: 3474122]; OAIC APP 6 determination [VERIFIED: OAIC blog]. Using the reviewer's displayed Google name is endorsed by Google ("Address the reviewer by name") [VERIFIED: 3474122].
6. **No offers, links-as-promotion or discounts in replies** — "avoid using your response to offer deals or promotions" [VERIFIED: 3474122]; Maps policy bans advertising/solicitation content [VERIFIED: 7400114].
7. **No keyword stuffing** — Whitespark lists keywords in owner responses as a myth [VERIFIED]; Google defines keyword stuffing as manipulation in its spam policies [VERIFIED: https://developers.google.com/search/docs/essentials/spam-policies] (that page does not mention GBP, so applying it to replies is [INFERENCE]).
8. **Status after posting is "submitted", not "live"** — replies are moderated, usually ≤10 minutes, up to 30 days [VERIFIED: 3474050]; re-read via `reviews.get` to confirm the reply is present before showing "Published" [INFERENCE].
9. **Handle rejection → edit loop** — Google asks you to edit a rejected reply [VERIFIED: 3474050].
10. **Rate-limit per location** — Business Information edits capped at 10/min per profile [VERIFIED: limits page]; whether reviews replies share that cap is [UNCONFIRMED].
11. **Detect review edits** — customers can change reviews after your reply [VERIFIED: 3474050]; `UPDATED_REVIEW` should re-open the draft [INFERENCE].
12. **Never touch solicitation fairness** — the card's review flow must not gate or incentivise reviews [VERIFIED: 7400114].

## Tactic classification table

| Tactic | Verdict | Harm / evidence |
|---|---|---|
| Replying to all reviews | WORKS (conversion) | 80% likely to use a business that responds to all; 42% unlikely if it never replies [VERIFIED: BrightLocal 2026]. Note Google says you "don't need to thank every reviewer publicly" per search snippet of an older version [UNCONFIRMED]; current page asks to avoid identical thank-yous [VERIFIED: 3474122]. Ranking effect UNPROVEN (Google silent; Whitespark Pack rank 122). |
| Reply speed (≤24 h) | WORKS (expectation) | 19% same day, 32% next day, 81% within a week [VERIFIED: BrightLocal 2026]. Ranking effect UNPROVEN. |
| AI-drafted replies with human approval | WORKS | Google requires manual review of AI content [VERIFIED: gen-AI page]; expert practice [VERIFIED: Whitespark 2026]. Templated output still puts off 50% [VERIFIED: BrightLocal]. |
| Fully auto-posted AI replies | HARMS (risk) | No human check breaches Google's "manually factcheck and review" advice [VERIFIED: gen-AI page]; PII leak risk under APP 6 [VERIFIED: OAIC]; generic replies put off 50% [VERIFIED: BrightLocal]. Penalty by Google for auto-replies specifically: UNPROVEN. |
| Keyword stuffing in replies | HARMS / UNPROVEN benefit | Rated a myth (Whitespark rank 6 myths; Pack rank 182) [VERIFIED]; reads as unnatural, against "conversational" guidance [VERIFIED: 3474122]. Penalty: UNPROVEN. |
| Links/promos in replies | HARMS | Google: avoid "deals or promotions" [VERIFIED: 3474122]; Maps policy bans advertising/solicitation [VERIFIED: 7400114]; reply may be rejected in moderation [VERIFIED: 3474050]. |
| Mentioning customer details | HARMS | Google forbids sharing reviewer's private info [VERIFIED: 3474122]; OAIC found APP 6 breach [VERIFIED: OAIC]. |
| GBP posts | UNPROVEN (this page) | Not researched here; no review-reply source covers posts. |
| Review velocity (steady new reviews) | WORKS — white-hat only | Google: more reviews and positive ratings can help ranking [VERIFIED: 7091]; Whitespark 2026 says review signals increased in importance [VERIFIED]. Harm if inflated by incentives/gating: removal under Maps policy [VERIFIED: 7400114]. |

## Sources table

| URL | Publisher | Tier | Accessed |
|---|---|---|---|
| https://support.google.com/business/answer/3474122?hl=en | Google Business Profile Help | 1 (platform owner) | 23/10/2026 |
| https://support.google.com/business/answer/3474050?hl=en | Google Business Profile Help | 1 | 23/10/2026 |
| https://support.google.com/business/answer/7091?hl=en | Google Business Profile Help | 1 | 23/10/2026 |
| https://support.google.com/contributionpolicy/answer/7400114?hl=en | Google Maps policy | 1 | 23/10/2026 |
| https://developers.google.com/my-business/content/review-data | Google for Developers | 1 | 23/10/2026 |
| https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews/updateReply | Google for Developers | 1 | 23/10/2026 |
| https://developers.google.com/my-business/content/prereqs | Google for Developers | 1 | 23/10/2026 |
| https://developers.google.com/my-business/content/limits | Google for Developers | 1 | 23/10/2026 |
| https://developers.google.com/my-business/content/basic-setup | Google for Developers | 1 | 23/10/2026 |
| https://developers.google.com/my-business/content/notification-setup | Google for Developers | 1 | 23/10/2026 |
| https://developers.google.com/my-business/reference/notifications/rest/v1/NotificationSetting | Google for Developers | 1 | 23/10/2026 |
| https://developers.google.com/search/docs/fundamentals/using-gen-ai-content | Google Search Central | 1 | 23/10/2026 |
| https://developers.google.com/search/docs/essentials/spam-policies | Google Search Central | 1 | 23/10/2026 |
| https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf | Google (QRG, 11/09/2025) | 1 | 23/10/2026 |
| https://www.oaic.gov.au/news/blog/exercise-caution-when-responding-to-negative-reviews | OAIC (AU regulator) | 1 | 23/10/2026 |
| https://www.brightlocal.com/research/local-consumer-review-survey/ | BrightLocal (survey, US sample) | 2 | 23/10/2026 |
| https://whitespark.ca/local-search-ranking-factors/ | Whitespark (expert-opinion survey) | 2 | 23/10/2026 |
| https://discuss.google.dev/t/oauth-business-manage-shown-as-non-sensitive-in-auth-platform-but-backend-blocks-all-external-users-with-error-403-access-denied-no-submit-for-verification-path-exists/384175 | Google Developer forum (user posts) | 3 | 23/10/2026 |
| Vault: Sources/sfc-v1-google-oauth-gsc-ga4-verification-2026-10-22.md | Internal (Google pages captured 22/10/2026) | 2 | 23/10/2026 |

Fetch failures: https://www.accc.gov.au/business/advertising-and-promotions/online-reviews (HTTP 403 — ACCC fake-review/incentive rules not verified this session); https://searchengineland.com/google-business-profile-test-reply-to-reviews-with-ai-472167 (HTTP 403 — Google's own AI reply-suggestion test is [UNCONFIRMED]).

## Claims ledger

| Claim | URL | Quote (≤15 words) |
|---|---|---|
| Google recommends replying | support.google.com/business/answer/3474122 | "As best practice, reply to reviews and share your perspective." |
| Keep short | same | "If a reply is too long, people might stop reading" |
| Not promotional | same | "Be conversational, not promotional." |
| No private info | same | "Never share a reviewer's private information or engage in personal attacks." |
| Personalise | same | "Address the reviewer by name and acknowledge their specific feedback." |
| Timely | same | "Respond in a timely manner" |
| Replies moderated | support.google.com/business/answer/3474050 | "If your reply isn't approved to be posted, you'll be asked to edit it." |
| Moderation time | same | "Replies usually take up to 10 minutes to review" |
| Up to 30 days | same | "sometimes a review can take up to 30 days." |
| Ranking: reviews count | support.google.com/business/answer/7091 | "More reviews and positive ratings can help your business's local ranking." |
| Replies show value | same | "When you reply to customer reviews, it shows that you value their feedback." |
| Ban on gating | support.google.com/contributionpolicy/answer/7400114 | "selectively solicit positive reviews from customers" |
| Personal info policy | same | "Do not distribute or post personal information without consent." |
| updateReply endpoint | developers.google.com/my-business/content/review-data | "PUT https://mybusiness.googleapis.com/v4/accounts/{accountId}/locations/{locationId}/reviews/{reviewId}/reply" |
| Scope | developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews/updateReply | "https://www.googleapis.com/auth/business.manage" |
| Eligibility 60 days | developers.google.com/my-business/content/prereqs | "verified and active for 60+ days." |
| Website required | same | "Have a website representing the business listed on the GBP." |
| 0 QPM | same | "If your quota is 0 QPM (Queries Per Minute), your project has not yet been approved." |
| 300 QPM | same | "If your quota is set to 300 QPM, your project is approved." |
| Edit cap | developers.google.com/my-business/content/limits | "Edits: 10 per minute per Google Business Profile (cannot be increased)" |
| Pub/Sub publisher | developers.google.com/my-business/content/notification-setup | "mybusiness-api-pubsub@system.gserviceaccount.com" |
| NEW_REVIEW | developers.google.com/my-business/reference/notifications/rest/v1/NotificationSetting | "A new review has been added to the location." |
| Q&A gone | same | "The Q&A API was discontinued on November 3, 2025." |
| Human review of AI | developers.google.com/search/docs/fundamentals/using-gen-ai-content | "manually factcheck and review all AI-generated content." |
| Keyword stuffing defined | developers.google.com/search/docs/essentials/spam-policies | "filling a web page with keywords or numbers" |
| QRG reviews | QRG PDF 11/09/2025 §3.3.2 | "Be skeptical of both positive and negative reviews." |
| QRG normal negatives | same | "Any store or business can get a few negative reviews—this is completely normal" |
| QRG no direct effect | same, §0.1 | "No single rating can directly impact how a particular webpage" |
| BrightLocal expect response | brightlocal.com/research/local-consumer-review-survey | "89% of consumers expect business owners to respond to reviews." |
| BrightLocal respond-all | same | "80% of consumers say they're likely to use a business that responds to all" |
| BrightLocal never replies | same | "42% say they're unlikely to use a business that never replies." |
| BrightLocal same day | same | "19% of consumers expect a response ... on the same day" (words elided) |
| BrightLocal generic | same | "Generic or templated replies put off 50% of consumers" |
| Whitespark trend | whitespark.ca/local-search-ranking-factors | "increased importance of review signals and behavioural signals." |
| Whitespark AI drafting | same | "Drafting review responses (but reviewing/editing before submitting)" |
| Forum bug | discuss.google.dev thread 384175 | "can only be accessed by developer-approved testers." |
| OAIC case | oaic.gov.au blog 08/11/2024 | "it isn't right to expose someone's personal information to pressure them" |
| OAIC alternative | same | "could have addressed the review without identifying him" |
