---
type: wiki
updated: 2026-07-17
---

# DR-NRPG — Disaster Recovery / National Restoration Practitioners Group

## Overnight autonomous run COMPLETE (2026-07-17)

Drove the agent-actionable remaining DR-NRPG Linear backlog to merged, cross-model-verified PRs via a Workflow (fan-out subagents → implement → **ollama `gpt-oss:120b` cross-verify, never self-approve** → repo gates → DRAFT PR → judge). CLIProxyAPI is NOT wired locally; gpt-oss is the working cross-model verifier (see [[verified-data-plane-2026-07-16]]). The cross-model gate caught **4 false-completes** (agents claimed work with zero commits on the branch) — always reconcile a PR against its real Linear ticket, not the run summary (the scope stage mislabeled DR-782 as a "footer aria-label" when it is a P1 APP-3 homepage collection-notice item in the Disaster-Recovery repo).

Outcome: merged #234/#236/#238/#239/#240/#241/#237 (+ a CI-baseline fix); closed #235 (misscoped epic slice); DR-908 rollback fully proven on main (flag-off + migration down-path + PITR drill: RTO 4min / RPO 8min / smoke PASS). Merge mechanics were the hard part — see [[estate-pr-merge-standard-2026-07-13]] §2026-07-17.

**DR-NRPG CI gotchas (reusable):** GitHub ubuntu runners have **no `dirmngr`/`/root/.gnupg`**, so apt signing keys must be fetched keyserver-free (`curl -fsSL https://dl.k6.io/key.gpg | gpg --dearmor`), not `gpg --recv-keys` — that's what fixed the flaky `grafana/setup-k6-action@v1` K6 check. Required PR checks on `main` = **`Build Check` + `E2E Tests (chromium)`** (deploy/smoke/load jobs skip on docs-only PRs). `gh run view --log` returned empty this session — diagnose CI via `gh api repos/.../actions/jobs/<id>` step conclusions.

## Migration baseline green — Go-Live E2E gate passing (2026-07-13)

The nightly-red `Go-Live E2E Proof` gate is **GREEN on main**: PR #223 squashed the broken 26-of-142-table migration chain to a single `00000000000000_init_baseline` (old migrations archived, prod marks baseline applied via `migrate resolve`) and PR #224 reinstated RLS; Complete Test Suite succeeded on the 2026-07-12 and 2026-07-13 runs. DR-868 had been a false-complete ("Done" with no landed code) — the durable lesson is to verify Done tickets against repo/CI state before trusting them. The 2026-07-13 Linear grooming found the board painting DR-NRPG sicker than it is; remaining known reds are the founder-gated Stripe health vars (DR-937) and 11 open CodeQL errors flagged in the estate security audit (UNI-2365).

## Online-First Search + Onboarding Mandate (2026-05-20)

Disaster Recovery / NRPG is not a storefront-location business. Treat it as an online-first service-area and marketplace/onboarding operation: clients submit disaster/restoration needs digitally, contractors apply and are vetted digitally, and [[synthex]]/Unite-Group routes demand, proof, content, and automation through the correct business context.

Search goal: rank #1 in the real locations where the network can serve clients, without creating fake offices or keyword-stuffed Google Business Profiles. GBP is only used where eligible as a service-area profile with a hidden public address if customers are not served at that address. Location dominance should be built through service-area pages, Search Console learning, real contractor/service coverage, reviews, structured data, local citations, and evidence-backed content.

Priority onboarding surfaces:

- Client intake: emergency restoration request, insurance/job context, location, urgency, photos/documents, consent, and contact path.
- Contractor intake: trade/service coverage, certifications, insurance, equipment, response capacity, service areas, licences, and onboarding status.
- Authority layer: NRPG standards, contractor requirements, restoration education, safety guidance, and industry-association pathway.
- [[synthex]] automation: drafts local pages, GBP/service-area updates where eligible, posts, review replies, contractor nurture, and reporting packets; live publishing remains evidence/QA gated.

