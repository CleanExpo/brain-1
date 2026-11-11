---
title: "Ad library — YouTube, Vimeo and web product films (879)"
type: wiki
updated: 2026-10-23
tags: [living-card, ad-library, video, launch-video, youtube, vimeo, product-film, saas, field-service, restoration, reference, research]
---

# Ad library — YouTube, Vimeo and web product films

A metadata-only reference catalogue of product and launch films from YouTube, Vimeo and agency "best examples" pages, for planning Unite Group product-story videos (RestoreAssist first). Benchmark: Abdulla Ababakre's PhoneUse launch on X (21/10/2026, 46 s), which is catalogued in the companion page `x-launch-videos.md` beside this one. Data file: `web-product-films.jsonl` beside this page (one JSON object per line). Part of [[living-card-map]]; companion to [[lc-09-demo-videos]].

**No video was downloaded, stored or watched.** Every row is public metadata (oEmbed, YouTube search card, yt-dlp metadata where it answered) plus inference from the title, channel and length.

## Count

- **879 distinct entries**, deduped by URL `[VERIFIED: local count of the .jsonl, 23/10/2026]`. The target was 400; the extra rows are kept because every one passed the oEmbed check, and the 25 picks below are the curated layer.
- 823 YouTube, 56 Vimeo, 0 "web" (every agency page embedded YouTube or Vimeo, so the row points at the video itself).
- 163 flagged `au: true`.
- 655 rows came from official-channel YouTube searches across 160 brand query sets; 224 from agency listicles (Vidico, CraveFX, Levitate, Lemonlight, Yum Yum, Buzzflick, Small Biz Trends).
- Relevance counts (a row can carry several): general 518, synthex 424, restoreassist 207, carsi 169, tradehall 134, nrpg 88, disaster-recovery 71, unite-group 37.
- Length known for 712 rows: 11–402 s, median 71 s.

## What is and is not evidence

- **Existence:** every row's URL returned a title and author from YouTube or Vimeo oEmbed on 23/10/2026 `[VERIFIED]`. 12 YouTube candidates failed oEmbed and were dropped.
- **`style_tags`, `story_beats`, `why_it_works` are inferred from title, channel and length, not from watching.** Each row carries `tag_basis: "metadata-inferred"` and every `why_it_works` starts `[INFERENCE …; not viewed]`. Treat them as leads for which ones to watch.
- **`published`:** exact DD/MM/YYYY for 274 rows (yt-dlp metadata for 218 YouTube rows, Vimeo oEmbed for 56). For the rest, `published` is null and `published_approx` holds YouTube's relative text ("2 yr ago"). yt-dlp hit YouTube's "Sign in to confirm you're not a bot" wall after about 230 lookups; it was not bypassed (no cookies used).
- **`duration_s`:** yt-dlp or Vimeo where available, otherwise the length shown on the YouTube search card. Null for about 167 listicle rows.
- **`aspect`:** measured for 274 rows; the rest say `16:9 (assumed: standard watch URL)`. YouTube Shorts were not collected (the parser reads only standard video cards).
- **`au`:** set from a fixed list of Australian/NZ brands (Canva, Atlassian, SafetyCulture/Mitti, Employment Hero, Linktree, Airwallex, Tradify, ServiceM8, Fergus, Xero, Deputy, Up, hipages, Airtasker, simPRO, HammerTech, Culture Amp, Afterpay, Envato, Tyro, Prospa, Go1, OpenLearning, Buildxact, AroFlo, Ignition, me&u, Timely, Ascora, Koala, Temple & Webster, Montu, Reckon, Movember, MobileMuster, Crazy Domains, Ubank). Brand origin is from general knowledge, not checked per brand this session `[INFERENCE]`. "PuroClean of Melbourne" is Melbourne, Florida and is correctly `au: false`.

## Method

