---
type: wiki
updated: 2026-10-23
---

# Website build frontier, October 2026: what "the ultimate website built today" means

Scope: platform, AI site builders, agent-readable sites, motion, generation pipelines and reference sites, as of 23/10/2026. Written for the Unite-Group landing page spec (unite-group.in) and the reusable website factory (the harness that builds done-for-you sites for small service businesses). House rules that beat model defaults: [[nexus-doctrine]] and [[nexus-design-system]]. Same-day sibling research: [[competitors-nexus-websites-and-cards-2026-10-23]] (head read only). Pasted leads folded in and checked here: [[2026-10-23-ai-landing-page-generators-paste]] and [[2026-10-23-ai-website-builders-survey-paste]].

How to read this page:

- "Grounded 2026-10-23" means I opened that page, file or API on that date. The date in brackets is the source's own date, or "date not shown".
- "search summary, page not opened" inside the brackets means the fact came from a web search result and I did not open the page. Treat it as a lead that points at a primary source. "Page opened" means I opened the page itself to check that fact.
- UNVERIFIED means I could not confirm it. "Model knowledge, unverified" means it comes from training, not from a source I checked.
- Most vendor pages show a bare "$" with no currency code. I name a currency only where the page does. WebFetch summaries come from a small model reading each page, so figures are as that read gave them.

## What this means for the Unite-Group landing page and the website factory

1. Build the landing page on Next.js 16.4 with Cache Components, the Node.js runtime and Fluid compute, but first confirm `apps/web` is on 16.4.1 or later: two critical remote-code-execution fixes shipped on 2026-10-14.
2. Show the whole chain on the page (site, agent, capture to CRM, drip). Perspective already sells that shape (funnels, CRM contacts and email follow-up) from EUR 47 a month, though which email features the base plan includes is unclear. Our `ai-website` pipeline has only its generate stage live, so advertise only what has shipped.
3. Make the page agent-readable with ordinary good practice: semantic HTML, labelled forms, stable layout, JSON-LD that matches visible text, WCAG 2.2 AA. Google says its AI features need no extra machine-readable or "AI text" files and no special markup (it does not name llms.txt), and WebMCP is still an origin trial.
4. Spend the motion budget on one designed moment with a poster fallback and a separate mobile plan. Across the seven bar sites I read, the Awwwards developer sub-scores (the "DEV AWARD" block on each page) rate accessibility between 6.40 and 8.00 out of 10 (median 7.00), so beating them on accessibility is cheap differentiation.
5. Keep the generator replaceable, but always build in the house kit behind deterministic gates, and run a reduced bake-off (Claude Code control, Claude Design, one free-tier tool): only owned subscriptions and free tiers fit the zero-spend rule.

## 1. Platform: Next.js 16, React 19, Vercel

Short answer: Next.js 16.4 (2026-10-06) is current and now recommends Cache Components for every app. The old PPR flag is gone. Vercel steers people off the Edge runtime. A security patch is urgent if `apps/web` is on 16.4.0 or earlier. I did not read the repo, so its version is UNVERIFIED.

### Rendering and caching

- Grounded 2026-10-23: Next.js 16.4 recommends Cache Components as "the best choice for every Next.js app"; new `create-next-app` apps have it on by default; it becomes the default in Next.js 17. Turn it on with `cacheComponents: true` and `partialPrefetching: true` in `next.config.ts` — https://nextjs.org/blog/next-16-4 (2026-10-06)
- Grounded 2026-10-23: 16.4 also ships `next upgrade --agent` (version-specific upgrade guidance for coding agents), an experimental `next-bundle-optimizer` agent skill, and shorter production CSS Module class names from Turbopack (relevant to our CSS Modules) — https://nextjs.org/blog/next-16-4 (2026-10-06)
- Grounded 2026-10-23: Instant Navigations is opt-in: routes that stream with `<Suspense>` or cache with `'use cache'` navigate instantly; `export const instant = false` lets a navigation block on purpose; an `instant()` Playwright helper comes from `@next/playwright`; DevTools gains a Navigation Inspector; the post lists issues with the Instant Insights tooling in Safari during development — https://nextjs.org/blog/next-16-3-instant-navigations (2026-06-25)
- Grounded 2026-10-23: Next.js 16 removed `experimental.ppr` in favour of Cache Components, made `proxy.ts` (Node.js runtime) replace `middleware.ts`, and kept `middleware.ts` only for Edge use cases as a deprecated file — https://nextjs.org/blog/next-16 (2025-10-21)
- Grounded 2026-10-23: With Cache Components on, the `dynamic`, `revalidate` and `fetchCache` route segment configs are superseded by `use cache` and `cacheLife`; `use cache` defaults to in-memory storage, while the `fetch` Data Cache persists across deployments and instances — https://nextjs.org/docs/app/guides/migrating-to-cache-components (date not shown; page opened)
- Grounded 2026-10-23: React 19.3 made `<ViewTransition>` and Fragment refs stable, with no breaking changes — https://react.dev/blog/2026/09/09/react-19-3 (2026-09-09; page opened)

So what: a landing page fits Cache Components well (static shell, one dynamic island for the form or agent behind Suspense). Instant Navigations matters for the multi-page site (cards, grow, order), not for one page.

### Security (do this first)

- Grounded 2026-10-23: the 2026-10-14 out-of-band update, fixed in v16.4.1 (Active LTS) and v15.5.28 (Maintenance LTS), covers a critical unauthenticated remote code execution in `use cache` functions that return typed arrays (GHSA-673q-mjm6-r5xr, "no known workaround"), a critical remote code execution in the Image Optimization API with SVG on glibc Linux (CVE-2026-96889; workaround: `sharp` 0.35.5 or later), and a high-severity denial of service through Server Actions (GHSA-p3m5-59mp-jv5r) — https://nextjs.org/blog/nextjs-security-update-october-14-2026 (2026-10-14)
- Grounded 2026-10-23: the Next.js blog index lists a September 2026 Security Release (2026-09-30), an advance notice (2026-10-08) and the 2026-10-14 update, so patches arrive in clusters — https://nextjs.org/blog (index fetched 2026-10-23)

So what: make "Next.js at the latest patch" a launch-checklist gate for every site, not a one-off.

### Runtime and delivery

- Grounded 2026-10-23: Vercel's docs say "We recommend migrating from edge to Node.js"; both runtimes run on Fluid compute with Active CPU pricing; from Next.js 16.3, `runtime = 'edge'` is unsupported and routes run on Node.js — https://vercel.com/docs/functions/runtimes/edge (last updated 2026-08-03)
- Grounded 2026-10-23: Fluid compute is on by default for new projects since 2025-04-23, billed on active CPU time plus provisioned memory — https://vercel.com/docs/fluid-compute (page states 2025-04-23; last updated 2026-08-24)
- Grounded 2026-10-23: `vercel.ts` (TypeScript project config, with the `@vercel/config` package) was introduced on 2025-12-19; its properties match vercel.json; the docs say to use one config file, not both — https://vercel.com/changelog/vercel-ts (2025-12-19); the docs page says "Use only one configuration file: vercel.ts or vercel.json" — https://vercel.com/docs/project-configuration/vercel-ts (date not shown)
- Grounded 2026-10-23: Rolling Releases went generally available on 2025-06-25: staged rollouts promoted automatically or by hand, error rates and Speed Insights compared across versions, one project free on Pro and Enterprise — https://vercel.com/changelog/rolling-releases-are-now-generally-available (2025-06-25)
- Grounded 2026-10-23: BotID went generally available on 2025-06-25 as an invisible CAPTCHA powered by Kasada — https://vercel.com/changelog/vercel-botid-is-now-generally-available (2025-06-25). Basic is free on all plans; Deep Analysis costs $1 per 1,000 `checkBotId()` calls on Pro — https://vercel.com/docs/botid (date not shown; page opened)
- Grounded 2026-10-23: Firewall custom rules can log, deny, challenge, bypass or rate limit, and apply immediately with no redeploy; the plan-by-plan rule matrix is UNVERIFIED — https://vercel.com/docs/vercel-firewall/vercel-waf/custom-rules (date not shown; page opened)
- Grounded 2026-10-23: Speed Insights is free on Hobby, Pro and Enterprise (10,000 events over the last 30 days, shared across the team; Real Experience Score only; 24-hour and 7-day ranges). Speed Insights Plus, on Pro and Enterprise, adds all Core Web Vitals, detailed breakdowns and Drains for $10 per project per month on Pro, with no included events, $0.65 per 10,000 events and a 30-day range — https://vercel.com/docs/speed-insights/limits-and-pricing (date not shown; page opened)
- Grounded 2026-10-23: Web Analytics includes 50,000 events a month on Hobby (1-month reporting window); on Pro it includes no events and charges $0.03 per 1,000 events (12-month window); Pro with Web Analytics Plus has a 24-month window — https://vercel.com/docs/analytics/limits-and-pricing (date not shown; page opened)
- Grounded 2026-10-23: image optimisation has an opt-in transformation-based price: $0.05 per 1K transformations, $0.40 per 1M cache reads, $4.00 per 1M cache writes; the older model was $5 per 1K source images; existing customers are unaffected unless they opt in — https://vercel.com/changelog/faster-transformations-and-reduced-pricing-for-image-optimization (2025-02-18; page opened)
- Grounded 2026-10-23: Vercel's video guide says large video files can lead to excessive bandwidth usage, offers Vercel Blob for storage, and lists dedicated platforms (Vimeo, S3 with BunnyCDN or CloudFront, Mux, Cloudinary) — https://vercel.com/kb/guide/best-practices-for-hosting-videos-on-vercel-nextjs-mp4-gif (2025-11-03). Separately, the maximum request or response body for a Vercel Function is 4.5 MB — https://vercel.com/docs/functions/limitations (date not shown)
- Grounded 2026-10-23: Vercel serves markdown from the same URL when a client sends `Accept: text/markdown` — https://vercel.com/kb/guide/how-to-serve-documentation-for-agents (2026-01-14; page opened)
- Grounded 2026-10-23: the newest Vercel changelog entries are WebSocket support generally available (2026-10-20), Routing Middleware in Python (2026-10-21), eight more free-domain TLDs for Pro (2026-10-22) and updated Hobby and Pro Terms of Service (2026-10-19; content not read) — https://vercel.com/changelog (fetched 2026-10-23)

