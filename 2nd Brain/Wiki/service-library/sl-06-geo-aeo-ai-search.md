---
title: "SL-06 — GEO and AEO: visibility in AI search"
type: service
service: "geo-aeo-ai-search"
captured: "2026-10-22"
tags: [service-library, geo-aeo-ai-search]
---

# SL-06 — GEO and AEO: visibility in AI search

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-01-technical-seo]] · [[sl-02-on-page-content-seo]] · [[sl-04-schema-structured-data]] · [[sl-05-links-digital-pr]] · [[sl-07-eeat]] · [[sl-08-content-marketing]] · [[sl-10-video-youtube-seo]] · [[sl-14-analytics-attribution]]
Generative Engine Optimisation (GEO) and Answer Engine Optimisation (AEO) are names for getting a business mentioned and cited when people ask Google AI Overviews and AI Mode, ChatGPT search, Claude, Perplexity or Microsoft Copilot instead of clicking ten blue links. By the authorities' own words it is mostly good SEO done well: let the right crawlers in, be indexable, publish non-commodity content from real experience, earn genuine mentions, and measure. Google states that llms.txt files and "special" markup do nothing for Google Search. For the group, the questions that matter are "best restoration training in Australia" (CARSI), "software for water damage restoration jobs" (RestoreAssist) and "flood restoration near me" (DR/NRPG). Candidate client metrics: CARSI paid enrolments and RestoreAssist trial sign-ups from AI-referred sessions, and brand citation share on a fixed prompt set. Prior leads (Tier 3, not proof): [[aeo-course-ahrefs-2026-08-03-ingest]], [[aeo-answer-engine-optimisation-ethan-smith-nextnewthing-2026-10-22-ingest]], [[aeo-guide-zapier-growth-nextnewthing-2026-10-22-ingest]], [[aiso-gridrank-river-blue-2026-08-03-ingest]], [[synthex-seo-aeo-geo-master-generator-2026-05-18]].

## What good looks like
- Google: "There are no additional requirements to appear in AI Overviews or AI Mode, nor other special optimizations necessary." Being indexed and eligible for a snippet is the entry ticket; normal SEO applies — https://developers.google.com/search/docs/appearance/ai-features [VERIFIED]
- Google's AI optimisation guide (added 15/05/2026) says you "don't need to create new machine readable files, AI text files, markup, or Markdown" and that llms.txt "will neither harm nor help your site's visibility or rankings in Google Search, as Google Search ignores them" — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide [VERIFIED]
- The same guide tells site owners to "Prioritize effective SEO strategies over "AEO/GEO hacks"" and says you can ignore "chunking" content and "pursuing inauthentic mentions" — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide [VERIFIED]
- The main lever is non-commodity content: Google contrasts generic "7 Tips" content with content that "provides unique expert or experienced takes that go beyond common knowledge". For the group, that means real job data, real photos and named practitioners (see [[sl-07-eeat]]) — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide [VERIFIED]
- Manipulating AI answers is spam: Google's spam policies now cover "attempting to manipulate generative AI responses in Google Search" — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Measure Google AI visibility first-party: Search Console's Generative AI performance reports show "impressions within generative AI features on Search, such as AI Overviews and AI Mode", rolled out to all sites worldwide by 31/08/2026. Google also warns "No third-party tool has access to our internal ranking or AI systems" — https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports · https://developers.google.com/search/docs/fundamentals/ai-optimization-guide [VERIFIED]
- To control AI use on Google, use snippet controls (`nosnippet`, `data-nosnippet`, `max-snippet`, `noindex`); Google-Extended governs training and grounding in "some of Google's other systems", not Search inclusion — https://developers.google.com/search/docs/appearance/ai-features [VERIFIED]
- OpenAI: "OAI-SearchBot is used to surface websites in search results in ChatGPT's search features"; GPTBot is separate, for model training, and "Each setting is independent of the others". Allow OAI-SearchBot on client sites; GPTBot is the client's choice — https://platform.openai.com/docs/bots [VERIFIED]
- Anthropic runs three bots: ClaudeBot (training), Claude-User (user-requested fetches) and Claude-SearchBot, which "navigates the web to improve search result quality for users"; blocking it "may reduce your site's visibility" in Claude's search answers — https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler [VERIFIED]
- Perplexity: "PerplexityBot is designed to surface and link websites in search results on Perplexity. It is not used to crawl content for AI foundation models." Allow it and its published IP ranges — https://docs.perplexity.ai/guides/bots [VERIFIED]
- Microsoft: Copilot answers draw on the Bing index; content tagged NOCACHE may appear in answers but "We will only display URL/Snippet/Title in the answer", and NOARCHIVE keeps it out. Do not tag client pages NOCACHE/NOARCHIVE if Copilot visibility is wanted (2023 Bing Chat post; current guidelines page unreadable this run) — https://blogs.bing.com/webmaster/september-2023/Announcing-new-options-for-webmasters-to-control-usage-of-their-content-in-Bing-Chat [VERIFIED]
- llms.txt is "A proposal to standardise on using an /llms.txt file to provide information to help agents use a website" (Jeremy Howard, 03/09/2024), not a web standard. Cheap to keep for coding/agent tools, zero Google value — https://llmstxt.org/ [VERIFIED]
- The GEO paper (Aggarwal et al., arXiv 2311.09735) measured visibility in generated answers on GEO-bench, "a benchmark consisting of 10000 queries", using a Google-retrieval plus gpt-3.5-turbo engine. Cite Sources, Quotation Addition and Statistics Addition improved visibility; "simple methods like Keyword Stuffing traditionally used in SEO don't perform well"; headline "up to 40%" and up to 37% on Perplexity.ai. A lab simulation from 2023, not a ranking guarantee on today's engines — https://arxiv.org/abs/2311.09735 · https://arxiv.org/html/2311.09735v3 [VERIFIED]
- IndexNow lets a site notify participating engines the moment a URL changes; one submission "will be shared across all IndexNow-enabled search engines" (Bing, Yandex, Naver, Seznam, Amazon listed). Google is not in the participating list, so IndexNow helps Bing/Copilot freshness only (from the endpoint list) — https://www.indexnow.org/faq [VERIFIED]

