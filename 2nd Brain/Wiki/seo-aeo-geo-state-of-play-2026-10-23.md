---
type: wiki
updated: 2026-10-24
---

# SEO, AEO and GEO: state of play, 23 October 2026

## What this means for the Unite-Group landing page and client sites

1. Treat AEO and GEO as ordinary SEO done well: Google says in writing (guide updated 10 Jul 2026) that no llms.txt, special schema, content chunking or AI files are needed, so build fast, server-rendered, indexable pages with first-hand proof (our own jobs, numbers, named people).
2. Bot access is the one cheap gate: allow Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, Claude-User and PerplexityBot; treat training bots (GPTBot, ClaudeBot, Google-Extended) as a separate business choice, because Google says Google-Extended does not affect inclusion in Search and that Googlebot's robots.txt rules are the control for AI Overviews and AI Mode, and check the Vercel and Cloudflare bot rules.
3. Spend effort where the evidence is strongest: a correct Google Business Profile for a business that meets customers face to face (corrected 24/10/2026: Unite Group itself is online-only and ineligible per Google's guidelines, so for our own site the entity work is OnlineBusiness markup plus Search Console and Bing Webmaster; see [[google-business-profile-online-only-and-home-page-position-map-2026-10-24]]), a dedicated page for each service and area, genuine ungated reviews, and mentions on third-party "best of" lists; avoid suburb clones and rank-and-rent networks, because doorway abuse is a named Google spam policy and Google ran spam updates on 18-21 Aug and 24 Sep to 8 Oct 2026, and do not publish self-ranked "best" pages, where the evidence is mixed.
4. Ship JSON-LD for clarity, not for a citation lift: Organization, LocalBusiness, Article with Person, BreadcrumbList, VideoObject; Ahrefs' May 2026 test found no citation lift, FAQ rich results ended 7 May 2026, and a business marking up its own reviews gets no stars; treat llms.txt and WebMCP as optional experiments.
5. Measure from launch with free tools (Search Console Generative AI report, Bing Webmaster AI Performance, Clarity Citations, GA4 AI Assistant channel, CDN bot logs, a fixed monthly prompt set) and expect AI referrals to be a small share of visits, while Ahrefs' two studies find the top result's click-through about 35% and then about 58% lower when an AI Overview shows (April 2025 and February 2026).

## How to read this page

- `Grounded 2026-10-23:` means I opened the page, or saw the tool output, on 23 October 2026, and the fact is on it. `Grounded 2026-10-24:` means the same for 24 October 2026, when a second pass re-opened the key sources and corrected or added lines. The bracket at the end is the source's own date, or "no date shown".
- `(secondary)` means a trade or vendor report of a study. I did not open the original.
- `page not opened` means the fact rests on the text a search result showed, not on the page itself.
- `UNVERIFIED` means I searched and could not confirm it. `Model knowledge, unverified` means it is my memory only.
- Tools: WebSearch and WebFetch only. WebFetch returns a small-model summary of each page, so quotes come from those summaries and are not byte-for-byte copies. The Exa tool returned HTTP 401 (invalid API key) and was not used. No Firecrawl, DataForSEO, Apify or other paid connector was used. No money was spent.
- WebSearch skews to US results. Australian evidence is thin and is flagged where it is.
- Status: research draft, not reviewed by a second agent. The second pass on 2026-10-24 re-opened the sources behind the main figures; lines it could not confirm were cut or relabelled UNVERIFIED. Dates are YYYY-MM-DD.
- Existing wiki pages checked in section 6: [[aeo-course-ahrefs-2026-08-03-ingest]], [[local-seo-microsites-cunningham-2026-08-03-ingest]], [[local-seo-one-person-claude-nico-2026-08-03-ingest]], [[local-seo-rank-fast-ulku-2026-08-03-ingest]], [[seo-worth-it-patel-2026-08-03-ingest]], [[seo-google-june-spam-2026-06]], [[seo-linkable-assets]], [[claude-seo-audit-critique-seojesus-2026-07-01]]. All eight exist in the vault.

## 1. What ranks and gets cited now

### 1.1 Short answer

Every engine still starts from a page it can crawl, index and quote. Google now says AEO and GEO are part of SEO. The old rule "rank in the top 10 and you get cited" has weakened: Ahrefs found about 38% of AI Overview citations came from a top-10 page in March 2026, against about 76% in July 2025 (the two studies measure differently). Citations come from a wider set of pages found through query fan-out, so topic coverage and third-party mentions matter more than one page's rank. AI answers cut clicks. Secondary reports say a cited link earns more clicks than an uncited one, but I could not open the original study (section 1.9).

### 1.2 Google: AI Overviews and AI Mode

- Grounded 2026-10-23: Google says SEO still applies to generative AI features; they use grounding and query fan-out built on core ranking and quality systems; Google treats AEO and GEO as part of SEO and tells publishers to weigh third-party AEO/GEO advice against its own guidance — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Grounded 2026-10-23: To be eligible, a page must be indexed and eligible to show in Search with a snippet, and the site must be included in Search generative AI features in Search Console (the default is included) — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Grounded 2026-10-23: "There are no additional requirements to appear in AI Overviews or AI Mode, nor other special optimizations necessary"; "You don't need to create new machine readable files, AI text files, or markup"; AI Overviews are "only shown when our systems determine that it is additive to classic Search" — https://developers.google.com/search/docs/appearance/ai-features (updated 2025-12-10)
- Grounded 2026-10-23: Google asks for a unique first-hand point of view and "non-commodity" content, and says content variations made to game AI responses breach the scaled content abuse policy — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Grounded 2026-10-23: At I/O, Google made Gemini 3.5 Flash the default model in AI Mode globally, launched an "intelligent search box", let people ask follow-ups from an AI Overview into AI Mode, and said AI Mode passed one billion monthly users — https://blog.google/products-and-platforms/products/search/search-io-2026/ (2026-05-19)
- Grounded 2026-10-24: (secondary) Search Engine Roundtable's monthly recap of 1 Sep 2026 (not a Google document) carries the headline "Google AI Overviews Pushing Searchers Into AI Mode, Drops Show More Button", but its body says Google started to push AI Mode into AI Overviews, so the direction is unclear from this source; the body also says AI Mode is partially powered by Gemini 3.7 Flash — https://seroundtable.com/sept-2026-google-webmaster-report-41979.html (2026-09-01)
- Grounded 2026-10-23: Ahrefs' March 2026 update (863K keywords, 4M AI Overview URLs): 37.9% of citations came from the top 10, 31.2% from positions 11-100, 31.0% from beyond 100; the blue-links-only view was 37.1%, 26.2%, 36.7%. Ahrefs says improved parsing means more citations are now visible, and suggests Gemini 3 and a greater reliance on query fan-out SERPs as possible causes of the drop (not confirmed), so I treat the two datasets as not like for like — https://ahrefs.com/blog/ai-overview-citations-top-10/ (2026-03-02)
- Grounded 2026-10-23: Ahrefs' July 2025 study: 76.10% of cited pages ranked top 10, 9.50% ranked 11-100, 14.40% did not rank in the top 100 (1.9M citations from 1M AI Overviews, top three citations each) — https://ahrefs.com/blog/search-rankings-ai-citations (2025-07-21)
- Grounded 2026-10-23: Ahrefs says YouTube is the most cited domain in AI Overviews; YouTube URLs were 18.2% of cited pages that ranked outside the top 100, which is 5.6% of all AI Overview URLs — https://ahrefs.com/blog/ai-overview-citations-top-10/ (2026-03-02)
- Grounded 2026-10-23: AI Overview and AI Mode traffic is counted inside the "Web" search type in Search Console; GA4 counts clicks from them as Organic Search, not as AI Assistant — https://developers.google.com/search/docs/appearance/ai-features (updated 2025-12-10) and https://support.google.com/analytics/answer/9756891 (no date shown)
- Counter-evidence: Ahrefs' own caveat (improved parsing; the cause is a possibility, not confirmed) means "76% to 38%" may overstate the real shift. Google has not confirmed any fan-out change. UNVERIFIED: AI Overview prevalence for Australian queries (the vendor figures I saw were US or undated).

### 1.3 Bing and Copilot

- Grounded 2026-10-23: Microsoft says AI Performance in Bing Webmaster Tools covers Microsoft Copilot, AI-generated summaries in Bing and select partner integrations, and that its citation counts show how often pages are cited, not their importance, ranking or placement in an answer — https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview (2026-02-10)
- Grounded 2026-10-23: Microsoft's own content tips: deepen coverage on topics already cited; use clear headings, tables and FAQ sections; back claims with examples, data and cited sources; update regularly; keep text, images and video consistent about the same entities; use IndexNow — https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview (2026-02-10)
- Grounded 2026-10-24: (secondary) Search Engine Journal's breakdown says Microsoft's "From Discovery to Influence" guide defines AEO as Answer/Agentic Engine Optimization and GEO as making content trusted and recommended; it recommends modular blocks (FAQs, specs, key features, comparisons) and structured data for products, offers, reviews, lists, FAQs and brand entities, and warns that exaggerated or misleading claims can reduce trust and limit visibility. It does not mention local businesses — https://www.searchenginejournal.com/a-breakdown-of-microsofts-guide-to-aeo-geo/565651/ (2026-01-22)
- Grounded 2026-10-23: (secondary, one site) Search Influence saw 19,717 Copilot citations on 86 pages between 12 Nov 2025 and 10 Feb 2026; one page took 69% and the top four pages took 90%; daily citations fell about 97% from early December to February. Citations are concentrated and volatile — https://www.searchinfluence.com/blog/bing-ai-performance-report-copilot-citations/ (2026-02-12)

### 1.4 ChatGPT search

- Grounded 2026-10-23: OpenAI says OAI-SearchBot surfaces sites in ChatGPT search; a site that opts out will not appear in ChatGPT search answers, though it may still show as a navigational link; allowing OAI-SearchBot does not require allowing GPTBot; changes take about 24 hours — https://developers.openai.com/api/docs/bots (no date shown)
- Grounded 2026-10-23: BrightLocal's study of 800 local searches in ChatGPT (data November 2024, 20 US cities): sources were 58% business websites, 27% business mentions, 15% directories; Yelp, Facebook and Google Maps did not appear as directory sources; Wikipedia was 39% of mention sources. This is old and US-only — https://www.brightlocal.com/research/uncovering-chatgpt-search-sources/ (2024-12-12)
- UNVERIFIED: that ChatGPT search draws on Bing in October 2026. OpenAI's bot page does not say so, and I found no other primary source.
- UNVERIFIED: ChatGPT search changes since August 2026. OpenAI's release-notes page returned HTTP 403. One blog (Android Headlines, 2026-10-07) reports GPT-6 rolling out in ChatGPT from 7-8 October and says OpenAI claims 44% faster live web search answers for GPT-6 Instant; I did not check this against OpenAI — https://www.androidheadlines.com/2026/10/openai-bringing-gpt-6-ai-models-chatgpt-everyone.html

### 1.5 Perplexity

- Grounded 2026-10-23: PerplexityBot is "designed to surface and link websites in search results" and is not used to train foundation models; Perplexity-User handles user-requested fetches and "generally ignores robots.txt"; both publish IP ranges — https://docs.perplexity.ai/guides/bots (no date shown)
- UNVERIFIED: Reddit's share of Perplexity citations. Evertune says roughly 1 in 5 (its own platform data, 2026); 5W Research says 46.7% of Perplexity's top-10 source share (report dated 2026-05-23, no study named); Everything-PR's figure of about 40% is a multi-engine aggregate, not a Perplexity number — https://www.evertune.ai/resources/ai-search-statistics-for-generative-engine-optimization , https://www.5wpr.com/research/state-of-ai-citations-2026/ , https://everything-pr.com/ai-platform-citation-source-index-2026/

### 1.6 Gemini

- Grounded 2026-10-23: Google-Extended is a robots.txt token that controls whether crawled content may train future Gemini models and be used for grounding in Gemini Apps and Vertex AI; Google says it "does not impact a site's inclusion in Google Search" and is not a ranking signal — https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers (updated 2026-10-15)
- Grounded 2026-10-24: Google's AI features page mentions Google-Extended once, as the way to limit AI training and grounding in some of Google's other systems, and says that because AI is built into Search, robots.txt rules for Googlebot are the site owner's control over crawling for Search — https://developers.google.com/search/docs/appearance/ai-features (updated 2025-12-10)
- Inference: no page I read says in one sentence that Google-Extended has no effect on AI Overviews or AI Mode. The two statements above (Googlebot rules are the control; Google-Extended covers other systems) imply it, so I treat Google-Extended as a training and grounding choice, not an AI Overviews switch.
- UNVERIFIED: how the Gemini app picks sources. I found no study. AI Mode runs on Gemini 3.5 Flash (I/O) and partly Gemini 3.7 Flash (September report), and uses Google's index.

### 1.7 Claude

- Grounded 2026-10-23: Anthropic lists three bots: ClaudeBot (training), Claude-User (fetches pages when a user asks; blocking "may reduce visibility in user-directed web search") and Claude-SearchBot (improves search quality; blocking may reduce visibility and accuracy in search results); all honour robots.txt; Crawl-delay is supported — https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler (2026-04-07)
- Grounded 2026-10-24: (secondary, vendor) Complete SEO's own test: for 1,481 matched queries, 87.8% of the URLs Claude retrieved also appeared in Brave's top 10 for the same query, against 45.6% for a Google control. Brave is inferred from a subprocessor list rather than confirmed by Anthropic, and the author sells AI visibility services — https://completeseo.com/claude-web-search-runs-on-brave/ (2026-09-01)
- UNVERIFIED: second-hand reports credit Profound with finding that 79.2% of Claude's cited URLs fell within Brave's top 10 (an earlier test reportedly gave 86.7% on a very small sample). I could not find Profound's original, nor any source for the claim that Claude searched the web on only 36.6% of tested prompts.
- UNVERIFIED: that Anthropic uses Brave. Anthropic's page does not say so; Complete SEO infers it from a subprocessor list. Treat "optimise for Brave" as a hypothesis.

### 1.8 Overlap between engines, and mentions

- Grounded 2026-10-23: (secondary, vendor) Something Inc's April-June 2026 study of 4,100 B2B queries found a source cited by ChatGPT was also named by Perplexity only 44% of the time — https://somethinginc.com/blog/2026-ai-citation-study/ (2026)
- Grounded 2026-10-23: Whitespark's 2026 local report (47 experts, 187 factors) puts these first for AI visibility: presence on expert-curated "best of" lists, a dedicated page for each service, prominence on key industry domains, quality of unstructured citations (news, blogs, government, associations), and authority of third-party review sites. Its author writes "mentions (citations) are the new link". This is an expert opinion survey, not causal proof — https://whitespark.ca/local-search-ranking-factors/ (2025-11-06)
- Grounded 2026-10-23: Google says seeking inauthentic "mentions" across the web "isn't as helpful as it might seem" — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)