1. **YouTube search (no API key):** fetched `youtube.com/results?search_query=…` and parsed `ytInitialData` video cards (id, title, channel, length, relative date). Two queries per brand (for example "Encircle restoration app", "SERVPRO commercial"). Kept only rows where the channel name contains the brand's official channel name, length 10–420 s, and the title is not a tutorial, review, webinar, comparison, pricing, podcast, interview or livestream. Up to 5 per brand.
2. **Wrong-channel cleanup:** dropped look-alike channels by hand (for example Jasper Engines, Gong cha, Buck Knives, Mercury Marine, Podium raceway, Sandwiches of History).
3. **Agency listicles:** pulled every embedded YouTube/Vimeo id from 16 agency "best examples" pages plus all 26 Vidico `/news/*example*` posts (from its sitemap). Pure FMCG, fashion and food ad lists were dropped unless the video was an app or software brand.
4. **Confirmation:** `youtube.com/oembed` and `vimeo.com/api/oembed.json` for every row; yt-dlp `--skip-download` for dates and frame size until it was blocked.
5. **Noise pass:** removed 27 off-topic rows (behind-the-scenes, agency showreels, fund-winner spotlights, a documentary trailer, tips videos, recaps). 4 brands returned nothing usable (DASH by CoreLogic, Hiscox, FieldEdge, NiceJob).
6. Each row keeps `source_of_listing` (the exact search query or listicle URL) and `channel`.

## Sources

- YouTube official brand channels via search, 23/10/2026 (160 brand query sets: SaaS launch brands, field-service and trades software, restoration software, restoration franchises, online learning, trades marketplaces, marketing software, AU/NZ SaaS).
- Vidico example posts, including the AU-specific lists: https://vidico.com/news/best-saas-explainer-video-examples-australia/, https://vidico.com/news/best-product-launch-video-examples-australia/, https://vidico.com/news/best-software-demo-video-examples-australia/, https://vidico.com/news/best-mobile-app-promo-video-examples-australia/, https://vidico.com/news/top-12-outstanding-saas-product-demo-videos/ and 21 more (each row names its page).
- https://cravefx.com/blog/10-best-saas-product-demo-videos-examples-to-copy/
- https://levitatemedia.com/learn/top-9-saas-video-examples-for-effective-product-demos
- https://smallbiztrends.com/best-saas-demo-videos/
- https://www.lemonlight.com/blog/7-best-explainer-video-examples-that-drive-results/
- https://www.yumyumvideos.com/blog/startup-explainer-video-examples/
- https://buzzflick.com/best-app-explainer-videos

**Not reached (say so before relying on coverage):** Webby, Clio, Cannes Lions and Ads of the World winner lists (one search returned only old Webby press releases; not pursued). Vimeo Staff Picks and sandwich.co (JavaScript-rendered; 0 ids extracted). Wistia, Demo Duck, Yum Yum SaaS and Breadnbeyond SaaS listicles (videos lazy-loaded; 0 ids extracted). Vimeo coverage is therefore thin (56 rows, mostly Vidico-hosted). exa, firecrawl and margot were not used.

## 25 best references

Shortlisted from metadata (official channel, length, title wording, relevance), **not viewed**. Each line is what to borrow in structure and pacing, `[INFERENCE]`. Watch before using.

