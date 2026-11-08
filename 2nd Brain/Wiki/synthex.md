---
type: wiki
updated: 2026-10-22
last_review_by: Margot overnight-prep 2026-06-09
last_delta: 2026-07-16 — Unite-Hub → Unite-Group Nexus connector rename fully shipped to prod via PR #786 (merge ae1727bd), zero stale Unite-Hub strings live. Version contradiction still unresolved (package.json=2.0.1 vs CHANGELOG=v11.1 vs PROGRESS.md stuck 2026-02-16). 4 RLS leaks OPEN-TRUE. Awaiting [[founder]] call.
---

# Synthex

> **Naming (2026-07-16):** Synthex is a *product under* the [[unite-group-nexus-architecture|Unite-Group Nexus]] umbrella — not the umbrella itself. The Unite-Hub→Unite-Group Nexus rename residuals (connector code, `unitehub` service keys, `UniteHubWidget`) were cleared in Synthex PR #786 and deployed to prod 2026-07-16.

Marketing-automation and AI social/content platform, hosted at synthex.social. **State (16/10/2026):** Synthex's governance canon (`docs/governance/CLAUDE.md`, reconstructed 15/06/2026) defines it as an **internal Unite Group tool, not a public SaaS**; outside clients are served as a Unite Group **managed service** using Synthex internally. See [[ree-commercial-plan-2026-10]]. Earlier wording here — "sold to external clients (including white-label agency portals)" and "over 1,000 active users" — is **UNVERIFIED** legacy public-SaaS copy, also flagged in Synthex's README. Do not quote it. The [[pathway-to-2b-2026-2028|pathway]] still targets external Synthex revenue: founder decision on SaaS vs managed service ([[ree-contradictions-and-open-decisions-2026-10]]).

**GitHub:** CleanExpo/Synthex  
**Version:** 2.0.1 (package.json) / v11.1 latest changelog release (2026-03-24)  
**Production:** https://synthex.social  
**Primary external client using Synthex:** [[ccw]] — uses Synthex for outbound email, segmentation, and campaign triggers driven by CRM-ERP events.

**UNVERIFIED (16/10/2026):** the "2.2x average engagement boost and 87% time savings" figures are legacy README marketing copy with no measured source. Do not quote them. Search-intelligence work (REE) lives in [[search-intelligence/ree-reverse-engineer-everything|REE]].

## Operator Cockpits

- [[chorus-agent-platform-2026-05-19]] - candidate external cockpit for Synthex
  Marketing Agency research, engineering support, campaign drafting, diagrams,
  and creative ideation. Integration remains adapter-gated until the Chorus
  URL/auth contract is verified.

## Synthex intelligence (22/10/2026)

Research map for building the agency: [[synthex-intel-00-hub]]. It covers Synthex as built ([[synthex-intel-01-synthex-as-built]]), the big agency groups, AI marketing platforms, automation stacks, current LLM vendor docs and trends.

## Targets

**Founder rule (repeated many times):** Synthex is the internal AI marketing agency for Unite-Group Nexus. It is not a SaaS or a public product. Its targets are functional and reliability targets for Unite Group's own marketing operations. The earlier targets here (retention, pricing tiers and subscription revenue) were wrong framing and have been removed (22/10/2026).

- Approved posts publish on schedule, and a failed publish is visible, never silent ([[synthex-intel-01-synthex-as-built]] found the publish-queue drain is not scheduled on main).
- Every channel's results are read back. A read that fails shows as unknown, never as zero.
- Every brand's output passes its approval gate before anything is published or spent.
- Unite-Group CRM missions reach Synthex and Synthex results flow back to the mission.
- Every model and API Synthex calls is current, with retired IDs removed on schedule.

## Agent Coverage

- **CFO bot:** Synthex cost to run (model, media and API spend) per brand and per campaign.
- **CMO bot:** campaigns for Unite Group's own businesses and managed-service clients.
- **QA bot:** publish failures, read-back gaps and approval-gate bypasses.

## Core Features

- **AI Content Intelligence:** Viral pattern analysis, persona learning, trend prediction, multi-provider AI generation (OpenRouter, Claude, Gemini, GPT)
- **Multi-Platform Scheduling:** Unified publishing across 9 networks (YouTube, Instagram, TikTok, X, Facebook, LinkedIn, Pinterest, Reddit, Threads), optimal time determination, visual calendar, bulk scheduling, timezone intelligence
- **Analytics & Discovery:** Real-time metrics, competitor analysis, ROI tracking, custom reporting, trending topics, hashtag research, visual asset library
- **Collaboration:** Role-based access, approval workflows, client portals, internal notes
- **GEO/SEO Engine:** Enterprise SEO framework (10,000+ pages), AI search visibility (AIO/Perplexity/ChatGPT citations), entity coherence + citation tracking, E-E-A-T framework, autonomous A/B testing, self-healing content pipeline