### 1.9 Clicks and traffic

- Grounded 2026-10-24: Ahrefs' original study (300,000 keywords, half with an AI Overview; Search Console average desktop click-through; March 2024 against March 2025) found the top-ranking page's click-through 34.5% lower when an AI Overview shows — https://ahrefs.com/blog/ai-overviews-reduce-clicks/ (2025-04-17)
- Grounded 2026-10-24: (secondary) Ahrefs' update (same method; December 2023 against December 2025) puts the figure at about 58% lower for the top result. Per search-result text it is a correlation across keyword samples, not a controlled test — https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ (2026-02-04; page not opened)
- UNVERIFIED: Seer Interactive's 2026 click-through update. Secondary blogs report click-through on AI Overview queries recovering from 1.3% (December 2025) to 2.4% (early 2026) and cited brands earning clearly more clicks than uncited ones, with the size of the gap varying from about 35% to about 120% by source. I could not open Seer's original, and Search Engine Land's write-up (https://searchengineland.com/google-ai-overviews-ctr-recovery-study-475566) returned HTTP 403.
- UNVERIFIED: a randomised experiment posted to SSRN in April 2026 (Agarwal and Sen) is reported to show a large fall in organic clicks and a rise in zero-click searches when an AI Overview appears. I did not capture the URL or open the paper, so I give no figures.
- Grounded 2026-10-23: Ahrefs' own site, 16 Jun 2025: AI search was 0.5% of visitors in the last 30 days (0.3% year to date) but 12.1% of sign-ups, a 23x conversion advantage. This is one site, one product, one year old — https://ahrefs.com/blog/ai-search-traffic-conversions-ahrefs/ (2025-06-16; search-result text, page not opened)
- Grounded 2026-10-24: (secondary) Conductor's benchmark (more than 13,000 domains and 3.3 billion sessions; traffic averages use US data from May to September 2025; released November 2025) puts AI referrals at 1.08% of all website traffic, with ChatGPT supplying 87.4% of them — https://www.businesswire.com/news/home/20251113364791/en/Conductor-Unveils-2026-AEO-GEO-Benchmarks-Report-How-AI-Shapes-Brand-Visibility-in-a-Zero-Click-World (2025-11-13; search-result text, page not opened)
- UNVERIFIED: other vendors' claims about AI-referral conversion multiples (for example Seer's ChatGPT conversion rate and Adobe's retail comparison) and about the share of AI visits that arrive with no referrer. I could not trace them to a source I opened.
- Takeaway: in the two sources I could confirm, AI referrals are a small share of visits (0.5% of Ahrefs' own visitors in June 2025; 1.08% in Conductor's benchmark). Conversion multiples are site-specific: Ahrefs' 23x is one site, and I could not confirm other vendors' figures. Referrers are often stripped, so AI visits may be under-counted (secondary, section 5). Do not promise a client a multiple.

### 1.10 What changed since August 2026