1. Encircle — *Encircle Hydro Overview: Make Water Damage Restoration Simple* (172 s, 02/12/2021) https://www.youtube.com/watch?v=GLP6zm5Rm98 — nearest product to RestoreAssist; a problem-to-workflow overview of drying jobs.
2. Albi — *Meet Albi Mobile 2.0, The All-in-One Software Built for Restorers* (128 s, 22/07/2025) https://www.youtube.com/watch?v=Y-VndjQZ3TQ — "meet X" reveal aimed at restorers; a template for RestoreAssist's mobile beat.
3. Housecall Pro — *2-Minute Demo: How Housecall Pro Runs Your Business End-to-End* (162 s, 15/08/2025) https://www.youtube.com/watch?v=bhJrxC96wt8 — one job followed from booking to paid; the clearest job-lifecycle spine.
4. ServiceTitan — *ServiceTitan Demo 2026: The AI-Powered Operating System for the Trades* (161 s, 06/05/2026) https://www.youtube.com/watch?v=kXK6u3O8hCU — current framing of AI for trades software in under 3 minutes.
5. CompanyCam — *Life of a Project* (57 s, 17/05/2023) https://www.youtube.com/watch?v=J3rouC0r_1A — a whole project told in under a minute through site photos.
6. magicplan — *On-Site Moisture Map Sketching | magicplan Restoration Workflow* (146 s, 01/09/2026) https://www.youtube.com/watch?v=vOUDCwwl3fY — one restoration task shown step by step on the device.
7. ServiceM8 — *ServiceM8 Overview — The app for field service businesses* (139 s) https://www.youtube.com/watch?v=7CPlhQMgcCM — Australian; a plain-spoken whole-app overview for tradies.
8. Tradify — *How Tradify Works* (60 s) https://www.youtube.com/watch?v=1YrUyGLP5_Y — NZ; quote to job to invoice in 60 s.
9. Mitti by SafetyCulture — *Mitti by SafetyCulture Introduction* (69 s) https://www.youtube.com/watch?v=DQW33zzePIk — Australian; inspection checklist ticking off, close to the benchmark's step-checklist beat.
10. Superhuman — *Introducing Superhuman* (60 s, 29/10/2025) https://www.youtube.com/watch?v=4XKq7qGnJus — the 60-second "introducing" reveal with UI beats.
11. Linear — *Introducing Linear Mobile* (54 s, 19/09/2024) https://www.youtube.com/watch?v=xZJZJ7G0J8Y — phone-mockup product film with minimal copy.
12. Notion — *Introducing the new Notion AI* (57 s, 25/09/2024) https://www.youtube.com/watch?v=S92KX8-Hmlc — feature reveal paced at one idea per beat.
13. Apple — *Introducing the new iPhone 18 Pro* (177 s, 09/09/2026) https://www.youtube.com/watch?v=Q3zwkxqh1t0 — the reference grammar for hero reveal, feature chapters and end card.
14. SERVPRO — *"Unexpected" Commercial :30* (31 s, 08/07/2025) https://www.youtube.com/watch?v=lAJHvE5EpJk — emergency-moment storytelling in 30 s.
15. ServiceMaster Restore — *ServiceMaster Restore Commercial :30sec* (30 s, 20/08/2025) https://www.youtube.com/watch?v=7TlKut0HhGA — 24/7 restoration promise in a single spot.
16. Paul Davis — *When things go wrong, we do what's right.* (30 s, 29/08/2025) https://www.youtube.com/watch?v=0wEMS4Wq1hk — values-led line for an emergency brand.
17. hipages — *Start with hipages* (30 s, 22/09/2025) https://www.youtube.com/watch?v=hebr_LhXr1o — Australian; homeowner-meets-tradie network story in 30 s.
18. Airtasker — *Welcome to Airtasker* (86 s, 02/10/2015) https://www.youtube.com/watch?v=vnJViGDikrk — Australian; explains a two-sided marketplace simply.
19. Go1 — *Essential training, made easy with Go1* (95 s) https://www.youtube.com/watch?v=wgC3upKzEd0 — Australian; compliance training as a product story.
20. MasterClass — *James Cameron Teaches Filmmaking | Official Trailer* (140 s, 17/06/2021) https://www.youtube.com/watch?v=OS4qHXx034E — the instructor-as-hero course trailer.
21. IICRC — *Welcome to the IICRC* (168 s, 16/06/2023) https://www.youtube.com/watch?v=PkzuMTFJfMw — industry-body credibility framing that CARSI learners recognise.
22. Jasper — *Introducing Jasper Agents & Jasper Canvas* (94 s, 10/06/2025) https://www.youtube.com/watch?v=5ujTEr3w_CY — AI marketing workflow told as a reveal.
23. Canva — *Canva | Designed for work* (31 s) https://www.youtube.com/watch?v=O1Dm5cy7X1E — Australian; a 30 s use-case montage for a broad tool.
24. AroFlo — *Introducing the AroFlo App* (34 s) https://www.youtube.com/watch?v=YCME6eAb2GU — a short app reveal from an Australian trades platform.
25. Lemonade — *Introducing The Lemonade App [See It In Action]* (103 s) https://www.youtube.com/watch?v=flSLI2JmWVE — an insurance claim lodged on a phone; the insurer side of a restoration job.

