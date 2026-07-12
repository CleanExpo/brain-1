---
type: wiki
updated: 2026-06-09
status: build-blocked-as-of-2026-05-14
refreshed_by: Margot overnight-prep 2026-06-09
---

> ⚠️ **BUILD STATE — 2026-05-14 AUDIT, refreshed 2026-06-09**
>
> This page presents CARSI in healthy product-terms (Next.js 16 / Prisma 7 / Stripe), and that is the design intent. However, the **actual repo is currently unbuildable** per [[carsi-discovery-audit-2026-05-14]] and the CEO-ranked action register in [[carsi-board-synthesis-2026-05-14]].
>
> **Concrete blockers as of 2026-05-14 (still open on 2026-06-09, no commit to `carsi/.` in the intervening 26 days):**
> - Unresolved git merge conflict in `carsi/package.json:35-45` and `carsi/package-lock.json` blocks every `npm` command (`EJSONPARSE`).
> - `npx tsc --noEmit` fails with **78 TypeScript errors** — root cause: stale Prisma client at `src/generated/prisma/` (60+ of 78 errors), plus 2 cosmetic (`loading`/`level` rename) and 2 readonly-cast issues.
> - Working tree is **12 local commits ahead, 131 behind `origin/main`, 110 modified files** (per the same audit). 28 days of zero commits to CARSI repo on 2026-05-14; 26 days on the 2026-06-09 check.
> - Leaked WooCommerce REST credentials in `carsi/.env.example:1-3` — `[ROTATE TODAY]` per P0-1.
> - QuizPlayer (`src/components/lms/QuizPlayer.tsx`) is orphaned — the **IICRC CEC moat is non-functional** without it.
> - WordPress legacy "Already Purchased This Course?" HTML leaks into every course hero (150 records).
>
> **CEO verdict from the board synthesis:** "Architecturally sound and operationally stalled." 1 sprint to first ship if the P0-1 → P0-6 register is executed. **Recommended path is to abandon the 131-behind branch and cherry-pick the 4 unique seed-script commits onto fresh `origin/main`**, not a mechanical rebase.
>
> **Overnight-prep 2026-06-09:** No P0 actions were executed — these all touch the build, the WooCommerce credentials, and require a named tech-lead and a merge to `main`. Each is a [[founder]] decision and a deployment-grade action. Surfaced for the morning board.
>
> **Do not treat the marketing copy below as evidence the repo builds or runs.** Treat the audit documents as ground truth until the build state is restored.

# CARSI — Online Training LMS

IICRC-aligned CEC learning platform for cleaning and restoration professionals in Australia. Delivers structured courses → enrolment → lessons → progress tracking → certificates.

**GitHub:** CleanExpo/carsi  
**Version:** 1.0.0  
**License:** MIT  
**Author:** Philip McGurk; Technical Lead: Rana Muzamil  
**Deployment:** Docker + DigitalOcean App Platform

## What It Is

CARSI is a modern LMS for restoration and cleaning professionals. Public course catalogue (SEO-first), Stripe-backed checkout for paid training, WordPress/WooCommerce import pipeline, admin analytics dashboard. Completion generates certificates.

## Certification Integration

CARSI is the **mandatory platform component (25 points)** within the NRPG 100-point certification system. All NRPG-certified specialists must complete CARSI education beyond IICRC credentials. NRPG onboarding framework ([[now]] archived at CleanExpo/NRPG-Onboarding-Framework) referenced CARSI as core educational infrastructure.

## Tech Stack

- **Frontend:** Next.js 16 (App Router), React 19, TypeScript 5.7, Tailwind CSS 4
- **Database:** PostgreSQL 15
- **ORM:** Prisma 7.6
- **Payments:** Stripe (checkout + webhooks)
- **Deployment:** Docker multi-stage + DigitalOcean App Platform (`app.yaml`)
- **Node:** 22.x, npm >=10
- **Testing:** Playwright

## Key Features

