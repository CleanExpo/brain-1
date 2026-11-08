---
title: "Service × stage matrix"
type: matrix
captured: "2026-10-22"
tags: [service-library, client-journey, matrix]
---

# Service × stage matrix

This page shows where each service in the [[service-library]] plugs into the [[client-journey-map]]. Each service note's "Where it plugs into the journey" section gives the detail.

This mapping is [INFERENCE] from the stage and service notes. It is a design proposal, not observed behaviour.

**Columns:**
- **01 Discovery:** we use it for our own visibility.
- **02 Conversation:** what the AI asks about it.
- **04 Access:** which accounts it needs.
- **05 Analysis:** what the initial review scans.
- **06 Scope:** how it appears in the proposal.
- **09 Production:** what agents make.
- **10 QA:** what is tested before the client sees it.
- **12 Delivery:** where it goes live.
- **13 Reporting:** what is measured.

**Codes:**
- **S** scan or measure
- **A** ask or collect
- **P** produce
- **T** test
- **R** report
- **G** needs a grant of access
- **·** not used

| Service | 01 | 02 | 04 | 05 | 06 | 09 | 10 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| [[sl-01-technical-seo]] | P | · | G (GSC, CMS) | S | A | P | T | P (redirects, sitemaps) | R |
| [[sl-02-on-page-content-seo]] | P | A (services, areas) | G (GSC) | S | A | P | T | P | R |
| [[sl-03-local-seo-gbp]] | P | A (locations) | G (GBP) | S | A | P | T | P (GBP posts) | R |
| [[sl-04-schema-structured-data]] | P | · | · | S | · | P | T | P | R |
| [[sl-05-links-digital-pr]] | P | · | · | S | A | P | T | · | R |
| [[sl-06-geo-aeo-ai-search]] | P | A ("found us via AI?") | · | S | A | P | T | P | R |
| [[sl-07-eeat]] | P | A (credentials, real jobs) | · | S | A | P | T | P | R |
| [[sl-08-content-marketing]] | P | A | G (CMS) | S | A | P | T | P | R |
| [[sl-09-social-media]] | P | A (platforms) | G (Meta, LinkedIn, TikTok) | S | A | P | T | P | R |
| [[sl-10-video-youtube-seo]] | P | A (owned footage) | G (YouTube) | S | A | P | T | P | R |
| [[sl-11-paid-media]] | · | A (budget band) | G (Ads accounts) | S | A (founder sets spend) | P | T | P (after spend approval) | R |
| [[sl-12-email-sms]] | · | A (consented lists) | G (ESP) | S | A | P | T | P | R |
| [[sl-13-cro-landing-pages]] | P | · | G (analytics) | S | A | P | T | P | R |
| [[sl-14-analytics-attribution]] | P | · | G (GA4, GSC) | S | A | P (tracking set-up) | T | P | R |
| [[sl-15-reputation-reviews]] | P | A | G (GBP) | S | A | P (replies, requests) | T | P | R |
| [[sl-16-website-design-build]] | P | A | G (CMS, DNS) | S | A | P | T | P (deploy) | R |

## How to read it for building
1. **Initial review (CJ-05).** Build one scanner per S cell in column 05. Together they make the initial review. See [[cj-05-analysis-initial-review-dossier]].
2. **QA gates (CJ-10).** Each T cell in column 10 is a QA gate, and its pass/fail test is in the service note's "KPIs and tests". See [[cj-10-quality-assurance-dossier]].
3. **Reports (CJ-13).** Each R cell in column 13 is a report section tied to the scope's metric. See [[cj-13-reporting-retention-dossier]].
4. **Access (CJ-04).** Each G cell is an access request. CJ-04 must collect every one before production. See [[cj-04-access-connections-dossier]].