| Date | Change | Evidence |
|---|---|---|
| 2026-08-07 | Ask Maps (Gemini inside Google Maps) begins rolling out in Australia, in English | Google Australia blog (primary): https://blog.google/intl/en-au/products/explore-get-answers/ask-maps-australia/ |
| August (recap 1 Sep) | AI Overviews and AI Mode merge further (the recap's headline and body disagree on direction); "Show more" button dropped (headline only); AI Mode partly on Gemini 3.7 Flash | Search Engine Roundtable recap (secondary): https://seroundtable.com/sept-2026-google-webmaster-report-41979.html |
| 2026-08-18 to 08-21 | August 2026 spam update | Search Engine Roundtable recap (secondary): https://seroundtable.com/sept-2026-google-webmaster-report-41979.html |
| 2026-08-28 | Site reputation policy: Google stops enforcing its manual actions for EEA searchers (reported effective 30 Aug; a later update says in effect as of 8 Sep); outside the EEA the policy and its manual actions still apply, which includes Australia | Google changelog (primary): https://developers.google.com/search/updates ; Google blog post, body not read: https://developers.google.com/search/blog/2026/08/update-site-reputation-policy ; detail from Search Engine Roundtable (secondary): https://seroundtable.com/google-site-reputation-policy-eea-41968.html |
| 2026-08-31 | Search Console Generative AI report and Search generative AI control available to all sites worldwide | Google help pages (primary): https://support.google.com/webmasters/answer/16984139 and https://support.google.com/webmasters/answer/16908024 |
| 2026-09-08, 09-18 | New Google page on regional Search differences; aggregator and supplier units now support local business queries | Google changelog (primary): https://developers.google.com/search/updates |
| 2026-09-24 | Search Console adds a Multimodal search type under Web (Lens, Circle to Search, image uploads, Chrome's Search this image) beside text-based; no query data; these searches were not in the Web counts before; rolling out globally | Search Engine Roundtable (secondary): https://www.seroundtable.com/google-search-console-multimodal-search-type-filter-42156.html |
| 2026-09-24 to 10-08 | September 2026 spam update, up to two weeks, global; Google named no policy; recovery "can take many months" | Search Engine Roundtable (secondary): https://seroundtable.com/google-september-2026-spam-update-done-42235.html |
| 2026-09-24 | VideoObject docs add a creator property | Google changelog (primary): https://developers.google.com/search/updates |
| 2026-10-01 | Google updates its "Using generative AI content" page with information from the Search Quality Raters guidelines | Google changelog (primary): https://developers.google.com/search/updates ; page: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content |
| 2026-10-04 | Lily Ray essay: self-ranked "best of" pages are cited but the brand is left out 83% of the time (June: 69%); she expects a larger ranking update; Google has named none | PPC Land 5 Oct (secondary): https://ppc.land/google-ai-overviews-cut-self-ranking-listicle-citations-38-lily-ray-finds/ |
| 2026-10-07 | Chrome updates its WebMCP page; still an origin trial | Chrome doc (primary): https://developer.chrome.com/docs/ai/webmcp |
| 2026-10-15 | Google's common-crawlers page shows this last-updated date (Google-Extended wording); I found no changelog entry for it in the part of the changelog I read | Google doc (primary): https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers |
| 2026-10-21 | "Control what you share with Google Search" now lists the Search generative AI control | Google doc (primary): https://developers.google.com/search/docs/crawling-indexing/control-what-you-share |
| reported 2026-10-07/08 | GPT-6 rolling out in ChatGPT | UNVERIFIED (one blog): https://www.androidheadlines.com/2026/10/openai-bringing-gpt-6-ai-models-chatgpt-everyone.html |

- Grounded 2026-10-23: The latest core update finished 2 June 2026 (May 2026 core update, 21 May to 2 June); the March 2026 core update ran 27 March to 8 April — https://www.seroundtable.com/google-may-2026-core-update-done-41435.html (2026-06-02)
- Grounded 2026-10-24: 2026 spam updates: 24-25 March, reported by Search Engine Journal and Search Engine Land (search-result text, pages not opened) — https://www.searchenginejournal.com/google-begins-rolling-out-march-2026-spam-update/570428 and https://searchengineland.com/google-march-2026-spam-update-done-rolling-out-472455 (2026-03); 18-21 August, from Search Engine Roundtable's 1 Sep recap — https://seroundtable.com/sept-2026-google-webmaster-report-41979.html (2026-09-01); 24 September to 8 October, global, no policy named, recovery "can take many months" — https://seroundtable.com/google-september-2026-spam-update-done-42235.html (2026-10-08)
- The June 2026 spam update (24-26 June) appears only in the vault's tier-3 note [[seo-google-june-spam-2026-06]]; I did not check it against a primary source.
- I found no report of a core update in August to October 2026. Scope: one WebSearch query plus the Search Engine Roundtable pages above, not an exhaustive sweep.

## 2. Technical signals that matter today

### 2.1 Core Web Vitals

- Grounded 2026-10-23: The set is LCP, INP and CLS. "Good" is LCP within 2.5 seconds, INP of 200 milliseconds or less, CLS of 0.1 or less, measured at the 75th percentile of page loads across mobile and desktop. INP replaced FID in 2024 — https://web.dev/articles/vitals (page last updated 2024-10-31)
- Grounded 2026-10-23: Google's Search Central documentation change list for 1 Aug to 23 Oct 2026 shows no Core Web Vitals entry (I read the first 100,000 of about 180,000 characters of that page) — https://developers.google.com/search/updates (read 2026-10-23)
- Grounded 2026-10-23: Google's AI guide asks for good page experience: displays well on all devices, low latency, main content clearly separated — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- UNVERIFIED: secondary posts mention talk of a 150 ms INP threshold and a refined CLS calculation in 2026. I found no primary source. Treat 2.5 s, 200 ms and 0.1 as current.
- Counter-evidence: secondary posts call Core Web Vitals a tiebreaker. Google's own docs I read do not rank its weight.

### 2.2 Schema.org and JSON-LD

- Grounded 2026-10-23: Google's structured data gallery lists Organization, Local business, Profile page, Article, Speakable, Q&A, Discussion forum, Product, Review snippet, Video, Image metadata, Event, Breadcrumb, Job posting, Recipe, Software app, Course list and Dataset among others. It does not mention FAQ, HowTo or Sitelinks searchbox — https://developers.google.com/search/docs/appearance/structured-data/search-gallery (updated 2026-10-16)
- Grounded 2026-10-23: FAQ rich results stopped appearing in Google Search from 7 May 2026 — https://developers.google.com/search/docs/appearance/structured-data/faqpage (entries dated 2026-05-08 and 2026-06-15)
- Grounded 2026-10-24: (secondary) Search Atlas reports that Search Console's FAQ reporting and Rich Results Test support go in June 2026 and Search Console API support ends in August, and says keeping existing FAQ markup is safe; it does not say whether other engines use the markup — https://searchatlas.com/news/faq-rich-results-are-dead-google-wants-control-of-the-answer-layer/ (2026-05-13)
- Grounded 2026-10-24: (secondary) Search Engine Journal's summary of Microsoft's guide still lists FAQs among the structured data Microsoft recommends (section 1.3). Inference: FAQ markup is retired as a Google rich result, not necessarily as a signal for other engines — https://www.searchenginejournal.com/a-breakdown-of-microsofts-guide-to-aeo-geo/565651/ (2026-01-22)
- Grounded 2026-10-23: If the business controls the reviews about itself, pages using LocalBusiness or any Organization type "are ineligible for star review feature" — https://developers.google.com/search/docs/appearance/structured-data/review-snippet (updated 2026-09-08)
- Grounded 2026-10-23: "Structured data isn't required for generative AI search", and there is no special schema.org markup for it; keep using it for rich-result eligibility — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Grounded 2026-10-24: (secondary) Ahrefs' controlled test, as reported by Search Engine Journal: 1,885 pages that added JSON-LD, each matched with three control pages from other domains with similar citation levels that never added JSON-LD, measured 30 days before and after. Against the controls, citations moved -4.6% in AI Overviews (which Ahrefs calls a small but statistically notable decline), +2.4% in AI Mode and +2.2% in ChatGPT (both too small to tell from random variation). Ahrefs ran four tests in all and none showed a clear positive or negative effect — https://www.searchenginejournal.com/schema-markup-didnt-move-ai-citations-in-ahrefs-test/574568/ (2026-05-11; Ahrefs' own post not opened)
- Grounded 2026-10-24: (secondary) Ahrefs' caveats, as reported: every test page already had 100+ AI Overview citations, so the result applies to pages already visible to AI; both groups were already declining in AI Overviews, so the dip could be a small negative effect or coincidence (Ahrefs draws no conclusion); test pages often changed other things at the same time; all schema types were pooled; 30 days may miss slower effects. In a wider analysis of 6 million URLs, pages cited by AI were about three times more likely to carry JSON-LD, which Ahrefs reads as a sign of overall site quality, not an effect of schema — https://www.searchenginejournal.com/schema-markup-didnt-move-ai-citations-in-ahrefs-test/574568/ (2026-05-11)
- Grounded 2026-10-24: (secondary) The same article cites a searchVIU experiment in which five AI systems ignored JSON-LD, Microdata and RDFa when fetching pages in real time and read only the visible HTML; the author notes this does not prove schema plays no role in training, indexing or retrieval — https://www.searchenginejournal.com/schema-markup-didnt-move-ai-citations-in-ahrefs-test/574568/ (2026-05-11)
- Grounded 2026-10-24: (secondary) Search Engine Roundtable's report of the same test says 1,885 pages added JSON-LD between August 2025 and March 2026 and were matched against 4,000 control pages, which does not agree with three controls per page (about 5,655 in all), and says the AI Mode and ChatGPT differences could easily be random noise. I did not open Ahrefs' post, so the control count is unresolved — https://www.seroundtable.com/study-schema-citations-study-41311.html (2026-05-13)
- Counter-evidence (secondary, as listed by Analyzify, a roundup page; most study dates are not stated and I did not open the originals): AirOps with Kevin Indig found a 38.5% ChatGPT citation rate for pages with JSON-LD against 32.0% without; Digital Applied found schema-marked pages cited 2.3 times more often in AI Overviews; UC Berkeley's GEO-16 reported a 39% citation lift for structured data; OtterlyAI (April 2026) reported a sitewide schema rollout lifting Google AI Overview citations by about 1,500% while citations fell on ChatGPT, Gemini and Copilot and did not change on Perplexity. Inference (my reading, not checked against the originals): these may reflect correlation or single-site designs, whereas Ahrefs used matched controls — https://analyzify.com/hub/schema-markup-ai-citations-research (2026, roundup)
- Grounded 2026-10-23: schema.org lists HomeAndConstructionBusiness under LocalBusiness; priceRange sits on LocalBusiness, areaServed on Organization, openingHoursSpecification and geo on Place, telephone on Place and Organization, sameAs on Thing — https://schema.org/LocalBusiness (V30.1, 2026-09-16)
- Model knowledge, unverified: Plumber, Electrician and similar trade types sit beneath HomeAndConstructionBusiness. The fetch did not list them.
- Inference for the build: use Organization (with sameAs), WebSite, Article with a Person author, BreadcrumbList, VideoObject, and a LocalBusiness subtype for client sites. Keep every marked-up fact visible on the page.

### 2.3 Open Graph

- Grounded 2026-10-23: The Open Graph protocol requires og:title, og:type, og:image and og:url; og:description, og:site_name, og:locale and og:image:alt are optional — https://ogp.me/ (no date shown)
- Grounded 2026-10-23: Google lists a `GoogleMessages` fetcher that "generates link previews for URLs shared in chat messages" — https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers (updated 2026-08-19)
- UNVERIFIED: that any search or answer engine uses Open Graph for ranking or citation. I found no source. Its job is link previews in chat and social. Inference: set the four required tags plus description, site_name, locale (en_AU) and image alt on every page.
- Model knowledge, unverified: a 1200 by 630 pixel image is the common preview size.

### 2.4 llms.txt

- Grounded 2026-10-24: Google says you do not need new machine-readable files, AI text files, markup or Markdown to appear in Google Search, "as Google Search itself doesn't use them"; creating llms.txt files for other services is fine but "will neither harm nor help" visibility or rankings in Google Search — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Grounded 2026-10-23: (secondary) Ahrefs server-log data from 137,000 domains found 97% of llms.txt files received zero requests in May 2026; AI retrieval bots made up 1.1% of requests to those files; the top requesters were SEO audit tools. Originality.ai counts llms.txt files rising from 4,088 (June 2025) to 36,120 (May 2026) — https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/ (2026-07-02)
- Grounded 2026-10-23: Chrome's agent-ready toolkit post does not mention llms.txt; some secondary posts claim Lighthouse audits llms.txt, but the primary post is silent — https://developer.chrome.com/blog/agent-ready-toolkit (2026-06-22)
- Verdict: folklore for search and citation. Cost is near zero, so it is harmless, but it must not be a release gate or a claimed ranking factor.

### 2.5 IndexNow

- Grounded 2026-10-23: Microsoft recommends IndexNow so participating engines learn when content is added, updated or removed — https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview (2026-02-10)
- Grounded 2026-10-23: (secondary) Google has still not adopted IndexNow in 2026; Bing, Yandex, Naver, Seznam and Yep take part; I found no 2026 announcement from Google or Microsoft — https://www.huntbee.com/resources/docs/seo-xml-sitemap-generator-pro/what-is-indexnow-a-complete-guide/ (2026, vendor)
- Use: ping on publish and on material edits. It helps Bing and Copilot freshness only. Google needs sitemaps and normal crawling.

### 2.6 Search Console and Bing Webmaster changes, February to July 2026

| Date | Tool | Change |
|---|---|---|
| 2026-02-10 | Bing Webmaster Tools | AI Performance report enters public preview |
| 2026-05-13 | Microsoft Clarity | Citations reaches general availability |
| 2026-06-02 to 06-03 | Search Console | Search generative AI control and Generative AI performance report announced, first for a UK subset |
| 2026-06-16 | Bing Webmaster Tools | Intents, Topics, Citation Share and Compare added (preview, global) |
| 2026-07-07 to 07-29 | Search Console | Platform properties (Instagram, TikTok, X, YouTube): reported 7 Jul, global 29 Jul |

- Grounded 2026-10-23: Bing's definitions: Intents sorts grounding queries into categories (Informational, Commercial, Navigational, Learn and Solve, Research, Creation, Local); Citation Share is your citations as a percentage of all citations shown for the same grounding query; Microsoft calls it observational, not a ranking — https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare (2026-06-16)
- Grounded 2026-10-23: Google titled a June 2026 Search Central post "Introducing Search Generative AI performance reports in Search Console"; the help page says the report shows impressions only and rolled out to all websites worldwide as of 31 Aug 2026 — https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports (2026-06, post body not readable by my fetch) and https://support.google.com/webmasters/answer/16984139 (as of 2026-08-31)
- Grounded 2026-10-24: (secondary) Platform properties let you track Instagram, TikTok, X and YouTube posts in Search Console. The article does not say whether connecting an account affects rankings, and gives 29 July 2026 as the date for all users — https://seroundtable.com/google-search-console-social-content-performance-41636.html (2026-07-07)

### 2.7 AI crawlers and robots directives

| Bot (owner) | What it does | Does robots.txt control it? |
|---|---|---|
| Googlebot (Google) | Crawls for Search, including AI Overviews and AI Mode | Yes, plus nosnippet, data-nosnippet, max-snippet, noindex |
| Google-Extended (Google) | Token, not a crawler: Gemini training and grounding in Gemini Apps and Vertex AI | Yes; does not affect Search |
| Google-Agent (Google) | Agents on Google infrastructure browse and act when a user asks | Generally ignores robots.txt; IP list published |
| OAI-SearchBot (OpenAI) | Surfaces sites in ChatGPT search | Yes; allow it to appear |
| GPTBot (OpenAI) | Collects content that may train models | Yes |
| ChatGPT-User (OpenAI) | Visits pages when a user asks | "robots.txt rules may not apply" |
| Claude-SearchBot (Anthropic) | Improves search result quality | Yes |
| Claude-User (Anthropic) | Fetches pages when a user asks | Yes, per Anthropic |
| ClaudeBot (Anthropic) | Training collection | Yes |
| PerplexityBot (Perplexity) | Indexes for Perplexity search; not training | Yes |
| Perplexity-User (Perplexity) | Fetches when a user asks | Generally ignores robots.txt |
| Bingbot (Microsoft) | Crawls for the Bing index that Copilot draws on | Yes (model knowledge, unverified) |

- Grounded 2026-10-23: Google's user-triggered fetchers, including Google-Agent (agents hosted on Google infrastructure that browse and act when a user asks), "generally ignore robots.txt rules" because a user requested the fetch; Google publishes their IP ranges and is experimenting with Web Bot Auth — https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers (updated 2026-08-19)
- The other rows rest on the Grounded lines in sections 1.4 (OpenAI), 1.5 (Perplexity), 1.6 (Google-Extended) and 1.7 (Anthropic). Bingbot's robots.txt behaviour is model knowledge, unverified, as its row says.
- Grounded 2026-10-23: Google's AI features page says "robots.txt directives for Googlebot is the control" for crawling, and points to nosnippet, data-nosnippet, max-snippet and noindex to limit what Search shows — https://developers.google.com/search/docs/appearance/ai-features (updated 2025-12-10)
- Inference for policy: allow every search and user-triggered bot above on the marketing site; training bots are a business decision. robots.txt is a request, not enforcement. Cloudflare's Content Signals (a robots.txt preference line for search, AI input and AI training) is the same kind of request; the product and its September 2025 launch are model knowledge, unverified.

### 2.8 Controls for AI features in Google

- Grounded 2026-10-23: Search Console, Settings, "Search generative AI": include (default) or exclude. Exclusion removes traffic and impressions from AI Overviews, AI Mode and generative AI features in Discover; it "isn't used as a ranking or inclusion signal affecting other parts of Search"; changes take a few days; child properties can inherit the parent setting. The page does not mention the Gemini app — https://support.google.com/webmasters/answer/16908024 (as of 2026-08-31)
- Grounded 2026-10-24: (secondary) 9to5Google reports Google announced the control on 2 Jun 2026, rolling out first to a subset of UK website owners, and that it does not cover the Gemini app — https://9to5google.com/2026/06/02/google-ai-mode-overviews-opt-out/ (2026-06-02)
- Grounded 2026-10-24: (secondary) Coverage dated 3 Jun 2026 reports that the UK CMA imposed a conduct requirement on Google to give publishers an opt-out from AI features in Search, including AI Overviews — https://www.advanced-television.com/2026/06/03/cma-imposes-google-publisher-ai-opt-out/ (2026-06-03; headline and search-result text, page not opened)
- Implication: the landing page and client sites must stay on "include". Add a check that the property setting has not been changed.

### 2.9 The agentic web, WebMCP and Lighthouse

- Grounded 2026-10-23: Chrome calls WebMCP "a proposed web standard" in origin trial from Chrome 149, with Imperative and Declarative APIs; "Clients and browsers must visit a site directly to know if it has callable tools". The page says nothing about search or ranking — https://developer.chrome.com/docs/ai/webmcp (published 2026-05-18, updated 2026-10-07)
- Grounded 2026-10-23: (secondary) The Blink intent approved the experiment for Chrome 149 to 156; secondary guides disagree on whether the API is navigator.modelContext or document.modelContext; one commentary says no mainstream agent consumes WebMCP yet — https://groups.google.com/a/chromium.org/g/blink-dev/c/gmYffo5WOE8/m/OJxuQRP3AAAJ (2026)
- Grounded 2026-10-23: Lighthouse's Agentic Browsing category (from Chrome 150) checks a subset of accessibility, layout stability (CLS) and WebMCP integration; it is "informational and unbenchmarked" with pass or fail and warnings, not a score. Chrome adds: "When agents are just searching for websites, the principles for Search Engine Optimization (SEO) still apply" — https://developer.chrome.com/blog/agent-ready-toolkit (2026-06-22)
- Grounded 2026-10-23: Google says browser agents may read screenshots, the DOM and the accessibility tree, and points to web.dev agent-friendly practices and the Universal Commerce Protocol — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Grounded 2026-10-23: At I/O Google said Search will offer agentic booking for more local services with links to finish booking with the provider (all US users "this summer"), and can call businesses on a user's behalf in select categories such as home repair — https://blog.google/products-and-platforms/products/search/search-io-2026/ (2026-05-19)
- UNVERIFIED: whether agentic booking or business calling is live in Australia. Google's Australian Ask Maps post does not mention it.
- Verdict: agent readiness today means labelled controls, valid forms, stable layout and a working accessibility tree, plus an answered phone and a bookable calendar. WebMCP is an experiment with no search role.

### 2.10 Hosting and CDN traps

- Grounded 2026-10-23: Vercel's "AI Bots Managed Ruleset" and "Bot Protection Managed Ruleset" are available on all plans and are inactive by default; setting AI Bots to Deny "blocks all traffic identified as coming from AI bots" — https://vercel.com/docs/vercel-firewall/vercel-waf/managed-rulesets (updated 2026-09-10)
- Grounded 2026-10-23: Cloudflare's AI Crawl Control is "available on all plans" and lets you allow or block crawlers one by one. The page does not say what new zones do by default — https://developers.cloudflare.com/ai-crawl-control/ (updated 2026-08-14)
- Grounded 2026-10-24: Vercel and MERJ's December 2024 crawl study found that ChatGPT's and Claude's crawlers fetch JavaScript files (11.50% and 23.84% of their requests) but do not execute them, lists the other AI crawlers it measured as not rendering JavaScript either, and found that Gemini and Applebot do render it — https://vercel.com/blog/the-rise-of-the-ai-crawler (2024-12-17)
- UNVERIFIED: whether that still holds in 2026. I saw mixed reports and one claim that OpenAI began rendering JavaScript on 25 September, none from a primary source.
- Google's guide still says to follow JavaScript SEO best practices.
- Inference: keep all content and JSON-LD in the server-rendered HTML. Test robots.txt and the CDN against each bot in the table.

### 2.11 Harness checks that follow from section 2

- Fetch /robots.txt and fail the build if Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, Claude-User or PerplexityBot is disallowed.
- View-source test: the main copy and every JSON-LD block are in the first HTML response.
- Field data at the 75th percentile: LCP 2.5 s or better, INP 200 ms or better, CLS 0.1 or better.
- JSON-LD validates; every marked-up fact is visible; no self-collected AggregateRating added in the hope of stars.
- Canonical, Open Graph (four required tags plus description, site_name, locale, image alt), sitemap, IndexNow ping on publish.
- Forms labelled, layout stable, accessibility tree clean. Report Lighthouse Agentic as information only.
- llms.txt and WebMCP: optional, never a gate.

## 3. Content structures that win AEO

### 3.1 What the engines themselves say

- Grounded 2026-10-24: Google's guide says that for Google Search you can ignore tactics such as chunking content, creating unnecessary AI text files such as llms.txt, or pursuing inauthentic mentions — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Grounded 2026-10-23: The same guide asks for a first-hand perspective and non-commodity content, clear structure (paragraphs, sections, headings), good images and video, and a good page experience; it says there is no ideal page length, that you do not need to write in a specific way for generative AI search, and that you need not chase every long-tail variant — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Grounded 2026-10-23: Microsoft: clear headings, tables and FAQ sections "help surface key information"; support claims with data and cited sources; update regularly; keep entities consistent across text, images and video — https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview (2026-02-10)
- The two official positions overlap on structure for readers and differ on engineering for machines. Google says no extra engineering and to ignore chunking and llms.txt. Microsoft recommends structure (headings, tables, FAQ sections, modular blocks) and I found no mention of special files; neither page I read endorses llms.txt.

### 3.2 What named practitioners say, with dates

- Grounded 2026-10-23: Ahrefs (2 Mar 2026) recommends clustering content around topics rather than single keywords, studying fan-out queries, treating YouTube as part of AI search, and strengthening pages that rank but are not cited — https://ahrefs.com/blog/ai-overview-citations-top-10/ (2026-03-02)
- Grounded 2026-10-23: Whitespark (6 Nov 2025): a dedicated page for each service is the number one local organic factor and number two for local AI visibility; concise, well-structured content also scores — https://whitespark.ca/local-search-ranking-factors/ (2025-11-06)
- Grounded 2026-10-24: (secondary) A Spanish-language report says Danny Sullivan of Google, speaking on Search Off the Record, described GEO and AEO as extensions of traditional SEO and said the core is still understanding how people search and offering useful content; it does not mention chunking, and it gives no episode title or date — https://prensamercosur.org/2025/12/29/google-aclara-el-futuro-del-seo-en-la-era-de-la-inteligencia-artificial/ (2025-12-29)
- UNVERIFIED: Kevin Indig's Search Engine Journal piece "Shorter, Focused Content Wins In ChatGPT" (14 Apr 2026). I saw the title and a one-line blurb only.
- UNVERIFIED and contradicted: the estate skill's figures "55% of citations from the first third of a page", "44% citation lift from FAQ blocks" and "92% of AI Overview citations from the top 10". I could not find the first two anywhere; the third is contradicted by Ahrefs (76% in 2025, about 38% in 2026).

### 3.3 Answer-first blocks and chunking

- Resolution: open each page with the plain answer in the first paragraph, then the detail. This is good for readers, harmless for engines, and consistent with Microsoft's tips. Do not force 50-word answers, fixed token chunks or a template that repeats on every page, because Google says chunking is not required and templated sameness is a scaled-content risk.

### 3.4 Entity pages

- Grounded 2026-10-23: Microsoft asks for consistency across text, images and video about the same entities, products or concepts — https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview (2026-02-10)
- Inference: one clear page per entity that matters (the company, each offer, each service, each service area, each named person), the same name and description everywhere (site, Google Business Profile, LinkedIn, YouTube), linked with sameAs in Organization markup.

### 3.5 FAQ

- FAQ rich results ended on 7 May 2026 (section 2.2). FAQ sections are still on Microsoft's list of structures that help surface information, and Search Engine Journal's summary of Microsoft's guide lists FAQs among the structured data Microsoft recommends (section 1.3, secondary). Use FAQs only for real questions taken from calls, quotes and emails, written as visible text. FAQPage markup is optional; the Ahrefs test (section 2.2) found no citation lift from schema, so treat it as harmless but not a citation lever (inference).

### 3.6 Author and E-E-A-T signals

- Grounded 2026-10-23: Google's "Using generative AI content" page does not mention E-E-A-T. It says rater guidelines "are not a guide to ranking first in Google" and rater ratings "don't directly influence ranking". It asks reviewers to check AI output, including titles, meta descriptions, structured data and alt text, before publishing — https://developers.google.com/search/docs/fundamentals/using-gen-ai-content (updated 2026-10-01)
- UNVERIFIED: Lily Ray (reported by PPC Land, 2026-10-05) says Google added language on 2 October calling fabricated creator profiles deception and a signal of a low-quality page, that the paragraph was new compared with June, and that the idea itself was not new. I could not find this wording on Google's "Using generative AI content" page (updated 2026-10-01), so I do not know which Google page carries it — https://ppc.land/google-ai-overviews-cut-self-ranking-listicle-citations-38-lily-ray-finds/
- Inference: real named authors with verifiable profiles, real photos, real job evidence; never invent staff, testimonials or credentials.

### 3.7 Freshness

- Grounded 2026-10-23: Microsoft says to update content regularly so AI systems reference the current version — https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview (2026-02-10)
- Grounded 2026-10-23: Google says to show a visible date, label it "Published" or "Last updated", keep visible and structured dates matching, and not use future dates — https://developers.google.com/search/docs/appearance/publication-dates (updated 2025-12-10)
- UNVERIFIED: the figures "89.7% of top ChatGPT citations updated in 2025" and "76% within 30 days" in [[aeo-course-ahrefs-2026-08-03-ingest]]. Do not change dates without changing the page.

### 3.8 Citations and mentions

- Google says inauthentic mentions are not as helpful as they might seem (section 1.8). Whitespark's panel says genuine third-party mentions matter most for AI visibility. Ahrefs' correlation of 0.664 between branded web mentions and AI Overview visibility (from the Ahrefs course in the wiki) was not re-checked today. Earn mentions from real work: association listings, local press, supplier and partner pages, real reviews, YouTube.

### 3.9 What to avoid

- Grounded 2026-10-23: Google's spam policies include doorway abuse ("sites or pages are created to rank for specific, similar search queries"), scaled content abuse, the site reputation policy and expired domain abuse; the intro defines spam as techniques that try to manipulate "generative AI responses in Google Search", but no policy is dedicated to it — https://developers.google.com/search/docs/essentials/spam-policies (updated 2026-08-28)
- Grounded 2026-10-23: Google said recovery from the September 2026 update "can take many months" — https://seroundtable.com/google-september-2026-spam-update-done-42235.html (2026-10-08)
- Mixed evidence on self-ranked listicles: Lily Ray measured 100 "best B2B software" queries on AI Overviews and found the brand ranking itself first was left out of the answer 69% of the time in June and 83% in September, with 38% fewer vendor "best of" pages cited since June. Kevin Indig found 62% of vendor-written list pages gained estimated organic traffic since January, and Scrunch found a self-ranking page lifted its author's recommendation rate from about 4% to 7%. One vertical, one surface, not independently audited — https://ppc.land/google-ai-overviews-cut-self-ranking-listicle-citations-38-lily-ray-finds/ (2026-10-05, secondary)
- Verdict: avoid a self-ranked "best X" page that puts us first. Being listed on honest third-party lists is the stronger play.

### 3.10 Harness checks that follow from section 3

- Each page opens with the answer; each page has a named human author or owner with a real profile; each date is genuine.
- One page per service and per service area, each with proof that exists only for that page (job photos, numbers, local rules). No find-and-replace clones.
- FAQs only from real questions. No FAQPage on pages with no FAQ.
- AI-assisted text is fact-checked by a person before it ships (Google's October wording).

## 4. Local SEO for Australian trades and services

### 4.1 What ranks (Whitespark 2026, 47 experts, published 6 Nov 2025)

| Rank | Local pack and maps factor | Local organic factor |
|---|---|---|
| 1 | Primary GBP category | Dedicated page for each service |
| 2 | Proximity of address to the searcher | Geographic keyword relevance of content |
| 3 | Keywords in GBP business title | Quality of inbound links to the domain |
| 4 | Physical address in the city searched | Keywords in GBP landing page title tag |
| 5 | Business open at time of search | Inbound links from industry-relevant domains |
| 6 | High Google rating (4 to 5) | Internal linking across the site |
| 7 | Address shown on GBP (not hidden) | Topical relevance across the site |
| 8 | Additional GBP categories | Keywords in GBP landing page headings |
| 9 | Quantity of Google reviews with text | Website focus on a specific niche |
| 10 | Correct map pin placement | Keywords in anchor text of inbound links |

- Grounded 2026-10-23: The table is the top ten of each Whitespark list. Further down the pack list: review recency (11), a steady flow of reviews rather than bursts (14), HTML NAP matching GBP NAP (15), GBP completeness (16), a dedicated page for each service (24) — https://whitespark.ca/local-search-ranking-factors/ (2025-11-06)
- Counter-evidence to a Whitespark habit: "keywords in GBP business title" ranks third, but Google's guidelines say the name should reflect the business's real-world name and do not allow marketing taglines, store codes, hours, phone numbers or trademark symbols in it — https://support.google.com/business/answer/3038177 (no date shown). Use the real-world name only.
- This is an expert survey of opinion. Reviews are in the pack top ten but not first, which matches [[local-seo-rank-fast-ulku-2026-08-03-ingest]].

### 4.2 Google Business Profile in 2026

- Grounded 2026-10-24: Google's Business Profile guidelines: the name should reflect the business's real-world name; a service-area business should hide its address from customers; use as few categories as possible to describe the core business; provide a website that represents the individual business location; phone numbers or URLs that redirect users to other pages or lines are not allowed — https://support.google.com/business/answer/3038177 (no date shown)
- Grounded 2026-10-23: Google says Business Profiles and Merchant Center can make products and services visible in AI responses — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Grounded 2026-10-23: (secondary) Google retired the Q&A API on 3 Nov 2025; BrightLocal's April 2026 guide says Q&A is discontinued and replaced by Ask Maps — https://www.brightlocal.com/learn/google-business-profile-qa (2026-04)
- Grounded 2026-10-23: (secondary) Google is aware that reviews are missing for reinstated Business Profiles — https://seroundtable.com/sept-2026-google-webmaster-report-41979.html (2026-09-01)
- Service-area businesses lose the "address shown on GBP" advantage (pack factor 7) because Google requires them to hide it. That makes the service page, the area page and reviews carry more weight (inference).

### 4.3 Reviews, and the law

- Grounded 2026-10-23: Google's policy tells businesses not to "discourage or prohibit negative reviews, or selectively solicit positive reviews from customers", and also bars incentivised reviews and fake engagement — https://support.google.com/contributionpolicy/answer/7400114 (no date shown)
- Consequence: the thumbs-up-goes-to-Google, thumbs-down-goes-to-a-private-form flow in [[local-seo-one-person-claude-nico-2026-08-03-ingest]] is review gating and breaches that policy. The page calls it a "policy gray area". It is not.
- Grounded 2026-10-24: (secondary) A law-firm summary says the Federal Court ordered the Electrodry franchisor, A Whistle & Co (1979) Pty Ltd, to pay A$215,000 in penalties (orders dated 18 Dec 2015) for fabricated customer testimonials posted on review sites including Yelp, Google and True Local, in breach of section 29(1)(e) of the Australian Consumer Law, which covers false representations that purport to be testimonials. The page does not say when the reviews were posted; it links to the judgment (the link address suggests [2015] FCA 1447), which I could not open (HTTP 403) — https://pulse.mallesons.com/in-competition/accc-steam-cleans-electrodry/ (orders dated 2015-12-18)
- Grounded 2026-10-24: The Treasury minister's release of 2 Jul 2026 says the Competition and Consumer Amendment (Unfair Trading Practices) Bill 2026 passed Parliament that day, that the new rules commence on 1 Jul 2027, and that subscription traps will be banned — https://ministers.treasury.gov.au/ministers/andrew-leigh-2025/media-releases/unfair-trading-tricks-and-traps-be-banned (2026-07-02)
- Grounded 2026-10-24: (secondary) HWL Ebsworth's summary: a general unfair trading practices prohibition (new s28B of the Australian Consumer Law), drip-pricing rules (s48A) and subscription rules (ss48B to 48H), with penalties up to A$100 million or a turnover-based alternative — https://hwlebsworth.com.au/parliament-passes-unfair-trading-practices-reforms-preparing-for-the-new-regime (2026-07-10)
- Inference: ask every customer the same way, with no incentive and no filtering; reply to every review in plain words. Price displays ("from $X", call-out fees) need a legal check before 1 Jul 2027.

### 4.4 Citations and directories

- Grounded 2026-10-23: Whitespark lists HTML NAP matching GBP NAP at number 15 for the pack, and unstructured citations (news, blogs, government, industry associations) and curated "best of" lists as top AI visibility factors — https://whitespark.ca/local-search-ranking-factors/ (2025-11-06)
- Model knowledge, unverified for 2026: Australian directories and marketplaces worth checking are Yellow Pages, True Local, Hotfrog, Apple Business Connect, Bing Places, Facebook, and the trade marketplaces hipages, Oneflare and ServiceSeeking. No Australian study of which of these AI engines cite was found. BrightLocal's US study named different sites (Three Best Rated, Expertise, Tripadvisor, Thumbtack, Angi, BBB).
- Inference: build a short, accurate NAP set on the few directories that matter in each trade, then put effort into industry-association pages, local press and "best of" inclusion.

### 4.5 AI and local in Australia

- Grounded 2026-10-23: AI Mode began rolling out in Australia, in English, on 8 Oct 2025 — https://blog.google/intl/en-au/products/explore-get-answers/ai-mode-in-australia/ (2025-10-08)
- Grounded 2026-10-23: Ask Maps began rolling out in Australia, in English, on 7 Aug 2026. The post does not say whether it uses business reviews or Business Profile data, and mentions no US-only features — https://blog.google/intl/en-au/products/explore-get-answers/ask-maps-australia/ (2026-08-07)
- Grounded 2026-10-24: (secondary) Ask Maps launched on 12 Mar 2026 in the US and India. Search Engine Journal says its answers draw on reviews and business details (photos are not mentioned); BrightLocal says it draws on the Business Profile, reviews, the website and third-party sources — https://www.searchenginejournal.com/google-maps-launches-ai-conversational-search-with-ask-maps/569585/ (2026-03-12) and https://www.brightlocal.com/learn/google-business-profile-qa (2026-04)
- UNVERIFIED: Local Services Ads categories and availability in Australia. UNVERIFIED: how often AI Overviews appear on Australian local-service queries (the only figure found is Local Falcon's US estimate of about 40% of local queries in April 2025, secondary). UNVERIFIED: the BrightLocal July 2026 survey claim that 45% of US consumers use AI to find local businesses.

### 4.6 Microsites and doorway pages

- Doorway abuse is a named Google spam policy, and Google ran spam updates in August and September 2026 (sections 1.10 and 3.9). The rank-and-rent microsite tactic in [[local-seo-microsites-cunningham-2026-08-03-ingest]] sits squarely in that risk. Exact-match domains do not appear in Whitespark's top 25 local organic factors. Do not use this tactic.

### 4.7 Harness checks that follow from section 4

- GBP: real name, correct primary category, hours, service area or address as appropriate, photos, services; reviews asked of every customer.
- Site: one page per service, one per area, each with proof unique to it; title and H1 pair the service with the place; HTML NAP matches GBP.
- LocalBusiness JSON-LD without self-collected review stars; telephone, areaServed, openingHoursSpecification, sameAs.
- Mentions plan: association listings, local press, "best of" inclusion, YouTube.
- Phone answered and booking link live (Google's agentic direction), tracking numbers set up so NAP stays consistent for Googlebot.

## 5. Measurement: what reports AI-search visibility, and what is free

| Tool | What it shows | Cost | Main limits |
|---|---|---|---|
| Search Console, Generative AI report | Impressions of your links in AI Overviews and AI Mode, by page, country, device, date | Free | No clicks or queries; 1,000-row limit; Search Labs excluded; hidden if impressions are too few |
| Search Console, Performance (Web) | AI feature traffic sits inside Web totals; since 24 Sep 2026 a Multimodal type (Lens, Circle to Search, image uploads) can be filtered, with no query data | Free | AI traffic is not separated in the main view |
| Bing Webmaster Tools, AI Performance (preview) | Citations in Copilot, Bing AI summaries, partners; grounding queries (a sample); page citations; Intents, Topics, Citation Share, Compare | Free | Shows citations, not clicks or ranking; does not cover ChatGPT or Gemini; API availability not stated |
| Microsoft Clarity, Citations | Page citations, queries, share of authority, AI referral share | Clarity is "free forever"; the post does not price Citations | Needs the Clarity tag and domain verification; surfaces not named |
| GA4 | "AI Assistant" default channel (ChatGPT, Gemini, Deepseek, Copilot, Grok); AI Overview and AI Mode clicks are Organic Search | Free | Referrers are often stripped; Perplexity and Claude coverage unclear (secondary) |
| CDN and server logs | Which AI bots fetch which pages | Cloudflare AI Crawl Control on all plans; Vercel firewall Log mode | Shows crawling, not citation |
| Manual prompt set | Whether and how engines name you | Free | Probabilistic; repeat runs; personalisation and location |
| Paid trackers (Ahrefs Brand Radar, Semrush, Profound and others) | Prompt-level visibility | Paid; not priced or used here | Google says no third-party tool has access to its internal ranking or AI systems |

- Grounded 2026-10-23: Search Console Generative AI report: covers AI Overviews and AI Mode, impressions only, dimensions Pages, Countries, Dates, Devices; includes data from the Web search type; "As of August 31, 2026, we've rolled out these insights to all websites worldwide" — https://support.google.com/webmasters/answer/16984139 (as of 2026-08-31)
- Grounded 2026-10-23: Clarity Citations reached general availability on 13 May 2026; it reports page citations, share of authority, AI referral traffic and the queries AI systems use; it needs the Clarity tracking code, and domain verification may be needed via Bing Webmaster Tools or Search Console — https://clarity.microsoft.com/blog/citations-now-generally-available/ (2026-05-13)
- Grounded 2026-10-23: GA4's default channel group lists "AI Assistant" (medium exactly "ai-assistant"); it excludes AI Overviews and AI Mode, which count as Organic Search — https://support.google.com/analytics/answer/9756891 (no date shown)
- Grounded 2026-10-23: Google says no third-party tool has access to its internal ranking or AI systems — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (updated 2026-07-10)
- Minimum stack (inference): Search Console domain property with the Generative AI report; Bing Webmaster Tools with IndexNow; Clarity with Citations; GA4 with the AI Assistant channel plus a "How did you hear about us?" field on forms; Cloudflare or Vercel bot logs; a fixed set of about 30 prompts, run monthly on three engines with Australian locations in the wording, logged in a sheet.

## 6. Stale vs still true (existing wiki pages)

Verdicts: Holds, Partly holds, Out of date, Wrong, Risky, UNVERIFIED. Evidence uses the Grounded lines above.

### 6.1 [[aeo-course-ahrefs-2026-08-03-ingest]] (source video 2026-06-17)

| Claim | Verdict | Evidence |
|---|---|---|
| SEO is the foundation; 76% of AI Overview citations came from the top 10, about 38% in recent data | Holds, with a caveat | Ahrefs 2025 vs 2026; detection changed, so not like for like |
| AI referrals about 0.25% of traffic, converting about 23x organic at Ahrefs | Partly holds | The 23x and 0.5% are Ahrefs' own site, June 2025; 0.25% not found; Conductor's late-2025 benchmark says 1.08% |
| Only 14% overlap among top-50 cited domains; AI Overviews and AI Mode 13.7% | UNVERIFIED | Not re-found; low overlap is supported by other vendors; Google is merging the two flows |
| Unblock GPTBot, ClaudeBot, Google-Extended, OAI-SearchBot | Partly wrong | Google says Google-Extended does not affect inclusion in Search, and Googlebot rules are the control for AI Overviews and AI Mode; GPTBot and ClaudeBot are training bots; allow OAI-SearchBot, Claude-SearchBot, Claude-User and PerplexityBot for search visibility |
| Use server-side rendering; ChatGPT's crawler does not render JavaScript | Holds | Vercel and MERJ 2024; 2026 tests mixed, so keep SSR |
| Schema helpful but unproven for AEO | Holds, stronger now | Ahrefs May 2026 test null; Google: not required |
| About 43.8% of cited pages are listicles; target "best, top, vs" | Contested | Third-party list inclusion is a top AI factor; self-ranked lists may backfire (Lily Ray); Indig and Scrunch disagree |
| Answer-first (BLUF), atomic sections, brand-label frameworks | Partly holds | Google: chunking not required; Microsoft endorses headings, tables, FAQ; branded frameworks UNVERIFIED |
| Tool, calculator and transactional queries still earn clicks because AI rarely replaces action intent | UNVERIFIED | Plausible; I found no 2026 source |
| Freshness is critical (89.7%, 76% within 30 days) | UNVERIFIED | Microsoft says update regularly; Google says dates must be genuine |
| Measure with a GA4 custom channel and Brand Radar | Out of date | GA4 has a native AI Assistant channel; free tools now exist (Search Console report, Bing AI Performance, Clarity) |

### 6.2 [[local-seo-microsites-cunningham-2026-08-03-ingest]] (source video 2026-07-15)

| Claim | Verdict | Evidence |
|---|---|---|
| The exact-match domain is the strongest signal | Not supported | Not in Whitespark's top 25 local organic factors; no Google source |
| 30 microsites per city, never interlink, do not submit to Search Console | Risky | Doorway abuse policy; spam updates in August and September 2026; hiding sites from Search Console is a footprint tactic |
| Suburb targeting, call tracking, after-hours answering | Holds in spirit | A dedicated page per service and area is Whitespark's number one organic factor; Google is moving to agentic calling and booking |
| Google can observe voice-agent answer rates | UNVERIFIED | No source found |
| The page's own "estate caution" | Holds | Matches Google's spam policy |

### 6.3 [[local-seo-one-person-claude-nico-2026-08-03-ingest]] (source video 2026-06-20)

| Claim | Verdict | Evidence |
|---|---|---|
| Thumbs-up to Google, thumbs-down to a private form is industry standard, "policy gray area" | Wrong | Google bars selectively soliciting positive reviews; ACL testimonial risk; new unfair trading ban from 1 Jul 2027 |
| Auto-reply to positive reviews with service and location keywords | UNVERIFIED benefit | No evidence found; natural wording only |
| Report merges Search Console, GA and GBP, with Bing optional | Out of date | Add Bing AI Performance, the Search Console Generative AI report and Clarity Citations |
| 100+ photos correlates with engagement; GBP posts from blog | UNVERIFIED | Not in Whitespark's top 25 lists |
| Paid stack costs and pricing tiers | Not checked | Paid connectors were out of scope |

### 6.4 [[local-seo-rank-fast-ulku-2026-08-03-ingest]] (source video 2026-07-25)

| Claim | Verdict | Evidence |
|---|---|---|
| Reviews alone do not decide the map pack | Holds | Whitespark: category and proximity first |
| Core 30: a page for every GBP category and service, mirroring the profile | Holds | Whitespark number one organic, number two AI |
| Title and H1: category plus city plus a differentiator | Holds | Whitespark: landing page title and headings in both top 20 lists |
| Nav and footer links pass about zero PageRank | UNVERIFIED | No Google source; Whitespark ranks internal linking sixth for organic |
| City-gating pages hit by the Aug 2025 spam update | Partly holds | Doorway abuse policy stands; the 2025 date was not rechecked; further spam updates ran in 2026 |
| 4.9 stars can convert better than 5.0 | UNVERIFIED | Not checked |

### 6.5 [[seo-worth-it-patel-2026-08-03-ingest]] (source video 2026-07-29)

| Claim | Verdict | Evidence |
|---|---|---|
| AI Overviews on about 22% of product, 20% of service, 14% of branded searches | UNVERIFIED | Vendor figures, undated; I found no primary source |
| Off-site brand mentions outrank on-site authority | Partly holds | Whitespark's panel agrees; no causal study found; Google says manufactured mentions do not help |
| Freshness is the driver (91% of 100 marketers) | Weak | A marketer opinion survey, not citation data |
| Traffic is the wrong primary measure | Partly holds | Ahrefs found the top result's click-through about 35% and then about 58% lower when an AI Overview shows; impressions and citations are now measurable for free |
| Cited brands get 35% more clicks (Sierra Interactive) | UNVERIFIED | Not checked; the Seer cited-versus-uncited data is itself unverified (section 1.9) |

### 6.6 [[seo-google-june-spam-2026-06]] (ingested 2026-06-30)

| Claim | Verdict | Evidence |
|---|---|---|
| June spam update ran 24-26 June 2026; May core update finished 2 June | Partly holds | The 2 June core update end is confirmed by Search Engine Roundtable; the 24-26 June dates appear only in that wiki page, and I did not check them against a primary source |
| Spam policies now explicitly cover manipulating generative AI responses | Partly holds | The intro defines spam that way; no dedicated policy (page updated 2026-08-28) |
| Winners show original information, customer proof, expert input | Holds | Matches Google's first-hand, non-commodity guidance |
| Missing since then | Out of date | Spam updates 18-21 Aug and 24 Sep to 8 Oct; EEA site reputation change 28 Aug |

### 6.7 [[seo-linkable-assets]] (updated 2026-05-11)

| Claim | Verdict | Evidence |
|---|---|---|
| Optimise Core Web Vitals; implement schema; build E-E-A-T | Holds, but vague | Use LCP 2.5 s, INP 200 ms, CLS 0.1; FAQ rich results ended 7 May 2026; Google's "Using generative AI content" page does not mention E-E-A-T (section 3.6) |
| Voice search optimisation as a trend | UNVERIFIED | No evidence found today |
| Topic clusters and internal linking to spread link equity | Holds | Ahrefs advises clustering content around topics; Whitespark ranks internal linking sixth for local organic |
| Build links on day one; DA is the wrong metric | Not rechecked | Whitespark ranks link quality third for local organic |

### 6.8 [[claude-seo-audit-critique-seojesus-2026-07-01]] (source video 2026-07-01; the page has no frontmatter)

| Claim | Verdict | Evidence |
|---|---|---|
| Disavow is rarely a priority | Holds | Google's disavow help calls it "an advanced feature" that "most sites will not need": https://support.google.com/webmasters/answer/2648487 |
| Funnel homepage authority to money pages | Holds in practice | Whitespark ranks internal linking sixth for local organic |
| Put the right entities on the page "the right number of times" | Unsupported | Google says do not chase variants; treat as folklore |
| Recency refreshes are the biggest quick boost | UNVERIFIED | Plausible; Google needs genuine dates |
| Meta descriptions are rewritten by Google | Not rechecked | Low importance |

### 6.9 Estate skill outside the brief: geo-optimization

I read `~/.claude/skills/geo-optimization/SKILL.md` because it sets harness defaults. I did not edit it.

| Claim in the skill | Verdict | Evidence |
|---|---|---|
| Top-10 organic ranking supplies 92% of AI Overview citations | Out of date | Ahrefs: 76% (2025), about 38% (2026) |
| 55% of citations from the first third; 44% FAQ citation lift; 800-token chunks | UNVERIFIED | Not found; Google says chunking is not required |
| FAQPage schema on every page | Out of date | FAQ rich results ended 7 May 2026; Ahrefs schema test null |
| AggregateRating on every LocalBusiness (3x lift) | Contradicted | Google gives no stars for self-controlled reviews; lift unverified |
| Place /llms.txt; agents probe it | Unsupported | Google: not used; 97% of files got zero requests |
| Lighthouse Agentic has four audits including llms.txt, CI gate at 0.75 | Not supported | Chrome lists accessibility, CLS, WebMCP; informational and unbenchmarked, pass or fail |
| Register a WebMCP tool via navigator.modelContext on every site | Experimental | Origin trial; API name unsettled; no search role |
| May 2026 core update penalised AI header images | UNVERIFIED | Google called it a regular update |
| AI crawlers do not run JavaScript; JSON-LD in initial HTML | Holds | Vercel and MERJ 2024; 2026 mixed |

Not audited: [[synthex-seo-aeo-geo-master-generator-2026-05-18]] was not in the brief.

## Sources

| URL | Publisher | Date |
|---|---|---|
| https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | Google Search Central | updated 2026-07-10 |
| https://developers.google.com/search/docs/appearance/ai-features | Google Search Central | updated 2025-12-10 |
| https://developers.google.com/search/docs/fundamentals/using-gen-ai-content | Google Search Central | updated 2026-10-01 |
| https://developers.google.com/search/docs/essentials/spam-policies | Google Search Central | updated 2026-08-28 |
| https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers | Google Search Central | updated 2026-10-15 |
| https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers | Google Search Central | updated 2026-08-19 |
| https://developers.google.com/search/docs/crawling-indexing/control-what-you-share | Google Search Central | updated 2026-10-21 |
| https://developers.google.com/search/docs/appearance/structured-data/search-gallery | Google Search Central | updated 2026-10-16 |
| https://developers.google.com/search/docs/appearance/structured-data/faqpage | Google Search Central | entries to 2026-10-21 |
| https://developers.google.com/search/docs/appearance/structured-data/review-snippet | Google Search Central | updated 2026-09-08 |
| https://developers.google.com/search/docs/appearance/publication-dates | Google Search Central | updated 2025-12-10 |
| https://developers.google.com/search/updates | Google Search Central | read 2026-10-23 (first part) |
| https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports | Google Search Central blog | 2026-06 (body not readable) |
| https://developers.google.com/search/blog/2026/08/update-site-reputation-policy | Google Search Central blog | 2026-08-28 (search-result text; body not read) |
| https://support.google.com/webmasters/answer/16984139 | Google Search Console Help | as of 2026-08-31 |
| https://support.google.com/webmasters/answer/16908024 | Google Search Console Help | as of 2026-08-31 |
| https://support.google.com/webmasters/answer/2648487 | Google Search Console Help (disavow) | no date shown |
| https://support.google.com/analytics/answer/9756891 | Google Analytics Help | no date shown |
| https://support.google.com/contributionpolicy/answer/7400114 | Google Maps contribution policy | no date shown |
| https://support.google.com/business/answer/3038177 | Google Business Profile Help | no date shown |
| https://web.dev/articles/vitals | Google web.dev | updated 2024-10-31 |
| https://blog.google/products-and-platforms/products/search/search-io-2026/ | Google | 2026-05-19 |
| https://blog.google/intl/en-au/products/explore-get-answers/ask-maps-australia/ | Google Australia | 2026-08-07 |
| https://blog.google/intl/en-au/products/explore-get-answers/ai-mode-in-australia/ | Google Australia | 2025-10-08 |
| https://developer.chrome.com/docs/ai/webmcp | Google Chrome | published 2026-05-18, updated 2026-10-07 |
| https://developer.chrome.com/blog/agent-ready-toolkit | Google Chrome | 2026-06-22 |
| https://groups.google.com/a/chromium.org/g/blink-dev/c/gmYffo5WOE8/m/OJxuQRP3AAAJ | Chromium blink-dev | 2026 (search result) |
| https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview | Microsoft Bing Webmaster Blog | 2026-02-10 |
| https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare | Microsoft Bing Blog | 2026-06-16 |
| https://clarity.microsoft.com/blog/citations-now-generally-available/ | Microsoft Clarity | 2026-05-13 |
| https://developers.openai.com/api/docs/bots | OpenAI | no date shown |
| https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler | Anthropic | 2026-04-07 |
| https://docs.perplexity.ai/guides/bots | Perplexity | no date shown |
| https://developers.cloudflare.com/ai-crawl-control/ | Cloudflare | updated 2026-08-14 |
| https://vercel.com/docs/vercel-firewall/vercel-waf/managed-rulesets | Vercel | updated 2026-09-10 |
| https://vercel.com/blog/the-rise-of-the-ai-crawler | Vercel | 2024-12-17 |
| https://schema.org/LocalBusiness | schema.org | V30.1, 2026-09-16 |
| https://ogp.me/ | Open Graph protocol | no date shown |
| https://hwlebsworth.com.au/parliament-passes-unfair-trading-practices-reforms-preparing-for-the-new-regime | HWL Ebsworth (law firm) | 2026-07-10 |
| https://ministers.treasury.gov.au/ministers/andrew-leigh-2025/media-releases/unfair-trading-tricks-and-traps-be-banned | Australian Treasury | 2026-07-02 |
| https://pulse.mallesons.com/in-competition/accc-steam-cleans-electrodry/ | Mallesons (law firm) | orders dated 2015-12-18 |
| https://www.searchenginejournal.com/a-breakdown-of-microsofts-guide-to-aeo-geo/565651/ | Search Engine Journal (on Microsoft's guide) | 2026-01-22 |
| https://www.searchinfluence.com/blog/bing-ai-performance-report-copilot-citations/ | Search Influence | 2026-02-12 |
| https://ahrefs.com/blog/ai-overview-citations-top-10/ | Ahrefs | 2026-03-02 |
| https://ahrefs.com/blog/search-rankings-ai-citations | Ahrefs | 2025-07-21 |
| https://ahrefs.com/blog/ai-search-traffic-conversions-ahrefs/ | Ahrefs | 2025-06-16 (search-result text; page not opened) |
| https://ahrefs.com/blog/ai-overviews-reduce-clicks/ | Ahrefs | 2025-04-17 |
| https://www.seroundtable.com/study-schema-citations-study-41311.html | Search Engine Roundtable (on Ahrefs) | 2026-05-13 |
| https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/ | PPC Land (on Ahrefs, Originality.ai) | 2026-07-02 |
| https://ppc.land/google-ai-overviews-cut-self-ranking-listicle-citations-38-lily-ray-finds/ | PPC Land (on Lily Ray) | 2026-10-05 |
| https://searchengineland.com/google-ai-overviews-ctr-recovery-study-475566 | Search Engine Land (on Seer) | not opened (HTTP 403) |
| https://seroundtable.com/google-september-2026-spam-update-done-42235.html | Search Engine Roundtable | 2026-10-08 |
| https://www.seroundtable.com/google-may-2026-core-update-done-41435.html | Search Engine Roundtable | 2026-06-02 |
| https://seroundtable.com/sept-2026-google-webmaster-report-41979.html | Search Engine Roundtable (monthly recap) | 2026-09-01 |
| https://seroundtable.com/google-search-console-social-content-performance-41636.html | Search Engine Roundtable | 2026-07-07 |
| https://9to5google.com/2026/06/02/google-ai-mode-overviews-opt-out/ | 9to5Google | 2026-06-02 |
| https://whitespark.ca/local-search-ranking-factors/ | Whitespark | 2025-11-06 |
| https://www.brightlocal.com/research/uncovering-chatgpt-search-sources/ | BrightLocal | 2024-12-12 |
| https://www.brightlocal.com/learn/google-business-profile-qa | BrightLocal | 2026-04 |
| https://www.searchenginejournal.com/google-maps-launches-ai-conversational-search-with-ask-maps/569585/ | Search Engine Journal | 2026-03-12 |
| https://completeseo.com/claude-web-search-runs-on-brave/ | Complete SEO (vendor) | 2026-09-01 |
| https://somethinginc.com/blog/2026-ai-citation-study/ | Something Inc (vendor) | 2026 (search result) |
| https://analyzify.com/hub/schema-markup-ai-citations-research | Analyzify (roundup) | 2026; study dates mostly not stated |
| https://searchatlas.com/news/faq-rich-results-are-dead-google-wants-control-of-the-answer-layer/ | Search Atlas | 2026-05-13 |
| https://www.huntbee.com/resources/docs/seo-xml-sitemap-generator-pro/what-is-indexnow-a-complete-guide/ | Huntbee (vendor) | 2026 (search result) |
| https://prensamercosur.org/2025/12/29/google-aclara-el-futuro-del-seo-en-la-era-de-la-inteligencia-artificial/ | Prensa Mercosur (on Search Off the Record) | 2025-12-29 |
| https://www.evertune.ai/resources/ai-search-statistics-for-generative-engine-optimization | Evertune (vendor) | 2026 (search result) |
| https://everything-pr.com/ai-platform-citation-source-index-2026/ | Everything-PR (PR firm) | 2026 (search result) |
| https://www.5wpr.com/research/state-of-ai-citations-2026/ | 5W Research (PR firm) | 2026-05-23 |
| https://www.androidheadlines.com/2026/10/openai-bringing-gpt-6-ai-models-chatgpt-everyone.html | Android Headlines | 2026-10-07 (one blog; not checked against OpenAI) |
| https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ | Ahrefs | 2026-02-04 (search-result text; page not opened) |
| https://www.businesswire.com/news/home/20251113364791/en/Conductor-Unveils-2026-AEO-GEO-Benchmarks-Report-How-AI-Shapes-Brand-Visibility-in-a-Zero-Click-World | Conductor, via Business Wire | 2025-11-13 (search-result text; page not opened) |
| https://seroundtable.com/google-site-reputation-policy-eea-41968.html | Search Engine Roundtable | 2026-08-28 |
| https://www.seroundtable.com/google-search-console-multimodal-search-type-filter-42156.html | Search Engine Roundtable | 2026-09-24 |
| https://www.searchenginejournal.com/google-begins-rolling-out-march-2026-spam-update/570428 | Search Engine Journal | 2026-03 (search-result text; page not opened) |
| https://searchengineland.com/google-march-2026-spam-update-done-rolling-out-472455 | Search Engine Land | 2026-03 (search-result text; page not opened) |
| https://www.searchenginejournal.com/schema-markup-didnt-move-ai-citations-in-ahrefs-test/574568/ | Search Engine Journal (on Ahrefs) | 2026-05-11 |
| https://www.advanced-television.com/2026/06/03/cma-imposes-google-publisher-ai-opt-out/ | Advanced Television | 2026-06-03 (search-result text; page not opened) |

## Open questions

- Is a Google core update coming? Lily Ray expects one and Google has named none. No core update has finished since 2 June 2026 (opinion and a short search only).
- Do self-ranked "best of" pages hurt? Lily Ray, Kevin Indig and Scrunch disagree. One vertical, one engine each.
- Does schema help pages that are not already cited? Ahrefs' test covered only heavily cited pages and pooled all types.
- Do AI crawlers render JavaScript in 2026? Evidence is mixed. Keep server rendering until OpenAI and Anthropic say otherwise in their docs.
- Does ChatGPT search lean on Bing in 2026? Does Claude lean on Brave? Neither OpenAI's nor Anthropic's pages I read say so.
- How does the Gemini app pick sources? No study found.
- Will Google add clicks or queries to the Generative AI report, or an API? The help page lists impressions only and does not mention an API.
- Will any engine start to use llms.txt? Today 97% of files get no requests and Google says it does not use it.
- What is live in Australia? Agentic booking and business calling, Local Services Ads categories, what data Ask Maps draws on here, and how often AI Overviews show for Australian local-service queries are all UNVERIFIED.
- How does the unfair trading practices ban (from 1 Jul 2027) treat "from $X" prices and call-out fees on trade sites? Needs legal advice and ACCC guidance, which Treasury says is coming.
- Which Australian directories and lists do AI engines actually cite for trades? No Australian study found. We could run our own prompt set.
- What changed in ChatGPT search since August 2026? OpenAI's release notes returned HTTP 403, so GPT-6 claims are unverified.
- Could not verify: the Ahrefs 14% overlap and 0.664 mention-correlation figures; the "55% of citations from the first third of a page" and "44% FAQ citation lift" figures in the estate skill; the SSRN click experiment (Agarwal and Sen); the Kevin Indig April 2026 findings; Seer Interactive's 2026 click-through figures; Profound's Claude and Brave figures and the claim that Claude searched on 36.6% of prompts; vendor claims on AI-referral conversion multiples; the Google Search Central post bodies for the June generative AI reports and the August site reputation update (I used help pages, the changelog and press coverage instead); the date of Bing's linked Grounding Queries and Pages views (one trade article, Practical Ecommerce, 2026-06-22, gives no change date); the period in which the Electrodry reviews were posted, and the judgment itself (HTTP 403); the total number of control pages in Ahrefs' schema test (reports disagree); any Google sentence saying that Google-Extended has no effect on AI Overviews or AI Mode (section 1.6 is an inference).
- Tooling note for the coordinator: the Exa MCP returned HTTP 401 (invalid API key) on 2026-10-23 13:33 UTC. I did not try to repair it.
