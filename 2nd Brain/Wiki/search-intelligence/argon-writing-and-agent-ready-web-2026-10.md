---
type: wiki
title: Argon writing and the agent-ready web — what to actually follow (Oct 2026)
description: Greg Isenberg's Gemini 4 Argon video decoded (voice-skill writing method, references for creative, plan/subagents/goal/learn) and checked against Google's own AI-search and agent-friendly-site guidance — there is no "Argon style for Google"; write people-first non-commodity content in your own voice and build sites agents can read and act on
updated: 2026-10-16
tags: [synthex, ree, writing, gemini-argon, aeo, geo, agentic-web, seo]
---

# Argon writing and the agent-ready web — what to actually follow (Oct 2026)

Source: [[greg-isenberg-gemini-4-argon-transcript-2026-10-16|Greg Isenberg — Make cool things with AI that people buy (Gemini 4 Argon)]] (Google-sponsored; full transcript in `Sources/Completed/2026-10-16-greg-isenberg-gemini-4-argon/`). Related: [[ree-platform-facts-2025-2026]], [[ree-content-playbook-2026-10]], [[seo-jesus-doctrine]], [[zanet-design-doctrine]].

Tags: `[VERIFIED]` = official page re-opened 16/10/2026; `[CREATOR]` = Greg's claim or experience (a lead, not proof); `[INFERENCE]` = our judgement.

## The answer, up front

**There is no "Argon writing style designed for Google" to copy.** Greg never says that. His point is that Argon is, in his week of testing, the best frontier model for *writing* once you teach it **your own voice** as a skill `[CREATOR]`. Google says the opposite of "write a special way for AI": "You don't need to write in a specific way just for generative AI search" `[VERIFIED: developers.google.com/search/docs/fundamentals/ai-optimization-guide, updated 10/07/2026]`. Google does not reward text because a Gemini model wrote it; AI-assisted content must meet Search Essentials and the spam policies, and mass generation without added value is scaled content abuse `[VERIFIED]`.

So the rule for everything Google or Bing will read (scripts, blogs, articles, listicles, schema): **use Argon (or any frontier model) as the writer, trained on our real voice and our real job evidence; publish non-commodity, people-first content with a clear technical structure.**

## What Greg actually teaches `[CREATOR]`

1. **Voice skill in one step.** Prompt: research everything about how I write (X, newsletters, YouTube), internalise it into a skill, then I'll test you with a topic. Argon produced a package: `SKILL.md` (core voice operating system, sentence-rhythm rules, mental models, structures), `voice-and-lexicon.md` (signature vocabulary, coined phrases), and verbatim samples + templates. He rated the output about 9.2/10, like a head of content. Better: run it with **subagents** in parallel. No public writing? Upload what you have written.
2. **References for creative.** Argon "needs good references for good creative"; without them his first site was "brutal". With references plus taste it rebuilt a 40,000-hour website as an interactive one. Don't outsource creative judgement.
3. **"Why build a normal website in an Argon age?"** Interactive, game-like sites stand out and get shared; the limit is imagination, not the model.
4. **Vibe manufacturing.** Customisers that output STL files for 3D printing (own printer or a print-on-demand API), e.g. an embeddable Shopify widget; niche SKUs; sell it as a service to other stores.
5. **Boring micro-SaaS.** Find recurring boring problems (G2, Capterra, Reddit complaints), ship a free focused tool first, then paid tools; his demo prompt was a **commercial-cleaning quote builder** (site-visit notes → reviewed price proposal) with "don't deploy, give an honest list of what remains unfinished".
6. **Six techniques:** `/plan` before edits; `/subagents` for parallel research and checks; `/goal` with a reference image for quality; `/browser` to test the real user journey; `/learn` to turn corrections into reusable rules or skills; reasoning **high** by default (start on medium to learn).
7. **Commercial notes:** Antigravity harness lags others; Google AI Ultra (US$100/month as he states) includes Antigravity app/CLI; Pro does not. Verify current AU pricing before buying — the founder's rule is no new spend without approval.

## What Google says matters for AI search `[VERIFIED: ai-optimization-guide]`