Implementation packet: `/Users/phill-mac/DR-NRPG/docs/service-area-search-onboarding-implementation-2026-05-20.md`. Cross-repo orchestration packet: `/Users/phill-mac/Documents/Marketing Team/docs/dr-nrpg-service-area-search-onboarding-cross-repo-plan-2026-05-20.md`. Unite-Group command-center packet: `/Users/phill-mac/pi-seo-workspace/unite-group/docs/dr-nrpg-service-area-command-center-2026-05-20.md`.

Two live products sharing the same monorepo (Turborepo). Production site: disasterrecovery.com.au.

## DR/NRPG ↔ RestoreAssist relationship (2026-05-14)

DR/NRPG is **tenant zero** for [[restore-assist]]. RA is the CRM the user's own restoration business will run on, AND will sell to other tradies as SaaS. The DR/NRPG → RA integration scaffolding exists in the RA repo:
- `DrNrpgIntegration` Prisma model (apiKey, baseUrl, webhookSecret, isActive, lastSyncAt)
- `DrNrpgJobSync` Prisma model (inspection ↔ DR/NRPG job link)
- `/api/dr-nrpg/connect/route.ts` (connection setup)
- `/api/webhooks/dr-nrpg/route.ts` (inbound jobs from DR/NRPG)
- `/api/cron/dr-nrpg-liveness/route.ts` (health probe)

Missing: the **job-import UX** — inbound DR/NRPG jobs should auto-populate the RA inspection list with one-tap "Start" action. Flagged as Section 18 in `docs/superpowers/specs/2026-05-14-signin-jobclose-audit-design.md` in the RA repo; folds into SP-A scope.

**GitHub (production):** CleanExpo/DR-NRPG  
**GitHub (sandbox):** CleanExpo/DR-Sandbox (safe experiment space, no Vercel link, created 2026-04-20 alongside DR-184 consolidation)  
**GitHub (archived):** CleanExpo/Disaster-Recovery, CleanExpo/NRPG-Onboarding-Framework (both archived via DR-184)  
**Production URL:** https://disasterrecovery.com.au

## Repo Status (DR-NRPG)

- **Code quality:** 100% — 0 ESLint warnings/errors, 151/151 tests passing
- **Infrastructure:** 100% — Docker PostgreSQL + Redis configured, 12 DB tables, seed data ready
- **README status:** 95% complete / production-ready code (dated 2025-12-27)
- **Security:** PR#103 merged (95% vuln reduction: 57→2); PR#350 merged (HSTS 2yr+preload)

## Monorepo Structure (Turborepo)

- `apps/nrpg-web` — Next.js frontend
- `apps/backend` — FastAPI Python backend (implied from DR-Sandbox architecture)
- `packages/*` — shared packages

## Tech Stack (DR-NRPG)

- **Framework:** Next.js 14.2 (nrpg-web app)
- **Language:** TypeScript 5.3
- **Styling:** Tailwind CSS 3.4
- **Database:** PostgreSQL 15, Prisma ORM
- **Cache:** Redis 7
- **Testing:** Jest 29, Playwright
- **Auth:** NextAuth, JWT
- **UI:** Radix UI, shadcn/ui
- **Build:** Turborepo 2.9+, pnpm
- **AI (dev):** `@google/generative-ai` ^0.24.1 in monorepo root devDeps

## DR-Sandbox Tech Stack

Lightweight experiment space: Node.js >=20, TypeScript 5.6, tsx, vitest, Anthropic SDK 0.32. Scripts include `council`, `autoresearch`, `score`, `proposals`, `expand`, `watch`, `voice:server`. Pi-Dev-Ops auto-PRs land here (not DR-NRPG).

## Content-Ops Architecture (DR-Sandbox)

Three loops: algorithm drift detection, coverage expansion, lead feedback. Six subsystems. Machine-readable content rubric at `rubric/v1.ts` — versioned, consumed by all agents. All scored pages carry rubric version for decay detection.

## NRPG Onboarding Framework (Archived)