## Technology Stack

- **Frontend:** Next.js 15 (App Router), TypeScript 5, Tailwind CSS, Framer Motion, Radix UI — WCAG 2.1 AA compliant
- **Backend:** Node.js 22 LTS, Supabase (PostgreSQL + connection pooling), Prisma 7.5.0 (~201 models per repo CLAUDE.md 2026-04-27), Redis via Upstash (serverless), Vercel multi-region edge deployment, BullMQ background job queues
- **AI:** OpenRouter (primary gateway), Anthropic SDK, Google AI SDK, OpenAI SDK, Vercel AI SDK
- **Integrations:** Stripe (subscription + webhooks), SendGrid + Resend (transactional email), OAuth 2.0 Google/GitHub via Supabase Auth (Synthex CLAUDE.md hard rule: Supabase only — never Clerk/NextAuth/Auth.js)
- **Security:** SOC 2 Type II + GDPR compliant, end-to-end encryption, CRON_SECRET enforced on all 21 cron routes (v11.1)
- **Build:** `next dev --turbopack` (dev), `next build --webpack` (prod), Turbopack for dev HMR

## Changelog Summary (key milestones)

| Version | Date | Milestone |
|---------|------|-----------|
| v11.1 | 2026-03-24 | SWARM Audit Sprint: audit logging, WCAG fixes, CSP unsafe-inline removed |
| v11.0 | 2026-03-23 | Obsidian markdown importer, real PDF reports, GDPR data export |
| v10.0 | 2026-03-19 | 498-route reference system, SSRF/JWT/IDOR security patches |
| v8.0 | 2026-03-13 | Stripe live (Pro/Growth/Scale AUD), synthex.social DNS live |
| v5.0 | 2026-03-11 | GEO optimiser v2, E-E-A-T framework, citation engine |
| v2.0 | 2026-03-03 | Agent orchestration hardening, AI workflow engine (7 step types), confidence gating |
| v1.0 | 2026-02-17 | Production hardening, RLS on 132 Prisma tables |

## Security (2026-05-09)

PR#218 merged: HSTS header added.

## Relationship to Remotion Skills Package

The `marketing-orchestrator` and `remotion-orchestrator` skill families produce marketing artefacts *for* Synthex clients (including [[ccw]]). Synthex-as-automation-platform is distinct from Synthex-as-marketing-target.

## Marketing Agency Runtime

The Synthex Marketing Agency environment [[now]] has a wiki-level runtime lifecycle:
[[synthex-marketing-agency-runtime-lifecycle-2026-05-19]]. It adapts the
[[service-layer-architecture-2026-05-18]] pattern to Synthex's actual stack:
Next.js App Router, Prisma, Supabase/Postgres, Vercel, `lib/marketing-agency/*`
service modules, and provider adapters. Convex language in prompts maps to this
service-layer boundary unless a future migration plan explicitly changes the
substrate.

The live link capture page is
[[synthex-marketing-agency-wikilinks-2026-05-19]]. It is the first place to add
new Synthex Marketing Agency pages so future agents do not re-discover the graph.

## External Resources

