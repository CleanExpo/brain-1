---
title: "AI marketing platform landscape"
type: wiki
updated: 2026-10-22
tags: [synthex-intelligence, platforms, competitors, build-buy-call, geo]
evidence: web research 22/10/2026 by a research agent; links are the evidence, agent prose is a lead until a link is opened
---

# AI marketing platform landscape

> Part of [[synthex-intel-00-hub|Synthex intelligence]]. Synthex is Unite Group's internal AI marketing agency, not a SaaS; nothing here is launch, pricing or customer framing for Synthex.

Purpose: the capability set Synthex (Unite Group's internal AI marketing agency) has to match or beat, and which of these tools Synthex should call instead of rebuilding. This is not a market-entry or pricing analysis.

Method and evidence grade: web research on 22/10/2026 using a search tool plus page fetches. Where I opened the source page myself, the link goes to that page. Where a claim rests only on a search-result summary or a single third-party page, it is marked **(single source)**. Claims I could not tie to any source are marked **UNVERIFIED**. Items dated before 2025 are flagged **[pre-2025]**. Vendor press releases and vendor blogs carry the vendor's own claims (ARR, customer counts, performance figures), not independent measurements.

---

## Headline read

1. **Ad platforms are absorbing the ad-production job.** Meta made Advantage+ creative video-from-static-images generally available on 06/10/2026 and is testing an assistant that sets up campaigns, targeting and budgets ([Relevant Audience, 08/10/2026](https://www.relevantaudience.com/meta/meta-advertising-week-new-york-2026-ad-tools/)). Google's Asset Studio now generates video with Gemini Omni, runs one-click creative tests and gives partners API access ([Adthena, 21/05/2026](https://www.adthena.com/resources/blog/google-marketing-live/)). Synthex should drive these engines rather than compete with them.
2. **Every major vendor now has "agents" plus an MCP or API surface.** Examples are Meta's ads MCP server, Typeface MCP, HeyGen's MCP connectors, OpusClip's MCP, Blotato's agent-first social API and Canva's official AI Connector. Synthex can increasingly orchestrate rather than build.
3. **Video models are commodities with short lives.** OpenAI removed Sora 2 and the Videos API from its API on 24/09/2026 ([OpenAI deprecations page, notice dated 24/03/2026](https://developers.openai.com/api/docs/deprecations)). Synthex needs a model-agnostic video layer, not a single-vendor dependency.
4. **AI-search visibility (GEO/AEO) is the heaviest-funded new category.** Profound raised US$180M at a US$1.8B valuation in September 2026 ([CMSWire, 15/09/2026](https://www.cmswire.com/digital-experience/profound-nabs-180m-to-scale-ai-marketing-platform/)), and Adobe closed its ~US$1.9B Semrush purchase in April 2026 ([DesignRush, 28/04/2026](https://news.designrush.com/adobe-completes-semrush-acquisition-ai-search-visibility)). For Australian service businesses, measuring and fixing how they show up in AI answers is a function Synthex has to own.
5. **No credible, funded "fully autonomous marketing agency" has shown audited end-to-end results.** The funded players are either agent-builder platforms (Relevance AI), single-function agents (11x and Artisan in sales, Creatify in ads) or general "autonomous company" platforms (Polsia). Synthex's agency layer of brief, plan, produce, publish, measure and learn across several brands is still a gap in the market, not a solved product.

---

## 1. Enterprise content and brand AI

| Product | Automates end-to-end | Still needs a human | Models (if stated) | What Synthex could call | Notable 2026 launches |
|---|---|---|---|---|---|
| Adobe GenStudio / Firefly (CX Enterprise) | Long-form to social, short video and email (Content Marketing module, early access); creative tagging and optimisation recommendations ([MarTech, 20/04/2026](https://martech.org/adobe-rebrands-experience-cloud-as-cx-enterprise-goes-all-in-on-ai-agents/)) | Adobe uses human-in-the-loop for campaign planning (same source) | Firefly Image Model 5 plus third-party and custom brand-trained models (same source) | Firefly Services APIs, launched with 20+ APIs ([Business Wire, 26/03/2024](https://www.businesswire.com/news/home/20240326654173/en) **[pre-2025]**); current partner-model exposure via API is **UNVERIFIED** | Experience Cloud rebranded as CX Enterprise, GenStudio split into three modules, ChatGPT ads activation (MarTech, above); GenStudio for Commerce Media Networks ([Adobe PDF, 17/06/2026](https://news.adobe.com/news/downloads/pdfs/2026/06/061726-adobe-genstudio-for-commerce-media-networks.pdf)) |
| Typeface (Arc) | Campaign scaffolding from a prompt; bulk multi-channel assets per segment with brand validation; export to Marketing Cloud, Meta and Google ([Typeface blog, 03/06/2026](https://www.typeface.ai/blog/typeface-salesforce-work-anywhere)) | Export happens after approval (same source) | Not named | Typeface MCP from ChatGPT, Gemini and Claude (same source) | Arc Agents, Personalization Strategy Agent, Arc Graph brand layer (same source) |
| Writer | Agent platform for marketing and revenue teams | Governance tooling implies review ([SiliconANGLE, 13/08/2026](https://siliconangle.com/2026/08/13/writer-launches-major-agentic-ai-improvements-palmyra-x6-flagship-model/)) | Palmyra X6, reportedly post-trained on GLM 5.2, at US$2/US$8 per million tokens in/out ([CMSWire, 08/2026](https://www.cmswire.com/digital-marketing/writer-releases-palmyra-x6-upgrades-enterprise-ai-agent-platform/)) **(single source for GLM base)** | Palmyra model API | Palmyra X6 and a rebuilt agent harness (13/08/2026) |
| Jasper | Optimisation Agent for SEO and AI search; research and setup agents; style guide applied at generation ([Jasper blog, 04/02/2026](https://jasper.ai/blog/january-2026-product-update)) | Web and Knowledge search are opt-in; agents are configured by humans (same source) | LLM not named; images via Google Nano Banana (same source) | API with OAuth (same source) | GEO and Translation agents appear in site navigation (same source); "100+ agents" claim comes from a Built In profile **(single source)** |
| Canva (AI 2.0, Affinity) | Conversational design, agentic workflows, connectors, scheduled background tasks ([rar.design, 04/2026](https://rar.design/posts/canva-create-2026)) **(third-party analysis)** | Design approval | Canva Design Model (same source); Affinity scripting via Claude | Official Canva AI Connector (MCP) on Connect API endpoints; brand-template Autofill API needs a Canva Enterprise org ([Dust docs](https://docs.dust.tt/docs/canva-mcp), [Canva autofill guide](https://www.canva.dev/docs/apps/rest-apis/autofill-guide/), both undated) | Canva AI 2.0 at Canva Create, 16/04/2026 ([Canva newsroom](https://www.canva.com/newsroom/news/canva-create-is-back/)) |
| Salesforce Agentforce Marketing | Marketing Goals Agent picks audiences, content, channels and timing within budgets and limits that marketers set ([NewsBytes, 08/06/2026](https://newsbytes.ph/2026/06/08/salesforce-expands-agentforce-with-ai-tools-for-marketing-teams/)) | Marketer sets objectives, budgets and limits (same source) | Not named | Only relevant if Salesforce is the CRM; not Unite's stack (**UNVERIFIED** that it is unused) | Content Agent (pilot), Piper and Hunter agents ([boldorange, 06/2026](https://boldorange.com/news/salesforce-connections-2026-rise-of-the-marketing-maker/)) |
| HubSpot (Breeze becoming the AI layer) | Marketing Studio with campaign and content agents; Breeze Assistant assigns agents from CRM context ([CMSWire, 16/09/2026](https://www.cmswire.com/customer-experience/hubspot-debuts-breeze-assistant-selfupdating-crm/)) | Not specified | Not named | HubSpot APIs (not researched here); ChatGPT Ads and Microsoft Advertising integrations (same source) | Outcome-priced Prospecting and Customer agents (April 2026); HubSpot AEO (Spring 2026) (same source) |
| Google Ads (Asset Studio, PMax, Ask Advisor) | Brief-to-asset generation, video via Gemini Omni, 1-click creative testing; Ask Advisor sets up campaigns across Ads, Analytics and Merchant Center ([Adthena, 21/05/2026](https://www.adthena.com/resources/blog/google-marketing-live/)) | Ask Advisor is in beta for English accounts (same source) | Gemini, Gemini Omni | Google Ads API; Asset Studio partner API (same source) | Conversational Discovery ads in AI Mode; Meridian in Analytics 360 ([Adthena](https://www.adthena.com/resources/blog/google-marketing-live/)) |
| Meta (Advantage+, business AI) | Video from static images (GA); catalogue product video (beta); Customer Lifecycle Strategy (live) ([Relevant Audience, 08/10/2026](https://www.relevantaudience.com/meta/meta-advertising-week-new-york-2026-ad-tools/)) | Agentic campaign setup, targeting and budget actions are still in test; brand-guideline import is in test (same source) | Not named | Meta ads MCP server, expanded for draft-to-Ads-Manager (same source); Marketing API | See note below |

**Notes**

- **Meta's "fully automated ads".** The goal of ads made from a product image or URL plus a budget, with no creative or targeting input, comes from a WSJ-sourced report ([Benzinga, 06/2025](https://www.benzinga.com/markets/tech/25/06/45722563/mark-zuckerbergs-meta-to-offer-fully-automated-ai-based-ad-creation-by-2026-report)) and Zuckerberg's own framing. As at 08/10/2026, the full no-input system is **not confirmed live**. Video from statics is GA, and agentic setup and budget actions are only "beginning to test" ([Relevant Audience](https://www.relevantaudience.com/meta/meta-advertising-week-new-york-2026-ad-tools/)). A 29/04/2026 piece claiming "AI agents now run entire ad campaigns" names no product and links no Meta source ([Startup Fortune](https://startupfortune.com/metas-ai-agents-now-run-entire-ad-campaigns-on-instagram-and-facebook/)), so treat it as **UNVERIFIED**.
- **Adobe** has the broadest enterprise stack: creative, GenStudio, brand governance and now Semrush. It is priced and built for enterprises. The useful takeaway for Synthex is the pattern: a brand knowledge layer, modular production and human-in-the-loop only at planning.
- **Typeface's Arc Graph** checks generated content against brand rules before release ([Typeface, 03/06/2026](https://www.typeface.ai/blog/typeface-salesforce-work-anywhere)). Synthex must replicate this per brand (RestoreAssist, CARSI, cleaning and so on), because it is the main quality control in a multi-brand agency.
- **HubSpot** is dropping Breeze as a separate brand and treating AI as the platform's operating layer. That reading comes from a consultant ([Integrate IQ, 23/09/2026](https://integrateiq.com/blogs/whats-new-hubspot-unbound-2026/)) **(single source, not an official HubSpot statement)**.

---

## 2. AI video and creative generation

| Product | Automates | Needs a human | Models | API / integration | 2026 notes |
|---|---|---|---|---|---|
| Higgsfield | Multi-model visual production for enterprise ads and marketing | Creative direction | Aggregates third-party models (specific list **UNVERIFIED**) | Higgsfield MCP is configured on this machine but not authorised in this session | US$400M Series B at US$5.4B; US$700M annualised run rate (unaudited); majority of revenue from enterprise ([Business Today MY, 26/08/2026](https://www.businesstoday.com.my/2026/08/26/higgsfield-secures-us400-million-series-b-at-us5-4-billion-valuation/)) |
| Runway | Text/image to video | Shot selection and edit | Gen-4.5 | Runway API; OpenRouter lists Gen-4.5 at US$0.12 per second, 720p, 2–10 s ([OpenRouter](https://openrouter.ai/runway/gen-4.5-20260729)) | Gen-4.5 launched December 2025 ([eWeek, 02/12/2025](https://www.eweek.com/news/runway-ai-video-model/)); no Gen-5 found |
| Google Veo / Gemini Omni | Video with native audio; Omni adds editing by conversation | Review | Veo 3.1 (Standard, Fast and Lite); Gemini Omni Flash `gemini-omni-1.1-flash` ([Gemini API docs](https://ai.google.dev/gemini-api/docs/omni.md.txt), undated) | Gemini API and Vertex. Veo 3.1 Standard is US$0.40/s and Fast US$0.10–0.30/s ([Finout, 2026](https://www.finout.io/blog/gemini-pricing-in-2026)) **(third-party; confirm on Google's pricing page)** | Gemini Omni launched at I/O, 19–20/05/2026 ([wwwhatsnew, 20/05/2026](https://wwwhatsnew.com/2026/05/20/gemini-omni-flash-generacion-video-ia-disponible/)); Veo 4 not found |
| OpenAI Sora | Retired | — | Sora 2 / 2 Pro | **Removed from the API 24/09/2026** ([OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)) | App closed after the 24/03/2026 announcement ([Axios, 24/03/2026](https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app)) |
| Kling (Kuaishou) | Video up to 4K and 15 s; multi-shot storyboard; native audio | Review | Kling 3.0, released 05/02/2026 ([Apiframe guide](https://apiframe.ai/guides/kling-3-0-guide)) **(reseller source)** | Official API (rollout details unclear) plus fal.ai, PiAPI and others | Pricing figures come from resellers only |
| Pika | Short video effects | — | Pika 2.1 reportedly current **(low-quality sources)** | — | No credible 2026 news found |
| HeyGen | Avatar video up to 30 min, translation, live streaming avatars | Script and approval | Avatar III/IV/V; Image N ([HeyGen blog, updated 20/10/2026](https://www.heygen.com/blog/heygen-june-2026-release)) | Avatar Realtime API, Cinematic Avatar API, HyperFrames MCP connector for Claude, cloud rendering for pipelines (same source) | Claims US$200M ARR (same source, vendor claim) |
| Synthesia | Avatar training and communications video; interactive agents | Script | Not named | API (not researched here) | US$200M Series E at US$4B, 26/01/2026 ([Synthesia](https://www.synthesia.io/post/series-e-200-million-4-billion-valuation-future-work)); focus is L&D, so most relevant to CARSI |
| Captions → Mirage | Short-form editing; Mirage Studio ad production | Review | Own multimodal models | — | US$75M from General Catalyst, March 2026 ([Dealroom, 03/2026](https://dealroom.co/news/126998-mirage-raises-75m-to-build-ai-video-models-and-crack-asian-markets/)); rebrand in 2025 ([TechCrunch, 04/09/2025](https://techcrunch.com/2025/09/04/captions-rebrands-as-mirage-expands-beyond-creator-tools-to-ai-video-research)) |
| Arcads | AI-actor UGC-style ads | Script, approval, disclosure | Not stated | API and MCP; API needs a custom offer ([Atlas Cloud](https://www.atlascloud.ai/tr/blog/tips/arcads-pricing)) **(third-party)** | US$16M seed, December 2025 ([ToolJunction](https://www.tooljunction.io/ai-tools/arcads/company)) **(single source)** |
| Creatify | AdMax end-to-end video ad agent: inspiration, production, testing, analytics | Budget and approval | Not stated | REST API and MCP ([Creatify MCP page](https://creatify.ai/es/features/mcp)) | US$15.5M Series A, May 2025 ([Business Wire, 28/05/2025](https://www.businesswire.com/news/home/20250528506486/en/Creatify-Crosses-$9M-ARR-Raises-$15.5M-Series-A-to-Launch-the-First-End-to-End-AI-Ad-Agent-for-Video)); "Creatify Agent 18/05/2026" is **UNVERIFIED** |
| Artlist (Studio, AI Toolkit) | Shot-by-shot AI production with licensed music, SFX and stock | Direction | Artlist Original 1.0 plus third-party models ([Newsshooter, 23/01/2026](https://www.newsshooter.com/2026/01/23/artlist-ai-video-ecosystem/)) | Artlist MCP is configured on this machine but not authorised in this session | Artlist Studio launched 20/04/2026; US$300M ARR claimed ([The Wise Marketer, 04/2026](https://thewisemarketer.com/artlist-hits-300m-arr-unveils-artlist-studio-for-ai-powered-video-production/)) |

**Notes**

- **Sora is the cautionary tale.** It was a frontier model with an API, and it was gone within about 12 months of the Sora 2 launch. Any Synthex video agent should call models through an abstraction (fal.ai-style aggregators, Higgsfield, or direct Gemini and Runway APIs) so a model can be swapped without rewriting the agent.
- **HeyGen** has moved closest to being infrastructure for agents. It offers MCP in Claude, a Cursor plugin, cloud rendering for CI/scheduled pipelines and real-time avatar APIs ([HeyGen, 20/10/2026](https://www.heygen.com/blog/heygen-june-2026-release)). For explainer and testimonial-style content, Synthex should call HeyGen rather than build avatars.
- **Adobe Firefly is a hub for third-party models.** Reported partner models include Nano Banana 2, Veo 3.1, Runway Gen-4.5 and Kling 2.5 Turbo ([FutureFive, 2026](https://futurefive.com.au/story/adobe-unveils-new-firefly-app-with-expanded-ai-content-tools)) **(app listing; API exposure UNVERIFIED)**.
- **AI-actor UGC (Arcads, Creatify).** Synthetic people endorsing real services raise disclosure and consumer-law risk in Australia (ACCC misleading-conduct principles; not researched here, **UNVERIFIED** for 2026 guidance). This is especially sensitive for restoration and insurance-adjacent work. Use with caution.

---

## 3. Social and content automation

| Product | Automates | Needs a human | API / integration for Synthex | 2026 notes |
|---|---|---|---|---|
| Blotato | Publishing and scheduling on 9 platforms, analytics on 8; comment replies and Instagram/Facebook DMs ([Blotato API page](https://www.blotato.com/social-media-api), undated) | Content strategy | REST API plus MCP, included on paid plans; caps such as 50 Instagram posts per account per day (same source) | Comments and messaging API, August 2026 ([TechIntelPro](https://techintelpro.com/news/marketing/ai/blotato-expands-social-media-api-with-comments-and-messaging)) |
| Hootsuite | OwlyGPT drafts, tone and alt text; Talkwalker listening ([Hootsuite what's new, 27/01/2026](https://hootsuite.com/whats-new/owlygpt-in-create)) | Approval | "Social OS / Wisdom agent with MCP connectors" is **UNVERIFIED** (third-party roundup only) | — |
| Buffer | Scheduling and an AI assistant | Approval | Public API, MCP and CLI reportedly shipped 27/05/2026 per a competitor page that also contradicts itself ([Socialync](https://www.socialync.io/mcp-server/buffer)), so **UNVERIFIED**; Zapier MCP connector exists ([Zapier](https://zapier.com/mcp/buffer)) | No official 2026 announcement found |
| Sprout Social | Trellis agent across listening, publishing, inbox and reporting; Trellis Studio for recurring skill templates ([Sprout press](https://sproutsocial.com/insights/press/now-generally-available-sprout-socials-ai-agent-trellis-is-helping-reshape-how-social-teams-prove-their-value/), mid-2026) | Strategy and escalations | Sprout API (not researched here) | Trellis on all plans from July 2026; Gartner MQ Visionary, 10/07/2026 (Sprout press, vendor claim) |
| Later | Scheduling, creator and influencer tools | — | No public MCP as at July 2026 ([PostEverywhere, 07/2026](https://posteverywhere.ai/blog/social-media-mcp-servers)) **(single source)** | No 2026 AI announcements found |
| Metricool | Scheduling, analytics, MetriLAB AI | — | Hosted MCP (reportedly on all plans) and REST API on Advanced or Custom plans ([Scalekit](https://www.scalekit.com/blog/metricool-mcp-vs-api)) **(third-party)**; [Metricool MCP guide](https://metricool.com/mcps-for-marketing/) | — |
| Ocoya | AI copy and scheduling | — | API not found | Changelog last updated 03/2026 ([aitoolsatlas](https://aitoolsatlas.ai/tools/ocoya/changelog)) |
| Predis.ai | Prompt or product URL to ads, videos, captions and scheduled posts | — | REST API with webhooks plus JS SDK ([yespress profile](https://yespress.io/products/predis-ai.md)) **(single third-party source)** | — |
| OpusClip | Long video to clips; Agent Opus turns topic, link or script into video | Selecting clips | Clip API (Pro beta, Business) and MCP at `api.opus.pro/api/mcp` ([OpusClip docs](https://help.opus.pro/api-reference/agent-setup), undated) | Agent Opus launched August 2025 ([ezugc review](https://www.ezugc.ai/review/opus-clip)) **(single source)** |

**Notes**

- **Publishing is solved infrastructure.** Blotato (built for agents), Metricool MCP and the native platform APIs all cover it, so Synthex should never rebuild schedulers. The thing to own is the per-brand editorial calendar and approval state that sits above them.
- **Sprout Trellis** is the best benchmark for social intelligence: listening turned into actions and reports in minutes. Its customer claims are vendor press-release claims ([Sprout press](https://sproutsocial.com/insights/press/now-generally-available-sprout-socials-ai-agent-trellis-is-helping-reshape-how-social-teams-prove-their-value/)).
- **OpusClip** is a cheap repurposing engine for CARSI course video and webinars, using MCP or API through the agent.

---

## 4. AI SEO, AEO and GEO (answer-engine visibility)

| Product | Automates | Needs a human | API / integration | 2026 notes |
|---|---|---|---|---|
| Profound | Visibility tracking; AI Marketer agent deploys sub-agents; Aim always-on action agent; Ads Studio for AI-search ads ([CMSWire, 15/09/2026](https://www.cmswire.com/digital-experience/profound-nabs-180m-to-scale-ai-marketing-platform/)) | Publishing decisions | API not mentioned in the coverage | US$96M Series C at US$1B ([Fortune, 24/02/2026](https://fortune.com/2026/02/24/exclusive-as-ai-threatens-search-profound-raises-96-million-to-help-brands-stay-visible)); US$180M Series D at US$1.8B (CMSWire, above) |
| Ahrefs Brand Radar | Brand mentions across AI engines, including Grok, AI Overviews and AI Mode; cited-pages report with AI traffic | Interpretation | Ahrefs API; new endpoint counting AI responses that cite a page; brand filter ([Ahrefs ES, 16/09/2026](https://ahrefs.com/es/blog/novedades-julio-agosto-2026/)) **(single source for API detail)** | Grok added 24/04/2026 ([Ahrefs, 04/2026](https://ahrefs.com/blog/new-features-apr-2026/)); prompt-based AI Mode index ([Ahrefs, 05/2026](https://ahrefs.com/blog/new-features-may-2026/)) |
| Semrush (now Adobe) | AI Visibility Toolkit (smaller teams) and Enterprise AIO: mentions, sentiment, competitor benchmarks, content gaps ([Semrush blog](https://www.semrush.com/blog/best-ai-visibility-tools/), 2026) | Interpretation | Semrush API; folding into Adobe LLM Optimizer and AEM ([Shopifreaks](https://www.shopifreaks.com/adobe-acquires-semrush-to-extend-brand-visibility-into-ai-search-and-agentic-discovery-within-cx-enterprise/)) | Acquisition closed April 2026 ([DesignRush, 28/04/2026](https://news.designrush.com/adobe-completes-semrush-acquisition-ai-search-visibility)) |
| Surfer | Content optimisation; AI tracker as a paid add-on | Writing quality | — | Review-sourced only ([eesel, 2026](https://eesel.ai/blog/best-ai-seo-content-generator-software)) |
| Writesonic GEO | Tracks AI engines (including Copilot and Claude) and links that tracking to content production | — | — | Comparison article ([Search Influence, 07/2026](https://www.searchinfluence.com/blog/se-ranking-vs-writesonic-geo-ai-seo-tool-comparison/)) |
| AthenaHQ | Monitoring, prompt volume, content agents (enterprise tier) | Agents "still maturing; requires human oversight" ([Rankability, 2026](https://www.rankability.com/blog/athenahq-ai-review/)) | — | Last confirmed funding is a US$2.2M seed, June 2025 ([KMWorld](https://www.kmworld.com/Articles/News/News/Athena-launches-from-stealth-promoting-%E2%80%98the-worlds-fastest-generative-engine-optimization-platform-170485.aspx)) |
| Peec AI | How brands appear in ChatGPT, Perplexity and Gemini answers: sources, sentiment, ranking factors | Action | — | US$21M Series A, 18/11/2025 ([Pulse 2.0](https://pulse2.com/peec-ai-21-million-series-a-raised-to-expand-its-ai-search-marketing-platform)); a June 2026 raise is reported by Sifted but the page was blocked to me (**UNVERIFIED** amount) |

**Notes**

- The category has split into **trackers** (Peec, Ahrefs, Semrush) and **trackers plus action agents** (Profound Aim and AI Marketer, Writesonic, AthenaHQ, the Jasper Optimization Agent). The action half (finding gaps, writing citation-worthy pages, adding schema, getting third-party mentions) is exactly what Synthex's SEO agent should do. The tracking half is cheaper to rent.
- Prompt panels are large: Ahrefs reports 30M prompts per platform (Ahrefs ES, above), and Semrush reports 261M–289M+ LLM prompts **(figures conflict between sources)**. Synthex cannot replicate panels at that scale. It can replicate **targeted prompt tracking** for its own brands' Australian service queries (for example "water damage restoration Brisbane") by calling the model APIs directly.

---

## 5. "AI agency" services and agentic marketing teams

| Player | What it is | Autonomy | 2026 status |
|---|---|---|---|
| Jasper agents | Marketing agent suite plus IQ brand layer | Configured agents with opt-in research ([Jasper, 04/02/2026](https://jasper.ai/blog/january-2026-product-update)) | Optimisation, GEO and Translation agents |
| Copy.ai → Fullcast | GTM workflows (prospecting, content, deal coaching) | Workflow automation | Acquired by Fullcast 15/10/2025 ([Fullcast](https://www.fullcast.com/content/fullcast-announces-the-acquisition-of-copy-ai/)); being rebranded "Fullcast Propel" ([Dealroom](https://app.dealroom.co/news/note/copy-ai-acquired-by-fullcast)) |
| Relevance AI (Sydney/SF) | No-code multi-agent "AI workforce" builder | Builder; humans design the agents | US$24M Series B, May 2025 ([TechCrunch, 06/05/2025](https://techcrunch.com/2025/05/06/relevance-ai-raises-24m-series-b-to-help-anyone-build-teams-of-ai-agents/)); no 2026 round found |
| 11x | AI SDR agents | Outbound sales | Last confirmed round is a ~US$50M Series B ([TechCrunch, 30/09/2024](https://www.techcrunch.com/2024/09/30/11x-ai-a-developer-of-ai-sales-reps-has-raised-50m-series-b-led-by-a16z-sources-say)) **[pre-2025]**; no 2026 news found |
| Artisan (Ava) | AI BDR agent | Outbound sales; early churn and hallucination issues admitted ([TechCrunch, 09/04/2025](https://techcrunch.com/2025/04/09/artisan-the-stop-hiring-humans-ai-agent-startup-raises-25m-and-is-still-hiring-humans)) | US$25M Series A, April 2025 |
| Epiminds (Lucy) | 20+ agents for reporting, bidding, budgets, audits and creative analysis for performance marketing | Agency-style performance ops | US$6.6M, Lightspeed, October 2025 ([Vestbee](https://vestbee.com/blog/articles/epiminds-secures-6-6-m)) |
| Polsia | AI agents that run whole small businesses | General, not marketing-specific | US$30M at US$250M, 22/05/2026 ([Noqta](https://noqta.tn/en/news/polsia-ai-autonomous-company-30m-funding-2026)) **(single source)** |
| MAI; Superscale; MarkeTeam.ai | "Autonomous growth" and virtual marketing teams | Claims full autonomy | 2025 rounds of US$25M (tracker figure), US$5M ([tech.eu, 18/06/2025](https://tech.eu/2025/06/18/superscale-ai-secures-5m-pre-seed-to-build-the-future-of-autonomous-marketing/)) and US$3M respectively; no audited outcomes found |
| Platform-native agents | Salesforce Marketing Goals Agent; HubSpot Marketing Studio; Google Ask Advisor; Meta business AI | Bounded by the platform | See section 1 |

**Notes**

- Context for the category: sales, marketing and CRM startups had raised about US$3.7B globally in 2026 by 08/05/2026 (Crunchbase via [PPC Land](https://ppc.land/ai-sales-and-marketing-startups-raised-3-7b-globally-in-2026/)).
- Gartner published its first Emerging Market Quadrant for AI Agents for Marketing in 2026 (Writer press claim, [SiliconANGLE, 13/08/2026](https://siliconangle.com/2026/08/13/writer-launches-major-agentic-ai-improvements-palmyra-x6-flagship-model/)), so analysts now treat this as a category.
- None of the startups above publishes independent, audited evidence of autonomous multi-channel results. The honest bar for Synthex is to beat its own human-run baseline on Unite's brands, not a competitor's marketing page.

---

## Build, buy or call — by marketing function

"Call" means use the vendor's API or MCP from a Synthex agent. "Replicate" means build it inside Synthex because it is the agency's core value or no adequate API exists. "Ignore" means not worth integrating for Unite's businesses now.

| Function | Decision | Call / replicate / ignore and one-line reason |
|---|---|---|
| Brand knowledge and rules per business | **Replicate** | This is Synthex's core asset (the equivalent of Typeface Arc Graph or Jasper IQ); it must hold brand rules for RestoreAssist, CARSI, cleaning and CRM brands, which no vendor knows. |
| Strategy, briefs, campaign planning | **Replicate** | This is the agency layer itself; vendor planning agents (Marketing Goals Agent, Ask Advisor) only plan inside their own channel. |
| Copywriting (web, email, social, ads) | **Replicate** on frontier LLM APIs | Jasper and Writer wrap the same class of models; calling Claude, Gemini or GPT directly with Synthex brand context avoids a margin layer. |
| Paid social creative and delivery (Meta) | **Call** the Meta Marketing API and ads MCP; use Advantage+ creative | Meta's in-platform video-from-static and optimisation use auction data Synthex cannot see. |
| Paid search and PMax (Google) | **Call** the Google Ads API and Asset Studio | Same reason; Gemini-generated assets are tested against live performance inside Google. |
| Static design and templates | **Call** the Canva Connect API, Autofill and AI Connector | Brand templates plus autofill cover most social and print assets; needs Canva Enterprise ([Canva docs](https://www.canva.dev/docs/apps/rest-apis/autofill-guide/)). |
| Image generation | **Call** model APIs (Gemini image, Firefly) | A commodity; keep it model-agnostic. |
| Generative B-roll and video | **Call** through an abstraction (Higgsfield, Gemini Veo/Omni, Runway, Kling via an aggregator) | The Sora shutdown shows single-model lock-in is a real risk. |
| Avatar and explainer video | **Call** HeyGen (API and MCP); Synthesia for CARSI learning content | Mature APIs; building avatars is pointless. |
| AI-actor UGC ads (Arcads, Creatify) | **Ignore for now** | Disclosure and trust risk for restoration and insurance-adjacent brands outweighs the volume benefit; revisit after legal review. |
| Clip repurposing | **Call** the OpusClip API or MCP | A cheap way to turn CARSI and webinar footage into shorts. |
| Social publishing, comments and DMs | **Call** Blotato (agent-first) or the native platform APIs | Solved infrastructure; Synthex owns the calendar and approval state above it. |
| Social listening and reporting | **Call** Sprout or Hootsuite only if already licensed; otherwise **replicate light** | For a few local brands, platform analytics plus LLM summaries are probably enough (**UNVERIFIED**: needs a test against real account data). |
| SEO tracking (rank and backlinks) | **Call** the Ahrefs or Semrush API | Their datasets cannot be replicated. |
| GEO/AEO tracking | **Replicate targeted** prompt tracking via model APIs, plus **call** Ahrefs Brand Radar for breadth | Unite needs maybe hundreds of local service prompts, not a 30M-prompt panel; Profound is enterprise-scale. |
| GEO/AEO remediation (content, schema, citations) | **Replicate** | This is the actual work, and it is where Synthex adds value over trackers. |
| Email and CRM journeys | **Call** whatever CRM each business already runs | Do not rebuild journeys; Salesforce and HubSpot agents only matter if that CRM is in use. |
| Outbound SDR (11x, Artisan, Piper) | **Ignore** for marketing scope | This is sales, not marketing, and the quality track record is mixed (Artisan's admitted churn). |
| Measurement and attribution | **Replicate** a cross-channel layer; **call** platform reporting APIs | Each platform marks its own homework; Synthex needs one neutral view across brands. |
| Enterprise suites (Adobe GenStudio, Agentforce, Typeface) | **Ignore** as products; **copy the patterns** | Built for enterprise budgets and data stacks; the useful parts are brand graphs, modular production and human-in-the-loop at planning only. |

---

## What I could not verify / did not look at

- **Primary sources missing for several big claims.** I did not open Meta's own newsroom posts (I used trade press), Salesforce's June 2026 Connections release, Google's Marketing Live blog, the HubSpot UNBOUND release or Canva's AI 2.0 release text. Feature names and availability could differ from the vendors' own wording.
- **Meta's no-input automated ads.** I found no confirmation that the URL-plus-budget-only system is live as at October 2026; it is treated as a stated goal.
- **APIs I did not check in the vendors' own docs:** Firefly Services' current partner models, Higgsfield, Synthesia, Sprout, HubSpot, Profound (no API mentioned in the funding coverage), Writesonic, Surfer, Arcads and Creatify (third-party summaries only), and Kling's official API status and pricing.
- **Pricing** is mostly third-party and unconfirmed. I did not use pricing to make decisions, in line with the Synthex scope.
- **Funding gaps:** the size of Peec AI's June 2026 round (Sifted returned 403); any 2026 rounds for 11x, Artisan, Relevance AI, AthenaHQ, Arcads and Creatify (none found in my search scope, which is not proof that none happened); Pika's 2026 status (only low-quality sources).
- **Model names behind most products** (HubSpot, Salesforce, Meta, Typeface, Jasper's LLM, Higgsfield's model mix) are not stated by the vendors in the sources I read.
- **Not looked at:** Australian regulatory guidance on AI-generated ads and synthetic testimonials (ACCC/AANA), Microsoft Advertising and Copilot ad tooling, LinkedIn and TikTok native AI ad tools, ElevenLabs and voice, Seedance (ByteDance), Midjourney, and the fal.ai/Replicate aggregator terms.
- **Not tested:** no API in this document was called. "Call" decisions rest on documentation and press, not on observed behaviour or quota limits. Each needs a live probe before Synthex depends on it.
- **Already configured but not authorised in this session:** Higgsfield, HeyGen, Artlist, Canva and Ahrefs MCP servers need authorisation before Synthex agents can use them from here.

## Related

[[synthex-intel-00-hub]] · [[synthex-intel-01-synthex-as-built]] · [[synthex-intel-02-agency-groups]] · [[synthex-intel-04-automation-stacks]] · [[synthex-intel-05-llm-vendor-docs-2026-10]] · [[synthex-intel-06-trends-and-signals]] · [[synthex]]