## How Synthex produces it
1. **Inputs** from [[cj-04-access-connections]]: Search Console (Generative AI report), Bing Webmaster Tools, robots.txt and CDN/WAF bot rules, server logs, the client's priority questions from [[cj-02-conversation-qualification]], approved facts.
2. **Access audit.** `seo-technical` and `seo-geo` skills plus `lib/seo/geo-readiness-service.ts` and `lib/seo/technical-seo-service.ts`: robots rules for OAI-SearchBot, GPTBot, Claude-SearchBot, Claude-User, ClaudeBot, PerplexityBot, Bingbot, Google-Extended; CDN bot-blocking; server-side rendering of main content; snippet controls; IndexNow key.
3. **Prompt set.** `lib/geo-citation/query-generator.ts` builds a fixed set of buyer questions per business (service + place, comparison, "best", "how much", "how to").
4. **Baseline citations.** `lib/geo-citation/run-weekly-monitor.ts` records whether AI answers mention or cite the brand. Its AI Overview fetch (`ai-overview-adapter.ts`) is founder-gated and writes an `error_reason` instead of fabricating a result when no provider is configured, which is the correct honest-status behaviour. Other engines via a tracker (below) or DataForSEO AI Optimization API.
5. **Content and page work.** `lib/geo/*` (`citability-scorer.ts`, `passage-extractor.ts`, `structure-analyzer.ts`, `entity-analyzer.ts`, `tactic-scorer.ts`) scores pages; the `geo-optimization` and `agent-ready-content` skills guide rewrites. Rewrites add real statistics, quotes from named practitioners and cited sources (the GEO-paper methods), never fan-out keyword stuffing. Note: the `seo-geo` and `geo-optimization` skills carry third-party correlation statistics (Ahrefs, Manus) that are Tier 3 leads, and both recommend llms.txt; Google's 15/05/2026 guide says Google ignores it, so the skills should be re-checked (finding, not edited here).
6. **Mentions.** Hand off to [[sl-05-links-digital-pr]] for genuine coverage; Google classes inauthentic mentions as a hack to ignore and manipulation as spam.
7. **Freshness.** Submit changed URLs via IndexNow (Bing/Copilot) and sitemaps (Google).
8. **Report** citation share and AI-referred conversions in [[cj-13-reporting-retention]].

## Automation and agents
- **Unattended:** robots/bot-access audit, server-rendering check, prompt-set generation, weekly citation sampling (each prompt run several times because answers vary), Search Console and Bing AI report pulls, IndexNow pings, content scoring and draft rewrites.
- **Human:** choosing whether to allow training bots (GPTBot, ClaudeBot, Google-Extended) is a client policy decision; any paid tracker subscription (spend gate, [[cj-x4-privacy-consent-cost]]); publishing rewritten pages in the client's name; signing off quotes from named people.
- **Cadence:** bot audit at onboarding and after any CDN/robots change; citation sampling weekly; content refresh monthly on the top prompts.