### Disconfirming evidence and what we do not know

- Cache Components is young: its `use cache` surface had a critical remote code execution fixed only on 2026-10-14, and the 16.3 post lists Safari tooling issues. "Recommended for every app" is Vercel describing its own framework.
- "vercel.ts replaces vercel.json" overstates it: Vercel's docs treat it as an alternative, one file per project.
- UNVERIFIED: a search summary credited Vercel with "up to 90%" savings from Active CPU pricing on idle-heavy workloads. I did not find that figure on the Fluid compute docs page, so treat it as a vendor marketing lead.
- UNVERIFIED: the repo's Next.js version, whether `cacheComponents` is on, the Firewall plan matrix, the effect of the 2026-10-19 Terms update on hosting client sites.
- `/Users/phillmcgurk/.claude/skills/vercel/SKILL.md` does not exist (checked 2026-10-23), so none of this came from that skill. Vercel plugin skills such as `vercel:nextjs` and `vercel:next-cache-components` are installed but were not read for this page.

## 2. AI site builders: output, ceiling, price, and where hand-built wins

### 2a. General builders (vendor pages fetched 2026-10-23)

| Builder | Output | Price on the vendor page | Limit seen |
|---|---|---|---|
| v0 (Vercel) | Prompt-to-UI; Design Mode, GitHub sync, Vercel deploy on the Free tier list | Free $0 (7 messages a day); Plus $30 per user a month; Business $100 per user a month | Credit-metered; 7 messages a day on Free |
| Lovable | Chat-driven builder for sites and apps (model knowledge, unverified) | Free $0 (5 daily credits, up to 30 a month); Pro $25 a month (100 credits); Business $50 a month | Credits cap iteration; Pro lists design systems; currency not stated |
| Framer | Canvas sites; Agents edit pages, components, CMS and SEO; External Agents link Claude Code, Codex, Cursor and Gemini CLI | Free; Basic $10 a month; Pro $30 a month; agent credits 500, 1,000, 3,000 | Currency not stated |
| Webflow | Visual builder with CMS (Premium); the free plan lists a Webflow AI MCP server; Team lists AEO agents | Starter free; Basic $15 and Premium $25 a month billed yearly; Team $2,500 a month (USD per site) | Add-ons: Optimize $299 a month, Analyze $9 a month |
| Wix | Prompt-to-site with AI, or drag-and-drop editing (model knowledge, unverified) | Free; Light $17.77; Core $29.77; Business $39.77; Elite $159.77 a month, yearly upfront, GST included | Reviewers say the AI layer adds less to final design (secondary) |
| Squarespace | Blueprint AI: guided interview to layout, copy and design | A$ a month, annual or monthly: Basic 17 or 24; Core 28 or 39; Plus 49 or 69; Advanced 109 or 149 | Pricing page does not name Blueprint; reviewers report no prompt iteration or code export (secondary) |
| Durable | AI-built site; CRM listed on all plans | Free; Launch $25 (comparison table says $22); Grow $49 ($41) | Yearly saves 15%; page shows two prices per plan |
| 10Web | Agentic builder with hosting (model knowledge, unverified) | AI Starter $10; Premium $15; Ultimate $22.50; Agency Starter $42.50; Agency Core $80 a month | 100 to 600 AI credits |
| Hostinger | Horizons merged into AI Builder (Manual and Agentic modes) | $2.49, $3.49, $7.99 a month, billed upfront for 48 months; the first plan renews at $10.99 a month | AI credits are a one-time gift (250 to 1,000) |
| Relume | AI site planning and component design (model knowledge, unverified); exports to Figma, Webflow and React (page) | Free; Pro from $14 a month; Site Builder Starter from $18, Pro from $40, Team from $36 (min 3 users) | relume.io redirects to relume.ai |
| Replit | Agent builds apps and sites (model knowledge, unverified) | Core $20 a month ($18 annual); Pro $100 ($90 annual) | Core lists "$20 towards more powerful models" |

- Grounded 2026-10-23: vendor pricing pages — https://v0.app/pricing, https://lovable.dev/pricing, https://www.framer.com/pricing, https://webflow.com/pricing, https://www.wix.com/plans, https://www.squarespace.com/pricing, https://durable.com/pricing, https://10web.io/pricing/, https://www.hostinger.com/ai-builder, https://www.relume.ai/pricing, https://replit.com/pricing (dates not shown; Lovable and Webflow were read from the rendered page text because the static fetch showed no prices)
- Grounded 2026-10-23: eCommerceNews Australia reports Framer launched Framer Agents: users can edit pages, components, styles, CMS content, SEO settings and publishing workflows; External Agents connect third-party tools (it names Claude Code, Codex, Cursor and Gemini CLI); Branching lets people review changes before publication — https://ecommercenews.com.au/story/framer-launches-ai-agents-for-website-creation-editing (article dated 2026-06-20; page opened). The launch date 2026-06-16 and the name "Framer 3.0" came from a search summary and are UNVERIFIED. Framer's own AI page is titled "AI agents to design, build, and manage websites" — https://www.framer.com/ai/ (date not shown)
- Grounded 2026-10-23: Wix's Q1 2026 results say Harmony is "now running on its own proprietary AI model, built by Wix" and that Base44 "achieved ~$150 million of ARR as of May" — https://seekingalpha.com/pr/20512579-wix-reports-first-quarter-2026-results (2026-05-13; page opened). UNVERIFIED (search summaries only): a later Base44 figure of USD 200 million ARR, and Harmony as a connected app inside Google Gemini from 2026-08-24.
- Grounded 2026-10-23: Hostinger's AI Builder page says it "evolved from merging our website builder and Horizons into a single builder with two modes" (Manual and Agentic); the first plan shown is $2.49 a month for 48 months ($119.52 upfront) and renews at $10.99 a month — https://www.hostinger.com/ai-builder (https://www.hostinger.com/horizons redirects there; date not shown)
- Grounded 2026-10-23: Blueprint AI is described as a five-step guided interview that produces layout, copy and design in about five minutes, and as "not a prompt-to-website generator" like Framer AI or Durable — https://computertech.co/squarespace-blueprint-ai-review/ (date not shown; page opened)

Quality ceiling, with the evidence thin:

