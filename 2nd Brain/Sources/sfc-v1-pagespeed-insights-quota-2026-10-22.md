---
title: "PageSpeed Insights API: key, quota and terms"
source: "https://developers.google.com/speed/docs/insights/v5/get-started"
captured: "2026-10-22"
credibility: tier-2
publisher: "Google (developers.google.com)"
topic_tags: [sfc-v1, website-redesign, pagespeed, site-scan, quota]
tags: [clippings, source-ingest]
---

# PageSpeed Insights API: key, quota and terms

Answers SFC v1 research item 3.1 (PageSpeed quota) for the site scan in [[sfc-v1-website-redesign/spec|SFC v1 spec]] §9.2 (initial review, Layer 1).
`[VERIFIED]` = reopened by the coordinating session on 22/10/2026.

## Findings
- [VERIFIED] "The API can be used with or without an API key, although a key is recommended for frequent, automated queries" (Google, PSI get-started, last updated 2025-08-28).
- [VERIFIED] The get-started page states no quota numbers (same page).
- [UNCONFIRMED] Quota figures of 25,000 queries a day, 400 per 100 seconds and about 240 a minute appear only on third-party sites; no official docs page checked states them (subagent searched get-started, about, FAQ, REST reference and release notes). The real figure is on the Google Cloud project's Quotas page, which needs sign-in.
- [UNCONFIRMED] That the API is free: no official PSI page checked states a price, and none was found.
- [VERIFIED] "We plan to discontinue including real-world data from the Chrome User Experience Report in this API", with the CrUX API recommended instead (same get-started page).
- [UNCONFIRMED] A shared API key can trigger captchas (subagent read the PSI FAQ, https://developers.google.com/speed/docs/insights/faq, last updated 2024-09-03; not reopened).
- [UNCONFIRMED] The Google APIs Terms of Service (https://developers.google.com/terms, last modified 9 November 2021) forbid circumventing limits, re-wrapping the API for third parties, and, unless the content owner permits, keeping cached copies longer than allowed or publicly displaying returned content (subagent read; not reopened).

## What this means for SFC v1
- [INFERENCE] Use our own API key for the scan worker and read the real quota from the Cloud project before setting the "20 scans per day" default; at that volume quota is unlikely to bind, but it is unproven until the console is read.
- [INFERENCE] Plan field data (real-user Core Web Vitals) from the CrUX API, not PSI, because Google says PSI will drop it.
- [INFERENCE] Before storing PSI output long-term or showing raw output to clients, check the APIs terms' content clause; summarising our own findings in our own words is the safer default.

> "The API can be used with or without an API key, although a key is recommended for frequent, automated queries." (Google for Developers, 2025)
