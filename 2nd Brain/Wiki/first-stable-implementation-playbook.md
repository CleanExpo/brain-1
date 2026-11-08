# First Stable Implementation Playbook

This document defines the checklist for delivering a stable CARSI implementation to clients, ensuring compliance with operational priority #5: first implementations stable and GP-team Linear hygiene.

## Purpose
Ensure consistent, stable deployments of CARSI before client onboarding to maintain quality and reduce support burden.

## Prerequisites
- Access to CleanExpo/CARSI repository
- DigitalOcean App Platform account
- Stripe account (for payments)
- Cloudinary account (for media)
- OpenAI API key (optional, for AI features)
- Google AI API key (optional, for image generation)
- WordPress/WooCommerce credentials (optional, for import pipeline)
- Linear access for GP-team

## Implementation Checklist

### 1. Build & Deployment Stability
- [ ] Main branch shows CI-green status (continuous stream of successful merges)
- [ ] Build state superseded (no "unbuildable" banner)
- [ ] Deployment uses Docker multi-stage + DigitalOcean App Platform (`app.yaml`)
- [ ] Build sequence verified: `prisma generate` → `prisma migrate deploy` → `next build`
- [ ] Build-time secrets configured (`RUN_AND_BUILD_TIME`) for Prisma client generation
- [ ] `NEXT_PUBLIC_FRONTEND_URL` set to real absolute URL (not empty)
- [ ] Node version 22.x, npm >=10 confirmed

### 2. Course Catalogue & Pricing
- [ ] All 37 course thumbnails generated and visible
- [ ] Duration-based pricing live:
  - ≤1h: $29 ×14 courses
  - >1–2h: $49 ×8 courses  
  - >2h: $99 ×15 courses
- [ ] Senior/Level-3 tier: $149 by level (not duration-based)
- [ ] Zero free courses in catalogue
- [ ] Stripe configuration uses inline `price_data` (zero per-course Price objects)
- [ ] Catalogue is SEO-first with public sitemap/robots

### 3. Media & Content Pipeline
- [ ] CI media generation decoupled from Vercel (uses GitHub Actions repo secrets)
- [ ] Cloudinary secret configured: `dmaulkthb`
- [ ] OpenAI/OpenAI API key configured (optional)
- [ ] ElevenLabs API key configured (optional)
- [ ] Media automation scripts functional:
  - Voiceover: `voice:plan/generate`
  - Brand video: `video:brand:plan/submit/poll/generate`
  - Lesson video: `video:lessons`
  - Demo video: `video:demo:plan/record/composite/upload`
- [ ] SEO scripts functional:
  - IndexNow submit: `seo:submit-indexnow`
  - SEO surface audit: `seo:audit-surface`

### 4. CEC Compliance (GP-498)
- [ ] Remediation tool installed: `scripts/clear-unapproved-cec-hours.ts`
- [ ] Live CEC compliance guard active:
  - `.github/workflows/live-cec-guard.yml`
  - `scripts/check-live-cec.ts`
- [ ] Recurrence guard enabled via `LIVE_CEC_CHECK=true` and `CARSI_PROD_DATABASE_URL`
- [ ] Zero unapproved CEC claims live in system
- [ ] All CEC-hour claims validated via explicit approval registry (`data/seed/cec-approvals.json`)

### 5. Core Functionality
- [ ] Learner enrolment flows functional (free and paid)
- [ ] Module/lesson progress tracking working
- [ ] Certificate generation on course completion
- [ ] Admin dashboard accessible (users, enrolments, completion analytics)
- [ ] WordPress/WooCommerce import pipeline tested and functional
- [ ] Stripe payments/webhooks functional (idempotency test passing: `test:stripe-webhook`)
- [ ] AI features optional and gated (OpenAI chat assistant, Google AI/Gemini image generation)

### 6. Technical Stack Verification
- [ ] Frontend: Next.js 16 (App Router), React 19, TypeScript 5.7, Tailwind CSS 4
- [ ] Database: PostgreSQL 15
- [ ] ORM: Prisma 7.6
- [ ] Payments: Stripe (checkout + webhooks)
- [ ] Testing: Playwright (e2e + a11y), Vitest (unit)
- [ ] Prisma client generated on install/build (`postinstall` + build script)
- [ ] AI posture maintained: LLMs as bounded assistants, not source of truth

### 7. GP-Team Linear Hygiene
- [ ] Linear tickets triaged within 24 hours
- [ ] No stale tickets (>14 days without activity)
- [ ] Proper labeling applied (bug, feature, tech debt, etc.)
- [ ] Templates used for common issue types
- [ ] Regular grooming sessions scheduled
- [ ] Blockers escalated appropriately
- [ ] Release notes documented for each deployment
- [ ] Definition of Done adhered to for all tickets

### 8. Pre-Deployment Verification
- [ ] Run full test suite: `npm test` (unit) and `npm run test:e2e` (end-to-end)
- [ ] Run linting: `npm run lint`
- [ ] Run type checking: `npm run type-check`
- [ ] Verify secrets are set in DigitalOcean App Platform
- [ ] Confirm `AI_WEBSITE_ENABLED` defaults off (routes 404 unless explicitly enabled)
- [ ] Review release playbook: `docs/ai-website/RUNBOOK.md` (if enabling AI website)
- [ ] Validate Stripe webhook endpoint is configured and receiving events
- [ ] Check email delivery for enrolment/payment confirmations

### 9. Deployment Procedure
1. Create release branch from main
2. Bump version in `package.json` if needed
3. Run `npm run build` to verify production build
4. Push branch and create pull request
5. Obtain GP-team review and approval
6. Merge to main (triggers CI/CD pipeline)
7. Monitor DigitalOcean deployment logs
8. Verify health checks pass
9. Smoke test critical paths (enrolment, payment, course access)
10. Update Linear ticket with deployment details
11. Notify stakeholders of successful deployment

### 10. Post-Deployment Monitoring
- [ ] Monitor error rates (target: <0.1%)
- [ ] Track uptime (target: >99.9%)
- [ ] Verify CEC compliance guard runs daily
- [ ] Check media generation workflow
- [ ] Validate Stripe webhook receipts
- [ ] Review admin dashboard for anomalies
- [ ] Conduct weekly GP-team retrospective

## Exit Criteria
A CARSI implementation is considered stable and ready for client deployment when:
1. All checklist items above are verified ✓
2. No P0 or P1 bugs in Linear for core functionality
3. CI remains green for 3 consecutive days post-deployment
4. GP-team confirms Linear hygiene is maintained
5. One reference client has successfully completed onboarding and training

## References
- Wiki: [[carsi]]
- Operational Priorities: [[operational-priorities-q2-2026]]
- GP-498 Details: PRs #562, #571
- CI Media Workflow: PR #568
- Build State Superseded: Wiki updated 2026-07-13
- Playbook for AI Website: `docs/ai-website/RUNBOOK.md`
- Stripe Webhook Test: `test:stripe-webhook`
- Live CEC Guard: `.github/workflows/live-cec-guard.yml`