---
title: "carsi Tech Stack"
source: "https://github.com/CleanExpo/carsi"
repo: "CleanExpo/carsi"
file_type: "tech-stack"
captured: "2026-06-29"
tags:
  - clippings
  - github
  - carsi
---

# carsi — Tech Stack

## package.json
```
{
  "name": "CARSI",
  "version": "1.0.0",
  "description": "CARSI - learning platform for courses, enrollments, and progress. Next.js, Prisma, PostgreSQL, and Stripe.",
  "author": "Philip McGurk",
  "contributors": [
    "Rana Muzamil (Technical Lead & Manager)"
  ],
  "license": "MIT",
  "private": true,
  "engines": {
    "node": "22.x",
    "npm": ">=10.0.0"
  },
  "type": "module",
  "scripts": {
    "postinstall": "prisma generate",
    "build": "prisma generate && next build",
    "dev": "prisma generate && next dev",
    "dev:with-migrate": "prisma generate && prisma migrate deploy && next dev",
    "start": "prisma migrate deploy && next start",
    "start:with-course-seed": "prisma migrate deploy && npm run db:seed-courses && next start",
    "db:export-courses": "npx tsx scripts/export-courses-catalog.ts",
    "db:seed-courses": "npx tsx scripts/seed-courses-catalog.ts",
    "db:thumbnails:plan": "npx tsx scripts/generate-course-thumbnails.ts --plan",
    "db:thumbnails:generate": "npx tsx scripts/generate-course-thumbnails.ts --generate",
    "db:seed-e2e-user": "npx tsx scripts/seed-e2e-user.ts",
    "db:seed-admin": "npx tsx scripts/seed-admin-credentials.ts",
    "db:seed-wp-export": "npx tsx scripts/seed-wordpress-export-courses.ts",
    "db:enrich-wp-export-cec": "npx tsx scripts/enrich-wp-export-cec.ts",
    "db:seed-cec-hours": "npx tsx scripts/seed-course-cec-hours.ts",
    "db:seed-wp-lessons": "npx tsx scripts/seed-wordpress-lessons-wxr.ts",
    "db:set-wp-export-draft": "npx tsx scripts/set-wp-export-courses-draft.ts",
    "db:export-draft-courses-wp": "npx tsx scripts/export-draft-courses-wp-dump.ts",
    "db:seed-air-quality-docx": "npx tsx scripts/seed-air-quality-docx.ts",
    "seo:submit-indexnow": "node scripts/submit-indexnow.mjs",
    "seo:audit-surface": "node scripts/audit-seo-surface.mjs",
    "db:seed-safety-ppe-docx": "npx tsx scripts/seed-safety-ppe-docx.ts",
    "db:seed-whs-compliance-docx": "npx tsx scripts/seed-whs-compliance-docx.ts",
    "db:seed-marketing-business-docx": "npx tsx scripts/seed-marketing-business-docx.ts",
    "db:seed-microbial-docx": "npx tsx scripts/seed-microbial-docx.ts",
    "db:seed-water-damage-txt": "npx tsx scripts/seed-water-damage-txt.ts",
    "db:seed-specialty-drying-txt": "npx tsx scripts/seed-specialty-drying-txt.ts",
    "db:seed-contents-specialty-drying-courses-txt": "npx tsx scripts/seed-contents-specialty-drying-courses-txt.ts",
    "db:seed-specialty-courses-resources-txt": "npx tsx scripts/seed-specialty-courses-resources-txt.ts",
    "db:seed-technology-inspection-tools-txt": "npx tsx scripts/seed-technology-inspection-tools-txt.ts",
    "db:seed-odour-smoke-psychro-drying-docx": "npx tsx scripts/seed-odour-smoke-psychro-drying-docx.ts",
    "lint": "eslint .",
    "type-check": "tsc --noEmit",
    "test:stripe-webhook": "node scripts/test-stripe-webhook-idempotency.mjs",
    "db:seed-phase2": "npx tsx scripts/seed-phase2-pathways-quizzes.ts",
    "db:seed-floor-care-quizzes": "npx tsx scripts/seed-floor-care-quizzes.ts",
    "db:seed-floor-care-course": "npx tsx scripts/seed-courses-catalog.ts --slug=floor-care-onboarding-operational-readiness",
    "test:a11y": "playwright test tests/accessibility",
    "test:e2e": "playwright test e2e",
    "test:unit": "vitest run",
    "voice:plan": "npx tsx scripts/generate-course-voiceover.ts --plan",
    "voice:generate": "npx tsx scripts/generate-course-voiceover.ts --generate",
    "video:brand:plan": "npx tsx scripts/automate-brand-videos.ts --plan",
    "video:brand:submit": "npx tsx scripts/automate-brand-videos.ts --submit",
    "video:brand:poll": "npx tsx scripts/automate-brand-videos.ts --poll",
    "video:brand:generate": "npx tsx scripts/automate-brand-videos.ts --execute",
    "video:lessons:plan": "npx tsx scripts/generate-course-lesson-videos.ts --plan",
    "video:lessons:generate": "npx tsx scripts/generate-course-lesson-videos.ts --generate",
    "video:demo:plan": "npx tsx scripts/generate-demo-videos.ts --plan",
    "video:demo:record": "npx tsx scripts/generate-demo-videos.ts --record",
    "video:demo:composite": "npx tsx scripts/generate-demo-videos.ts --composite",
    "video:demo:upload": "npx tsx scripts/generate-demo-videos.ts --upload",
    "video:demo:generate": "npx tsx scripts/generate-demo-videos.ts --execute",
    "prisma:generate": "prisma generate",
    "prisma:migrate": "prisma migrate deploy",
    "db:studio": "prisma studio",
    "db:set-user-password": "npx tsx --tsconfig tsconfig.json scripts/ensure-lms-user-password.ts",
    "db:list-low-module-courses": "npx tsx scripts/list-courses-under-module-count.ts",
    "db:analyze-module-mismatch": "npx tsx scripts/analyze-module-title-mismatch.ts",
    "db:sync-specialty-modules": "npx tsx scripts/sync-specialty-modules-from-collection-txt.ts",
    "db:seed-specialty-collection-txt": "npx tsx scripts/seed-carsi-specialty-courses-collection-txt.ts",
    "db:strip-ai-vendor-refs": "npx tsx scripts/strip-ai-vendor-references-from-lms.ts",
    "ccw:scrape:plan": "npx tsx scripts/scrape-ccw-products.ts --plan",
    "ccw:scrape": "npx tsx scripts/scrape-ccw-products.ts"
```