100-point certification system for restoration contractors:
- Specialisation portfolio (40 pts), [[carsi]] mandatory platform (25 pts), industry associations (20 pts), Govt Cert IV + CPD (15 pts)
- Levels: Certified Specialist (60-69) → Professional (70-84) → Expert (85-99) → Master (100+)
- 22 training modules: CSE (10 modules, 10hr) + WRT (12 modules, 24hr)
- 3-part ecosystem: Website (authority) + NRPG (SEO dominance) + CRM (contractor connection)
- Partners with Clean Claims (https://cleanclaims.com) for field documentation

## Expansion into ANZ Industry Association (2026-05-11)

NRPG is the existing wiki/legal scaffold that expands into the full [[industry-association-vision-2026|ANZ Property Services Industry Association]] — the certification-and-cert-firm pillar of a broader association covering media, advocacy, events, member services, and cross-trade scope. See [[association-launch-plan-2026]] Wave 2 — the 100-point cert above gets repackaged as the association's flagship Individual cert, with a new **Certified Firm** organisation-level tier sitting above it (modelled on IICRC Certified Firm program, see [iicrc.org](https://iicrc.org/iicrccertifiedfirm/)). IICRC affiliation is maintained (we sit alongside, not against) and we add AU-specific standards where IICRC has gaps (storm response, hard floor cleaning).

## IAQ Credential Layer (added 2026-05-11)

IAQ Magazine Australia + IAQA Australia Chapter membership [[now]] feed the **industry associations** scoring bucket (20 pts) in the 100-point cert system. Practitioners who hold IAQAA membership (or AIRAH equivalents) earn credit; [[carsi]]'s incoming IAQ + Building Science pillar feeds the platform points. [[founder|Phill]]'s IAQ Magazine Australia editorial committee seat is the portfolio-wide E.E.A.T. anchor — schema.org author markup on disasterrecovery.com.au must reflect. See [[iaq-building-science-initiative]].

## Related Products & Services

### Custom DrawPlan for your business

We offer customizable functionality for specific business needs, allowing rebranding and publishing under your company name. Services include:
- Custom features and workflows
- Branding integration (logo, colors, name)
- Dedicated app build and release support
- Option to publish under your company on the App Store / Play Store
- Priority support and roadmap alignment

Target industries include Contractors, Builders, Real Estate Designers, Architects, and Renovators.

### Encircle Floor Plan (Estimating Workflow)

Encircle converts simple smartphone videos into professional, Xactimate-ready floor plans in under six hours, enabling immediate estimating. The platform automates documentation, eliminating the need for training, tripods, or manual drawing.

**Key Features:**
*   **Workflow:** Transforms video footage into accurate, professional floor plans.
*   **Speed:** Enables starting estimates on Day 1.
*   **Accuracy:** Provides professional-grade documentation without hardware headaches.
*   **AI Scope Generation:** Encircle Scope turns real job data into a clear, defensible scope in minutes, ensuring nothing is missed and maximizing captured work.
*   **Field Documentation:** Captures detailed job data using photos, videos, notes, and 360°s, providing evidence to prevent profit loss from missing documentation.
*   **AI Tools:** Includes AI-powered video summaries and automated photo labeling/organization by room.

**Comparison to Competitors:**
*   **VS DocuSketch:** Addresses the unpredictability of costs, tour fees, and rush fees associated with Docusketch billing. [See Encircle Vs. DocuSketch](https://explore.getencircle.com/compare-encircle-vs-docusketch/)
*   **VS Magicplan:** Provides a complete platform solution, unlike Magicplan, which is better suited for single-room sketches and can be clunky for full floor plans. [See Encircle Vs. Magicplan](https://explore.getencircle.com/compare-encircle-vs-magicplan/)

### Encircle Field Documentation (Proof Capture)

Encircle provides comprehensive field documentation capabilities, allowing crews to capture every detail required for accurate billing and scope definition. This includes:
*   Centralized real-time field data capture.
*   AI-powered tools for documentation and analysis.
*   Comprehensive evidence capture to support billing and scope verification.

### Related Resources

*   **Demo:** [Link to Demo]
*   **Pricing:** [Link to Pricing]

### Related Products

*   **[Product Name]:** [Link]

### Related Services

*   **[Service Name]:** [Link]

### Related Partners

*   **[Partner Name]:** [Link]

### Related Content

*   **Blog:** [Link]

### Related Support

*   **Support:** [Link]

### Related Community

*   **Community:** [Link]

### Related Legal

*   **Terms of Service:** [Link]

### Related Privacy

*   **Privacy Policy:** [Link]

### Related Contact

*   **Contact Us:** [Link]

### Related Careers

*   **Careers:** [Link]

### Related Sitemap

*   **Sitemap:** [Link]

### Related Sitemap

*   **Sitemap:** [Link]

### Related Sitemap

*   **Sitemap:** [Link]


## Repo-confirmed facts (ingested 2026-06-30 — from GitHub extraction)

_Source: `Sources/Completed/github-disaster-recovery-*.md` — Tier 2 (vendor's own repo), captured 2026-06-29/30._


### DR-Sandbox — safe experimentation repo for Disaster Recovery (disasterrecovery.com.au)  ·  _README_

DR-Sandbox (CleanExpo/DR-Sandbox) is an isolated experimentation/scratch repo for the Disaster Recovery product, created 2026-04-20 alongside the DR-184 consolidation. It exists so new features, refactors, POCs, and Pi-Dev-Ops auto-generated work can be developed with zero risk to the live site disasterrecovery.com.au (served from the production-only CleanExpo/DR-NRPG repo). It is deliberately NOT connected to Vercel, NOT a fork of DR-NRPG (a sibling, not a downstream), and shares no production state; promotion to production is strictly manual via a human-reviewed PR into DR-NRPG. It also serves as the staging ground for a continuously-learning content operation that ships DR-NRPG updates as Google's algorithms shift and NRPG contractors onboard.

**Stack:**
- No dependencies declared yet ('Install dependencies (none yet — add what you need)'; npm install commented out)
- Git-based workflow; clone/branch examples given in PowerShell
- rubric/v1.ts — machine-readable TypeScript definition of 'good DR content', versioned, consumed by all content agents
- docs/content-ops-architecture.md — three loops (algorithm drift, coverage expansion, lead feedback), six subsystems
- Pi-Dev-Ops auto-PR integration: pidev/auto-* branches target this repo via projects.json
- Env: .env.local with test/dev values only (no production DB creds, API keys, or Stripe webhooks)
- Explicitly NOT connected to Vercel — no preview/production deploys

**Key facts:**
- Repo: CleanExpo/DR-Sandbox; Owner: Phill McGurk (CleanExpo); Status: Active sandbox, not production
- Parent/production repo is CleanExpo/DR-NRPG which serves disasterrecovery.com.au
- Created during DR-184 consolidation, which archived CleanExpo/Disaster-Recovery (legacy single-app) and CleanExpo/NRPG-Onboarding-Framework (legacy training content)
- Content agents (council, autoresearch, generator) all read the same versioned rubric; scored pages carry the rubric version for like-with-like decay detection
- Boundary rules: experiments stay here, no Vercel link, no shared production state, Pi-Dev-Ops auto-PRs land here, promotion is manual and human-reviewed


### disaster-recovery (DR-Sandbox) Tech Stack  ·  _tech-stack_

DR-Sandbox (CleanExpo/DR-Sandbox) is a safe experimentation space for Disaster Recovery work, explicitly isolated from the disasterrecovery.com.au production site. It's a TypeScript/Node ESM project (package v0.1.0, private) that runs a set of AI experiments via tsx scripts — a "council" deliberation runner, an autoresearch-lite runner, a baseline scorer, a proposals generator, an expander, a watcher, and a voice server. It uses the Anthropic SDK as its only runtime AI dependency and Vitest for testing. It also carries a script to sync Pi-Dev-Ops Linear issue IDs, tying it to the broader portfolio tooling.

**Stack:**
- Language: TypeScript ^5.6.3 (ESM, "type": "module")
- Runtime: Node >=20 (engines), executed via tsx ^4.19.2
- AI wiring: @anthropic-ai/sdk ^0.32.1 (only runtime AI dep)
- Config: dotenv ^16.4.7
- Testing: vitest ^4.1.4 + @vitest/coverage-v8 ^4.1.4
- Dev deps: @types/node ^22.9.0, fast-glob ^3.3.3
- Package: dr-sandbox v0.1.0, private

**Key facts:**
- Purpose: isolated sandbox for DR experiments, separate from disasterrecovery.com.au production
- Experiment scripts: council (experiments/council/run.ts), autoresearch (experiments/autoresearch-lite/runner.ts), score (scorer/baseline.ts), proposals (generator/proposals.ts), expand (expander/run.ts), watch (watcher/run.ts), voice:server (voice/server.ts)
- Has sync:linear-ids script (scripts/sync-pi-dev-ops-linear-ids.ts) linking it to Pi-Dev-Ops Linear
- No web framework or DB declared in package.json — script-runner sandbox, not a deployed app
- Captured 2026-06-29 from github.com/CleanExpo/DR-Sandbox


## Repo-confirmed facts (ingested 2026-06-30 — from GitHub extraction)

_Source: `Sources/Completed/github-dr-nrpg-*.md` — Tier 2 (vendor's own repo), captured 2026-06-29/30._


### Disaster Recovery - NRPG Platform (CleanExpo/DR-NRPG)  ·  _README_

DR-NRPG is the Disaster Recovery NRPG Platform, a multi-tenant Next.js 14 web application for disaster-recovery operations with admin, client, and contractor roles. It ships a production-ready codebase (self-reported 95% complete, 151/151 tests passing, 0 lint errors) backed by a 12-table PostgreSQL schema via Prisma, Redis caching, and NextAuth/JWT auth. The README documents a 10+ hour autonomous build session across three campaigns (lint fix, test fix, database infrastructure). A known blocker is that Prisma Client cannot authenticate to Docker PostgreSQL on Windows, so production requires cloud PostgreSQL or a Linux deploy. The product targets the AU market with production URL disasterrecovery.com.au, all rights reserved to NRPG Unite Group Australia.

**Stack:**
- Framework: Next.js 14.2 (app directory)
- Language: TypeScript 5.3
- Styling: Tailwind CSS 3.4
- Database: PostgreSQL 15 via Prisma ORM (12 tables)
- Cache: Redis 7
- Testing: Jest 29, Playwright (151/151 tests)
- Auth: NextAuth, JWT
- UI: Radix UI, shadcn/ui
- Runtime: Node.js 20+
- Infra: Docker Desktop / docker-compose (PostgreSQL + Redis)
- Deploy target: cloud PostgreSQL (AWS RDS, Google Cloud SQL, Azure, Supabase, Neon, PlanetScale) or Docker on Linux

**Key facts:**
- Repo: CleanExpo/DR-NRPG; production URL https://disasterrecovery.com.au
- Multi-tenant with Auth/Theme/Tenant React contexts; admin/client/contractor roles
- Known issue: Prisma Client cannot auth to Docker PostgreSQL on Windows (this is the Windows machine per project-machine-split memory) — use cloud PG or Linux
- Self-reported status: 95% complete, code quality 100% (0 lint warnings/errors), 151/151 tests passing
- Local path referenced: D:\Disaster Recovery - NRP\ (Windows)
- License: All rights reserved - NRPG Unite Group Australia
- No AI/MCP wiring described in README
- Performance claims: 43% faster LCP, 60% less image bandwidth, 85% faster tests


### dr-nrpg — Tech Stack (CleanExpo/DR-NRPG)  ·  _tech-stack_

A package.json digest of CleanExpo/DR-NRPG, the "Disaster Recovery NRPG Platform" — a private pnpm/Turbo monorepo (name "nrpg", v1.0.0). It splits into apps/* and packages/* workspaces, with a Next.js-style web app (nrpg-web, has Prisma-style db:generate/push/migrate/studio + Storybook) and a separate backend service. Tooling includes Docker Compose for local infra, Jest smoke tests, tsx seed/training scripts, and Google Generative AI wiring for training-image generation. The pnpm overrides block is dominated by security pins forcing patched versions of transitive deps.

**Stack:**
- Monorepo: pnpm workspaces (apps/*, packages/*) + Turbo (turbo ^2.9.14)
- Apps: nrpg-web (frontend, has Storybook + db:* tasks implying Prisma) and backend service
- DB tooling: db:generate / db:push / db:migrate / db:studio via turbo --filter=nrpg-web (Prisma-style)
- AI: @google/generative-ai ^0.24.1 (used by training:generate-images / integrate-images scripts)
- Language/runtime: TypeScript, @types/node ^20.19.41, tsx for scripts
- Local infra: Docker Compose (docker:up/down/reset)
- Testing: Jest smoke tests (jest.smoke.config.js), turbo run test
- dotenv ^17.4.2
- pnpm security overrides pinning axios>=1.15.2, undici>=7.24.0, ws>=8.17.1, vite>=7.3.2, storybook>=10.2.10, dompurify>=3.4.0, nodemailer>=8.0.5, and many others

**Key facts:**
- GitHub: CleanExpo/DR-NRPG, captured 2026-06-29
- package name is 'nrpg', private monorepo, version 1.0.0
- Has demo-admin and demo-admin-with-tenant seed scripts (multi-tenant platform)
- Large pnpm overrides block is almost entirely CVE/security version pins
- package.json digest is truncated at line 97 (overrides block cut off); dependencies/prod deps not captured


### NRPG-Onboarding-Framework: Disaster Recovery contractor onboarding & certification framework  ·  _README_

CleanExpo/NRPG-Onboarding-Framework is a content/documentation framework (not a code app) for onboarding and certifying Australian restoration-industry contractors under NRPG (National Restoration Professionals Group). It defines a business-ownership partnership model, a 100-point professional certification system with four NRPG levels (Specialist/Professional/Expert/Master), and a complete 22-module training program split across Customer Service Excellence (10 modules, 10 hrs) and Water Damage Restoration (12 modules, 24 hrs). The framework is positioned as the contractor layer of NRPG's 3-part ecosystem (Website + NRPG marketing/SEO authority + CRM). It integrates Australian regulatory compliance, IICRC/CARSI/government certification, and a partnership with the Clean Claims field-documentation platform.

**Stack:**
- No software stack — repository is markdown documentation + JSON metadata, not application code
- Structure: contractor-onboarding/ with README.md, all-modules-summary.json, business-ownership-framework/ (10 .md docs), customer-service-excellence/ and water-damage-restoration/ (course-info.json + per-module folders, 5 components each)
- Module data described via course-info.json and all-modules-summary.json files

**Key facts:**
- Repo: CleanExpo/NRPG-Onboarding-Framework (master branch); part of the DR/NRPG portfolio line
- 3-part NRPG ecosystem: Website (Part 1), NRPG marketing/SEO (Part 2), CRM (Part 3)
- 100-point certification: Specialisation Portfolio 40 + CARSI Mandatory 25 + Industry Association 20 + Govt Cert IV/Continuing Ed 15
- Cert levels: Specialist (60-69), Professional (70-84), Expert (85-99), Master (100+)
- 22 training modules: CSE 10 modules/10hrs + WRT 12 modules/24hrs; each module has 5 components
- Clean Claims (cleanclaims.com) partnership for field documentation/insurance integration
- Specialisation-friendly: single operators (mould/fire/water-only) welcome; Australian regulatory + multicultural/indigenous focus
- CARSI integration referenced (ties to CARSI portfolio product)