## Tools and APIs
- **Google Search Console, Generative AI performance report** — impressions, pages, countries, devices for AI Overviews/AI Mode and Discover; free; OAuth to the client property; worldwide since 31/08/2026 — https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports [VERIFIED]
- **Bing Webmaster Tools AI Performance (public preview, February 2026)** — citations in Copilot/Bing AI answers; free. The announcement page timed out this run — https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview [UNCONFIRMED]
- **IndexNow** — URL change pings; key of "a minimum of 8 and a maximum of 128" hexadecimal characters hosted on the site; free — https://www.indexnow.org/documentation [VERIFIED]
- **Otterly.AI** — prompt-based AI-search monitoring (ChatGPT, Perplexity, Google AIO); "Our Lite Plan starts at $29/month and comes with 15 search prompts", Standard 100 prompts at $189/month, Premium 400 at $489/month (USD, read 22/10/2026) — https://otterly.ai/pricing [VERIFIED]
- **Peec AI** — AI visibility tracking across ChatGPT, Perplexity, AI Overviews, AI Mode, Copilot, Gemini; price not readable from the page this run — https://peec.ai/ [VERIFIED] (coverage only; no price)
- **Profound** — enterprise AI visibility suite ("Answer Engine Insights", prompt volumes, agent analytics); demo-led, no public price read — https://www.tryprofound.com/ [VERIFIED] (features only)
- **DataForSEO AI Optimization API and LLM Mentions API** — "Universal data source for Generative Engine Optimization": AI search volume and aggregated LLM responses for keywords and brands; pay-as-you-go with the existing DataForSEO credential (price not read) — https://dataforseo.com/apis/ai-optimization-api [VERIFIED]
- **Ahrefs Brand Radar** — tracks brand mentions across AI answers (AI Overviews, AI Mode, Gemini, Copilot, Perplexity, ChatGPT) on a modelled prompt index; paid add-on, price not read — https://ahrefs.com/brand-radar [VERIFIED]

## Open-source candidates
- **elmohq/elmo** — "Open-source Answer Engine Optimization (AEO) and Generative Engine Optimization (GEO) platform", self-hostable citation tracker across ChatGPT, Claude, Perplexity, Gemini, Copilot, Grok and AI Overviews — MIT, 479 stars, last push 21/10/2026 — https://github.com/elmohq/elmo [VERIFIED]
- **Auriti-Labs/geo-optimizer-skill** — "Open-source Answer Engine Optimization (AEO) & Generative Engine Optimization (GEO) toolkit" (audit, optimise, track citations; CLI, Python, MCP) — MIT, 1,142 stars, last push 21/10/2026 — https://github.com/Auriti-Labs/geo-optimizer-skill [VERIFIED]
- **yaojingang/GEORank** — "Open-source GEO ranking and generative engine optimization platform." — Apache-2.0, 506 stars, last push 21/10/2026 — https://github.com/yaojingang/GEORank [VERIFIED]
- **cxcscmu/AutoGEO** — ICLR 2026 research code that learns generative-engine preferences and rewrites content; research use, check claims before production — MIT, 231 stars, last push 14/06/2026 — https://github.com/cxcscmu/AutoGEO [VERIFIED]
- **GEO-optim/GEO** — the original GEO paper code and GEO-bench — Apache-2.0, 344 stars, last push 30/10/2025 — https://github.com/GEO-optim/GEO [INFERENCE] (no repo description to quote; link from the paper's project not re-checked)
- **AnswerDotAI/llms-txt** — reference spec and tooling for "The /llms.txt file, helping language models use your website" — Apache-2.0, 2,665 stars, last push 24/09/2026 — https://github.com/AnswerDotAI/llms-txt [VERIFIED]

## What we have
- `geo-citation-monitor` cron (present) runs a weekly AI-citation monitor; `lib/geo/geo-analyzer.ts` (file exists) with citability scoring behind `/api/geo/*`. [VERIFIED]
- GEO-readiness service and citation aggregator routes; `lib/aeo/tracking.ts` unused; AI-overview adapter has no DataForSEO client. Unite-Group has its own citation tracker. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
More GEO code exists than any other area; missing is one source of truth (two trackers: Synthex and Unite-Group), crawler-access checks for OAI-SearchBot/ClaudeBot/PerplexityBot, and AI-referral measurement. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- Google AI impressions and pages (Search Console Generative AI report), weekly.
- Citation share: share of runs, across a fixed prompt set per business and engine, in which the brand is cited or named; sampled at least 3 times per prompt per week because answers vary. Source: tracker or `geo_citation_events`.
- AI-referred sessions and conversions (GA4 referrers chatgpt.com, perplexity.ai, copilot.microsoft.com, claude.ai, gemini.google.com), monthly: CARSI enrolments, RestoreAssist trial sign-ups, calls (see [[sl-14-analytics-attribution]]).
- Accuracy: share of AI answers about the brand that state correct facts (price, location, services), monthly; wrong facts become a content fix.