- Public SEO-first course catalogue + sitemap/robots
- Learner enrolment (free or paid) + structured learning flows
- Module/lesson progress tracking
- Certificate generation on completion
- Admin dashboard: users, enrolments, completion analytics
- WordPress/WooCommerce import pipeline (keeps course data in sync)
- Optional OpenAI API key for AI features

## Architecture Notes

- Prisma client generated on install/build (`postinstall` + build script)
- Production build sequence: `prisma generate` → `prisma migrate deploy` → `next build`
- Build-time secrets required (`RUN_AND_BUILD_TIME`) for Prisma client generation and static metadata
- `NEXT_PUBLIC_FRONTEND_URL` must be a real absolute URL (not empty)

## Course Pillars (May 2026)

CARSI's IICRC-aligned catalogue is [[now]] joined by a new **IAQ + Building Science** pillar (see [[iaq-building-science-initiative]]). Candidate course modules drawn from the AU/global IAQ source base:

- **Wildfire smoke assessment & restoration** — Dr Joe Spurgeon protocol (sampling, soot/char/aldehyde, persistence)
- **Mould inspection & detection** — including canine detection (Hank Nolan IAQAA ep6), mould in underground environments (Ash Boss-Handley)
- **HVAC + IAQ** — AS 1668.2 (AU), EN 16798-3 (EU), ISO 16890 filter selection, MERV-A real-world ratings
- **NCC compliance for IAQ remediation** — performance-based code references for ventilation, energy efficiency, and health-amenity provisions
- **IICRC S520 + AU mould context** — mould-illness clinical arc (Dr Mali Rezaei / Brandon Chappo references)

Authority anchor: [[founder|Phill]]'s IAQ Magazine Australia editorial committee seat. Schema.org `Person` author markup must reflect.

## Media and Resources

