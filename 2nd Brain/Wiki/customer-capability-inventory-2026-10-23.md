---
type: wiki
updated: 2026-10-24
---

# Customer capability inventory (23/10/2026)

Phill's rule: every function we sell to a customer must run on our own site first, visibly. This page lists what the product can do today, what each customer-facing skill delivers, the menu we could sell, and the gaps between that menu and what unite-group.in shows or runs. Synthex in this page means the internal marketing agency engine for Unite-Group's own businesses, never a product we sell.

## What this means for the Unite-Group landing page

- There is no public front door yet: in the repo copy `/` sends everyone to the login page, and the only public pages are /grow, /cards, /cards/order and the privacy and terms pages.
- /grow sells AI chat, a Google profile, reviews, a website, AI-search visibility, social posts and a monthly video, but none of it is visibly running on our own site (no chat widget, no reviews, no scores, no sample report).
- Fastest win: the AI chat engine is built and waits on one founder step (F9, mint a production site key), and our llms.txt, robots.txt and sitemap currently tell AI assistants the opposite of the pitch, which is a quick fix.
- Living cards are the one offer the site shows end to end (11 film openers, $249 ready-made and $449 made-for-you). Update 24/10/2026: the Mini home at origin/main 2bfd888ef matches the live order page (a tier shows only while its Stripe Payment Link variable is set, so both card links are set in production); no order has been placed, so completion is still unproven. /grow has no pay buttons (F7) and the footer on all three offer pages reads "ABN pending".
- AI-Websites, our closest thing to a website factory, has one live stage (generate, in Synthex code); embed, capture, follow-up, deploy and provisioning are pending, so the factory cannot yet build or show our own site.

## 1. Product inventory (what the product can do today)

### 1.0 Reading notes

| Short name | Full path |
|---|---|
| UG | /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web |
| UGR | /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand |
| SX | /Users/phillmcgurk/.claude-worktrees/syn-1070 |
| SK | /Users/phillmcgurk/.claude/skills |

