---
title: "Sign-up, instant-review and taste-card UI patterns from real products"
source: "https://design-system.service.gov.uk/patterns/question-pages/"
captured: "2026-10-22"
credibility: tier-2
publisher: "Vendors' own docs and design systems (GOV.UK Design System, Stripe, Google, Stitch Fix, Wix, Squarespace, Semrush, Ahrefs)"
topic_tags: [sfc-v1, website-redesign, onboarding, ui-patterns, flashcards]
tags: [clippings, source-ingest]
---

# Sign-up, instant-review and taste-card UI patterns from real products

Answers SFC v1 research item 3.5 (flashcard and sign-up patterns) for [[sfc-v1-website-redesign/spec|SFC v1 spec]] §9.2 (staged sign-up, initial review, vision flashcards).
**Mobbin was not used:** its flow pages returned HTTP 403 without a login and its MCP needs a paid plan; nobody signed in. Patterns come from public vendor pages. Nothing behind any product's sign-up was seen. `[VERIFIED]` = reopened by the coordinating session on 22/10/2026.

## Findings
- [VERIFIED] One question per page: "Asking just one question per question page helps users understand what you're asking them to do"; "Always include a Back link component at the top of question pages"; "Start by testing your form without a progress indicator" (GOV.UK Design System, https://design-system.service.gov.uk/patterns/question-pages/).
- [UNCONFIRMED] Resume-later via a task list page (GOV.UK, https://design-system.service.gov.uk/patterns/complete-multiple-tasks/; subagent read, not reopened).
- [VERIFIED] Pre-fill then confirm: Stripe's hosted onboarding "asks the account holder to confirm the pre-filled information", which they "can edit"; platforms choose "up front" or "incrementally" collection; users can "click Save for later at any point in the flow" (https://docs.stripe.com/connect/hosted-onboarding).
- [UNCONFIRMED] pay.com.au (Australian) asks for ABN and entity type first, then offers an optional Xero connect; pre-filled fields are labelled "From Xero", stay editable, and the connect can be skipped (subagent read https://help.pay.com.au/hc/en-au/articles/17243994186639-Connecting-Xero-during-Sign-Up; the coordinator's fetch got HTTP 403).
- [UNCONFIRMED] Value before sign-up ends: HubSpot Website Grader asks only for a website and email and is "Powered by Google Lighthouse" (subagent read https://website.grader.com/; the coordinator's fetch did not show the form). Squarespace Blueprint shows a live preview while choices are made (https://www.squarespace.com/blog/starting-a-website-with-squarespace-blueprint; not reopened).
- [VERIFIED] Taste elicitation by thumbs up/down: Stitch Fix Style Shuffle has had "10 billion interactions" since March 2018 and about "4.5 million new interactions" a day; ratings update the style profile live (https://newsroom.stitchfix.com/blog/10-billion-interactions-and-counting-on-style-shuffle-the-data-powering-your-personalized-shopping-experience/). No stopping rule is published.
- [UNCONFIRMED] Other card patterns: Wix AI site creation offers a small curated set plus regenerate (https://support.wix.com/en/article/wix-editor-creating-an-ai-generated-site); Spotify's 2018 post asks for "five or more" artists (https://newsroom.spotify.com/tag/taste-onboarding/); Pinterest and Looka use one multi-select grid (third-party descriptions only).
- [VERIFIED] Google granular consent: "Users can select which permissions they want to approve", so apps "can't assume users grant all requested scopes" and "should always check which scopes were granted" (https://developers.google.com/identity/protocols/oauth2/resources/granular-permissions).
- [UNCONFIRMED] SEO tools present Google connection as optional enrichment: Ahrefs lists "Google Search Console (recommended)" first of four verification methods (https://help.ahrefs.com/en/articles/3275938-verifying-ownership-of-your-project-or-website); Semrush states the minimum Google roles needed (https://www.semrush.com/kb/778-connect-my-google-accounts). Not reopened.
- [UNCONFIRMED] No public docs were found showing ABN pre-fill at Xero, Airwallex, Zeller or Square Australia (subagent search; absence, not proof).

## What this means for SFC v1
- [INFERENCE] Step 1, sign-up: one question per screen with a Back link and no progress bar at first; ABN or business-name lookup pre-fills fields tagged "From ABR" that the client confirms or edits; Save-for-later from any step (from GOV.UK and Stripe).
- [INFERENCE] Step 2, initial review: start the scan the moment the URL is entered and fill results in live, each check showing "checking", "done" or "couldn't check", so a failed check never looks like a pass (from the Squarespace/HubSpot pattern and the honest-status rule).
- [INFERENCE] Step 3, flashcards: round 1 a multi-select grid of 4–6 cards per category, seeded from the client's own site tokens; round 2 three composed directions; round 3 tweaks one dimension; then stop. This matches the spec's cap of 3 rounds; the card counts are a starting proposal, not a published norm (Stitch Fix publishes no stopping rule).
- [INFERENCE] Step 4, Google connect: a pre-screen saying what we read, Skip for now, and per-source connected/skipped states; after consent, read back the granted scopes because the client may untick some (from Google granular consent).

> "Your app should always check which scopes were granted by the user" (Google for Developers)
