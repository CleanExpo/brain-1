---
type: wiki
title: Search platform facts July 2025 – October 2026 (verified)
description: Verified Google/Bing/AI-engine/GBP/YouTube/Semrush facts that change SEO, AEO and GEO work — each re-opened 16/10/2026 — incl. AI search uses the normal index, llms.txt ignored, GSC AI reports, Bing AI citations, GBP Q&A API gone, FAQ rich results retired, Googlebot 2 MB, update calendar
updated: 2026-10-16
tags: [seo, aeo, geo, google, bing, gbp, verified]
---

# Search platform facts, July 2025 – October 2026

Every row was re-opened on 16/10/2026, or is marked otherwise. Full 39-row ledger with URLs: Synthex `docs/ree/sources/platform-changes-2025-2026.md`.

A vendor announcement proves the vendor said it. It does not prove Australian rollout for a given account, or any ranking benefit.

## Google Search

**Updates.** The confirmed calendar (Search Status Dashboard), now read live by Synthex Sentinel Phase 1:

| Update | Dates |
|---|---|
| June 2025 core | 30/06 – 17/07/2025 |
| August 2025 spam | 26/08 – 22/09/2025 |
| December 2025 core | 11/12 – 29/12/2025 |
| February 2026 Discover | 05/02 – 27/02/2026 |
| March 2026 spam | 24/03 – 25/03/2026 |
| March 2026 core | 27/03 – 08/04/2026 |
| May 2026 core | 21/05 – 02/06/2026 |
| June 2026 spam | 24/06 – 26/06/2026 |
| August 2026 spam | 18/08 – 21/08/2026 |
| September 2026 spam | 24/09 – 08/10/2026 |

Feed: `https://status.search.google.com/incidents.json`.

**AI search:**
- AI Overviews and AI Mode use the normal index: a page must be indexed and snippet-eligible. There is no special AI schema.
- Google says sites can **ignore llms.txt** and "special" AI markup for Google Search.
- AI Mode launched in Australia on 08/10/2025.

**Measurement:**
- Search Console added generative-AI performance reports (June 2026), platform properties (July 2026) and a multimodal search type (September 2026).
- GA4 added an **AI Assistant** traffic channel (13/05/2026).

**Crawling and rich results:**
- Googlebot fetches only the **first 2 MB** of a page (64 MB for PDFs).
- **FAQ rich results are no longer shown.**
- A 304 response means content is reusable from the previous crawl.

**Policy:**
- Site-reputation abuse policy updated 28/08/2026.
- Generative-AI content guidance updated 01/10/2026: mass generation without added value is scaled content abuse.
- E-E-A-T is "not a specific ranking factor"; Google warns against AI headshots, made-up names and false credentials.

## Google Business Profile and Maps

- The **Q&A API was discontinued on 03/11/2025**.
- 2026 API additions: recurring posts, review media, reply policy-violation fields.
- **API policy:** the business's express consent; never auto-revert Google's edits; narrow caching.
- **Ask Maps** is rolling out in Australia (announced 07/08/2026).
- **Local ranking factors:** relevance, distance and "popularity" (prominence). Ranking cannot be bought.
- **Video verification:** "An unedited, unique, and complete recording with no breaks", showing proof of management.
- **Service areas:** up to 20, overall area about 2 hours' travel.
- **Posts:** archived after 6 months unless dated.
- **Product editor:** for "a local store which sells physical goods".
- **Maps policy forbids:** incentives, selective (gated) solicitation, discouraging negatives, and **asking customers to include specific content** in reviews.

## Bing / Microsoft

- Bing Webmaster **AI Performance** (10/02/2026) reports citations and sampled grounding queries. It is "not ranking".
- **Topics Portfolio** beta added 13/10/2026.
- Bing Places moved to a new portal (03/10/2025).
- IndexNow takes up to 10,000 URLs per POST.

## AI engines and crawlers

| Engine | Search / discovery | Training | User-triggered fetch |
|---|---|---|---|
| OpenAI | OAI-SearchBot | GPTBot | ChatGPT-User |
| Anthropic | Claude-SearchBot | ClaudeBot | Claude-User |
| Perplexity | PerplexityBot | — | Perplexity-User |

**Google-Extended** controls Gemini training and grounding, not Search. ChatGPT Atlas was retired `[lane-sourced; fetch blocked]`.

## Vendors and media

- **Adobe completed the Semrush acquisition** (28/04/2026). Semrush has an official MCP server (OAuth).
- **YouTube** renamed "repetitious" content to "inauthentic" (15/07/2025). This is not a blanket AI ban.
- **VideoObject markup** needs name, thumbnailUrl and uploadDate.
- **Ahrefs** (75k brands) found mentions correlate with AI visibility. Correlation is not cause.
- **Ads in AI Overviews** are available in Australia. These are irrelevant to us while the [[pathway-to-2b-2026-2028|no-ad-spend]] rule stands.

## Implications

- Build on truthful, indexable, evidence-rich pages and consistent entities.
- Measure AI visibility separately per engine.
- Never sell "special AI files", FAQ rich results or ranking guarantees.

See [[ree-reverse-engineer-everything]].