- Status words: shipped = code exists and is reachable by its intended user. Partial = works only behind a flag, in mock mode or without a credential. Planned = spec, catalogue entry or skill text only. Needs founder = blocked on a named FOUNDER-QUEUE item or a decision. Unproven = I could not observe it.
- Repo identity: UG is commit a3e576e6e on branch feat/nexus-brand-assets (dated 22/10/2026). For the cards pages that copy was behind production (section 3.7). Update 24/10/2026: the working home is the Mini clone at origin/main 2bfd888ef (includes #1215 UNI-2986 showroom and order page, #1217 poster crop, #1218 brand assets); its cards pages match production. SX is the Synthex worktree on feature/k2-ga4-authority; its HEAD read 05e03f8a3 at write time, and earlier in this task I recorded 15c93aae, so another session moved it. Synthex observations are not bound to one commit.
- Live pages: fetched on 23/10/2026 with WebFetch (only /grow, /cards, /cards/order). The tool returns a condensed summary and would not reproduce the pages verbatim, so quoted fragments are short and the rest is paraphrase.
- Evidence lines start with `Grounded 2026-10-23:`. Anything I worked out rather than saw is marked "inferred".

### 1.1 What the product is

- Unite-Group (apps/web) is a private founder CRM and operating cockpit: one user, every table scoped by founder_id, Next.js 16, React 19, Supabase, Vercel. It is not built as a public SaaS, so a customer-facing CRM would be a different build.
- The portfolio registry lists the businesses around it.

| Product | Registry status | Registry purpose |
|---|---|---|
| Unite-Group | merged | AI-first marketing CRM and email automation; the surviving product, now apps/web |
| Authority-Site | retired | Former authority site and CEO dashboard, absorbed into apps/web |
| RestoreAssist | active | Restoration product |
| Disaster-Recovery | active | DR consumer product |
| DR-NRPG | active | NRPG contractor platform |
| CCW-CRM | active | CCW client CRM product |
| Synthex | active | Marketing platform (registry wording; internal engine under the founder rule) |
| ATO-APP | active | Tax and accountant app |
| CARSI | active | Online training LMS |
| Pi-Dev-Ops | active | Pi-CEO DevOps tooling |
| Hermes | active | Operator command centre (wiki, agent runtime) |
| Duncan-Perkins-Ventures | planned | Purpose not read in this pass |
| ATIA | blocked | Purpose not read in this pass |

- NorthStar: the spec lists 25 founder sections and claims 25/25 GREEN as of 19/06/2026, but its own bottom line says 3 GREEN, 18 AMBER, 4 RED. Treat both as unproven until re-checked.

Grounded 2026-10-23 lines for 1.1:

- Grounded 2026-10-23: apps/web is a private founder CRM, "NOT a public SaaS. One user." — UG/CLAUDE.md
- Grounded 2026-10-23: the root registry marks Unite-Group merged, Authority-Site retired, Duncan-Perkins-Ventures planned, ATIA blocked, and the rest active — UGR/.portfolio/PORTFOLIO.yaml (the apps/web copy, generated 24/05/2026, says the root file is authoritative)
- Grounded 2026-10-23: NORTHSTAR-SPEC states 25/25 GREEN as of 19/06/2026 and, at the bottom, 3 GREEN / 18 AMBER / 4 RED; not re-verified — UG/docs/NORTHSTAR-SPEC.md (19/06/2026)
- Grounded 2026-10-23: the working copy read is commit a3e576e6e on feat/nexus-brand-assets — git rev-parse and branch --show-current in UGR (exit 0)

### 1.2 Pages and the public surface

68 page files and 308 API route files sit under UG/src/app. Eleven pages are outside the founder app and 57 are behind login.

| Area | Pages | Public? |
|---|---|---|
| Offers | /grow, /cards, /cards/order | Yes (exact allow-list) |
| Legal | /privacy-policy, /terms-of-service | Yes |
| Sign-in | /auth/login and one more under /auth, /forgot-password | Yes |
| Root | / (redirects: logged in goes to /founder/command-centre, otherwise /auth/login) | Redirect only |
| Other | /docs (OpenAPI viewer), /preview/knowledge-console | /docs gated by the allow-list (inferred); preview only when KNOWLEDGE_CONSOLE_PREVIEW is 1 |
| Command centre and operations (14) | command-centre and nine sub-pages, dashboard, mission-control-next, nexus, nexus-status | No |
| CRM and work (10) | contacts (2), opportunities, notes, kanban (2), approvals, schedule, calendar, email | No |
| Marketing and content (11) | campaigns (3), content, social, experiments (2), analytics, brand-video, site-agent, strategy | No |
| Finance and advice (5) | bookkeeper, invoices, xero, advisory, boardroom | No |
| Coaching (3) | coaching, an engagement page, its review page | No |
| Knowledge and platform (11) | wiki (2), knowledge-console, vault, skills, settings, pi, workspace, weekly-tasks/margot, chat, agents | No |
| Per-business pages (3) | [businessKey], its page/[id] and page/new | No |

Static public files: /llms.txt, /robots.txt, /sitemap.xml, /site.webmanifest, /founder-os-sw.js, the chat script under /widget, and card films under /cards/media.

- Grounded 2026-10-23: 68 page.tsx files and 308 route.ts files under src/app, all 308 route files being under src/app/api in 58 groups — find over UG/src/app (exit 0)
- Grounded 2026-10-23: public paths are /auth, /forgot-password, /privacy-policy, /terms-of-service, /api/auth, /api/health, /api/cron, /api/webhooks, /api/leads, /api/agent, /widget, /cards/media, plus the exact files /llms.txt, /robots.txt, /sitemap.xml, /site.webmanifest, /founder-os-sw.js, /grow, /cards, /cards/order — UG/src/proxy.ts (PUBLIC_PATHS and EXACT_PUBLIC_FILES)
- Grounded 2026-10-23: four exact POST routes authenticate their own bearer or enrolled signature instead of a session (agents/runner/research, claim, release and integrations/idea-evidence) — UG/src/proxy.ts (isRouteAuthenticatedPath)
- Grounded 2026-10-23: `/` redirects to /founder/command-centre for a logged-in user and to /auth/login otherwise — UG/src/app/page.tsx lines 11 and 14
- Grounded 2026-10-23: llms.txt says `/` redirects to /founder/dashboard, which does not match page.tsx — UG/public/llms.txt (last updated 14/10/2026)
- Grounded 2026-10-23: /preview/knowledge-console is public only when KNOWLEDGE_CONSOLE_PREVIEW is 1 — UG/src/proxy.ts
- Grounded 2026-10-23: /docs is "Nexus API documentation viewer (OpenAPI 3.1)"; robots.txt disallows it, and its comments call it public while the proxy allow-lists do not list it, so whether it is reachable is unproven — UG/src/app/docs/page.tsx; UG/public/robots.txt (comment dated 10/08/2026)
- Grounded 2026-10-23: the only analytics on our own site is Vercel Analytics, and a search for googletagmanager, gtag, google-site-verification and msvalidate across src and public found nothing (the control search for @vercel/analytics found layout.tsx line 7) — UG/src/app/layout.tsx
- Grounded 2026-10-23: the root layout title is "Unite-Group Nexus" and its description is "Private founder CRM and operating cockpit" — UG/src/app/layout.tsx lines 10 and 11

### 1.3 API routes (58 groups, 308 route files)

Access is read from proxy.ts: anything not on the public lists needs a Supabase session and the founder allow-list. A route may add its own check on top. "Inferred" means I read the group name, not a header comment.

| Group (files) | Access | What it does |
|---|---|---|
| advisory (9) | Session | Accounting advisory cases, proposals and scores |
| agent (2) | Public, site key | Public site chat agent and voice signed-URL |
| agents (5) | Session; 3 runner routes use route auth | Agent event intake, runner claim, release, research |
| analytics (1) | Session | Analytics endpoint (no header comment) |
| approvals (1) | Session | Founder approve or reject on an approval-queue row |
| auth (14) | Public | Supabase and Google sign-in callbacks and authorise routes |
| boardroom (8) | Session | Board decisions: create, list, update |
| bookkeeper (12) | Session | Bookkeeper workbench and BAS summary export |
| brand-video (1) | Session | Queue a Brand Video Studio render |
| calendar (1) | Session | Create a Google Calendar event |
| campaigns (12) | Session | Campaign briefs, assets, drip campaigns |
| cloudinary (1) | Session | Signed direct upload to Cloudinary |
| coaches (2) | Session | Ask a macro coach; read coach reports |
| coaching (2) | Session | Coaching engagements; review of extracted items |
| command-centre (59) | Session | Tasks, board review, clarify, operations (largest group) |
| connected-projects (2) | Session | Hub satellite records |
| contacts (3) | Session | Contacts, paginated (default 100, maximum 500) |
| content (4) | Session | Generated content: read, approve or reject, promote to a social post |
| cron (29) | Public, secret | Scheduled jobs: analytics sync, bookkeeper, drip processing and more |
| dashboard (2) | Session | KPI and stats batch endpoints |
| data (1) | Session | Financial data analysis with Claude |
| email (9) | Session | Email campaigns and bulk thread actions |
| experiments (7) | Session | A/B experiments, variants and results |
| files (2) | Session | File upload; transcription (live provider disabled, mock only) |
| founder (8) | Session | Founder chat (streaming) and credential seeding |
| frontdesk (1) | Session, dark | AI Front Desk chat; returns 404 unless its flag is on |
| health (4) | Public; one route founder-only | Health and config-presence checks |
| hermes (16) | Session | Operator-gateway status surfaces |
| ideas (2) | Session | Idea capture conversation; create an approved spec as a Linear issue |
| integrations (3) | Session; idea-evidence uses route auth | 1Password access grant; idea-evidence intake |
| kanban (3) | Session | Own board cards and moves |
| knowledge (3) | Session | Knowledge notes |
| leads (1) | Public | Website lead capture to CRM; optional drip enrolment |
| linear (3) | Session | Linear issues and KPIs |
| margot (2) | Session, dormant | Founder-voice reply drafts and approval |
| nexus (4) | Session | Branches and pull requests for routed work items |
| notes (1) | Session | Notes content (no header comment) |
| notifications (2) | Session | Notification inbox |
| openapi (1) | Session (inferred) | Serves the OpenAPI 3.1 spec |
| pi (4) | Session | Run queue and workflows |
| pi-ceo (3) | Session | Voice task intake |
| pipeline (1) | Session | Run a pre-registered AI pipeline |
| research (2) | Session | Web research with Claude; GitHub and Hugging Face source search |
| satellites (1) | Session | Dispatch a work package to a satellite business through Linear |
| search (1) | Session | Search (no header comment) |
| settings (5) | Session | Connected mailbox settings and disconnect |
| skills (1) | Session | Skill health records |
| social (12) | Session | Social platform connect, OAuth callback, posting |
| strategy (5) | Session | Strategy analysis and insights |
| studio (1) | Session | Visual Campaign Studio concept rounds |
| synthex (1) | Secret inside the route | AI citation report for a brand's keywords |
| telegram (3) | Session | Telegram feed and approval-button callback |
| vault (2) | Session | Encrypted credential vault entries |
| video (3) | Session | HeyGen talking-head generate and status |
| webhooks (8) | Public, signature | Provider callbacks (Plaud coaching, front-desk witness and others) |
| wiki (4) | Session | Wiki pages: list, search, fetch |
| work (1) | Session | Plain-English work intake, classified by system and type |
| xero (7) | Session (inferred) | Xero accounting (inferred from the name and CLAUDE.md) |

- Grounded 2026-10-23: per-group route file counts above come from a find over the api folder; the one-line descriptions come from each group's header comments — UG/src/app/api/*/route.ts (exit 0)
- Grounded 2026-10-23: POST /api/leads is public lead capture into crm_leads, with optional drip enrolment in the same call — UG/src/app/api/leads/route.ts
- Grounded 2026-10-23: POST /api/agent is the public site chat agent and authenticates by publishable site key checked inside the route — UG/src/app/api/agent/route.ts
- Grounded 2026-10-23: the frontdesk route returns 404 unless UNITE_FRONT_DESK_ENABLED is true — UG/src/app/api/frontdesk/chat/route.ts
- Grounded 2026-10-23: the citation-check route is protected by CRON_SECRET but /api/synthex is not on the proxy's public list, so a caller without a session would be stopped first (inferred) — UG/src/app/api/synthex/citation-check/route.ts; UG/src/proxy.ts

### 1.4 Library subsystems (src/lib, about 50 folders)

| Subsystem (files) | What it does | Customer relevant? |
|---|---|---|
| campaigns (14) | Campaign engine: brand DNA, campaign generation, multi-platform assets; drip processor | Yes, behind login |
| content (14) | AI content generation engine | Yes, behind login |
| site-agent (5) | Public chat agent grounding, site keys, quota | Yes, when a key exists |
| frontdesk (5) | AI Front Desk per-brand configuration; ships dark | Yes, when switched on |
| aiw (4) | AI-Website lead-capture payload, corpus and drip-idempotency helpers; imported by no page or route | Spec helpers only |
| integrations (37) | Calendar write, Analytics, Search Console, SendGrid, HeyGen, social, Stripe, Xero | Yes, founder side |
| studio (4) | Gemini image generation for Visual Campaign Studio concept rounds | Yes, behind login |
| brand-video (2) | Queue and render on-brand faceless videos | Yes, behind login |
| experiments (5) | A/B testing engine | Yes, behind login |
| crm (8) | Activity timeline and CRM helpers | Founder side |
| coaching (4) | Coaching sessions, with a recording-consent gate | Founder side |
| margot (13) | Founder-voice drafting and approval | Founder side |
| bookkeeper (11) | Bookkeeper workbench and BAS | Founder side |
| revenue (3) | Revenue panel maths | Founder side |
| metering (13) | Project cost metering | Founder side |
| legal (1) | Single read of the company ABN for the public legal pages | Yes, public pages |
| synthex (3) | AI citation tracker and sync verification | Partial, see 1.5 |

Internal plumbing, not customer facing: advisory, agent-pipeline, ai (38), anthropic, auth, ceo-board, coaches, command-centre (95), cron, email, founder-chat, founder-os, ideas, kanban, mcp, middleware, mission-authority, mission-control-next, navigation, nexus, notifications, obsidian, operating-brain, operator-gateway, provider-pool, rag, research, security, strategy, supabase, webhooks, weekly-tasks, wiki, work.

- Grounded 2026-10-23: lib/aiw holds four helper files (capture schema, corpus, drip idempotency, public paths) and no file under src/app imports lib/aiw (the control search for site_keys found three route files) — UG/src/lib/aiw; grep over UG/src/app
- Grounded 2026-10-23: COMPANY_ABN is the single read of the company ABN and is a founder-supplied fact — UG/src/lib/legal
- Grounded 2026-10-23: the citation tracker runs in mock mode when PERPLEXITY_API_KEY is absent, and its Google AI Overview signal is always inferred, never live — UG/src/lib/synthex/citation-tracker.ts (header comments)

### 1.5 Customer-relevant functions

| Function | Path | Status | Gate or note |
|---|---|---|---|
| Public lead capture to CRM | UG/src/app/api/leads/route.ts | Shipped in code | Rate-limited; consent-gated drip enrolment; business keys unite-smb (/grow) and unite-cards (/cards/order) |
| Follow-up email drip | UG/src/lib/campaigns/drip-processor.ts; UG/src/app/api/cron/drip-process | Partial | Sends only when DRIP_LIVE_SEND_ENABLED is exactly true; cron every 30 minutes; F10 |
| Public AI chat agent | UG/src/app/api/agent/route.ts; UG/public/widget/nexus-agent.js; UG/src/lib/site-agent/ | Partial | Needs a minted site key with allowed origins (F9); durable quota; streaming |
| Chat admin: keys and embed snippet | UG/src/app/(founder)/founder/site-agent | Shipped in code | Founder only |
| Voice call-to-action | UG/src/app/api/agent/voice/signed-url/route.ts | Needs founder | Dark until a site key and ELEVENLABS_SITE_AGENT_ID exist (F11) |
| AI Front Desk | UG/src/app/api/frontdesk/chat/route.ts; UG/src/lib/frontdesk/ | Partial | Ships dark behind a flag |
| Campaign, content and studio engines | UG/src/lib/campaigns/; UG/src/lib/content/; UG/src/app/api/studio/turn | Shipped in code | Founder only; production use not verified |
| A/B experiments | UG/src/app/api/experiments/ | Shipped in code | Founder only |
| Social connect and publish | UG/src/app/api/social/ | Needs founder | App secrets for Facebook, LinkedIn, TikTok (F6) |
| Analytics and Search Console data | UG/src/lib/integrations/google-analytics; google-search-console | Needs founder | Connect Google (F2) |
| AI citation check | UG/src/lib/synthex/citation-tracker.ts | Partial | Mock without a key; Google signal inferred only |
| Talking-head and brand video | UG/src/app/api/video/generate; UG/src/app/api/brand-video/generate | Partial | HeyGen avatar and voice flagged stale (24/07/2026) |
| Living business cards | UG/src/app/cards/ | Shipped | Pages live; order payment path unproven |
| Stripe Payment Link on /grow | UG/src/app/grow/packages.ts | Needs founder | Link variables unset, so no pay button (F7) |
| Bookkeeper, BAS and Xero | UG/src/app/api/bookkeeper/; UG/src/app/api/xero/ | Needs founder | Xero connection (F3); internal use |

- Grounded 2026-10-23: live sends need DRIP_LIVE_SEND_ENABLED to be exactly 'true' on the server — UG/src/lib/campaigns/drip-processor.ts lines 52 to 58
- Grounded 2026-10-23: pay buttons appear only when an https buy.stripe.com link is set in STRIPE_PAYMENT_LINK_LOCAL_GROWTH, STRIPE_PAYMENT_LINK_WEBSITE_FOUND or STRIPE_PAYMENT_LINK_LEAD_MACHINE — UG/src/app/grow/packages.ts lines 72 to 85
- Grounded 2026-10-23: no file in src, public html or js other than the admin snippet (SiteAgentAdminClient.tsx) and the script itself mentions nexus-agent, so no public page loads the chat widget — grep over UG/src and UG/public (exit 0)
- Grounded 2026-10-23: no review-request, booking or client-portal implementation exists in apps/web; the only regex hits were the /grow package text and unrelated internal review features — grep over UG/src (*.ts, *.tsx, non-test)
- Grounded 2026-10-23: the HeyGen avatar and voice configuration is flagged STALE (24/07/2026) — SK/library/connections.md

### 1.6 Founder-held gates that affect the customer menu

| Item | What it unlocks | Status |
|---|---|---|
| F2 Click Connect Google | Google Analytics, Search Console, Gmail, Calendar, Drive data | Open, oldest, 109 days |
| F3 Xero | Accounting data (internal) | Open |
| F5 LINEAR_API_KEY | Linear sync | Open |
| F6 Social app secrets (Facebook, LinkedIn, TikTok) | Social publishing | Open |
| F7 Stripe connection | Pay buttons on /grow | Open |
| F9 Mint the first production site key with allowed origins | AI chat on public pages | Open |
| F10 Controlled test recipient and approval of one test drip | Follow-up emails | Open |
| F11 Sign-off on @elevenlabs/react and ELEVENLABS_SITE_AGENT_ID (after mint cap UNI-2917) | Voice call-to-action | Open |

F1, F4 and P9 were not checked for customer relevance.

- Grounded 2026-10-23: 11 founder-queue items are open and 2 resolved; the oldest is F2 at 109 days — node scripts/founder-queue.mjs in UGR (integrity OK); UGR/FOUNDER-QUEUE.md
- Grounded 2026-10-23: the F-item meanings above were read from the queue file earlier in this task; only F2's text and the counts were re-read at write time — UGR/FOUNDER-QUEUE.md

## 2. Skills as services (36 customer-facing skills)

All 36 folders exist under SK (none missing). "Registry" is what `SK/library/connections.md` says about the dependency: HEALTHY and NEEDS AUTH are its own status words; "listed" means a row with no status word; "not listed" means no row. The registry rows carry no dates, so they are leads, not proof.

Note 1, DataForSEO: the registry lists it as "wired inside seo* skills" with no status word. The read-only preflight check for the SEO skills exited 2 (not configured) on this MacBook. Six skills depend on it: seo, seo-audit, seo-page-fix, seo-gbp-audit, seo-rankings, seo-report-pdf. I did not check the Mac Mini or the PC.

Note 2, naming: the three pi-seo-* skills are internal code-security scanners, not search SEO.

### 2.1 Search and AI visibility

| Skill | What it delivers | Needs to run | Registry |
|---|---|---|---|
| seo | Full SEO toolkit on real Google data: keywords, competitors, rank tracking, backlinks, technical crawl, content gaps, client PDF; hands work to the seo-* skills | DataForSEO credential | Note 1 |
| seo-audit | Audit by five specialist agents with a 0 to 100 score and prioritised plan | DataForSEO credential | Note 1 |
| seo-page | Deep check of one URL: on-page, content, meta, schema, images, performance | The URL | No row needed (inferred) |
| seo-page-fix | Itemised fix list for one URL that a developer can act on | DataForSEO; GBP data; Linear | Note 1; Linear HEALTHY (desktop); GBP not listed |
| seo-schema | Detects, checks and writes Schema.org JSON-LD | The page or business details | None needed |
| seo-sitemap | Checks an XML sitemap or generates one from industry templates | A site URL | None needed |
| seo-programmatic | Plans pages generated at scale, with thin-content and index-bloat safeguards | A data source | None needed |
| seo-gbp-audit | Checks Google Business Profile primary category fit; recommends a category set against competitors | GBP details; DataForSEO and Search Console named; Linear | Note 1; GBP and Search Console not listed |
| seo-gbp-posting | Writes an 8-week GBP calendar: 2 posts a week with call to action, image brief, tracked link | GBP details | GBP not listed |
| seo-rankings | Live Google position check for a domain across a keyword list, one next action each | DataForSEO SERP API | Note 1 |
| seo-report-pdf | Client-ready PDF from a saved audit: score gauges, plan, keyword tables, competitors | A saved DataForSEO audit | Note 1 |
| geo-optimization | The standard for being found and cited by AI assistants: llms.txt, JSON-LD, WebMCP, agent readiness, answer-engine content | Nothing external | None needed |
| eeat | Scores content for experience, expertise, authority and trust before it ships; returns fixes | Nothing external | None needed |
| nextjs-image-seo | Image fixes in a Next.js code base for SEO and accessibility | A Next.js code base | None needed |

### 2.2 Copy, claims, social and brand

| Skill | What it delivers | Needs to run | Registry |
|---|---|---|---|
| marketing-orchestrator | Entry point for the marketing package: reads a brief and runs copy, social, launch and video steps in order | The marketing-* skills; Remotion for video; Linear | Linear HEALTHY (desktop); Remotion is a local tool |
| marketing-copywriter | Long-form copy (landing pages, blogs, email sequences, ads) in the brand's voice | Brand and audience files | None needed |
| marketing-social-content | Short social posts (LinkedIn, X threads, Instagram captions, TikTok hooks); hands video shorts to Remotion | Brand and audience files; Meta login to publish | Meta not listed |
| marketing-launch-runbook | A day-by-day launch runbook from 30 days before to 30 days after, with owners, gates, contingencies | Campaign, positioning and channel plans; Linear; Telegram | Linear HEALTHY; Telegram HEALTHY |
| nexus-copywriter | Quality gate for any client or public words: sourced claims, active calls to action, a testable conversion idea | Reading and web search only | None needed |
| claim-verifier | Last gate before copy ships: each factual claim tied to evidence or cut; Australian Consumer Law deny-list; frozen evidence ledger | Nothing external | None needed |
| brand-guardian | Reviews non-code output against each business's brand voice and facts before it reaches a client | Nothing external | None needed |
| connecting-meta-facebook-instagram | Fixes or sets up Facebook and Instagram login and posting permissions in a web app | A Meta app; a browser | Meta not listed (F6 open) |

### 2.3 Video and creative

| Skill | What it delivers | Needs to run | Registry |
|---|---|---|---|
| brand-video | Faceless on-brand videos from a topic: script, ElevenLabs voice-over, one styled image per beat, 1080p stitch, optional unlisted YouTube upload | ElevenLabs key; image generator; ffmpeg; YouTube upload | ElevenLabs listed; Margot image tool HEALTHY; YouTube not listed |
| video-director | Creative director for any video brief; runs the script, voice, edit, grade and sound team | Remotion; ElevenLabs; HeyGen; Supabase; Telegram | ElevenLabs listed; HeyGen listed with a STALE CONFIG warning; Supabase and Telegram HEALTHY |
| nexus-viral | One idea into a 9:16 short plus eight platform cuts, grounded in live trend research, through the internal Synthex video engine | Synthex video engine; Artlist; YouTube and Meta to publish | Artlist listed; YouTube and Meta not listed; Exa HEALTHY |
| heygen-director | Presenter and avatar videos through the HeyGen tool, including other languages | HeyGen account and avatar | Listed with STALE CONFIG (24/07/2026) |
| remotion-production | Production checks and render evidence before a Remotion video counts as shippable | A Remotion project | Local tool, no row |
| creative-director | Turns a short prompt into a deck, page, campaign or prototype: finds the client, asks only the gaps, routes to specialists, runs a polish gate | Artlist tool; Linear | Artlist listed; Linear HEALTHY |
| impeccable | Design review and polish for websites, landing pages, dashboards and forms | `npx impeccable` and a browser | Browser tools HEALTHY |
| design-system | Routes any UI task to the right design skill | Playwright | Local tool, no row |

### 2.4 Onboarding and billing

| Skill | What it delivers | Needs to run | Registry |
|---|---|---|---|
| client-portal-provision | Hour-1 client set-up from a name and email: Linear project, portal content in Supabase, Telegram intake bot, welcome email, ping to Phill | The Pi-Dev-Ops provisioner script; Linear; Supabase; email; Telegram | Linear, Supabase, Telegram HEALTHY; email (SendGrid) not listed |
| sow-draft | Milestone statement of work (4 to 7 milestones, deposit percentage) after an ABN and GST check on the ABR public lookup | ABR lookup | ABR not listed |
| stripe-milestone-invoice | Stripe customer, product, GST registration, deposit payment link and draft invoices from the statement of work | Stripe key resolved from the local env file, never pasted | Stripe (Unite-Group) HEALTHY |

### 2.5 Internal code security (not search SEO)

| Skill | What it delivers | Needs to run | Registry |
|---|---|---|---|
| pi-seo-scanner | Prioritises code-security scan findings: blast radius, false positives, fix now or later | Pi-SEO scan results | Not a connection |
| pi-seo-health-monitor | Portfolio code-health trends and alert digests from scan history | Scan history files | Not a connection |
| pi-seo-remediation | Step-by-step fix cards for findings that cannot be fixed automatically, such as leaked keys | Pi-SEO findings | Not a connection |

- Grounded 2026-10-23: 36 skill folders were read for name and description; none missing; the folder ai-website-provision does not exist — SK/<name>/SKILL.md; ls of SK/ai-website-provision (exit 2)
- Grounded 2026-10-23: dependencies per skill come from a keyword scan of each SKILL.md and are leads until the skill is run — SK/<name>/SKILL.md
- Grounded 2026-10-23: the registry lists DataForSEO as "wired inside seo* skills" with no status word; it lists Linear (desktop HEALTHY, cloud NEEDS AUTH), Supabase HEALTHY, Telegram HEALTHY, Stripe for Unite-Group HEALTHY, Margot HEALTHY, Exa HEALTHY, and a separate claude.ai Stripe connector NEEDS AUTH; it has no row for Google Business Profile, Search Console, Analytics, YouTube upload, SendGrid, the ABR lookup or Meta login — SK/library/connections.md (87 lines, rows undated)
- Grounded 2026-10-23: the SEO skills' read-only credential check printed the DataForSEO setup notice and exited 2 on this MacBook — SK/seo/scripts/preflight.sh (exit 2)

## 3. Customer-facing menu

Status words as in 1.0. "On unite-group.in?" answers one question: does our own site show or run this today? Live facts come from the three fetched pages and the repo copy.

### 3.1 Website build

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Site section generated from a Google Business Profile, copy checked by the estate validators | Partial: generate stage live in Synthex code, deployed state unproven | SX/lib/site-generator/; SX/lib/ai-websites/generate-for-org.ts; SX/app/api/ai-websites/generate/route.ts | No example site shown |
| 5-page site with chat and lead capture, hosting and care (sold on /grow) | Planned: embed, capture, deploy stages pending; kit K7 catalogued, not built | SK/ai-website/SKILL.md; SX/lib/kits/catalogue.ts | Sold, not shown running |
| On-page fixes to a live site | Planned: kit K8, one artefact | SX/lib/kits/catalogue.ts | No |
| Design and UX review before build | Shipped (skills) | SK/impeccable; SK/design-system | Not applicable |

### 3.2 SEO foundation

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| SEO audit with score and plan | Needs founder credential (DataForSEO) | SK/seo-audit; preflight exit 2 | No sample; the free audit on /grow promises one |
| Single-page check and fix list | Partial: seo-page needs no paid tool, seo-page-fix needs DataForSEO | SK/seo-page; SK/seo-page-fix | No |
| Schema, sitemap and trust checks | Shipped (skills) | SK/seo-schema; SK/seo-sitemap; SK/eeat | Partly: structured data on /grow only; our sitemap omits our public pages |
| Search-engine onboarding (Search Console, Bing, IndexNow) | Planned: kit K1 has 6 artefacts, kit not built | SX/lib/kits/catalogue.ts | No verification tag found in the repo copy |
| Technical SEO audit | Partial: kit K4 has 4 artefacts | SX/lib/kits/catalogue.ts | No |
| Rank checks and PDF report | Needs founder credential (DataForSEO) | SK/seo-rankings; SK/seo-report-pdf | No |

### 3.3 AEO and GEO (found in AI answers)

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| AI-readiness files: llms.txt, structured data, agent readiness | Shipped as a standard; our own files contradict it | SK/geo-optimization; UG/public/llms.txt | Yes, but wrong: llms.txt says there is no public offer |
| Monthly AI-answer checks (ChatGPT, Perplexity, Google) | Partial: mock without a key, Google signal inferred; Synthex meter is a proposal | UG/src/lib/synthex/citation-tracker.ts; SX/docs/superpowers/specs/2026-10-22-answer-engine-visibility-design.md | No result for unite-group.in shown |
| Content trust scoring | Shipped (skill) | SK/eeat | Not applicable |

- Grounded 2026-10-23: Synthex has a typed kit catalogue of 14 kits (K1 to K14) plus a client-manifest entry, with 47 artefacts marked wired and 8 not wired; the kits themselves are not built — SX/lib/kits/catalogue.ts; SX/docs/superpowers/specs/2026-10-22-kit-library-design.md (status line, 22/10/2026)
- Grounded 2026-10-23: the answer-engine visibility spec is "proposal (22/10/2026), not approved for build"; lib/geo-citation holds three files (ai-overview-adapter, query-generator, run-weekly-monitor) — SX/docs/superpowers/specs/2026-10-22-answer-engine-visibility-design.md; SX/lib/geo-citation/
- Grounded 2026-10-23: the channel read-back spec is "proposal (22/10/2026), not approved for build" — SX/docs/superpowers/specs/2026-10-22-channel-readback-design.md

### 3.4 Local SEO and Google Business Profile

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Profile category audit | Partial: needs profile data | SK/seo-gbp-audit | No profile link on the site |
| 8-week posting calendar | Shipped as a calendar writer; live posting not evidenced | SK/seo-gbp-posting | No |
| Profile set-up and upkeep, Bing Places, directory listings | Planned: kit K5, 4 of 5 artefacts wired, kit not built | SX/lib/kits/catalogue.ts | Unknown whether Unite Group has a profile |
| A page for each service area (sold in Lead Machine) | Planned: planning skill only | SK/seo-programmatic | Not applicable to our own business (inferred) |

### 3.5 Analytics and consoles

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Analytics and Search Console data in the CRM | Needs founder credential (F2) | UG/src/lib/integrations/google-analytics; google-search-console | Our site carries Vercel Analytics only |
| Measurement set-up: GA4, tag manager, consent | Planned: kit K2, 4 artefacts; branch feature/k2-ga4-authority suggests work in progress | SX/lib/kits/catalogue.ts | No |
| Before and after speed and visibility scores (sold in Website + Found) | Planned: no producing code found | UG/src/app/grow/packages.ts | No scores shown for any site |

### 3.6 Social publishing

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Connect Facebook, Instagram, LinkedIn, TikTok | Needs founder credential (F6) | UG/src/app/api/social/; SK/connecting-meta-facebook-instagram | No social links or posts shown |
| Draft, approve and promote to a social post | Shipped in code, founder only | UG/src/app/api/content/[id]/promote/route.ts | Not applicable |
| 4 owner-approved posts a week with a calendar | Planned: kit K9 has 4 artefacts; read-back spec is a proposal | SX/lib/kits/catalogue.ts | No |

### 3.7 Living business cards and films

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Living business card: film opener, contact details, one-tap save, one link or QR | Shipped (pages live); order payment path unproven | UG/src/app/cards/; https://unite-group.in/cards (23/10/2026) | Yes |
| Order page: ready-made $249, made-for-you $449, one-off, GST included | Shipped (live page and the home at 2bfd888ef agree, 24/10); no order placed, so completion unproven | https://unite-group.in/cards/order (23/10/2026); UG/src/app/cards/order/ | Yes |
| 11 film openers (ten editions plus the signature reveal), labelled AI-generated | Shipped | UG/src/app/cards/editions.ts | Yes; the fetch could not confirm a video player |
| Faceless brand videos, presenter videos, viral shorts | Partial: skills exist; HeyGen avatar flagged stale | SK/brand-video; SK/heygen-director; SK/nexus-viral | Only the card films are shown |

- Grounded 2026-10-23: the live /cards page lists 11 film openers (Signature reveal, Blueprint, Forge, Constellation, Ink, Rewind, Skyline, Origami, Portal, Restoration, Magnet) under a "Ten editions" heading, shows no prices, no chat widget and no testimonials — https://unite-group.in/cards (fetched 23/10/2026)
- Grounded 2026-10-23: the live /cards/order page says "One-off price, GST included. No subscription.", offers Ready-made at $249 and Made for you at $449, says payment is through Stripe, offers a call-me option, and shows no offline banner — https://unite-group.in/cards/order (fetched 23/10/2026, condensed by the fetch tool)
- Grounded 2026-10-23: the repo copy of the order page carries an "orders-offline / not online yet" banner and the proxy comment calls it an enquiry page with "no payment", so production is ahead of this copy — UG/src/app/cards/order/order-view.tsx (read earlier today); UG/src/proxy.ts
- Grounded 2026-10-24: at origin/main 2bfd888ef, order-view.tsx shows a tier only while STRIPE_PAYMENT_LINK_CARD_READY or STRIPE_PAYMENT_LINK_CARD_CUSTOM holds an https buy.stripe.com link (lines 16, 23, 30) and renders the NOT ONLINE YET banner otherwise (lines 72-73); the live page showed both tiers on 23/10, so both links are set in production. proxy.ts line 79 still says "no payment" (stale comment). Commits: f967ab68d (#1215, 23/10) added the showroom and order page, f6a691f5c (#1217, 23/10) the poster crop — ssh read of the Mini home clone
- Grounded 2026-10-23: the proxy comment describes /cards as "ten editions + signature reveal", which explains the 11 clips under a "Ten editions" heading — UG/src/proxy.ts
- Grounded 2026-10-23: editions.ts defines 11 clips, each marked "AI-generated clip (Higgsfield)" — UG/src/app/cards/editions.ts lines 39 to 62

### 3.8 AI chat and voice

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Embeddable AI chat for a customer's site | Partial: built, running on no public page; needs F9 | UG/src/app/api/agent/route.ts; UG/public/widget/nexus-agent.js | No |
| Voice call-to-action | Needs founder (F11) | UG/src/app/api/agent/voice/signed-url/route.ts | No |
| AI Front Desk | Partial: ships dark behind a flag | UG/src/app/api/frontdesk/chat/route.ts | No |

### 3.9 Lead capture and follow-up

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Website form to CRM lead | Shipped in code; form visible live; submission not tested by me | UG/src/app/api/leads/route.ts; UG/src/app/grow/lead-form.tsx | Yes: /grow and /cards/order |
| Consent-gated follow-up emails | Partial: dormant; needs F10 | UG/src/lib/campaigns/drip-processor.ts | Not visible to a visitor |
| Free AI-visibility audit | Promised on /grow; no code found that produces the report | UG/src/app/grow/page.tsx | Promised, not shown |

- Grounded 2026-10-23: the live /grow page offers a "Get a free AI-visibility audit" form (name, business, email, phone, website, interest, notes, marketing consent) that checks site speed, Google profile and AI-assistant mentions — https://unite-group.in/grow (fetched 23/10/2026)
- Grounded 2026-10-23: the /grow lead form posts with business_key unite-smb and the cards enquiry form with unite-cards — UG/src/app/grow/lead-form.tsx; UG/src/app/cards/order/enquiry-form.tsx (read earlier today)

### 3.10 CRM and email

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Contacts, opportunities, boards, notes | Shipped, founder only (single-user product) | UG/src/app/(founder)/founder/contacts and siblings | No, behind login by design |
| Email campaigns and compliant sequences | Partial: engine in code, live send dormant; kit K11 catalogued | UG/src/app/api/email/; SX/lib/kits/catalogue.ts | No |

### 3.11 Reviews and reputation

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Review requests and replies (sold in Local Growth) | Planned: no implementation in apps/web; kit K6 has 1 artefact | grep over UG/src; SX/lib/kits/catalogue.ts | No reviews, testimonials or case studies on any public page |

### 3.12 Reporting

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Monthly report: calls, enquiries, reviews | Planned: kit K14 has 2 artefacts, kit not built | SX/lib/kits/catalogue.ts | No sample report |
| Founder dashboards and KPIs | Shipped, internal | UG/src/app/api/dashboard/ | No |

### 3.13 Client portal and onboarding

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Hour-1 client set-up | Shipped as an internal script, not a client-facing portal | /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py; SK/client-portal-provision | No |
| Online booking | Planned: none found; the chat agent prompt mentions booking only | UG/src/app/api/agent/route.ts | No |

### 3.14 Billing and trust

| Item | Status | Proof | On unite-group.in? |
|---|---|---|---|
| Statement of work, Stripe deposit link and invoices | Shipped as internal skills; the money step is founder-gated | SK/sow-draft; SK/stripe-milestone-invoice | No |
| Pay online for a /grow package | Needs founder credential (F7) | UG/src/app/grow/packages.ts | No pay button in the fetched page |
| Company ABN on public pages | Needs founder decision: the footer on all three offer pages reads "ABN pending" | https://unite-group.in/grow (23/10/2026); UG/src/lib/legal | Yes, and it reads pending |

- Grounded 2026-10-23: the live /grow page shows Local Growth at $397 a month plus $495 setup, Website + Found at $497 a month plus $2,495 setup, and Lead Machine at $995 a month plus $3,995 setup, all AUD excluding GST, each with a "Free audit first" button and no pay button — https://unite-group.in/grow (fetched 23/10/2026)
- Grounded 2026-10-23: the package list in code matches those prices and inclusions (24/7 AI chat, Google Business Profile upkeep, review requests and replies, monthly report; 5-page site with chat and lead capture, structured data and llms.txt, before and after scores; monthly AI-answer checks, service-area pages, 4 social posts a week each approved by the owner, one short video a month) — UG/src/app/grow/packages.ts lines 15 to 59
- Grounded 2026-10-23: the live /grow page shows no chat widget, testimonials, reviews, case studies or before and after examples, and the footer reads "Unite-Group Nexus Pty Ltd · ABN pending" — https://unite-group.in/grow (fetched 23/10/2026)
- Grounded 2026-10-23: structured data (JSON-LD) is written only by the /grow page and its packages file; the fetch tool could not show it in the converted text — UG/src/app/grow/page.tsx; UG/src/app/grow/packages.ts (grep for application/ld+json across UG/src, non-test)
- Grounded 2026-10-23: the cards footer also reads ABN pending — https://unite-group.in/cards (fetched 23/10/2026)

### 3.15 AI-Websites product line (the closest thing we have to a website factory)

The idea: a normal-looking local-business site with an AI agent, lead capture, follow-up and a CRM under the hood. The `ai-website` skill owns the seven-stage sequence and says to run only what is live and report the rest as pending.

| Stage | Skill says | What the code shows | My reading |
|---|---|---|---|
| 1 Intake | Ready | An inline step in the skill: business, profile location, brand, deploy target | Manual, ready |
| 2 Generate | Live (Synthex phases 3 and 4) | SX/lib/site-generator/ (14 files incl. builder, validators, JSON-LD, copywriters); SX/lib/ai-websites/generate-for-org.ts; SX/app/api/ai-websites/generate/route.ts; tool generate_site_from_gbp at SX/lib/services/ai/studio-tools/index.ts line 608 | Shipped in code; deployed state unproven |
| 3 Embed agent | Pending phase 2 | UG has the chat route, widget script and site keys; the generator does not embed them; no public page loads the script | Engine built, not connected; needs F9 |
| 4 Capture to CRM | Pending phase 2 | UG POST /api/leads is built and used by two site forms; SX bindLeadCapture() targets it, but only tests call it; lib/aiw helpers are imported by no route | Partly built; the skill's state column is out of date (inferred) |
| 5 Follow-up drip | Pending phase 2 | Drip tables, processor and a 30-minute cron exist; sending is dormant | Built, dormant; needs F10 |
| 6 Deploy | Pending phase 2 | No deploy or revalidate route found; a human deploy gate is intended | Planned |
| 7 Provision into Synthex | Pending phase 5 | The skill folder ai-website-provision does not exist | Planned; framing flagged below |

Flagged framing: the skill's stage 7 ("client onboarding/pricing") and the plan's sections 2 and 3 (read earlier today) treat Synthex as a business we sell to clients. Under the founder rule Synthex is the internal agency, so this is wrong framing and is not carried into the menu or the landing page. Stage 7 should be reworded or dropped when the skill is next edited.

Why it matters for the landing page: the Website + Found package is this pipeline. Until stages 3 to 6 are connected, we cannot honestly say unite-group.in was built by it or show it running there.

- Grounded 2026-10-23: the ai-website skill's state table lists Intake ready, Generate live, and stages 3 to 6 pending phase 2, and stage 7 pending phase 5 — SK/ai-website/SKILL.md
- Grounded 2026-10-23: ai-website-generate describes Synthex lib/site-generator, the generate_site_from_gbp tool and POST /api/ai-websites/generate as "merged + deployed"; I saw the code in the worktree but not the deployment — SK/ai-website-generate/SKILL.md; SX/lib/site-generator/
- Grounded 2026-10-23: site-generator holds 14 files (README, brand-presets, builder, copywriter, index, industry-starters, jsonld, lead-capture, llm-copywriter, pipeline, profile-fetcher, template, types, validators) — SX/lib/site-generator/ (ls, SX HEAD 05e03f8a3)
- Grounded 2026-10-23: bindLeadCapture is defined in lead-capture.ts, re-exported in index.ts and called only by a unit test; its default endpoint is /api/leads — SX/lib/site-generator/lead-capture.ts line 36; grep over SX/lib, SX/app, SX/tests
- Grounded 2026-10-23: the AI-Websites plan is absent from the Synthex worktree and present in the Unite-Group worktree (287 lines, shaped 10/07/2026) — SX/docs/superpowers/specs/2026-07-10-ai-websites-design.md (ls exit 2); UGR/docs/superpowers/specs/2026-07-10-ai-websites-design.md
- Grounded 2026-10-23: the folder SK/ai-website-provision does not exist — ls (exit 2)

## 4. Dogfood gap list (landing-page priority order)

Items we would sell, or must show to be believed, that our own site does not yet run or show. Order is what the landing page needs first.

| # | Gap | Proof | Smallest next step |
|---|---|---|---|
| 1 | No public front door: `/` redirects to login in the repo copy, and the sitemap names `/` as the public entry | UG/src/app/page.tsx; UG/public/sitemap.xml | Decide the public home and add it to the proxy allow-list (founder decision) |
| 2 | AI chat is the first thing Local Growth sells, but no public page loads the widget | grep result in 1.5; live /grow | Mint a production site key for unite-group.in (F9), then load the widget on the landing page, /grow and /cards |
| 3 | AI-readiness files say the opposite of the pitch: llms.txt says there is no public landing page, contact form or pricing page and sends agents to synthex.social (wrong framing); robots.txt blocks GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web; the sitemap omits /grow, /cards and /cards/order | UG/public/llms.txt (14/10/2026); UG/public/robots.txt; UG/public/sitemap.xml (10/08/2026) | Rewrite llms.txt to describe the offer, add the three pages to the sitemap, decide the AI-crawler policy (founder), keep /founder and /api disallowed |
| 4 | Structured data on /grow only; none on the cards pages or a home page | grep result in 3.14 | Add Organization and Offer data to the landing page and cards pages; check with the seo-schema skill |
| 5 | No proof of results: no before and after scores, sample monthly report or AI-answer check for unite-group.in, though /grow promises all three | live /grow; no producing code found | Run the free checks on our own site and publish dated results; build the report from our own data first |
| 6 | The free audit has no visible machinery: the form posts a lead, nothing produces an audit report, and the DataForSEO audit skills cannot run here | UG/src/app/grow/page.tsx; route list in 1.3; preflight exit 2 | Define what the free audit returns using tools that need no DataForSEO (seo-page, geo-optimization, citation tracker), or add the credential (founder) |
| 7 | No online payment on /grow, and the cards order page shows Stripe payment on the live page while the repo copy says orders are not online | UG/src/app/grow/packages.ts; live /cards/order; repo order page | F7, then one founder-run test order end to end before payment is advertised |
| 8 | Trust: the footer on all three offer pages reads "ABN pending" beside live prices, and the order page says "GST included" | live fetches; UG/src/lib/legal | Founder confirms ABN and GST registration and sets COMPANY_ABN |
| 9 | No reviews, testimonials or case studies on any public page, and no review engine in apps/web | live fetches; grep in 1.5; kit K6 | Get one real customer's written consent for a case study (the Nexus doctrine page names CCW as the first paying external client; not re-checked). Never invent reviews |
| 10 | No social presence shown and social connect is blocked | F6; no social links in the fetched text | Founder supplies app secrets, connect one channel, show owner-approved posts |
| 11 | Video: card films are shown, no monthly video pipeline is shown, and the HeyGen setup is flagged stale | UG/src/app/cards/editions.ts; SK/library/connections.md | Embed one or two card films on the landing page; verify the HeyGen avatar and voice before any presenter video |
| 12 | Google presence is unknown: no profile link, no audit of Unite Group's own profile, no Search Console or Analytics tag in the repo copy | grep in 1.2 | Founder confirms whether a profile exists; Connect Google (F2); verify the domain in Search Console and Bing |
| 13 | AI-Websites: only the generate stage is live, so unite-group.in is not produced by, or shown running on, the pipeline | table in 3.15 | Wire embed and capture into the generator output, then build the landing page with it |
| 14 | Booking and a client portal are implied by "monthly proof" and onboarding but not built | grep in 1.5; kit catalogue | Leave them off the first landing page, or add them only when built |

## Sources

Files (full paths):

- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/CLAUDE.md
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/docs/NORTHSTAR-SPEC.md
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/proxy.ts
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/page.tsx
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/layout.tsx
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/grow/page.tsx, packages.ts, lead-form.tsx
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/cards/ (page, editions.ts, order/order-view.tsx, order/enquiry-form.tsx)
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/api/leads/route.ts, agent/route.ts, agent/voice/signed-url/route.ts, frontdesk/chat/route.ts, synthex/citation-check/route.ts
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/lib/campaigns/drip-processor.ts, lib/synthex/citation-tracker.ts, lib/aiw/, lib/legal/, lib/site-agent/
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/public/llms.txt, robots.txt, sitemap.xml, widget/nexus-agent.js
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/.portfolio/PORTFOLIO.yaml
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/FOUNDER-QUEUE.md and scripts/founder-queue.mjs
- /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/docs/superpowers/specs/2026-07-10-ai-websites-design.md
- /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/site-generator/, lib/ai-websites/generate-for-org.ts, app/api/ai-websites/generate/route.ts, lib/services/ai/studio-tools/index.ts, lib/kits/catalogue.ts, lib/geo-citation/
- /Users/phillmcgurk/.claude-worktrees/syn-1070/docs/superpowers/specs/2026-10-22-kit-library-design.md, 2026-10-22-answer-engine-visibility-design.md, 2026-10-22-channel-readback-design.md
- /Users/phillmcgurk/.claude/skills/library/connections.md
- /Users/phillmcgurk/.claude/skills/<name>/SKILL.md for the 36 skills above, plus ai-website and ai-website-generate
- /Users/phillmcgurk/.claude/skills/seo/scripts/preflight.sh
- /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py

Live pages (fetched 23/10/2026, condensed by the fetch tool):

- https://unite-group.in/grow
- https://unite-group.in/cards
- https://unite-group.in/cards/order

## Open questions

1. Public front door: should `/` become the public landing page, or should the landing page live at another path and `/` keep redirecting? Either needs a proxy allow-list change and a founder decision. Founder context 24/10/2026 (Phill): "pi-dev-ops is my personal login ... on the login page I can log in that way, but nobody else can." Default adopted for the spec (D-root, reversible): `/` becomes the public landing page for signed-out visitors, a signed-in Phill still lands on the command centre, /auth/login stays at its route behind a small link, and no public sign-up or customer login is built.
2. Is production ahead of the repo copy for the cards pages? Which change added the prices and Stripe payment to /cards/order, and does an order complete a payment today? I did not place an order or submit any form. Answered 24/10/2026: a3e576e6e was behind; #1215 (UNI-2986) added the prices and Stripe Payment Links and #1217 the poster crop, both in origin/main 2bfd888ef. Still open: whether an order completes a payment (no order placed). 24/10: both links open live-mode Stripe Checkouts at A$249.00 and A$449.00 whose merchant is CARSI Pty Ltd; Phill confirmed the same day that this is deliberate (the CARSI Stripe account is the one linked to his bank account), so it is a copy note for the order page, not a decision; see [[living-business-cards-offer-2026-10-23]] question 15.
3. The order page says "GST included" while the footers on all three offer pages say "ABN pending". Is Unite-Group Nexus Pty Ltd registered for GST, and what is the ABN?
4. AI-crawler policy: keep robots.txt blocking GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web, or allow them on public pages so we can be cited? The block conflicts with the "found in AI answers" pitch.
5. Does Unite Group have a Google Business Profile, a Bing Places listing or social pages? Answered 24/10/2026 in part: Phill says Unite Group is online-only, and Google's guidelines allow a profile only for a business that meets customers face to face, so no Business Profile or Bing Places listing is created for Unite Group itself; the site carries OnlineBusiness markup with Search Console and Bing Webmaster instead ([[google-business-profile-online-only-and-home-page-position-map-2026-10-24]]). Which social pages really exist is still Phill's to confirm (for sameAs).
6. DataForSEO: is the credential held on the Mac Mini or the PC, or does it need buying? A memory note (lead only, 02/09/2026) says it was never credentialed and the registry says "wired".
7. Is the Synthex site generator deployed? The skill says merged and deployed; I only saw code on feature/k2-ga4-authority.
8. Should the AI-Websites skill and plan be corrected where they frame Synthex as a client business (stage 7, plan sections 2 and 3)?
9. What does the free audit return, and which tool produces it without DataForSEO?
10. The NorthStar 25/25 GREEN claim is four months old and contradicts its own bottom line. Re-verify before any customer claim rests on it.
11. Which real customer can be named in a case study, with written consent?

Not verified in this pass:

- Live state of llms.txt, robots.txt, sitemap.xml, JSON-LD and the `/` redirect (only the three pages were fetched; the rest is the repo copy at a3e576e6e, which is behind production for the cards pages). Re-checked 24/10/2026 against origin/main 2bfd888ef: page.tsx still redirects `/` to login, robots.txt still blocks GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web, sitemap.xml still lists only `/`, privacy and terms, llms.txt still calls the product "Unite Hub" and says there is no public marketing landing page, and JSON-LD still appears only under /grow.
- Production state of the drip, site keys, voice, Stripe payment links and any form submission path.
- Tests were not run; test files were not counted as evidence.
- DataForSEO on the Mac Mini and the PC.
- Whether the Synthex generator is deployed, and Synthex files at a single commit (the worktree HEAD moved from 15c93aae to 05e03f8a3 during the task).
- Credential state of ElevenLabs, HeyGen, Artlist and Higgsfield beyond the registry's words.