- Grounded 2026-10-23: I found no rigorous independent side-by-side study. Roundups are vendor-affiliated or self-published (Appy Pie ranks its own product sixth). The one hands-on test of 12 builders rates Framer among the strongest on design, Lovable "surprisingly decent" and Squarespace "a little soulless" — https://icons8.com/blog/articles/ai-website-builder-test/ and https://www.appypie.com/blog/best-ai-website-builders (dates not shown; search summary, page not opened)
- Grounded 2026-10-23: a Framer review says human designers still need to correct hierarchy, generic copy, responsive behaviour, accessibility, brand consistency and unsupported claims — https://www.itechguides.com/framer-review-2026-ai-wireframes-and-design-control/ (date not shown; search summary, page not opened)
- Roundups name Framer first on design and v0 for the cleanest React code, and conflict on the rest (search summary; sources include https://designrevision.com/blog/best-ai-website-builders and https://till-freitag.com/en/blog/ai-website-builder-comparison, dates not shown). Treat as direction, not measurement.
- Price anchor for a small business: self-serve builders sit between about $10 and $50 a month (10Web, Durable, Wix, Framer Basic and Pro, Base44 Starter). The page must say what our fee buys beyond that.

### 2b. Landing-page generators from the first paste

| Tool | Output | Price seen on the vendor page | A hand-built Next.js site must beat |
|---|---|---|---|
| Perspective | Mobile-first funnels and pages; Contacts (CRM); Messages (email automations); multi-step forms are not described on its homepage | EUR 47 (Base: 2 live funnels, 40 AI credits a month), EUR 147, EUR 297, EUR 969 a month, charged annually; extra feature bundles come as "Addon-Suites" | The whole chain in one purchase and a mobile-first form flow. Its headline numbers have no baseline or method |
| Unbounce | Landing pages, A/B testing, Smart Traffic routing; MCP server on all plans; "Smart Builder" is not named on its pages | Starter $29 ($22 annual, up to 500 visitors); Build $99 ($74); Experiment $149 ($112); Optimize $249 ($187, up to 50k visitors) | Variant routing (vendor claim: 30% more sales and signups on average; starts after as few as 50 visits). Needs an experiment layer and traffic. Smart Traffic is listed on Optimize |
| Framer AI | As in 2a. "Wireframer" and "from $15" in the paste are not on the Framer pages I read (AI and pricing) | Free; Basic $10; Pro $30 a month | Polish on a canvas, client self-edit, hosting included |
| Figma Make | Prototypes and web apps from a prompt ("Prompt to code anything you can imagine"); Figma Sites (beta) is the separate publishing product | Professional Full seat $16 a month with 3,000 AI credits a month; Organization $55; Enterprise $90 | Fidelity to a Figma design system. "Build in any codebase" is listed as coming soon |
| Lovable | As in 2a | Pro $25 a month; Business $50 | Speed of conversational iteration. Pro lists "Design systems" |
| Base44 | Apps, websites and agents from plain language; built-in backend, auth, hosting and payments; footer reads Wix.com Ltd | Free (25 message credits); Starter $16; Builder $40; Pro $80; Elite $160 a month (annual rates, currency not stated) | Its pricing page says you "can ship complete apps" on the Free plan. Hand-built must beat the one-prompt app-plus-backend speed |

- Grounded 2026-10-23: Perspective's pricing page shows euros, "Net price, charged annually" (the paste said USD) — https://www.perspective.co/pricing (date not shown). The page says feature bundles "such as integrations, whitelabeling, or messaging" can be added through Addon-Suites; whether Email Sequences sit in the base plan is UNVERIFIED. Its homepage lists Funnels, Messages (email follow-up), Metrics, Contacts (CRM) and Integrations, and headline numbers ("700% Higher Conversion", "300% Better Lead Quality", "42x Faster Building") with no baseline or method — https://www.perspective.co/ (date not shown)
- Grounded 2026-10-23: Smart Traffic is listed as included on Unbounce's Optimize tier (pricing page, read from the rendered page earlier); the Smart Traffic page says marketers who turn it on "get 30% more sales and signups (on average)" and that routing starts "after as few as 50 visits" — https://unbounce.com/pricing/ and https://unbounce.com/product/smart-traffic/ (dates not shown). Neither page names "Smart Builder", and https://unbounce.com/product/smart-builder/ redirects to the Landing Pages product page.
- Grounded 2026-10-23: Figma Make is presented for prototypes and web apps; publishing responsive websites is the separate Figma Sites product, marked Beta in Figma's menu — https://www.figma.com/make/ and https://www.figma.com/pricing/ (dates not shown)
- Grounded 2026-10-23: Base44 says it builds apps, websites and AI agents with backend, hosting and payments built in, and its footer reads "© 2026 Wix.com Ltd." — https://base44.com/ and https://base44.com/pricing (dates not shown)

### 2c. Perspective is the comparison point for the website factory

Perspective's "whole funnel" shape (page, capture, CRM, follow-up, built together) is the same shape as the estate's own AI-Websites pipeline: the `ai-website` skill runs intake, generate, embed agent, capture to CRM (`crm_leads`), drip (SendGrid), deploy and provision. Today only intake (ready) and generate (live) exist; stages 3 to 6 are marked pending in the skill's own table. So a client can already buy page, CRM contacts and email follow-up from Perspective from EUR 47 a month (which email features the base plan includes is unclear), while our chain is not yet connected.

What our chain is designed to add that Perspective's pages do not list (stage 3 is still pending): an embedded chat agent with a voice call to action, GBP-derived copy checked by the estate's validators (Aid Rule, ACL superlatives, schema and copy match, forbidden words), schema-marked output, done-for-you art direction, and one data home. What Perspective has that we do not yet: stages 3 to 6 working today, as its pages claim (I did not test it). See [[ai-websites-gold-rush-ponte-2026-07-08-ingest]] for the "sell the website, not the agent" positioning (Tier 3 source, creator claims unverified).

- Grounded 2026-10-23: stage table of the `ai-website` skill: 1 Intake ready; 2 Generate live; 3 Embed agent, 4 Wire capture to CRM, 5 Follow-up drip, 6 Deploy pending Phase 2; 7 Provision pending Phase 5 — /Users/phillmcgurk/.claude/skills/ai-website/SKILL.md (local file, read 2026-10-23)

### 2d. The David Alex review the paste cites

- Grounded 2026-10-23: "The BEST AI Landing Page Builder in 2026: I Built the Same Page in 5 Tools", David Alex, published 2026-10-12, 11 min 44 s, 301 views when fetched. It compares Perspective, Unbounce, Leadpages, Instapage and Wix. The description carries an affiliate link for all five (Perspective with an extended 30-day trial), says only Perspective handles what happens after the form is filled, and repeats Perspective's own claim that its funnels convert 2 to 3 times better — https://www.youtube.com/watch?v=13xdw9KzkvM (2026-10-12). I read the watch-page metadata and description. I did not watch the video.
- Only two of the paste's tools (Perspective, Unbounce) are in that video; Framer, Figma Make, Lovable and Base44 are not. Treat the review as an affiliate-funded view of five funnel tools, not as evidence for the paste's ranking.

### 2e. Where a hand-built site clearly wins, and where it does not

Wins (the first two are inference from named observations):

1. One data home and our own agent surfaces. Perspective, Durable and Base44 each bundle their own forms, CRM or backend, so leads sit in the vendor's store. The estate rule is one canonical home ([[nexus-doctrine]] rule 5.3), and our pipeline writes to `crm_leads`. On our own site we also decide what agents see: JSON-LD from our data now, WebMCP tools later.
2. Art direction and performance control past a kit. Reviewers say Framer output still needs human fixes and that Wix and Squarespace AI add less to design. Of the seven reference-site homepages I fingerprinted in section 6 (Cartier's blocked plain requests), five run custom code stacks (Next.js twice, Astro, Nuxt, Three.js), one runs Webflow, one is unidentified.
3. Ownership and no meter. Webflow and Framer charge per site, v0 per user, Lovable, Framer and Base44 by credit. Next.js code moves to any host. Caveat: our own incremental hosting cost per client site is UNVERIFIED because I did not capture Vercel plan allowances.

Where builders win (disconfirming):

- Time to a first draft is minutes, and hosting, CMS and client self-editing come in the box.
- Perspective's integrated funnel works today; ours does not yet.
- A Webflow site (ERA Residence) took Awwwards Site of the Month for August 2026, so a builder is not a ceiling.

### 2f. Open-source builders (GitHub API read 2026-10-23)

| Project | Licence and activity | Needs a paid key to run? | Verdict for us |
|---|---|---|---|
| Dyad — https://github.com/dyad-sh/dyad | Apache-2.0 outside `src/pro`; `src/pro` is FSL-1.1-ALv2 (GitHub reports NOASSERTION); 22,043 stars; v1.20.0 on 2026-10-19; pushed 2026-10-22 | Bring your own API key or local models (OpenAI, Anthropic, Google, Ollama, LM Studio named); the site mentions no Claude or ChatGPT subscription login; Pro $20 a month adds 200 credits, Max $79 adds 900 | Candidate (local-first). Read the FSL terms before using `src/pro` |
| bolt.diy — https://github.com/stackblitz-labs/bolt.diy | MIT; the WebContainers API "has specific commercial licensing terms for enterprise deployment"; 19,982 stars; v1.0.1 on 2026-10-12; pushed 2026-10-14 | API keys for 22+ providers, or local endpoints (Ollama, LM Studio) | Candidate. Check WebContainers terms for client work |
| Screenshot-to-Code — https://github.com/abi/screenshot-to-code | MIT; 80,659 stars; pushed 2026-10-09; no release object | Needs an OpenAI, Anthropic or Gemini key; Ollama "not recommended due to poor-quality results" | Useful for reference-to-code; outputs HTML, Tailwind, React or Vue, so it needs re-building in CSS Modules |
| OpenPage — https://github.com/buildingopen/openpage | MIT; 103 stars; last commit 2026-03-07; no releases; React 19, TypeScript, Tailwind, JSON-first pages | Gemini key for AI generation | Weak: small, stale, Tailwind. The JSON-as-source-of-truth idea is the useful part |
| OpenHands — https://github.com/OpenHands/OpenHands | MIT; 91,643 stars; v1.32.0 on 2026-10-23 (a later read showed v1.33.0, also dated 2026-10-23) | Bring your own model; can also run Claude Code, Codex, Gemini and other ACP agents | An agent harness, not a site builder. Test as an orchestrator; whether it can ride our subscription logins is UNVERIFIED |
| Appsmith — https://github.com/appsmithorg/appsmith | Apache-2.0; 41,109 stars; v2.5.1 on 2026-10-21 | Self-host | Wrong category: admin panels and internal tools |
| Webstudio — https://github.com/webstudio-is/webstudio | AGPL-3.0-or-later core; the optional animation package is proprietary under an EULA; 9,103 stars; 0.306.0 on 2026-10-14 | Free to self-host | A Webflow-style visual builder. Read the AGPL network clause before modifying and serving it (model knowledge, unverified) |

- Grounded 2026-10-23: the table rows are from `gh api repos/<owner>/<repo>`, its latest-release call and the README text, run 2026-10-23. The paste's name "OpenPage" resolves to `buildingopen/openpage`, the only repo matching "visual editor plus AI generation, JSON-first" (a search of two phrasings) — https://github.com/buildingopen/openpage (last commit 2026-03-07)
- Grounded 2026-10-23: Dyad's site lists Free (no sign-up, bring your own API key), Pro $20 a month with 200 AI credits, Max $79 a month with 900 credits, and works with OpenAI, Anthropic, Google, Ollama and LM Studio — https://www.dyad.sh/ (date not shown)

### 2g. Hugging Face spaces (HF API read 2026-10-23)

| Space | Live today? | Licence and last change | Note |
|---|---|---|---|
| DeepSite v4 — https://huggingface.co/spaces/enzostvs/deepsite | RUNNING (docker, cpu-xl) | MIT; modified 2026-02-06; 16,604 likes | Models listed: DeepSeek-V3-0324, DeepSeek-V3.2, Qwen3-Coder-30B-A3B-Instruct, Kimi-K2-Instruct-0905, GLM-4.7, MiniMax-M2.1 |
| Qwen3 Coder WebDev — https://huggingface.co/spaces/Qwen/Qwen3-Coder-WebDev | RUNNING (gradio, cpu-basic) | Apache-2.0; modified 2025-07-30; 1,198 likes | Stale: no change in over a year |
| InstantCoder — https://huggingface.co/spaces/osanseviero/InstantCoder | RUNNING (docker) | No licence declared; modified 2025-07-01; 1,460 likes | Stale |
| AnyCoder — https://huggingface.co/spaces/akhaliq/anycoder | RUNNING (docker, cpu-basic) | No licence declared; modified 2026-04-20; 3,319 likes | The paste's "Kimi K2-powered" claim is UNVERIFIED |
| "Open Source Web Studio" | Not found | Four search phrasings returned no match; "web studio" hits were unrelated static spaces with 0 to 2 likes | UNVERIFIED that it exists |

"RUNNING" is the Space's reported stage. I did not submit a prompt to any of them, so working output is untested. Public Spaces are not a place for a client's brief.

### 2h. The bake-off proposal, assessed against the zero-spend rule

The rule: owned Claude Max, Codex and Cursor subscriptions, the Vercel account, free tiers only, and no API-key billing inside a third-party tool.

| Candidate | Fits zero-spend? | Why | Cost otherwise |
|---|---|---|---|
| bolt.diy | Only with a free or local model route | Takes provider keys or local endpoints; no subscription login documented in its README | Provider list price per token, for example Opus 5.5 $4 in / $20 out per MTok, Sonnet 5.5 $2 / $10. Per-site cost UNVERIFIED |
| Dyad | Same as bolt.diy | The app is free; models come from your key or local runtime | Pro $20 a month (200 credits), Max $79 (900), or token cost |
| OpenPage | Possible on the Gemini free tier | AI generation needs a Gemini key; the free tier is labelled "Content used to improve our products" | Gemini paid prices not captured: UNVERIFIED |
| v0 | Yes, on Free only | $0, 7 messages a day, Vercel deploy; likely too small for a multi-section page | Plus $30 per user a month ($30 credits and $2 daily); Business $100 |
| DeepSite | Yes, for public briefs only | Public Space; no key | Hugging Face PRO $9 a month includes $2 of monthly inference credits; free-account limits UNVERIFIED |
| Control: Claude Code with design skills | Yes | Runs inside the owned Max subscription | None beyond the subscription |
| Control: Claude Design | Yes | Included in Pro and Max; uses subscription limits; extra usage must stay off | None beyond the subscription |

- Grounded 2026-10-23: Claude Design (Anthropic Labs research preview, launched 2026-04-17) is available to Pro, Max, Team and Enterprise, uses the plan's limits (extra usage is optional), exports PPTX, Canva, PDF and standalone HTML, and packages a handoff bundle for Claude Code; the launch post names Claude Opus 4.7 (the current model is UNVERIFIED) — https://www.anthropic.com/news/claude-design-anthropic-labs (2026-04-17)
- Grounded 2026-10-23: Anthropic list prices per million tokens: Opus 5.5 $4 input / $20 output, Sonnet 5.5 $2 / $10, Fable 5.1 $10 / $50 — https://platform.claude.com/docs/en/about-claude/pricing (date not shown). Quoted only to show what a metered key costs; none of it is allowed under the rule.
- Grounded 2026-10-23: On Google's Gemini API pricing page the Free tier lists "Limited access to certain models", "Free input & output tokens" and "Content used to improve our products", while the Paid tier lists "Content not used to improve our products" — https://ai.google.dev/gemini-api/docs/pricing (date not shown)
- Grounded 2026-10-23: Hugging Face PRO is $9 a month and includes "$2 of included inference credits monthly"; free-account Inference Providers limits are not shown — https://huggingface.co/pricing (date not shown)
- Grounded 2026-10-23: v0 Free is $0 with 7 messages a day; Plus is $30 per user a month with $30 monthly credits and $2 free daily credits; Business is $100 per user a month — https://v0.app/pricing (date not shown)

Assessment (mine, labelled as inference):

- The architecture is sound: the generator is a replaceable part and the repository, the gates and the deployment stay the authority. It matches the ingests: freeze the workflow into a skill with a fixed design system ([[fable-5-animated-website-skill-zapier-mesarich-2026-07-08b-ingest]]) and give the model tools plus a way to verify its own work ([[fable-5-25-websites-get-out-of-the-way-saraev-2026-07-08b-ingest]]).
- "Replaceable" breaks if outputs differ in stack. Screenshot-to-Code emits HTML, Tailwind, React or Vue; OpenPage emits React with Tailwind. So gates must run against the built URL, and the real build must happen in the house kit (CSS Modules and Nexus tokens, not the Tailwind default look). Then a generator is a source of layout and copy ideas, not of the shipped code.
- The five-way bake-off is too wide. OpenPage is weak (103 stars, last commit 2026-03-07). DeepSite is a public Space. v0's free tier may not finish the brief. The control that matters, Claude Code with the house skills, is missing.
- Reduced bake-off (proposed): same real brief (a restoration contractor from a Google Business Profile), arms A Claude Code with the house skills, B Claude Design then Claude Code handoff, C v0 Free, D bolt.diy only if the founder confirms a free model route (see Open questions). Judge blind with a model from another family on screenshots, plus the gates in section 5, against a named reference from section 6.
- Saraev's "$5 to 10 per site" is a creator claim (Tier 3) about token spend, not our cost. Our per-site figure under Max is UNVERIFIED.
- Framing: the paste writes the factory "for Synthex". Under the Synthex scope rule this is an internal Unite-Group harness with no pricing, billing or launch phase. The `ai-website` skill's stage 7 wording (client onboarding and pricing) conflicts with that rule, so I did not carry it over.

## 3. Agent-readable sites

Short answer: "Lighthouse Agentic" is real but experimental. WebMCP is real but still an origin trial with an unstable API. llms.txt has weak evidence. The durable layer is ordinary semantic HTML, accessibility, structured data and speed, which we need for humans anyway.

- Grounded 2026-10-23: Lighthouse's Agentic Browsing category is "experimental and based on proposed standards"; testing it needs Chrome 150 or later, and the WebMCP audits need the WebMCP origin trial; it has no weighted 0 to 100 score (it shows a fractional pass ratio, pass or fail statuses and informational counts); the audits are Registered WebMCP tools, Forms missing declarative WebMCP, WebMCP schema validity, an llms.txt discoverability check, Accessibility for agents (a complete accessibility tree; missing labels block agents) and Layout stability (CLS) — https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring (the base URL .../agentic-browsing redirects here; last updated 2026-05-05)
- Grounded 2026-10-23: Chrome's agent-ready toolkit post calls the category "informational and unbenchmarked" and adds Chrome DevTools for Agents, which turns your coding agent into a browsing agent so it can simulate the steps an agent would take — https://developer.chrome.com/blog/agent-ready-toolkit (2026-06-22)
- Grounded 2026-10-23: the WebMCP origin trial opens for sign-up in Chrome 149; origin trials are time-limited and the API may change — https://developer.chrome.com/blog/ai-webmcp-origin-trial (2026-06-09). A third-party guide says the trial runs Chrome 149 to 156: UNVERIFIED — https://www.agentready.it.com/blog/webmcp-origin-trial-enroll (2026-07-25; search summary, page not opened)
- Grounded 2026-10-23: the WebMCP spec repository (authors from Microsoft and Google) uses `document.modelContext` with `registerTool()`, `getTools()` and `executeTool()`; it defines no declarative form attributes (only "being explored"); its acknowledgments say it was first published on 13 August 2025 and the draft "has evolved significantly" since — https://github.com/webmachinelearning/webmcp (README read 2026-10-23; it does not state a W3C status)
- Grounded 2026-10-23: the implementation and the spec text disagree. Lighthouse's docs describe declarative (HTML) WebMCP tools and a "forms missing declarative WebMCP" audit, while the spec README defines none. Do not hard-code against either yet.
- Grounded 2026-10-23: web.dev says agents read pages through screenshots, raw HTML and the accessibility tree, and calls hover-heavy, shifting, fluid pages "functionally broken for agents". It advises `for`-linked labels, native `<button>` and `<a>`, no transparent overlays, stable control positions, task elements visible and above 8 square pixels, and WebMCP tools with a confirmation for sensitive actions. It does not mention CAPTCHAs or login walls — https://web.dev/articles/ai-agent-site-ux (last updated 2026-04-01)
- Grounded 2026-10-23: Google says you "don't need to create new machine readable files, AI text files, or markup" to appear in its AI features (AI Overviews and AI Mode), that there is "no special schema.org structured data that you need to add", and it lists keeping structured data matched to the visible text; it does not name llms.txt, so "AI text files" is the nearest wording — https://developers.google.com/search/docs/appearance/ai-features (last updated 2025-12-10)
- Grounded 2026-10-23: Google's LocalBusiness structured data requires `address` and `name`, and recommends `geo`, `openingHoursSpecification`, `telephone`, `url` and `priceRange` — https://developers.google.com/search/docs/appearance/structured-data/local-business (last updated 2026-09-08)
- Grounded 2026-10-23: Common Crawl found 22.32% of 4,895,688 sampled `/llms.txt` URLs returned a 200; of 584,107 non-empty files, 68.27% are templated (Wix alone 41.34%); it says "The shape is followed but the substance is not", that llms.txt "grants nothing and blocks nothing" and that no crawler is obliged to read it, and that 10.61% of successful responses were really robots.txt files served at the llms.txt path — https://commoncrawl.org/blog/a-content-analysis-of-llms-txt-files-from-the-july-2026-crawl-archive (2026-08-31). The post also cites earlier studies: Sistrix (adoption under 0.005% of websites), Semrush (two months of one site's server logs showed no visits from GPTBot, ClaudeBot, PerplexityBot or Google-Extended) and Ahrefs (137,210 domains: 28% publish an llms.txt and 97% of those files were never requested)
- Search-summary leads on llms.txt effect, not primary: SE Ranking's 300,000-domain analysis reportedly found no significant link to AI citations, and Otterly.AI reportedly saw 84 file requests among 62,100+ AI bot visits in 90 days (the Ahrefs figures are better sourced in the Common Crawl post above) — https://somethinginc.com/blog/does-llms-txt-work-2026-data/ (date not shown; search summary, page not opened). The sibling page flags that our /grow page promises llms.txt: [[competitors-nexus-websites-and-cards-2026-10-23]].
- Grounded 2026-10-23: Core Web Vitals "good" thresholds are unchanged: LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less, at the 75th percentile, mobile and desktop separately — https://web.dev/articles/vitals (last updated 2024-10-31)
- Grounded 2026-10-23: Deque writes that the Australian Human Rights Commission "affirmed WCAG 2.2 Level AA as the minimum standard" in April 2025 guidelines that extend Disability Discrimination Act obligations to SaaS platforms, AI tools, IoT devices and mobile apps. This is a vendor's reading; the AHRC document itself is UNVERIFIED — https://www.deque.com/blog/accessibility-updates-in-australia-in-2026/ (published 2026-03-15; page opened)

Derived checklist for the landing page and every client site (inference from the lines above):

1. Native `<button>`, `<a>`, `<label for>`; no click-through overlays; controls stay in place between pages.
2. JSON-LD with `name` and `address` plus the recommended LocalBusiness fields, matching visible text. The estate's `ai-website-generate` already emits schema-marked output checked for schema and copy match.
3. WCAG 2.2 AA checked by a tool, then by hand on forms and focus.
4. Core Web Vitals inside the thresholds on mobile at the 75th percentile after launch (Vercel Speed Insights), and a lab run before launch.
5. Lighthouse Agentic in CI as information only (Chrome 150 or later); no pass mark exists to enforce.
6. robots.txt for crawler policy. llms.txt optional and not sold as a ranking tactic.
7. WebMCP: a spike behind a flag at most. The API name and the declarative form API are unsettled.

Performance budgets: I found no authoritative budget standard beyond the Core Web Vitals thresholds. A JavaScript or payload budget for the landing page should be set from a measured baseline of the current page (UNVERIFIED, not measured). For image sequences, one Claude skill guide suggests about 1 to 2 MB total on mobile (rough guidance, section 4).

Disconfirming: Google's own guidance makes the AI-visibility work look like ordinary SEO, and the agent-specific tooling is unbenchmarked. Spending effort here beyond the checklist is a bet, not a requirement.

## 4. Motion and visual craft

| Technique | Status on 2026-10-23 | Mobile cost and mitigation | Use on the landing page |
|---|---|---|---|
| CSS scroll-driven animations | MDN banner: "Limited availability"; shipped in Chrome in 2023 | Needs a fallback (GSAP ScrollTrigger or none) | Progressive enhancement only |
| CSS scroll-triggered animations (`animation-trigger`, `timeline-trigger`, `trigger-scope`) | Chrome 145; other browsers not stated | The Chrome demo keeps an IntersectionObserver fallback | Optional |
| View Transitions | Same-document: Baseline Newly available as of 2025-10-14 (Firefox 144); React 19.3 has stable `<ViewTransition>` | Light; use for page-to-page continuity | Yes, between cards, grow and order |
| WebGL, Three.js, React Three Fiber | WebGPU is supported in Chrome, Edge, Firefox and Safari 26, with Android limits; keep a WebGL 2 fallback | Under about 100 draw calls a frame, instancing, `frameloop="demand"`, `dpr={[1, 2]}`, dispose assets, poster fallback | One hero scene, lazy-loaded behind a poster |
| GSAP | All plugins free, including SplitText and ScrollTrigger (3.15.0 README) | JavaScript cost; load only where used | Yes, for scroll choreography |
| Rive and Lottie | Vendor claim: a .riv is 10 to 15 times smaller than Lottie JSON; no independent web benchmark found | Unverified | Rive for small interactive pieces, after a test |
| Video hero | A video poster counts as an LCP element; Vercel says use dedicated video hosting | Preload the poster, short loop, separate mobile file | Yes if the hero is the card film |
| Image sequence ("3D scroll") | Generated video split into frames and scrubbed on scroll; ceiling is frame resolution | WebP at quality 75 to 80, a separate mobile sequence, 60 to 90 frames at 960x540, about 1 to 2 MB on mobile (rough guidance) | Strong for a "card opens" story and cheap to ship |

- Grounded 2026-10-23: MDN's `animation-timeline` page carries the banner "Limited availability" — https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline (undated; the banner reads "This feature is not Baseline because it does not work in some of the most widely-used browsers")
- Grounded 2026-10-23: scroll-triggered animations ship in Chrome 145 and replace many IntersectionObserver uses; scroll-driven animations shipped in 2023 — https://developer.chrome.com/blog/scroll-triggered-animations (2025-12-12)
- Grounded 2026-10-23: same-document View Transitions became Baseline Newly available with Firefox 144 — https://web.dev/blog/same-document-view-transitions-are-now-baseline-newly-available (published 2025-10-16; page opened; Baseline Newly available as of 2025-10-14). Cross-document support is UNVERIFIED (version numbers conflicted across sources).
- Grounded 2026-10-23: WebGPU is "officially supported across Chrome, Edge, Firefox, and Safari" (Safari: macOS Tahoe 26, iOS 26; Firefox: Windows from 141, macOS on ARM64 from 145), with Chrome on Android needing Android 12 or newer and Qualcomm or ARM GPUs; a Baseline label is not confirmed — https://web.dev/blog/webgpu-supported-major-browsers (2025-11-25; page opened)
- Grounded 2026-10-23: Utsubo's "100 Three.js tips" (updated 2026-09-11): target about 100 draw calls per frame on mobile; one InstancedMesh draws 1,000 repeated objects in a single call; the page says WebGPU is "production-ready since r171" with automatic WebGL 2 fallback — https://www.utsubo.com/blog/threejs-best-practices-100-tips (page opened)
- Grounded 2026-10-23: React Three Fiber advice from one community blog: `frameloop="demand"` with `invalidate()`, a capped pixel ratio, for example `dpr={[1, 2]}` — https://www.hontran.dev/blog/three-js-performance-optimization (date not shown; page opened; not official docs)
- Grounded 2026-10-23: GSAP's README says "Thanks to Webflow, GSAP is now 100% FREE including ALL of the bonus plugins" (it names SplitText) — https://cdn.jsdelivr.net/npm/gsap@3.15.0/README.md (version 3.15.0; page opened)
- Grounded 2026-10-23: Rive says its files are "often 10 to 15 times smaller than equivalent Lottie JSON files" (its example: a 240 KB Lottie recreated at 16 KB) — https://rive.app/blog/rive-as-a-lottie-alternative (vendor; date not shown). LottieFiles, a Lottie vendor, publishes its own "LottieFiles or Rive" comparison (2026-03-20); I did not find it confirming the ratio — https://lottiefiles.com/blog/lottie-animations/lottiefiles-or-rive
- Grounded 2026-10-23: web.dev lists `<video>` elements among LCP candidates ("the poster image load time or first frame presentation time for videos is used—whichever is earlier") — https://web.dev/articles/lcp (page opened; date not captured)
- Grounded 2026-10-23: one Codrops case study built separate frame sequences per device, more frames on desktop and fewer on mobile — https://tympanus.net/codrops/?p=103024 (date not shown; search summary, page not opened). The 60 to 90 frames at 960x540 and 1 to 2 MB figures come from a Claude skill guide and are rough, not measured — https://claudskills.com/skills/scroll-animation/SKILL.md (date not shown)
- Grounded 2026-10-23: the cinematic-3D ingest says the "3D scroll" effect is a generated video decomposed into frames and scrubbed on scroll, so frame quality sets the ceiling — [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]]. The Saraev ingest calls shaders and games "experiences", not performant production sites — [[fable-5-25-websites-get-out-of-the-way-saraev-2026-07-08b-ingest]].
- Grounded 2026-10-23: Anthropic's frontend-design skill sets a quality floor that includes "responsive down to mobile, visible keyboard focus, reduced motion respected" and says motion should be sparing: one orchestrated moment beats scattered effects — https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md (commit dated 2026-09-03)

How studios cut mobile cost, from the sources above: separate mobile assets, fewer frames, posters instead of autoplay scenes, capped pixel ratio, render on demand, a WebGL 2 or static fallback, and motion only where it carries the story.

Disconfirming:

- On all seven Awwwards reference sites the developer sub-scores (the "DEV AWARD" block on each page) rate Animations/Transitions above Accessibility. Accessibility ranged 6.40 to 8.00 out of 10 (median 7.00) while Animations ranged 7.00 to 8.80: ESR Bespoke 6.40, Bruno's Portfolio 6.60, Oryzo AI 7.00, Floema 7.00, FORMAT 7.20, ERA Residence 7.20, Cartier 8.00 — each site's page under https://www.awwwards.com/sites/ (slugs in section 6; read 2026-10-23). The winning bar rewards craft more than access.
- I have no mobile measurements for any reference site (PageSpeed Insights quota, see Method limits), so I cannot say what the bar sites cost a mid-range phone.
- Rive's size claim has no independent web benchmark in what I found.

## 5. Generation pipelines and the website factory

### Who is doing it, last 90 days

I read watch-page titles, descriptions and dates by plain page requests. I did not watch or transcribe any video, so each technique claim below is UNVERIFIED beyond the title and description. Views are as at 2026-10-23. I found no X posts: a search for them returned only general Claude Code web-design pages, so X is UNVERIFIED. Searches for Nick Saraev, Brock Mesarich, Riley Brown and Zubair Trabzada website videos from September and October returned nothing in that scope (Saraev and Mesarich are in the vault from 2026-07-08, outside the 90 days).

| Creator | Video and date | Views | Caveat |
|---|---|---|---|
| Jack Roberts | How to Use Claude Design Better Than 99% of People, 2026-10-09 (IYNAyRkUsjI) | 56,807 | Claude Design is the owned-subscription route |
| Matteo AI | Claude Opus 5.5 Made My Designs 10X Better, 2026-10-09 (DhKuXnQoyt8) | 20,254 | Title claim only |
| Tutorial Stack | Claude and Lovable: Build a Full Website With AI in 2026, 2026-10-10 (U2jf7o6vRww) | 1,217 | Small reach |
| David Alex | Same Page in 5 Tools, 2026-10-12 (13xdw9KzkvM) | 301 | Affiliate links; see 2d |
| Create a Pro Website | How to Build Stunning 3D Websites with Claude Opus 5.5, 2026-10-13 (fSFrHISdpt8) | 28,394 | 3D focus |
| Easy AI Coding | How to Create a Website using Claude Code for FREE, 2026-10-14 (AiewbroXV8c) | 7,729 | "Free" route unverified |
| Matt Penny (Applied AI) | Claude + Three.js = Premium 3D Motion Graphics, 2026-10-15 (CCUSpJkAfgU) | 78,126 | Motion graphics, not a client site |
| Nafay 3D | How I Build a $500 Website for a Real Client using Claude, 2026-10-16 (dYUL9-m6U1o) | 16,096 | Description has a Hostinger affiliate link and an "anti ai slop prompt" lead magnet |
| MiladiCode | Build a Cinematic 3D Website with Claude Opus 5.5 + Three.js, 2026-10-16 (1dvdXWmQXM8) | 19,420 | 3D focus |
| Viktor Oddy | Design Is Over. Claude Just Changed Everything., 2026-10-19 (Ivd-dxxPvLE); first listed as "The NEW Era of 3D Websites Is Here (Claude Full Guide)" | 30,570 | Promotes motionsites.ai "600+ prompts" |
| Code with Beto | Claude Code: Build Real Apps with Codex for a Complete AI SDLC, 2026-10-19 (6mJ-_gtB5J8) | 12,926 | Claude Code and Codex together |
| Creating with Conor | The Only Claude Design Tutorial You Need in 2026, 2026-10-20 (b0aapjYhQUI) | 16,667 | Claude Design |

- Grounded 2026-10-23: watch URLs follow the pattern https://www.youtube.com/watch?v=<id> using the ids in the table; publish dates are each page's `publishDate` field (2026-10-09 to 2026-10-20) — YouTube watch pages (read 2026-10-23)
- Grounded 2026-10-23: the Next.js team's own posts show how a framework team uses agents: "How we closed 1,500 GitHub issues in one month" (2026-09-04) and "Improving navigation experience in v0 with Next.js 16.4" using Partial Prefetching and a coding agent (2026-10-16) — https://nextjs.org/blog (index fetched 2026-10-23)
- Grounded 2026-10-23: a design studio writes that AI tools "collapsed our Figma-to-live-website time from days to under a day on simple projects" and that the biggest gains come from the design-to-code bridge (Figma MCP plus Claude Code), while prompt-to-screen generators "still need heavy editing to look like anything but the default AI aesthetic"; this is self-reported — https://www.925studios.co/blog/best-ai-design-tools-studio-2026 (date not shown; page opened). I found no measured agency case study for weeks-long projects.
- Grounded 2026-10-23: a Substack post titled "The Design Gap Between Claude Web and Claude Code Is Real — But Fixable" is described in search results as finding that Claude Code alone produced "a competent but generic page" — https://baremetaldigest.substack.com/p/the-design-gap-between-claude-web (date not shown; the page returned HTTP 404 when I tried to open it, so this is a lead only)
- Grounded 2026-10-23: OpenAI's GPT-5.4 frontend guide advises selecting a low reasoning level to begin with, defining the design system and constraints up front, providing visual references or a mood board, and defining a narrative or content strategy; its starter prompt sets hard rules such as "The first viewport must read as one composition" — https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4 (2026-03-20; page opened)

### Tooling stack that is real today

- Grounded 2026-10-23: Anthropic's `frontend-design` skill lives in the public `anthropics/skills` repo (the repo shows no licence field; the skill points to a LICENSE.txt). Its latest change, dated 2026-09-03, is titled "Update frontend-design skill to avoid generic design defaults". It works in two passes: write a compact token plan (4 to 6 named hex colours, type roles, layout concept, principles), review the plan against the brief for generic defaults, then build and self-critique — https://github.com/anthropics/skills/tree/main/skills/frontend-design (read 2026-10-23)
- Grounded 2026-10-23: Impeccable (Paul Bakaus) is Apache-2.0 with 85,283 stars; its README says "1 skill, 24 commands, live browser iteration, and 62 deterministic detector rules for AI-generated frontend design"; `/impeccable init` writes `PRODUCT.md` and a separate `DESIGN.md`; it installs into Claude Code, Codex, Cursor and others; the latest release is cli-v4.7.0 on 2026-10-19 — https://github.com/pbakaus/impeccable (read 2026-10-23). The 62 deterministic rules are the part that can act as a gate.
- Grounded 2026-10-23: DESIGN.md (Google Labs) is an Apache-2.0 format for describing a visual identity to coding agents; its spec version is "alpha"; its CLI validates references, checks WCAG contrast and diffs two versions — https://github.com/google-labs-code/design.md (28,494 stars; README read 2026-10-23)
- Grounded 2026-10-23: the Design Tokens Community Group released its first stable specification, version 2025.10, on 2025-10-28. It is a Community Group specification, not a W3C Recommendation — https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/ (2025-10-28; search summary, page not opened). Style Dictionary (Apache-2.0, 4,868 stars, pushed 2026-10-23) is the build system for turning tokens into CSS — https://github.com/style-dictionary/style-dictionary

### A design-perception risk for our own look

- Grounded 2026-10-23: the same `frontend-design` skill lists "traits" that AI-generated design clusters around, among them a near-black background with a single bright acid-green or vermilion accent, a tinted near-black (#0B0B0B, #111) standing in for black, a monospace face for small data labels, tracked-out all-caps eyebrow labels, and "→" appended to links and buttons. It adds that traits are legitimate for some briefs and that "the brief's own words always win" — https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md (commit dated 2026-09-03)
- Grounded 2026-10-23: the Nexus tokens are a `#0e1014` canvas, Candy Red `#b30000` as the primary accent, Syne for headings and UI, JetBrains Mono reserved for numeric KPIs, code and structured data values, a 4px grid, and a shadcn HSL bridge — [[nexus-design-system]]

Inference: the Nexus command-deck palette overlaps partly with that cluster (near-black canvas, one red accent, a mono face for data). The house look is legitimate, and the doctrine says it wins. The risk is that an outside viewer reads it as the AI default. So distinctiveness on the landing page has to come from the story, one designed hero moment and real artefacts (a live sample card, real scores), not from the palette. Whether Impeccable's 62 detectors flag the Nexus look is UNTESTED.

### Harness sketch: the repeatable website factory

| Stage | What happens | Deterministic gate | Estate piece |
|---|---|---|---|
| Intake | Business, GBP location, trade, offer, proof assets, brand | Brief complete; claims list started | `ai-website` stage 1 (ready); `claim-verifier` |
| Direction | Three story concepts, one picked blind; three live references from section 6 | Reference list is not empty (doctrine footer) | [[nexus-doctrine]] rules 3.1 to 3.10 |
| Tokens | Brand tokens as DTCG JSON, built to CSS custom properties; `PRODUCT.md` and `DESIGN.md` per client | DESIGN.md CLI: broken references and WCAG contrast | Style Dictionary; Impeccable; [[nexus-design-system]] registers |
| Kit | Typed content model plus a CSS Modules component kit (hero, proof, services, gallery, reviews, FAQ, contact, footer) | Types compile; no Tailwind default look | House kit (to be built) |
| Generate | Any generator may propose layouts and copy; the build is Claude Code inside the kit | Schema and copy match; superlative check; forbidden words | `ai-website-generate` (live) |
| QA | Lighthouse mobile (performance, accessibility), axe for WCAG 2.2 AA, Lighthouse Agentic (information), Impeccable detectors, link and form test into the CRM, cite-or-cut on copy, blind side-by-side with the reference | LCP 2.5 s, INP 200 ms, CLS 0.1; zero serious axe violations (proposed) | `impeccable`, `claim-verifier`, `visual-qa` |
| Launch | DNS, redirects, sitemap, robots.txt, analytics, Speed Insights, BotID Basic and a Firewall rate limit on the form, rollback path, Next.js at the latest patch | Form submissions land in `crm_leads`; owner approves the preview | Vercel features; the human deploy gate (stage 6) |
| Evidence | A Done contract per site with receipts bound to the commit; field Web Vitals reviewed after real traffic | Evidence tied to the commit | `done-harness` |

Open choice for the spec: the content store. Three of the bar sites I fingerprinted use Sanity (ESR Bespoke, Odyssee Clinic, Floema). The estate already has Supabase. OpenPage's idea of the site as reviewed JSON in the repository is a third option. I recommend deciding on how the client edits copy, not on fashion.

## 6. Reference sites: the bar for 2026

Awwwards credits show the studio, not the software. The stack column comes from my plain GET of each homepage on 2026-10-23 (markers in the HTML and response headers), or from the Awwwards tags where I did not fetch the page.

| Site | Studio and stack | Technique | Why it is the bar |
|---|---|---|---|
| ESR Bespoke — https://www.esrbespoke.au/ | Nightjar; Next.js on Vercel with Sanity (HTML check); Awwwards tags After Effects, Figma, Sanity | Awwwards tags Big Background Images, Luxury, Clean; canvas and video in the HTML | Site of the Day 2026-10-23; jury 7.31, Dev 7.26. An Australian luxury autobody business: the closest peer to a trades client |
| Odyssee Clinic — https://www.odysseeclinic.com.au/ | Nightjar; Next.js on Vercel with Sanity (HTML check) | Minimal layout, video present | Minimal Gallery, published 2026-10-11. Same studio as ESR; an Australian service business at small-business scale |
| Cartier, Le Choeur des Pierres — https://www.cartier.com/en-fr/lechoeurdespierres | makemepulse with Alexandre Saad and Alexis Demachy; WebGL | An immersive journey through Cartier High Jewellery (Awwwards description); tags Animation, Colorful, WebGL | Site of the Day 2026-10-20; jury 7.51, Dev 7.84, users 9.18. Story-first luxury |
| FORMAT — https://format.obys.agency/ | Obys; CSS, GSAP, Matter.js; nginx, no framework marker in the HTML | Format (shapes, proportions, boundaries) as a design tool; tags Typography, Transitions, Interaction Design | Site of the Day 2026-10-19; jury 7.59, Dev 7.54. No WebGL, so cheap on phone GPUs |
| Oryzo AI — https://oryzo.ai | Lusion; Three.js, GSAP, WebGL; Astro on Cloudflare (HTML check) | An ordinary cork coaster turned into a cinematic product story (Awwwards description) | Site of the Day 2026-04-13, Site of the Month April; jury 7.86, Dev 7.87. Closest to showing one physical object (a card) as a living piece |
| Floema — https://www.floema.com/en | Bürocratik; Nuxt and Sanity on Vercel (HTML check), WebGL, GSAP | 3D header, product storytelling | Site of the Day 2026-05-13, Site of the Month May; jury 7.65, Dev 7.67. First HTML response was 1.78 MB (effect on LCP not measured) |
| ERA Residence — https://www.era-residence.com/ | The First The Last; Webflow with GSAP and Lenis (HTML check), video | Parallax, photo and video storytelling | Site of the Day 2026-08-31, Site of the Month August; jury 7.61, users 9.78. Proof a Webflow build can win |
| Bruno's Portfolio — https://bruno-simon.com | Bruno Simon; Three.js, GSAP, WebGL; nginx | An immersive 3D experience (Awwwards description) | Site of the Day 2026-01-21, Site of the Month January; jury 8.11, Dev 7.65. The craft ceiling, not a client pattern |

The nine 2026 Sites of the Month, as the wider bar (Awwwards page, undated, fetched 2026-10-23; I did not open the four marked "not examined"):

| Month | Site | Credit | URL |
|---|---|---|---|
| Sep 2026 | Why Zero (not examined) | Sindhur Dutta | https://why.zero.university/ |
| Aug 2026 | ERA Residence | The First The Last | https://www.era-residence.com/ |
| Jul 2026 | Lama Lama (not examined) | Lama Lama | https://lamalama.com/ |
| Jun 2026 | Son Daven (not examined) | The First The Last | https://sondaven.com/en |
| May 2026 | Floema | Bürocratik | https://www.floema.com/en |
| Apr 2026 | Oryzo AI | Lusion | https://oryzo.ai |
| Mar 2026 | GQ & AP The Extraordinary Lab (not examined) | Immersive Garden | https://www.gq.com/sponsored/story/the-extraordinary-lab |
| Feb 2026 | The Renaissance Edition | Shopify Design | https://www.shopify.com/editions/winter2026 |
| Jan 2026 | Bruno's Portfolio | Bruno Simon | https://bruno-simon.com |

- Grounded 2026-10-23: site, studio, date, tags and scores are from each site's Awwwards page — https://www.awwwards.com/sites/esr-bespoke, https://www.awwwards.com/sites/cartier-le-choeur-des-pierres, https://www.awwwards.com/sites/format, https://www.awwwards.com/sites/oryzo-ai, https://www.awwwards.com/sites/floema, https://www.awwwards.com/sites/era-residence, https://www.awwwards.com/sites/brunos-portfolio (read 2026-10-23; dates are the badge dates on each page). Odyssee Clinic is from https://minimal.gallery/odyssee/ (published 2026-10-11, credit Nightjar, tag Healthcare).
- Grounded 2026-10-23: Awwwards lists twelve Sites of the Day from 2026-10-12 to 2026-10-23, with ESR Bespoke newest — https://www.awwwards.com/websites/sites_of_the_day/ (fetched 2026-10-23). The month list is from https://www.awwwards.com/websites/sites_of_the_month/ (page opened 2026-10-23; undated).
- Grounded 2026-10-23: Minimal Gallery's recent entries include Causal (today), Driessen Architectuur (1 day ago) and Odyssee (2 weeks ago) — https://minimal.gallery/ (fetched 2026-10-23). SiteInspire's newest additions include SIHA (siha.com.au, added 2026-10-07; not examined) — https://www.siteinspire.com/websites (fetched 2026-10-23). Godly redirected to recent.design and was not fetched, so it is UNVERIFIED.

Disconfirming: the jury scores sit between 7.3 and 8.1 out of 10, so "bar" means a narrow band, and the most trades-relevant site, ESR Bespoke, has the lowest jury score of the seven Awwwards entries (7.31) and the lowest Animations score (7.00); Odyssee has no Awwwards score that I found. That is the point for a service business: the bar for our clients is restrained craft on a normal stack, not a WebGL world. I did not find the Awwwards Site of the Year 2025 winner, so the top of the scale is UNVERIFIED.

## Method limits

- Exa returned HTTP 401 (invalid API key) on 2026-10-23, so it was not used. I made no attempt to repair credentials. WebSearch, WebFetch, plain page requests, the GitHub CLI and the Hugging Face API were used; no paid connector and no spend.
- PageSpeed Insights returned HTTP 429 on all six calls ("Quota exceeded ... limit 0" without a key), so I have no Lighthouse or Chrome UX Report numbers for any reference site, and no measured mobile cost. Stack facts come from raw HTML.
- Verification pass after drafting: I requested all 133 URLs on this page again and compared each page title; 124 returned HTTP 200 with the expected title. The other nine: icons8, Codrops, W3C and Cartier blocked plain requests (403), SiteInspire returned 429, Bare Metal Digest returned 404, Google's Gemini pricing page redirected (302; read with a cookie jar instead), and rive.app and why.zero.university failed Python's TLS handshake (curl returned HTTP 200 for both; only the Rive page was read). I then re-checked about 150 quoted figures and phrases against the pages and corrected the errors that showed up (prices, dates, attributions and quotes). Pricing that renders in JavaScript (Unbounce, Base44, Squarespace, Lovable, Webflow, Wix, v0, Framer) was read earlier from the rendered page and was not re-checked by this pass.
- Builder-versus-hand-built Core Web Vitals could not be established: the search returned secondary roundups that disagree with each other (for example Webflow at 58% and 67.4% passing) and never reached HTTP Archive or the Web Almanac. UNVERIFIED.
- WebFetch summaries come from a small model; where a page was dynamic I read rendered text instead.
- The vault has no `ai-website` page (both pastes link `[[ai-website]]`); the skill file was read instead.

## Open questions

1. Which Next.js version is `apps/web` on today? It needs 16.4.1 or 15.5.28 or later. I did not touch the repo.
2. Does the founder's Ollama ruling cover LM Studio and every local-model route? The bolt.diy and Dyad zero-spend path depends on it. The memory index lists "Ollama banned" and "Ollama OUT (21/10)"; I did not re-open those notes.
3. Is the estate's OpenRouter free-model harness allowed for site generation, and which free models are live now? bolt.diy enables OpenRouter by default. Current free-model availability is UNVERIFIED.
4. Does the Gemini free-tier clause ("content used to improve our products") rule out using client briefs with OpenPage or any Gemini free key? Same question for public Hugging Face Spaces.
5. Content store for client sites: Sanity (three bar sites), Supabase (already ours) or JSON in the repository? This decides the kit's content model.
6. Should the WebMCP spike happen now (origin trial from Chrome 149, unstable API name, spec and Lighthouse disagree) or wait for a stable name?
7. Do Impeccable's 62 deterministic detectors flag the Nexus palette? Test before making them a blocking gate.
8. What do Vercel's updated Hobby and Pro Terms (2026-10-19) say about hosting client sites on our team? Not read.
9. Real mobile numbers for the reference sites and for our current pages: needs a local Lighthouse run or a Google API key (a key is a founder-gated credential step). Not attempted.
10. X posts from creators: needs a logged-in browser session or API access. Not attempted.
11. The AHRC April 2025 guidelines themselves (primary text) and the Awwwards Site of the Year 2025 winner were not found.
12. Per-site generation cost under Claude Max: unmeasured. A real brief run through the control arm would give the first honest number.
13. The `ai-website` skill's stage 7 names client onboarding and pricing for Synthex. That conflicts with the Synthex-is-internal rule and needs a rename or removal by whoever owns the skill.

---

Doctrine applied: 1.2 and 1.3 (wiki first, then live dated references; model knowledge last and labelled; every price and status here is from a tool result of 2026-10-23 or marked UNVERIFIED), 3.7 and 3.8 (references first, follow the frontier: real sites and creators from the last 90 days), 3.10 (beat a named reference, set as the bar for the build and not yet run), 4.5 (Australian English), 4.12 and 5.10 (advertise only what has shipped; owned subscriptions and free tiers first), 5.3 (one canonical home).

References followed: Jack Roberts, https://www.youtube.com/watch?v=IYNAyRkUsjI, 2026-10-09; Matt Penny, https://www.youtube.com/watch?v=CCUSpJkAfgU, 2026-10-15; Nafay 3D, https://www.youtube.com/watch?v=dYUL9-m6U1o, 2026-10-16; Viktor Oddy, https://www.youtube.com/watch?v=Ivd-dxxPvLE, 2026-10-19; David Alex, https://www.youtube.com/watch?v=13xdw9KzkvM, 2026-10-12; Paul Bakaus (Impeccable), https://github.com/pbakaus/impeccable, 2026-10-19 release; Nightjar (ESR Bespoke), https://www.awwwards.com/sites/esr-bespoke, 2026-10-23; Lusion (Oryzo AI), https://www.awwwards.com/sites/oryzo-ai, 2026-04-13.

## Sources

Platform

- https://nextjs.org/blog/next-16-4 — Next.js blog, Vercel (2026-10-06)
- https://nextjs.org/blog/next-16-3-instant-navigations — Next.js blog, Vercel (2026-06-25)
- https://nextjs.org/blog/next-16 — Next.js blog, Vercel (2025-10-21)
- https://nextjs.org/blog/nextjs-security-update-october-14-2026 — Next.js blog, Vercel (2026-10-14)
- https://nextjs.org/blog — Next.js blog index, Vercel (fetched 2026-10-23)
- https://nextjs.org/docs/app/guides/migrating-to-cache-components — Next.js docs, Vercel (date not shown)
- https://react.dev/blog/2026/09/09/react-19-3 — React team (2026-09-09)
- https://vercel.com/docs/functions/runtimes/edge — Vercel docs (last updated 2026-08-03)
- https://vercel.com/docs/fluid-compute — Vercel docs (last updated 2026-08-24)
- https://vercel.com/changelog/vercel-ts — Vercel changelog (2025-12-19)
- https://vercel.com/docs/project-configuration/vercel-ts — Vercel docs (date not shown)
- https://vercel.com/changelog/rolling-releases-are-now-generally-available — Vercel changelog (2025-06-25)
- https://vercel.com/changelog/vercel-botid-is-now-generally-available — Vercel changelog (2025-06-25)
- https://vercel.com/docs/botid — Vercel docs (date not shown)
- https://vercel.com/docs/vercel-firewall/vercel-waf/custom-rules — Vercel docs (date not shown)
- https://vercel.com/docs/speed-insights/limits-and-pricing — Vercel docs (date not shown)
- https://vercel.com/docs/analytics/limits-and-pricing — Vercel docs (date not shown)
- https://vercel.com/changelog/faster-transformations-and-reduced-pricing-for-image-optimization — Vercel changelog (2025-02-18)
- https://vercel.com/kb/guide/best-practices-for-hosting-videos-on-vercel-nextjs-mp4-gif — Vercel knowledge base (2025-11-03)
- https://vercel.com/docs/functions/limitations — Vercel docs (date not shown)
- https://vercel.com/kb/guide/how-to-serve-documentation-for-agents — Vercel knowledge base (2026-01-14)
- https://vercel.com/changelog — Vercel changelog (entries 2026-10-19 to 2026-10-22; fetched 2026-10-23)

Builders and generators

- https://v0.app/pricing, https://lovable.dev/pricing, https://www.framer.com/pricing, https://www.framer.com/ai/, https://webflow.com/pricing, https://www.wix.com/plans, https://www.squarespace.com/pricing, https://durable.com/pricing, https://10web.io/pricing/, https://www.hostinger.com/ai-builder, https://www.relume.ai/pricing, https://replit.com/pricing — vendor pages, each by its own publisher (dates not shown; fetched 2026-10-23)
- https://www.perspective.co/pricing, https://www.perspective.co/, https://unbounce.com/pricing/, https://unbounce.com/product/smart-traffic/, https://unbounce.com/product/smart-builder/, https://www.figma.com/pricing/, https://www.figma.com/make/, https://base44.com/pricing, https://base44.com/ — vendor pages (dates not shown; fetched 2026-10-23)
- https://www.youtube.com/watch?v=13xdw9KzkvM — YouTube, David Alex (2026-10-12)
- https://ecommercenews.com.au/story/framer-launches-ai-agents-for-website-creation-editing — eCommerceNews Australia (2026-06-20)
- https://seekingalpha.com/pr/20512579-wix-reports-first-quarter-2026-results — Wix Q1 2026 results via Seeking Alpha (2026-05-13)
- https://computertech.co/squarespace-blueprint-ai-review/ — Computertech (date not shown; page opened)
- https://www.itechguides.com/framer-review-2026-ai-wireframes-and-design-control/, https://icons8.com/blog/articles/ai-website-builder-test/, https://www.appypie.com/blog/best-ai-website-builders, https://designrevision.com/blog/best-ai-website-builders, https://till-freitag.com/en/blog/ai-website-builder-comparison — third-party reviews and roundups (dates not shown; search summaries, pages not opened)
- https://www.anthropic.com/news/claude-design-anthropic-labs — Anthropic (2026-04-17)
- https://platform.claude.com/docs/en/about-claude/pricing — Anthropic (date not shown)
- https://ai.google.dev/gemini-api/docs/pricing — Google (date not shown)
- https://huggingface.co/pricing — Hugging Face (date not shown)
- https://www.dyad.sh/ — Dyad (date not shown)

Open source and Hugging Face

- https://github.com/dyad-sh/dyad, https://github.com/stackblitz-labs/bolt.diy, https://github.com/abi/screenshot-to-code, https://github.com/buildingopen/openpage, https://github.com/OpenHands/OpenHands, https://github.com/appsmithorg/appsmith, https://github.com/webstudio-is/webstudio — GitHub repositories (API and README read 2026-10-23)
- https://huggingface.co/spaces/enzostvs/deepsite, https://huggingface.co/spaces/Qwen/Qwen3-Coder-WebDev, https://huggingface.co/spaces/osanseviero/InstantCoder, https://huggingface.co/spaces/akhaliq/anycoder — Hugging Face Spaces (API read 2026-10-23)

Agent-readable web

- https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring — Chrome for Developers (last updated 2026-05-05)
- https://developer.chrome.com/blog/agent-ready-toolkit — Chrome for Developers (2026-06-22)
- https://developer.chrome.com/blog/ai-webmcp-origin-trial — Chrome for Developers (2026-06-09)
- https://github.com/webmachinelearning/webmcp — WebMCP specification repository (README read 2026-10-23)
- https://www.agentready.it.com/blog/webmcp-origin-trial-enroll — agentready (2026-07-25; search summary)
- https://web.dev/articles/ai-agent-site-ux — web.dev, Google (last updated 2026-04-01)
- https://web.dev/articles/vitals — web.dev, Google (last updated 2024-10-31)
- https://web.dev/articles/lcp — web.dev, Google (date not captured)
- https://developers.google.com/search/docs/appearance/ai-features — Google Search Central (last updated 2025-12-10)
- https://developers.google.com/search/docs/appearance/structured-data/local-business — Google Search Central (last updated 2026-09-08)
- https://commoncrawl.org/blog/a-content-analysis-of-llms-txt-files-from-the-july-2026-crawl-archive — Common Crawl (2026-08-31)
- https://somethinginc.com/blog/does-llms-txt-work-2026-data/ — Something Inc. (date not shown; search summary)
- https://www.deque.com/blog/accessibility-updates-in-australia-in-2026/ — Deque (2026-03-15)

Motion

- https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline — MDN (undated)
- https://developer.chrome.com/blog/scroll-triggered-animations — Chrome for Developers (2025-12-12)
- https://web.dev/blog/same-document-view-transitions-are-now-baseline-newly-available — web.dev (2025-10-16)
- https://web.dev/blog/webgpu-supported-major-browsers — web.dev (2025-11-25)
- https://www.utsubo.com/blog/threejs-best-practices-100-tips — Utsubo (updated 2026-09-11)
- https://www.hontran.dev/blog/three-js-performance-optimization — hontran.dev (date not shown)
- https://cdn.jsdelivr.net/npm/gsap@3.15.0/README.md — GSAP via jsDelivr (version 3.15.0)
- https://rive.app/blog/rive-as-a-lottie-alternative — Rive (date not shown; vendor)
- https://lottiefiles.com/blog/lottie-animations/lottiefiles-or-rive — LottieFiles (2026-03-20; vendor)
- https://tympanus.net/codrops/?p=103024 — Codrops (date not shown; search summary)
- https://claudskills.com/skills/scroll-animation/SKILL.md — claudskills.com (date not shown)

Pipelines, tooling and references

- https://github.com/anthropics/skills/tree/main/skills/frontend-design — Anthropic (commit 2026-09-03)
- https://github.com/pbakaus/impeccable — Paul Bakaus (release cli-v4.7.0, 2026-10-19)
- https://github.com/google-labs-code/design.md — Google Labs (pushed 2026-10-16)
- https://github.com/style-dictionary/style-dictionary — Style Dictionary (pushed 2026-10-23)
- https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/ — Design Tokens Community Group, W3C (2025-10-28; search summary)
- https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4 — OpenAI (2026-03-20)
- https://www.925studios.co/blog/best-ai-design-tools-studio-2026 — 925 Studios (date not shown)
- https://baremetaldigest.substack.com/p/the-design-gap-between-claude-web — Bare Metal Digest (date not shown; page returned 404)
- YouTube watch pages for the twelve ids in section 5 — YouTube (2026-10-09 to 2026-10-20)
- https://www.awwwards.com/websites/sites_of_the_day/, https://www.awwwards.com/websites/sites_of_the_month/, and the individual `/sites/<slug>` pages listed in section 6 — Awwwards (badge dates 2026-01-21 to 2026-10-23)
- https://minimal.gallery/ and https://minimal.gallery/odyssee/ — Minimal Gallery (2026-10-11 for Odyssee)
- https://www.siteinspire.com/websites — SiteInspire (fetched 2026-10-23)
- Homepages of the seven fingerprinted reference sites (plain GET, 2026-10-23), and the local files /Users/phillmcgurk/.claude/skills/ai-website/SKILL.md and /Users/phillmcgurk/.claude/skills/ai-website-generate/SKILL.md (read 2026-10-23)
