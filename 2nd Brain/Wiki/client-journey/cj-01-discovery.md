---
title: "CJ-01 — Discovery"
type: framework
stage: "01"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-01 — Discovery

Purpose: make a prospective client (an Australian small or mid-size business owner) find Unite Group's agency at the moment they are asking "who can fix my website / my Google ranking / my social / my YouTube?", wherever they ask it: Google search, Google Maps and the Business Profile, AI answer engines (ChatGPT search, Perplexity, Google AI Overviews and AI Mode, Gemini, Copilot), a referral, an ad, a social post or a piece of content. The strongest discovery asset is a free, instant, honest check of the prospect's own business (website, Google and AI visibility) that proves value before any conversation. "Done" for the client: they have found Unite Group, seen a short personalised result about their own business on their phone, and have one obvious next action (talk to us now, by voice or chat, which hands into CJ-02). "Done" for Unite Group: the visit, its source and any consented contact details are recorded in Nexus with the free-check result attached, so CJ-02 does not ask again.

## What it looks like

1. **Found.** The owner searches Google ("website redesign Brisbane", "why is my site not on ChatGPT"), asks ChatGPT/Perplexity "who are good AI marketing agencies in Australia", sees a Google Business Profile in Maps, clicks a referral link from an existing client, or taps an ad or social post. Each entry point lands on a page that answers that exact question in plain AU English, with the answer in the first two lines (answer-engine friendly).
2. **Free check, no form first.** On the phone the page shows one field: "Your website or business name". The owner types it (or says it, using the device's dictation). No email is asked yet.
3. **Instant result, on their phone, in under about 60 seconds.** A one-screen scorecard for their business, service-agnostic: website speed and mobile health (Lighthouse), basic SEO (titles, indexability, broken links), Google Business Profile presence, and "what AI assistants say about you" (is the business mentioned or cited by ChatGPT/Perplexity/AI Overviews for two or three plain queries in their suburb and trade). Each line is green/amber/red with one sentence of why. Service flavour: for website redesign, show their homepage on mobile and the three worst issues; for SEO, the AI/Google visibility lines lead; for social/YouTube, show channel presence and posting recency from public data.
4. **Honest labels.** Any check that could not run shows "Could not check" (never a green tick). Results are labelled as a snapshot with date (DD/MM/YYYY).
5. **One next action.** "Want us to walk you through this? Talk now" (tap-to-talk voice or chat, which starts CJ-02 with the scorecard already loaded), plus "Email me the full report", which asks for email and consent at that point.
6. **Referral path.** A referral link carries the referrer's code; the landing greets "Recommended by [business name]" (only if the referrer agreed), and the referral is recorded for later reward handling by a human.
7. **Unite Group's own visibility loop (behind the scenes).** Weekly, the system asks the main AI engines a fixed set of buyer questions ("best AI marketing agency for tradies in Australia", etc.) and records whether Unite Group is mentioned and cited, then drafts content fixes for an operator to approve.

## How to build it

**Components (Nexus side, public, unauthenticated):**
- **Landing pages per intent** (service x location x question), server-rendered text, FAQ blocks with schema.org markup, fast on mobile. Generated from a template, reviewed by a human before publishing (publishing is Unite Group speaking in public).
- **Free-check service** (`POST /free-check` with URL or business name): fan-out workers.
  - Lighthouse run on the homepage plus up to N pages (Lighthouse / Unlighthouse), mobile profile.
  - Crawl-light SEO checks (status codes, titles, meta, robots.txt, sitemap, whether OAI-SearchBot and Googlebot are allowed).
  - Google Business Profile lookup via Places data (presence, category, review count/rating).
  - AI-visibility probe: run 3–5 templated questions against AI engines' APIs (with web search on) and record mention/citation of the business domain. Use an open-source tracker engine (see candidates) or own code; cache per domain for 24 hours to cap cost.
  - Each worker returns `{status: ok | failed | not_run, evidence, checked_at}`; the scorecard renders `failed`/`not_run` as "Could not check", never as pass.
- **Scorecard renderer**: one mobile screen, plus a shareable private link (unguessable token, expires).
- **Consent capture**: email/phone only when the client asks for the report or a callback; express consent recorded with timestamp and wording shown (Spam Act 2003 requires consent, sender identification and an unsubscribe for commercial electronic messages; ACMA page not reachable in this run, so re-check before launch).
- **Attribution**: first-touch source (utm, referrer, referral code, "AI engine" when the referrer is chatgpt.com / perplexity.ai) stored on the lead.
- **Own AI-visibility monitor** for Unite Group's domain: scheduled job, fixed prompt set, results table, weekly diff to operator. Optional `llms.txt` on Unite Group's site (cheap, but Google states no AI text files are needed, so it is not a priority).

**Data written (Nexus):** `visit` (source, landing, timestamp), `free_check` (domain, per-check status/evidence, cost), `lead` (only if contact given: name, email/phone, consent record, referral code), `ai_visibility_run` (engine, prompt, mentioned, cited_urls, date).

**Events out:** `discovery.free_check.completed` (to CJ-02 so the conversation opens with the result), `discovery.lead.created`, `discovery.referral.attributed`, `visibility.weekly_report.ready` (to operator).

**Which AI does what:** a small fast model writes the one-sentence explanations from structured check results (it must not invent findings; it only explains fields it is given); AI engines are probed, not trusted, and their answers are stored verbatim as evidence; a larger model drafts content fixes for Unite Group's own pages, which a human approves.

**Failure states:** target site blocks crawlers or times out -> "Could not check" with reason; AI engine API error or rate limit -> "Could not check AI visibility today"; Places lookup ambiguous -> ask the owner to pick their business from up to 3 matches; abuse (bulk checks of competitors) -> rate-limit per IP and per domain; cost guard -> daily spend cap on probe APIs, after which the AI line shows "Not run" rather than a stale or fake result.

**Imagery:** any visuals on landing pages or ads come from Unite Group's or the client's owned real photos (Synthex grounded pipeline); a stock-image or AI-invented "hero" conflicts with the real-images rule.

## Who already does it

- **HubSpot AI Search Grader** — free one-time check of what AI assistants say about a brand, scored out of 100 from company name, location, product and industry; copy the "what AI says about you" line as a free-check component — https://www.hubspot.com/ai-search-grader [VERIFIED]
- **HubSpot Website Grader** — the classic free website grader lead magnet for speed and SEO; copy the single-URL entry and instant score. Only the page title rendered in this run, so behaviour details are not confirmed — https://website.grader.com/ [UNCONFIRMED]
- **Semrush free tools** — a large catalogue of no-sign-up checkers including AI Search Visibility and AI Overviews Visibility checkers plus GBP helpers; copy "no sign-up first, account later" — https://www.semrush.com/free-tools/ [VERIFIED]
- **Ubersuggest (Neil Patel)** — free keyword and site-audit tool used as the funnel into an agency; copy the agency-behind-a-free-tool model. Page returned 403 in this run — https://neilpatel.com/ubersuggest/ [UNCONFIRMED]
- **Insites (white-label audit widget)** — agencies embed a branded audit; the prospect enters a URL, the report is emailed and the sales team gets the lead with results attached; copy "lead arrives with the audit attached" — https://insites.com/blog/how-agencies-use-a-free-white-label-seo-audit-tool-to-generate-leads-on-autopilot/ [VERIFIED]
- **Profound** — AI-search visibility platform that tracks what people ask AI tools and how AI describes a brand, with an AI agent drafting content for human approval; copy "draft fixes, human approves" for Unite Group's own visibility loop — https://www.tryprofound.com/ [VERIFIED]
- **Otterly.AI** — monitors brand mentions and website citations across ChatGPT, Google AI Overviews, AI Mode, Gemini, Perplexity, Copilot; copy the engine list for the probe — https://otterly.ai/ [VERIFIED]
- **Peec AI** — AI-search analytics for marketing teams: visibility, competitor benchmarks across ChatGPT, Perplexity, Gemini; copy competitor benchmarking in the scorecard — https://peec.ai/ [VERIFIED]
- **Google Search Central (AI features guidance)** — states there are no extra requirements or special files to appear in AI Overviews/AI Mode; standard SEO fundamentals apply. Implication: do not sell llms.txt as an AI-ranking fix — https://developers.google.com/search/docs/appearance/ai-features [VERIFIED]
- **OpenAI OAI-SearchBot** — sites must allow OAI-SearchBot in robots.txt to appear in ChatGPT search answers; copy as a free-check line ("Is ChatGPT allowed to read your site?") — https://developers.openai.com/api/docs/bots [VERIFIED]
- **Google Business Profile local ranking** — local results rank on relevance, distance and prominence (reviews, links); you cannot pay for better local ranking; copy as the GBP section of the scorecard — https://support.google.com/business/answer/7091 [VERIFIED]

## Open-source candidates

- **GoogleChrome/lighthouse** — the audit engine for speed, mobile, accessibility, SEO basics in the free check — Apache-2.0, 30,923 stars, last push 2026-10-21 — https://github.com/GoogleChrome/lighthouse [VERIFIED]
- **harlan-zw/unlighthouse** — runs Lighthouse across a whole site with one dashboard; good for the deeper emailed report — MIT, 4,902 stars, last push 2026-10-21 — https://github.com/harlan-zw/unlighthouse [VERIFIED]
- **sethblack/python-seo-analyzer** — crawl-based technical SEO warnings — licence NOASSERTION on GitHub (risk: confirm the actual licence file before use), 1,485 stars, last push 2026-10-08 — https://github.com/sethblack/python-seo-analyzer [VERIFIED]
- **AnswerDotAI/llms-txt** — the llms.txt spec and tooling; low priority given Google's guidance — Apache-2.0, 2,665 stars, last push 2026-09-24 — https://github.com/AnswerDotAI/llms-txt [VERIFIED]
- **limelit-co/open** — self-hosted AI visibility tracker (single Go binary, SQLite, MCP-first, bring your own keys); fits Unite Group's own weekly monitor — Apache-2.0, 218 stars, last push 2026-10-20 — https://github.com/limelit-co/open [VERIFIED]
- **oneglanse/oneglanse** — tracks mentions/citations through real product UIs incl. Google AI Overview; UI scraping may breach engine terms, prefer API mode — MIT, 227 stars, last push 2026-10-04 — https://github.com/oneglanse/oneglanse [VERIFIED]
- **danishashko/geo-aeo-tracker** — self-hosted tracker for ChatGPT, Perplexity, Gemini, Copilot, AI Mode; depends on Bright Data scraper APIs (paid) — MIT, 302 stars, last push 2026-10-19 — https://github.com/danishashko/geo-aeo-tracker [VERIFIED]
- **Canonry/canonry** — agent-first AEO/GEO platform — MIT, 189 stars, last push 2026-10-21 — https://github.com/Canonry/canonry [VERIFIED]
- **ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool** — AI visibility tracking tool — licence NOASSERTION ("Other"; risk, may be source-available), 496 stars, last push 2026-09-28 — https://github.com/ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool [VERIFIED]

## Community signals

- Hacker News on llms.txt (206 points): skeptics see no benefit to site owners and note scrapers ignore robots.txt anyway; supporters say it helps users feed docs to coding tools rather than helping crawlers. Consistent with Google's "no special files needed" — https://news.ycombinator.com/item?id=41439983 [VERIFIED]
- Hacker News Show HN listings show a crowded wave of small GEO/AI-visibility trackers (geo-lint, ReachLLM, GEO platforms), most with very few points, suggesting the tracking itself is commodity and the value is in acting on it — https://hn.algolia.com/api/v1/search?query=GEO%20AI%20search%20visibility&tags=story [INFERENCE]
- Agency forums and vendor blogs claim free audits convert well (figures from 5–15% to 65%), but every figure found was vendor self-reported; no first-hand Reddit thread was surfaced in this run — https://insites.com/the-secret-lead-generation-tactic-digital-marketing-agencies-are-using-to-attract-small-medium-businesses [UNCONFIRMED]

## What we have
- S `lib/google/business-profile.ts`: Google Business Profile posting, used by routes and the `gbp-monitor` cron. [UNCONFIRMED]
- S `app/api/opportunity-map/handoff`: a prospect handoff that creates a lead and requires a consent flag. [UNCONFIRMED]
- U `app/grow`: public package page with a lead form. [UNCONFIRMED]
- S `lib/aeo/*`: FAQ schema and AEO helpers exist but are mostly not imported. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
Build the free instant check (speed, SEO basics, GBP, what AI engines say) as the lead magnet, with its result handed straight to CJ-02. Revive or delete the unused `lib/aeo` code rather than starting a third copy. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

Discovery is mostly the client finding us, so voice enters in three places:
1. **Asking an AI assistant out loud.** Many owners will say "Hey Siri / Google / ChatGPT, who can fix my website in Brisbane?" ChatGPT voice mode, Gemini Live and Perplexity answer from the same web index as their text search, so being cited there is the same AEO work (crawlable text answers, OAI-SearchBot allowed, GBP complete). This is the Unite Group own-visibility loop above.
2. **Speaking the free-check input.** The single field accepts the phone's built-in dictation; no custom voice stack needed at this stage.
3. **"Talk now" button on the scorecard.** One tap opens a browser voice session (WebRTC via LiveKit Agents or Pipecat, or a hosted Vapi/Retell web call) or a click-to-call phone number, and the agent already holds the scorecard, so the first sentence is "I can see your site loads slowly on mobile; want me to explain the top three fixes?" That is the hand-off into CJ-02.

## Human checkpoint

- **Publishing landing pages, ads and social posts in Unite Group's name — operator/founder.** Public claims about Unite Group (and any comparisons with competitors) are publishing and fall under the Australian Consumer Law on misleading conduct. AI drafts; a human approves. Could later be auto-published only for pre-approved templates with a claims checker, never for new claims.
- **Ad spend — founder.** Any paid ads budget or increase is a spend decision. Automation may adjust bids inside a founder-set cap; it never raises the cap.
- **Referral rewards — founder/operator.** Paying or crediting referrers is money and needs a human until rules are written and capped.
- **Free-check wording that judges a business — operator review of templates.** The scorecard comments on a third party's business; templates are human-approved once, then run automatically. Results that could not be checked must say so.
- **Consent wording and the Spam Act 2003 — founder (legal).** Opt-in wording, sender identification and unsubscribe must be approved before any follow-up email/SMS is automated. ACMA guidance could not be fetched in this run; re-check it.
- **Fully automatable now:** running the checks, rendering the scorecard, attribution, the weekly AI-visibility probe and drafting (not publishing) content fixes.

## Sources

1. https://www.hubspot.com/ai-search-grader
2. https://website.grader.com/
3. https://www.semrush.com/free-tools/
4. https://neilpatel.com/ubersuggest/
5. https://insites.com/blog/how-agencies-use-a-free-white-label-seo-audit-tool-to-generate-leads-on-autopilot/
6. https://insites.com/the-secret-lead-generation-tactic-digital-marketing-agencies-are-using-to-attract-small-medium-businesses
7. https://www.tryprofound.com/
8. https://otterly.ai/
9. https://peec.ai/
10. https://developers.google.com/search/docs/appearance/ai-features
11. https://developers.openai.com/api/docs/bots
12. https://support.google.com/business/answer/7091
13. https://llmstxt.org/
14. https://unlighthouse.dev/
15. https://github.com/GoogleChrome/lighthouse
16. https://github.com/harlan-zw/unlighthouse
17. https://github.com/sethblack/python-seo-analyzer
18. https://github.com/AnswerDotAI/llms-txt
19. https://github.com/limelit-co/open
20. https://github.com/oneglanse/oneglanse
21. https://github.com/danishashko/geo-aeo-tracker
22. https://github.com/Canonry/canonry
23. https://github.com/ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool
24. https://news.ycombinator.com/item?id=41439983
25. https://hn.algolia.com/api/v1/search?query=GEO%20AI%20search%20visibility&tags=story
26. https://www.acma.gov.au/avoid-sending-spam (timed out, not read)
