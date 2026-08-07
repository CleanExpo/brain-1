---
type: wiki
source: "AI SEO Course for Beginners: Complete AEO Tutorial — Sam Oh / Ahrefs (YouTube uza9GX0E2mw, published 2026-06-17)"
integrated: 2026-08-08
tags: [aeo, geo, seo, ai-search, brand-radar, citations, youtube, measurement]
updated: 2026-08-08
---

# Ahrefs AEO Course — Answer Engine Optimization

AEO (answer engine optimization; synonymous with GEO/LLMO) is the practice of earning **mentions and citations** in AI-generated answers — not ranking for blue-link positions. Ahrefs' thesis: **SEO remains the foundation** (76% of AI Overview citations historically came from Google's top 10; still ~38% in recent data), but the winning metric shifts from clicks to **probabilistic brand visibility** across ChatGPT, Google AI Overviews/AI Mode, Perplexity, and Gemini. AI referral traffic is tiny (~0.25% of total traffic on average) but converts at **~23× organic search** at Ahrefs because recommendations arrive pre-qualified.

## How AI search actually works

Two information sources drive answers:

| Source | Mechanism | Your lever |
|---|---|---|
| **Training data** | Static snapshot (books, sites, YouTube transcripts) | Wide, consistent brand mentions bake you into model weights |
| **Real-time retrieval (RAG)** | Live web fetch when freshness/specificity needed | Traditional SEO — rank pages the crawler can retrieve |

**Query fan-out** is the structural shift: one prompt expands into 9–11 (up to 28+) synthetic subqueries run in parallel. You cannot keyword-target fan-out strings (95%+ have zero human search volume); instead, build **topic-wide coverage** so at least one retrieved chunk matches each sub-angle.

Citations are **probabilistic**, not positional — same prompt may cite you 3/5 times. Consensus across sources, freshness (~25.7% fresher than organic SERP citations), and authority (pages ranking in Google) increase citation probability.

## Platform divergence (optimize strategically, not uniformly)

Only **14% overlap** among top-50 cited domains across AI Overviews, ChatGPT, and Perplexity. AI Overviews ↔ AI Mode share just **13.7% citation overlap** despite ~86% answer similarity.

| Platform | Bias |
|---|---|
| **Google AI Overviews** | Authoritative sites, YouTube (~5.6% of citations), Reddit |
| **ChatGPT** | High-DR publishers (median DR 90), listicles, licensing partners |
| **Perplexity** | Most Google-aligned (~28.6% from top-10 Google pages) |
| **Google AI Mode** | YouTube-dominant; Quora 3.5× AI Overviews; more social |

Prioritize Google + ChatGPT for volume; lean into YouTube/Reddit for Overviews, editorial mentions for ChatGPT.

## Three visibility types

1. **Cited + linked** — direct traffic; easiest to measure.
2. **Mentioned, not linked** — ~72% of mentions overall; Perplexity links ~52%, AI Overviews only ~11%. Still builds training associations ("peanut butter → jelly").
3. **Invisible** — fix only what you measure.

**Branded web mentions** correlate **0.664** with AI Overview visibility — stronger than backlinks, DR, or referring domains (75K-brand study). Mentions on highly linked pages: **0.7** correlation.

## Strategy: brand gap analysis → keyword/prompt research

**Map branded entities** (company, products, metrics, people) → associate each with topics/attributes via keyword modifiers.

**Six gap dimensions** (Despina/Ahrefs framework):

1. Visibility — competitors cited, you aren't
2. Narrative — AI mispositions your brand
3. Topic — missing association with relevant queries
4. Format — no listicles, video, comparisons AI prefers
5. Web mentions — third-party lists/forums cite competitors only
6. Demand — branded search opportunities uncaptured

Prioritize each gap: **Fix** (optimize existing), **Build** (new content), **Influence** (off-site mentions).

**Keyword vetting — BID + AI filter:**

- **B**usiness potential, **I**ntent match (SERP shape), **D**ifficulty
- **AI filter:** if AI Overview fully satisfies the query, pivot from click SEO to **mention SEO**
- Tool/calculator/transactional queries still earn organic clicks (AI rarely replaces action intent)
- ~43.8% of cited pages are listicles — target "best/top/vs/review/alternative" mention gaps in Brand Radar