- AI Overviews and AI Mode are "rooted in our core Search ranking and quality systems" (retrieval-augmented generation and **query fan-out**). AEO/GEO "is still SEO".
- **Non-commodity content** wins: a unique point of view, first-hand experience, expert takes beyond common knowledge. Google's own contrast: "7 Tips for First-Time Homebuyers" (commodity) versus "Why We Waived the Inspection & Saved Money: A Look Inside the Sewer Line" (non-commodity).
- Organise for humans (paragraphs, sections, headings); add **high-quality images and video**.
- Do **not** create pages for every fan-out variation: that violates the scaled content abuse policy.
- Eligibility: indexed and snippet-eligible, and the site must be included in Search generative AI features in Search Console.
- **Things you can ignore for Google:** llms.txt and other "special" AI markup or Markdown files (harmless, but Google ignores them); "chunking"; rewriting content just for AI; inauthentic mentions; special schema (structured data is not required for AI features; keep it for rich-result eligibility where it matches the page).
- **Local and ecommerce:** Google Business Profile and Merchant Center feeds feed AI responses; **Business Agent** is a conversational brand experience on Search.
- Measure with the Search Console **Generative AI performance report**; be wary of tools claiming "internal" Google metrics.

## Agent-ready websites (2026 and beyond)

**What Google and web.dev say `[VERIFIED: web.dev/articles/ai-agent-site-ux, updated 01/04/2026]`:** agents read a site through screenshots, raw HTML/DOM and the **accessibility tree**, and the best ones combine all three.

- Use semantic HTML: `<button>` and `<a>`, not clickable `<div>`s (or give `role` and `tabindex`); link `<label for>` to inputs.
- No "ghost" transparent overlays over interactive elements; `cursor: pointer` on actionable elements; interactive elements larger than 8 square pixels.
- **Stable layouts:** the same action in the same place across pages; no shifting layouts.
- **WebMCP** (proposed standard, Chrome origin trial): declare explicit tools/tasks for agents, with confirmation for sensitive actions such as purchases. It is still changing; experiment, don't depend on it.
- **Universal Commerce Protocol (UCP)** is named by Google as an emerging protocol letting Search agents do more (`ucp.dev`; details not verified here).
- "Everything we suggest to make a site agent-ready also makes sites better for humans."

**Other engines and crawlers `[VERIFIED in ree-platform-facts-2025-2026]`:** allow the *search* bots you want cited by (OAI-SearchBot, Claude-SearchBot, PerplexityBot, Bingbot) separately from training bots (GPTBot, ClaudeBot, Google-Extended); Bing Webmaster Tools AI Performance reports citations; IndexNow notifies Bing and partners of changes; Googlebot reads only the first 2 MB of a page.

**Tension to manage `[INFERENCE]`:** Greg's "game-like" interactive sites are great for attention, but heavy motion, canvas/3D and shifting layouts are what agents (and screen readers) struggle with. For business sites keep the money pages (services, pricing, booking, contact, proof) as plain, semantic, stable HTML, and put interactive "wow" pieces on separate campaign pages or as progressive enhancement.

## How this applies to Synthex and our sites `[INFERENCE]`

1. **Voice skills per brand.** Build a voice package for Phill and each brand (CCW, CARSI, RestoreAssist, DR, NRPG) from their real writing and video transcripts: voice OS, lexicon, verbatim samples, templates. Use it in every generation; check output against `brand-voice-enforce`.
2. **Non-commodity by default.** Every page or script starts from real job evidence (photos, measurements, the technician's own explanation) — this is exactly where restoration businesses can beat commodity "7 tips" content. Fits REE D1 (real-job evidence capture) and the real-images-only rule.
3. **No fan-out page farms.** One strong page per real service/location with genuine local proof; never a page per query variant.
4. **Agent-ready checklist for every site we build:** semantic HTML and accessibility audit (Lighthouse/axe), stable booking and quote flows, server-rendered core content, accurate structured data that matches the page, GBP and (for products) Merchant Center feeds kept current, crawler policy per bot purpose, IndexNow on publish, Search Console Gen-AI report plus Bing AI Performance as the measures.
5. **Pilot WebMCP / Business Agent** only as an experiment on one site (e.g. a quote or booking tool), behind a feature flag, after the booking flow is clean.
6. **Productised idea:** Greg's cleaning-quote micro-SaaS maps directly onto CCW/CARSI audiences — a free "site visit → price proposal" tool as the free first tool in a product studio. Needs a founder decision.
7. **Argon itself:** treat as one writer model among others; trial it on one brand's voice skill against our current model with a blind side-by-side before switching. Paid tiers are a founder decision.

## Open questions

- Does Argon measurably beat our current writer on our own blind test? (unknown)
- UCP and Business Agent availability for Australian businesses — not verified.
- WebMCP browser support beyond the Chrome origin trial — not verified.