**Automated QA checks (pass/fail)**
1. Bot access: robots.txt returns allow for OAI-SearchBot, Claude-SearchBot, Claude-User, PerplexityBot, Bingbot and Googlebot on all public pages, and a live request with each user-agent string gets HTTP 200 (catches CDN/WAF blocks). Source: OpenAI, Anthropic, Perplexity bot docs.
2. Training-bot policy matches the client's recorded decision for GPTBot, ClaudeBot, Google-Extended, CCBot. Fail on mismatch.
3. Main content present in server HTML (curl without JavaScript contains the H1 and first paragraph). Source: `seo-geo` skill note that AI crawlers do not run JavaScript [INFERENCE].
4. No snippet suppression on money pages: no `nosnippet`, NOCACHE or NOARCHIVE on pages meant to be cited. Source: Google ai-features, Bing 2023 post.
5. No fake-mention or prompt-injection tactics: fail on hidden text aimed at AI, mass-generated Q&A pages or seeded forum posts. Source: Google spam policies and ai-optimization-guide.
6. Every statistic on a page meant for citation has a visible source or dated internal dataset. Source: GEO paper (Cite Sources, Statistics Addition) plus [[sl-07-eeat]].
7. IndexNow: key file reachable at the key location and the last submission returned 200/202 within 24 hours of a publish. Source: IndexNow documentation.
8. Honest status: a citation monitor run with no provider configured records "not configured", never "not cited". Source: `lib/geo-citation/run-weekly-monitor.ts` contract; project rule `lib/api/not-provisioned.ts`.

## Where it plugs into the journey
- [[cj-01-discovery]] is where AI answers send people to the group; this service is how the group shows up there.
- [[cj-05-analysis-initial-review]] runs the bot-access audit and a first citation baseline for the client's top questions.
- [[cj-06-proposal-scope-agreement]] fixes the prompt set and engines measured, and says outright that no one can guarantee AI citations.
- [[cj-09-production]] rewrites priority pages with real data, quotes and sources, and fixes access.
- [[cj-10-quality-assurance]] runs checks 1–8.
- [[cj-12-delivery-publishing]] publishes and pings IndexNow and sitemaps.
- [[cj-13-reporting-retention]] reports Google AI impressions, citation share, accuracy and AI-referred conversions.
- [[cj-x1-voice-conversational-layer]] can answer "are we showing up in ChatGPT?" from the same citation data.

## Compliance and risks
- **Spam:** Google's spam policies apply to generative AI responses; inauthentic mentions, scaled AI pages and hidden prompt text are violations — https://developers.google.com/search/docs/essentials/spam-policies.
- **Selling myths:** promising AI citations, or selling llms.txt or schema as an AI-ranking fix, conflicts with Google's published guidance — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide.
- **Training opt-in is a client decision:** allowing GPTBot/ClaudeBot/Google-Extended lets content train models; record the client's choice, default to allowing search bots only if they have no preference.
- **Third-party trackers sample, they do not see the engines' internals** (Google says so directly); report their numbers as samples with the prompt set and run count attached.
- **Synthex's own site (finding, not edited):** `app/robots.ts` names GPTBot, PerplexityBot, ClaudeBot, anthropic-ai, CCBot and Google-Extended but not OAI-SearchBot, Claude-SearchBot or Claude-User (they fall back to the `*` rule). `public/llms.txt` describes Synthex as for "solo creators through to multi-brand agencies", which conflicts with FD-8 (Synthex is internal) and should be reviewed by the owner.
- **Real images only** for any visual made for AI-visible pages (`.claude/rules/real-images-only.md`).

## Sources
1. https://developers.google.com/search/docs/appearance/ai-features
2. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
3. https://developers.google.com/search/docs/essentials/spam-policies
4. https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports
5. https://platform.openai.com/docs/bots
6. https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
7. https://docs.perplexity.ai/guides/bots
8. https://blogs.bing.com/webmaster/september-2023/Announcing-new-options-for-webmasters-to-control-usage-of-their-content-in-Bing-Chat
9. https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview
10. https://llmstxt.org/
11. https://arxiv.org/abs/2311.09735
12. https://arxiv.org/html/2311.09735v3
13. https://www.indexnow.org/faq
14. https://www.indexnow.org/documentation
15. https://otterly.ai/pricing
16. https://peec.ai/
17. https://www.tryprofound.com/
18. https://dataforseo.com/apis/ai-optimization-api
19. https://ahrefs.com/brand-radar
20. https://github.com/elmohq/elmo
21. https://github.com/Auriti-Labs/geo-optimizer-skill
22. https://github.com/yaojingang/GEORank
23. https://github.com/cxcscmu/AutoGEO
24. https://github.com/GEO-optim/GEO
25. https://github.com/AnswerDotAI/llms-txt