**Prompt research** differs from keywords: conversational, non-repeatable, fan-out-driven — optimize for **topic clusters**, not single prompts.

## Execution frameworks

**Content that gets cited:**

- Word count irrelevant (r=0.04); **freshness critical** (89.7% of ChatGPT top citations updated in 2025; 76% within 30 days)
- Formats: listicles, comparisons, original stats, how-to
- Structure: **BLUF** (bottom line upfront), **atomic sections** (each H2 stands alone), **entity-rich** prose, short declarative sentences
- **Brand-label proprietary frameworks** — LLMs flatten unnamed concepts
- Refresh **sleeper pages** (declining traffic + existing backlinks)

**Three-tier mention earning:**

| Tier | Source | Tactic |
|---|---|---|
| 1 | Editorial listicles, review sites, niche pubs, YouTube reviewers | Content Explorer: `title:"best" -brand`; filter by referring domains |
| 2 | Reddit, Quora, forums | Genuine answers in threads AI already cites; find via Brand Radar cited domains |
| 3 | Owned properties (YouTube, podcast, LinkedIn, secondary domains) | Additional indexed training examples |

**YouTube:** strongest single factor for ChatGPT visibility (r=0.737); target **search hits** (keywords YouTube ranks in Google top 3), not viral hits. Checklist: keyword in title, description summary, timestamps/chapters, spoken keyword in audio, match ranking format.

**Technical gates:**

- Unblock **GPTBot, ClaudeBot, Google-Extended, OAI-SearchBot** in robots.txt (Cloudflare AI-block default catches many sites; ~5.9% of sites block GPTBot)
- **SSR** for JS-heavy sites (ChatGPT crawler doesn't render JS)
- Page speed matters more in live retrieval than traditional crawl
- Clean H1→H2→H3 hierarchy; schema helpful but unproven for AEO specifically
- Redirect **AI-hallucinated 404 URLs** (2.87× more common from AI than Google search)

## Measurement stack

1. **AI referral traffic** — GA4 custom channel (chatgpt.com, perplexity, gemini.google.com, copilot, claude.ai); undercounts due to stripped referrers on some surfaces
2. **Bot analytics** — which pages citation bots hit repeatedly (Cloudflare + Ahrefs Bot Analytics)
3. **Self-reported attribution** — "How did you hear about us?" captures brand searches after unlinked mentions

Monthly: AI share of voice, new citing domains, topic coverage, mention sentiment. Quarterly: competitive re-audit.

**Misinformation risk:** planted fake sources repeated 37–39% by Gemini/Perplexity; counter with specific official FAQs, numbers, dates on your site.

## Weekly action plan (minimum viable AEO)

1. Check robots.txt AI bot access (~5 min)
2. Set up AI analytics + signup attribution question
3. Refresh top 5–10 pages meaningfully
4. Run Brand Radar gap analysis baseline
5. Identify top 10 mention-earning targets

## Estate relevance

- **[[synthex-seo-aeo-geo-master-generator-2026-05-18]]** — operationalizes citation eligibility, crawl/index gates, and republish loops; this course supplies the **demand-side** playbook (mentions, fan-out topic coverage, platform-specific prioritization).
- **[[marketing-brain-system]]** — keyword workbook + PAA mine feeds topic-gap and listicle-target lists; add Brand-Radar-style mention-gap pass as a seventh pipeline step.
- **[[ccw]]** / **[[restore-assist]]** — local service businesses need mention SEO on "best [service] [city]" listicles and Reddit/forum threads, not just map-pack clicks.
- **[[marketing-agency-blueprint-2026]]** / **[[industry-association-vision-2026]]** — member-services tier can productize gap analysis + mention earning as a recurring deliverable; AI conversion quality supports premium CPQL narrative in sales pitch.
- **[[seo-linkable-assets]]** — calculators/tools escape the AI-filter trap (action intent queries AI can't satisfy).

## Related

- [[synthex-seo-aeo-geo-master-generator-2026-05-18]]
- [[marketing-brain-system]]
- [[marketing-agency-blueprint-2026]]
- [[claude-marketing-full-course-mesarich-2026-07-08b-ingest]]
- [[geo-optimization]]
- [[seo-linkable-assets]]
- [[ccw]]
- [[restore-assist]]
- [[semrush-api]]