- **GitHub:** [CleanExpo/Synthex](https://github.com/CleanExpo/Synthex)
- **Production:** [synthex.social](https://synthex.social)
- **Docs:** [docs.synthex.social](https://docs.synthex.social)
- **Support:** support@synthex.social (Brisbane QLD, AEST)

## Cross-refs

[[businesses-overview]] · [[ccw]] · [[pi-ceo-architecture]] · [[wave-roadmap]] · [[seo-linkable-assets]] · [[synthex-seo-aeo-geo-master-generator-2026-05-18]] · [[semrush-health-check-and-nexus-ingestion-plan-2026-05-18]] · [[synthex-search-growth-management-index-2026-05-18]] · [[synthex-marketing-agency-runtime-lifecycle-2026-05-19]] · [[synthex-marketing-agency-wikilinks-2026-05-19]]

## Board Directives [[log]]

### 2026-05-16 — Synthex finalisation execution sequence
**Decision (historical record; the "Stripe churn mix" measure is wrong framing for an internal agency, flagged 22/10/2026):** Phase 1 measure-first (RLS adversarial baseline + Stripe churn mix + Vercel CFR), then Phase 2/3/4 parallel dispatch via Pi-CEO swarm with merge-gate of adversarial-RLS-≥50% before Phase 3 ships, Phase 6 sign-off gated on vibetest-use top-10 journey pass.
**Directive to:** Senior PM (PM-Core) — Phase 1 starts immediately, single-shot Telegram on completion to surface SOC 2 real-or-aspirational ruling.
**Condition for revisit:** RLS adversarial baseline reveals <5/131 actually-secure tables (P0 — pause everything, security-only sprint).

### 2026-05-19 — Marketing Agency runtime lifecycle
**Decision:** The `/Users/phill-mac/Documents/Marketing Team` sandbox is a command
center, not a duplicate application repo. Synthex Marketing Agency work uses
runtime reconciliation before edits, keeps provider mechanics behind adapters,
keeps domain policy in Synthex service/orchestration layers, and compacts state
back into the wiki at lifecycle boundaries.
**Directive to:** PM-Synthex + Technical Architect + QA Lead.
**Condition for revisit:** Synthex migrates away from Next.js/Prisma/Supabase/Vercel
or an explicit Convex migration plan is approved.

### 2026-05-19 — Command Center Campaign Studio
**Decision:** The next Synthex Dashboard direction is Campaign Command Studio:
a client-facing operating room where Toby/[[ccw]] can send a voice brief, Synthex
grounds it in Shopify/product data and current channel research, then shows a
branded campaign Kanban, storyboard, approval gates, production meter, and
learning loop before any paid production or publishing.
**Directive to:** PM-Synthex + Product Strategist + Technical Architect + Creative
Director + QA Lead.
**Condition for revisit:** A live platform connection or commercial policy changes
the no-publish/no-spend/default-draft boundary.

### 2026-05-19 — Media Assets Production Stack
**Decision:** The Synthex media stack uses Remotion and HyperFrames for
deterministic branded overlays, launch videos, captions, diagrams, thumbnails
and source-to-video demos. Artlist is reserved for licensed music and high-value
source media behind credential, budget, consent and licence gates. The first
mini-app backlog is Storyboard Builder, Overlay Pack Generator, Thumbnail Lab,
Lead Magnet Preview, Website Ideation Preview, Production Meter, Media QA Review
and Asset Ledger.
**Directive to:** PM-Synthex + Creative Director + Technical Architect + QA Lead
+ Compliance.
**Condition for revisit:** Artlist exposes and verifies a public Studio AI media
API, HyperFrames access/docs change materially, or Remotion licensing/render
volume changes the production economics.

### 2026-05-19 — Gen Media Command Center Build
**Decision:** Build the next Synthex Command Center around Gen Media mini-apps:
voice brief intake, source grounding, campaign cards, shared human/agent asset
grid, Remotion/HyperFrames overlay lane, production meter, licence/QA gates and
exportable state. Riley Brown's FAL/Buffer/Paper examples are pattern references
only; this slice uses Synthex's approved providers and existing API surfaces.
**Directive to:** PM-Synthex + Technical Architect + Creative Director + QA Lead.
**Condition for revisit:** The sandbox cockpit fails to create a clearer client
approval path than the existing campaign package page, or service-layer tests
cannot validate the command-center state contract.

### 2026-05-21 — Governed Signal Ledger M12
**Decision:** Start M12 with the governed signal contract before UI, persistence,
or provider work. Synthex Marketing Agency signals [[now]] need typed source,
evidence, score, risk, approval, opportunity, and outcome-learning objects before
they can become campaign recommendations.
**Directive to:** PM-Synthex + Technical Architect + QA Lead.
**Condition for revisit:** The service contract fails to map live Apify, Google,
social, or Wiki research output into ranked opportunities without losing
evidence, confidence, risk, and approval state.

### 2026-05-22 — Governed Signal Ledger M12 Slice 3
**Decision:** Persist governed Marketing Agency signals before UI exposure. The
durable store [[now]] carries source evidence, signal score, risk state, approval
gate, linked opportunities, and outcome-learning events.
**Directive to:** PM-Synthex + Technical Architect + QA Lead.
**Condition for revisit:** Command Centre or Health Loop consumers cannot query
persisted signal/opportunity state by organization without bypassing approval
or evidence gates.

### 2026-05-22 — Governed Signal Ledger M12 Slice 4
**Decision:** Expose the persisted opportunity ledger through a read-only
Marketing Agency API and dashboard panel before adding any execution controls.
**Directive to:** PM-Synthex + Technical Architect + QA Lead.
**Condition for revisit:** The dashboard cannot show evidence, confidence, risk,
approval state, next action, and outcome metric from persisted organization
records without falling back to fixtures.

### 2026-05-22 — Governed Signal Ledger M12 Slice 5
**Decision:** Feed Marketing Agency outcome events into the Command Centre
Health Loop as optional learning signals, not required pipeline health.
**Directive to:** PM-Synthex + Technical Architect + QA Lead.
**Condition for revisit:** Outcome learning starts blocking core Health Loop
status for new organizations, or the Command Centre cannot display recent
Marketing Agency outcome events without bypassing organization scope.

### 2026-05-22 — Governed Signal Ledger M12 PR #285 Review Gate
**Decision:** Treat CodeRabbit's PR #285 review as a merge gate and harden the
M12 ledger before merge. Outcome events [[now]] require matching signal/opportunity
ownership, historical outcomes can surface stale learning, malformed capture
timestamps fail fast, and Prisma/RLS boundaries include tenant-scoped relations.
**Directive to:** PM-Synthex + Technical Architect + QA Lead.
**Condition for revisit:** Hosted review or branch protection continues to block
merge after `ca417ea0` and all local verification remains green.

### 2026-05-22 — Governed Signal Ledger M12 Production Migration Closure
**Decision:** PR #285 is merged and production is not considered closed until
the database schema is verified live, because the deploy workflow does not apply
Prisma migrations. PR #286 adds the missing `marketing_agency_campaigns`
prerequisite table to the M12 migration source after production execution exposed
the gap. Production [[now]] has the campaign, signal, opportunity, and outcome-event
tables with org-isolation RLS policies and composite tenant foreign keys.
**Directive to:** PM-Synthex + Technical Architect + QA Lead.
**Condition for revisit:** A future deploy workflow starts applying migrations
automatically, or live schema verification shows drift from the committed Prisma
migration source.

### 2026-05-22 — Governed Signal Ledger M12 Final Green Gate
**Decision:** Treat the post-merge dependency security failure as part of the M12
closure, not a separate backlog item. PR #287 removed the vulnerable
`react-use` -> `js-cookie@2.2.1` dependency path, kept `SearchBar` debounce local
to React, and moved vault ZIP magic validation out of the route module export so
the production build remains valid under Next route export rules. Main commit
`642258b3` is green across CI, Security, DESIGN.md lint, Deploy, deploy-workflow
Lighthouse, standalone Lighthouse Audit, and live production HTTP smoke.
**Directive to:** PM-Synthex + Technical Architect + QA Lead.
**Condition for revisit:** Dependabot or branch protection reopens a dependency
or build blocker on the M12 surface, or production smoke stops returning HTTP 200.

### 2026-05-22 — Governed Signal Ledger M12 Slice 6
**Decision:** Add passive Board/Margot/@team routing visibility to the Command
Centre before any execution controls. Draft packets [[now]] show Board source,
Margot pass, evidence, risk, approval gate, and @team route in the dashboard,
while provider execution, persistence, publishing, approvals, and ad spend stay
blocked.
**Directive to:** PM-Synthex + Technical Architect + QA Lead.
**Condition for revisit:** Operators need durable queue history or action
controls after the review contract is proven by draft-only usage.


## Repo-confirmed facts (ingested 2026-06-30 — from GitHub extraction)

_Source: `Sources/Completed/github-synthex-*.md` — Tier 2 (vendor's own repo), captured 2026-06-29/30._


### Synthex — CHANGELOG.md (CleanExpo/Synthex)  ·  _CHANGELOG_

Synthex is a Unite-Group AI-native marketing-automation / content SaaS (repo CleanExpo/Synthex, live at synthex.social) that generates, schedules, and optimises brand content with autonomous AI workflows. The changelog tracks v1.0 (2026-02-17) through v11.1 (2026-03-24), spanning production hardening, an AI workflow engine, a GEO/citation/E-E-A-T optimisation engine, creator monetisation (CRM, affiliate cloaking, link-in-bio), platform integrations, and heavy compliance/accessibility/security sprints. It reached production go-live at v8.0 with live Stripe AUD billing and Vercel deployment on synthex.social. (Repo's own wording, captured 2026-06-30. Wrong framing for Synthex's current role as an internal agency; the billing routes are legacy, see [[synthex-intel-01-synthex-as-built]].) Core architecture is a Next.js app with Prisma (132 tables), Supabase Auth, and a deterministic AI agent orchestrator with confidence-gated human approval.

**Stack:**
- Next.js (App Router) — sitemap route, Edge runtime /api/og dynamic OG images
- TypeScript + ESLint (enforced --max-warnings 0 on Vercel prod builds)
- Prisma ORM — 132 tables, Row Level Security applied to all
- Supabase Auth (account-deletion deletes auth record)
- Stripe live billing — Pro/Growth/Scale AUD tiers, webhook at synthex.social/api/webhooks/stripe
- Deploy target: Vercel production, DNS synthex.social
- Zod schema-based contract testing; route Zod coverage
- Playwright E2E + Jest unit tests (74% route Zod coverage)
- shadcn-ui components (components.json)
- Resend (contact form email delivery)
- Axiom HTTP transport for production error tracking
- Slack via AlertManager for unhandled 500s
- twitter-api-v2 SDK; other platform services use fetch() directly
- Integrations: Canva, Buffer, Zapier (webhook + ZAPIER_WEBHOOK_SECRET), OAuth/credential ConnectDialog
- Lighthouse CI workflow auditing production URL

**Key facts:**
- Linear ticket prefixes SYN-, UNI-, plus COMP-/FUNC-/INFRA-/SEC-/QG-/STRUCT- workstreams — Unite-Group board
- AI workflow engine (v2.0): WorkflowExecution/StepExecution/WorkflowTemplate Prisma models, 7 step types (ai-generate, ai-analyse, ai-enrich, human-approval, action-publish, action-schedule, action-notify), confidence gating auto-approve ≥0.85, 2-retry cap before human escalation
- GEO & Citation Engine (v5.0): entity coherence + citation tracking, GEO optimiser v2, E-E-A-T framework, algorithm sentinel, autonomous A/B testing, self-healing content pipeline
- Creator monetisation (v1.4): CRM Sponsor→Deal→Deliverable, affiliate link cloaking, link-in-bio, social listening (TrackedKeyword/SocialMention)
- Compliance focus: GDPR data export/rectification, cookie consent (GDPR/CCPA), WCAG 2.1 AA contrast across 408 files
- Security: CRON_SECRET on 21 cron routes, CSP unsafe-inline removed, SSRF/IDOR patches, JWT hardening, RLS on all tables
- NEXUS branding + Unite-Hub connector (v3.1); Obsidian markdown importer (v11.0); 498 routes / 100 pages route reference
- Contact: support@synthex.social, Brisbane QLD, AEST


### SYNTHEX — AI-Powered Social Media Agency Platform (CleanExpo/Synthex)  ·  _README_

SYNTHEX is an AI-powered social media management platform positioned as a "complete social media agency in one platform" — targeting business owners, influencers, marketing agencies, and entrepreneurs. It combines multi-provider AI content generation, viral pattern/persona learning, an analytics dashboard (engagement, competitor analysis, ROI), intelligent scheduling, content discovery, and team collaboration. It publishes to 9 social platforms (YouTube, Instagram, TikTok, X, Facebook, LinkedIn, Pinterest, Reddit, Threads) from a unified dashboard. Live at synthex.social with a claimed 1000+ users and Stripe subscription billing. This is the CleanExpo/Synthex repo — Phill's marketing-automation tool, MIT-licensed.

**Stack:**
- Frontend: Next.js 16 (App Router), TypeScript 5, Tailwind CSS, Framer Motion, Radix UI
- Backend/Infra: Supabase (PostgreSQL with connection pooling), Prisma 7.5.0 ORM (~201 models per repo CLAUDE.md 2026-04-27), Redis via Upstash (serverless cache), Vercel multi-region edge deploy, BullMQ background job queues
- AI: OpenRouter (primary multi-model gateway), Anthropic SDK (Claude), Google AI SDK (Gemini), OpenAI SDK (GPT), Vercel AI SDK (streaming + tool use)
- Integrations: Stripe (subscriptions + webhooks), SendGrid + Resend (transactional email), OAuth 2.0 Google & GitHub via Supabase Auth (CLAUDE.md hard rule: Supabase only — never Clerk/NextAuth/Auth.js), 9 social platforms
- Runtime/prereqs: Node.js 22 LTS, PostgreSQL/Supabase, Redis/Upstash
- License: MIT

**Key facts:**
- Repo: CleanExpo/Synthex (README captured 2026-06-29); live at synthex.social
- Prisma schema has 67 models — substantial data domain
- Multi-provider AI gateway: OpenRouter primary, with direct Anthropic/Claude, Gemini, GPT SDKs and Vercel AI SDK
- Marketing claims: 2.2x engagement boost, 87% time savings, 1000+ active users, SOC 2 Type II + GDPR compliant (unverified vendor claims)
- Publishes to 9 social platforms from one dashboard; white-label ready for agencies
- Per memory project-ccw-client-model: Synthex is the marketing-automation tool feeding CCW


### SYNTHEX Documentation Hub (docs/README.md)  ·  _docs_

SYNTHEX is an AI-powered marketing automation platform that turns content ideas into optimized campaigns across major social platforms using specialized AI agents. This file is the documentation hub/index for the CleanExpo/Synthex repo, routing developers to onboarding, API, architecture, database, scalability, deployment, and integration docs. It is an index of pointers rather than implementation detail, but it confirms the product's purpose, production presence, and operational maturity (runbooks, checklists, migration strategy). Production runs at synthex.social and the project is managed in Linear.

**Stack:**
- No explicit framework versions given in this index file
- Stripe — payment integration (STRIPE_SETUP_GUIDE.md)
- Redis — caching (REDIS_SETUP.md)
- Sentry — error monitoring (SENTRY_SETUP.md)
- Database with documented migration strategy + data-integrity/validation guides
- AI wiring: specialized AI agents for content-to-campaign generation
- Deploy target: production at synthex.social (PRODUCTION_DEPLOYMENT_RUNBOOK.md)

**Key facts:**
- Repo: CleanExpo/Synthex, file docs/README.md, captured 2026-06-29, doc last updated 2026-02-02
- Social-platform integrations documented (PLATFORM_INTEGRATIONS.md)
- Mature ops docs: production checklist, deployment runbook, environment variables reference, scalability (caching/rate limiting), testing guide
- Project management via Linear
- Note: this Synthex uses Sentry for error monitoring — contrast with Pi-CEO no-Sentry policy for RestoreAssist et al.


### Synthex Tech Stack (package.json digest)  ·  _tech-stack_

Synthex (CleanExpo/Synthex), v2.0.1, is an "AI-Powered Social Media Automation Platform" — a Next.js web app and the marketing-automation tool in the Unite-Group portfolio (feeds CCW per project memory). The package.json digest shows a Next.js + Prisma + Supabase stack deployed to Vercel at synthex.social, with extensive DB migration tooling, env-validation scripts, and Google/social-connection audit orchestrators. It carries a deep ops harness: deploy-readiness verification, production env audits, schema-drift checks, and Playwright E2E suites targeting the live production domain. There is an in-repo AI evaluation harness (ai:eval via lib/ai/eval/cli.ts). This is a portfolio product, not a template.

**Stack:**
- Language: TypeScript (tsc --noEmit type-check; tsx for scripts)
- Framework: Next.js (next dev --turbopack, next build --webpack)
- Package manager: npm@11.8.0
- Module type: ESM ("type": "module")
- ORM/DB: Prisma (prisma@7.5.0 in legacy build; prisma generate postinstall, migrate deploy/dev, prisma studio)
- Database: Supabase (Postgres; supabase/complete-schema.sql)
- Testing: Jest (jest.worktree.cjs config), Playwright E2E (tests/e2e/production-critical-paths.spec.ts)
- UI dev: Storybook (port 6006)
- Linting/format: ESLint (--max-warnings 0), Prettier, Husky git hooks
- Deploy target: Vercel (deploy:prod = vercel --prod; build:vercel via scripts/build-with-migrations.sh; verify-vercel-production-env.js)
- Prod domain: synthex.social
- Dev port: 3008
- AI wiring: in-repo AI eval harness (ai:eval -> tsx lib/ai/eval/cli.ts); Google + social connection audit orchestrators
- version: 2.0.1

**Key facts:**
- Repo: CleanExpo/Synthex, captured 2026-06-29
- Description verbatim: AI-Powered Social Media Automation Platform
- Heavy DB migration/ops tooling: backup, restore, rollback, migration-history reconcile, drift-check, integrity-check
- Env governance scripts: validate-env, verify-vercel-production-env, audit-env-inventory, validate-claude-settings
- Google authority + social launch readiness orchestrators write reports under docs/marketing-agency/
- Production E2E tests run against https://synthex.social with security-header and signup critical paths
- File digest is truncated at script line ~97 (package.json scripts only; dependencies block not captured)
