---
title: "Google OAuth verification for Search Console and GA4 read-only scopes"
source: "https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification"
captured: "2026-10-22"
credibility: tier-2
publisher: "Google (developers.google.com, support.google.com)"
topic_tags: [sfc-v1, website-redesign, google-oauth, search-console, ga4, intake]
tags: [clippings, source-ingest]
---

# Google OAuth verification for Search Console and GA4 read-only scopes

Answers SFC v1 research item 3.1 (Google OAuth verification) for [[sfc-v1-website-redesign/spec|SFC v1 spec]] §9.2 fact `C` (credential grant record) and W1 credentials register.
Evidence tags per the Fabel standard. `[VERIFIED]` = the page was reopened by the coordinating session on 22/10/2026 and the quote matched. Vendor docs for their own product are Tier 2.

## Findings
- [VERIFIED] Neither scope is restricted. Google's restricted list covers only Gmail, Drive, Fit, Chat, Data Portability, Photos Ambient and Google Health API scopes (Google Cloud Help, Restricted Scopes, https://support.google.com/cloud/answer/13464325).
- [VERIFIED] Sensitive-scope verification "typically takes 3-5 business days to complete" (Google, sensitive-scope verification page, last updated 2026-08-19).
- [VERIFIED] Sensitive-scope verification needs a demo video showing how a user grants each scope, uploaded to YouTube as "Unlisted"; the page does not mention a security assessment (same page).
- [VERIFIED] Verification is not required while the app is in development or testing: "if your app is in the development, testing, or staging phases, verification isn't required" (same page).
- [VERIFIED] In "Testing" publishing status the project "is issued a refresh token expiring in 7 days", unless it requests only basic profile scopes (Google, OAuth 2.0 overview, https://developers.google.com/identity/protocols/oauth2, last updated 2026-10-16). Clients connected during Testing would have to reconnect weekly [INFERENCE from this rule; GSC/GA4 scopes are not basic profile scopes].
- [VERIFIED] An unverified app is capped at "100 new users in total, after the app presents the unverified app screen" (Google Cloud Help, Unverified apps, https://support.google.com/cloud/answer/7454865).
- [INFERENCE] The CASA security assessment does not apply to us, because it is required for restricted scopes and neither of our scopes is restricted (from the restricted list above and the restricted-scope verification page, reported by a research subagent and not reopened).
- [UNCONFIRMED] Scope strings `https://www.googleapis.com/auth/webmasters.readonly` and `https://www.googleapis.com/auth/analytics.readonly` (subagent read them on https://developers.google.com/identity/protocols/oauth2/scopes, updated 2026-09-14; not reopened by the coordinator).
- [UNCONFIRMED] Whether either scope is classed "sensitive". No public Google page names it; the Cloud Console Data Access page shows it when the scope is added. Plan as if both are sensitive.
- [UNCONFIRMED] Service-account access instead of OAuth. Search Console: Google's Indexing API prerequisites tell owners to add a service-account email as a delegated owner (https://developers.google.com/search/apis/indexing-api/v3/prereqs), so a service account is an accepted principal, but read-only Search Analytics use is not documented. GA4: no official page found that describes adding a service-account email in Property Access Management; only third-party guides.

## What this means for SFC v1
- [INFERENCE] Brand verification needs a public homepage, a privacy policy on the same domain, and the domain verified in Search Console before the OAuth client leaves Testing (from the verification pages above). Budget about a week for Google's review plus the demo video.
- [INFERENCE] Keep the pilot in Testing with named test users (no review, but weekly reconnects), and submit verification before any client outside the test list connects.

> "The sensitive scope verification process typically takes 3-5 business days to complete." (Google for Developers, 2026)