## Australian references

For Phill's direction: Australian, and keep our own branding. **Borrow structure and pacing only (beat order, length, how much screen time the UI gets, where the reveal lands), never another brand's colours, type, logo motion or music.**

- ServiceM8 overview (139 s) — whole-app tour order for a trades app.
- Tradify "How Tradify Works" (60 s, NZ) — quote, job, invoice in one minute.
- Mitti by SafetyCulture introduction (69 s) — checklist-led story.
- AroFlo "Introducing the AroFlo App" (34 s) and "Get To Know AroFlo" (119 s) https://www.youtube.com/watch?v=EeH_v2wUT-I — short reveal plus longer explainer as a pair.
- Ascora "Powerful Job Management Made Easy" (106 s) https://www.youtube.com/watch?v=ja2SJ5xsq_U — small Australian trades-software explainer.
- hipages "Start with hipages" (30 s) — network/marketplace spot.
- Airtasker "Welcome to Airtasker" (86 s) — marketplace explainer.
- Go1 "Essential training, made easy" (95 s) — training product story.
- Canva "Designed for work" (31 s) — montage spot.
- Employment Hero "Employment Operating System" (31 s) https://www.youtube.com/watch?v=tjjxXqPSepg — platform positioning in 30 s.
- Deputy "Why do things the hard way?" (67 s) https://www.youtube.com/watch?v=ApZxzkyGMTQ — problem-first workforce app story.
- Xero "How Xero will change your whole life (for the better)" (108 s, NZ) https://www.youtube.com/watch?v=6sjDwyOLNNY — small-business emotional framing.
- Linktree "Link Everything You Are" (30 s) https://www.youtube.com/watch?v=hwOtIpKN6DU — one-idea product spot.
- Vidico's Australian lists (Koala, Reckon payroll, Montu, Airwallex, Temple & Webster) — rows carry the source page.

## Patterns seen

From titles, channels and lengths across 879 rows `[INFERENCE: not viewed]`:

- **Two lengths dominate:** 30 s spots (TV-style, lifestyle-led, restoration franchises, marketplaces) and 50–180 s product films (SaaS reveals and demos). Median 71 s.
- **"Introducing X" is the default launch title** for SaaS (Linear, Notion, Superhuman, Stripe, Cursor, Webflow, Runway, ElevenLabs): about 180 rows carry the reveal tag. The trades and restoration software brands mostly use "Overview" or "Demo" instead, which is an opening for a cleaner RestoreAssist reveal.
- **Restoration software films are workflow-first** (Encircle, Albi, magicplan, DocuSketch): one job type, step by step, on a phone or tablet. Restoration franchise ads (SERVPRO, ServiceMaster, Paul Davis, Rainbow) are emotion-first: the disaster moment, the crew, then the brand.
- **Field-service leaders (ServiceTitan, Jobber, Housecall Pro) pair a 30 s customer-story spot with a 2–3 minute end-to-end demo.** A two-asset pattern worth copying for RestoreAssist.
- **Founder-to-camera is rare on brand channels** (2 rows). The benchmark's founder-led format lives mainly on X (see `x-launch-videos.md`), which makes it more distinctive on YouTube.
- **Learning brands sell the teacher or the outcome**, not the platform (MasterClass trailers, Udemy career accelerators, Go1 compliance).
- **Agency explainers (Vidico, Breadnbeyond, Kasra, Epipheo) lean on 2D animation and voiceover.** That suits abstract B2B; for RestoreAssist, real UI captures follow the real-images rule better.