![banner](https://www.iaqmagazine.com.au/images/may2025banner.jpg)

- [Clean Indoor Air in Buildings: Can this be Achieved?](http://www.iaqmagazine.com.au/flipbook/May2025.html)
- [From Macro to Micro: Bridging the Gap from Field to Microscope](http://www.iaqmagazine.com.au/flipbook/May2025.html)

[![logo](https://www.iaqmagazine.com.au/images/scan-iq.jpg)](http://www.iaqmagazine.com.au/flipbook/May2025.html)

[Open Flipbook](http://www.iaqmagazine.com.au/flipbook/May2025.html)

## Videos / Articles

![img](https://www.iaqmagazine.com.au/images/video-img3.jpg)

[![icon](https://www.iaqmagazine.com.au/images/play-icon.png)](https://youtu.be/tdl6BWwA1js)

![img](https://www.iaqmagazine.com.au/images/video-img4.jpg)

[![icon](https://www.iaqmagazine.com.au/images/play-icon.png)](https://youtu.be/bJxEDPumcvw)

![img](https://www.iaqmagazine.com.au/images/video-img1.jpg)

[![icon](https://www.iaqmagazine.com.au/images/play-icon.png)](https://youtu.be/LjiVoF3o_3I)

![img](https://www.iaqmagazine.com.au/images/video-img2.jpg)

[![icon](https://www.iaqmagazine.com.au/images/play-icon.png)](https://youtu.be/lifr2d5uxLA)

## Older Issues

 [![older-img](https://www.iaqmagazine.com.au/images/may2023cover.jpg)](http://www.iaqmagazine.com.au/flipbook/May2023.html)May 2023 IssueNovember 2022 Issue

⛌ ![logo](https://www.iaqmagazine.com.au/images/logo-black.png)

## Cross-refs

[[businesses-overview]] · [[dr-nrpg]] · [[restoration-industry-context]] · [[voice-klark-brown]] · [[iaq-building-science-initiative]] · [[iicrc-content-initiative]] · [[founder]]

## Repo-confirmed tech stack (ingested 2026-06-30)

_Additive note from the live GitHub repo — Tier 2 (vendor's own repo). Does not override the build-state audit above._


### carsi Tech Stack (package.json)
_Source: `Sources/Completed/github-carsi-tech-stack.md`_

A captured package.json from the CleanExpo/carsi repo documenting the tech stack of CARSI, a learning platform for courses, enrollments, and progress. The stack is Next.js + Prisma + PostgreSQL + Stripe on Node 22.x / npm >=10, type:module, MIT-licensed and private. The scripts section reveals an extensive content-seeding and media-automation pipeline: dozens of tsx seed scripts for WordPress/WXR/DOCX/TXT course imports, CEC-hour enrichment, plus automated voiceover, brand-video, lesson-video and demo-video generation (plan/submit/poll/generate phases). Testing is via Playwright (e2e + accessibility) and Vitest (unit), with SEO tooling (IndexNow submit, SEO surface audit) and a Stripe webhook idempotency test. Authored by Philip McGurk with Rana Muzamil as Technical Lead & Manager.

**Key facts:**
- package name CARSI, version 1.0.0, license MIT, private:true
- engines: node 22.x, npm >=10.0.0, type:module
- Stack: Next.js, Prisma, PostgreSQL, Stripe
- Author Philip McGurk; contributor Rana Muzamil (Technical Lead & Manager)
- Prisma generate runs on postinstall, build, dev; start runs prisma migrate deploy
- Testing: Playwright (test:e2e, test:a11y) and Vitest (test:unit)
- Media automation scripts: voice:plan/generate, video:brand:plan/submit/poll/generate, video:lessons, video:demo:plan/record/composite/upload
- SEO scripts: seo:submit-indexnow, seo:audit-surface
- Stripe idempotency test: test:stripe-webhook
- Content seeding from WordPress export (WXR), DOCX, and TXT sources incl. CEC hours, specialty drying, microbial, air-quality, WHS compliance


### CARSI — Online Training LMS (CleanExpo/carsi README)
_Source: `Sources/Completed/github-carsi-README.md`_

The README for the CARSI repo (CleanExpo/carsi) documents an IICRC-aligned online training LMS for Australian cleaning and restoration professionals, covering the full flow of courses → enrolment → lessons → progress tracking → certificates. The tech stack is Next.js 16 (App Router) + React 19 + TypeScript + Tailwind, PostgreSQL with Prisma 7 ORM, Stripe payments/webhooks, and Docker + DigitalOcean App Platform deployment. It includes a WordPress/WooCommerce import pipeline to keep course data in sync, an admin analytics dashboard, and a public SEO-first catalogue. Notably it states an explicit AI posture: LLMs are treated as "bounded assistants, not the product's source of truth" — auth, payments, enrolments, certificates, discounts, admin permissions, and IICRC reporting all stay deterministic application logic, with an evidence-first independent-verifier and audit layer. AI features (OpenAI chat assistant, Google AI/Gemini image generation) are optional and gated by env vars.

**Key facts:**
- Repo: CleanExpo/carsi, source README captured 2026-06-29, MIT license
- Stack: Next.js 16 App Router, React 19, TypeScript, Tailwind; PostgreSQL 15; Prisma 7 ORM; Stripe payments
- Deployment: Docker multi-stage + Next.js standalone output on DigitalOcean App Platform (app.yaml, Dockerfile)
- Production build runs prisma generate → prisma migrate deploy → next build
- AI posture: LLMs are bounded assistants, NOT source of truth; auth/payments/enrolments/certificates/discounts/admin/IICRC reporting remain deterministic
- AI integration points: app/api/lms/public/chat/route.ts assistant, src/ai/model-registry/ model policy, src/lib/agents/independent-verifier.ts, src/lib/audit/
- Canonical public URL: https://carsi.com.au; NEXT_PUBLIC_FRONTEND_URL must be a real absolute URL
- Optional AI env vars: OPENAI_API_KEY, OPENAI_CHAT_MODEL, GOOGLE_AI_API_KEY; WordPress sync via WC_CONSUMER_KEY/WC_CONSUMER_SECRET
- Some secrets needed at build time (RUN_AND_BUILD_TIME) for Prisma client gen and SEO/static metadata
