---
title: "restoreassist Tech Stack"
source: "https://github.com/CleanExpo/RestoreAssist"
repo: "CleanExpo/RestoreAssist"
file_type: "tech-stack"
captured: "2026-07-01"
tags:
  - clippings
  - github
  - restoreassist
---

# restoreassist — Tech Stack

## package.json
```
{
  "name": "restoreassist",
  "version": "1.0.0",
  "private": true,
  "engines": {
    "node": "20.x || 22.x",
    "npm": ">=10.0.0"
  },
  "type": "module",
  "pnpm": {
    "overrides": {
      "dompurify": "^3.4.5",
      "loader-utils": "^2.0.4",
      "tar": "^7.5.13",
      "tmp": ">=0.2.6",
      "ws": ">=8.21.0",
      "qs": ">=6.15.2",
      "effect": ">=3.20.0",
      "defu": ">=6.1.5",
      "nodemailer": ">=9.0.1",
      "pilot-tester>undici": "^7.28.0",
      "postcss": ">=8.5.10",
      "uuid": ">=11.1.1",
      "ip-address": ">=10.1.1",
      "brace-expansion": ">=2.0.3",
      "minimatch@3.1.5>brace-expansion": "1.1.12",
      "minimatch": ">=9.0.5",
      "@tootallnate/once": ">=3.0.1",
      "fast-xml-builder": ">=1.1.7",
      "fast-uri": ">=3.1.2",
      "basic-ftp": ">=5.3.1",
      "esbuild": ">=0.28.1",
      "vite": ">=6.4.2",
      "mermaid": ">=11.15.0",
      "@grpc/grpc-js": ">=1.14.4",
      "form-data": "^2.5.6",
      "protobufjs": "^7.6.1"
    },
    "auditConfig": {
      "ignoreGhsas": [
        "GHSA-hfvx-25r5-qc3w",
        "GHSA-22p9-wv53-3rq4"
      ]
    }
  },
  "scripts": {
    "postinstall": "prisma generate",
    "build": "NODE_OPTIONS=\"--max-old-space-size=8192\" sh scripts/build.sh",
    "validate:next-build-no-db": "sh scripts/validate-next-build-no-db.sh",
    "dev": "next dev",
    "start": "next start",
    "lint": "eslint . --max-warnings 851",
    "check:standards": "tsx scripts/check-standards-citations.ts",
    "check:no-verbatim": "tsx scripts/check-no-verbatim-standards.ts",
    "type-check": "NODE_OPTIONS=\"--max-old-space-size=8192\" tsc --noEmit",
    "check:no-emoji": "node scripts/check-no-emoji.mjs",
    "test:parity": "node scripts/ci/check-test-parity.mjs",
    "test:db": "bash scripts/ci/test-with-db.sh",
    "audit:ai": "tsx scripts/audit-ai-call-sites.ts --gate",
    "audit:rls": "tsx scripts/audit-rls.ts",
    "audit:api": "tsx scripts/audit-api-routes.ts",
    "audit:advisors": "tsx scripts/ci/supabase-advisor-gate.ts",
    "backfill:account-tokens": "tsx scripts/backfill-encrypt-account-tokens.ts",
    "security:scan": "node scripts/security/route-safety-scan.mjs",
    "verifier:ledger": "node scripts/verifier-ledger.mjs",
    "prisma:generate": "prisma generate",
    "prisma:migrate": "prisma migrate deploy",
    "db:studio": "prisma studio",
    "db:seed:ceo": "npx tsx prisma/seed-ceo.ts",
    "script:grant-trial-credits": "npx tsx scripts/grant-trial-credits.ts",
    "build:help-index": "tsx scripts/build-help-index.ts",
    "prebuild": "tsx scripts/build-help-index.ts",
    "test:smoke": "playwright test --grep @smoke",
    "test:smoke:ci": "playwright test --grep @smoke --reporter=line",
    "test:smoke:prod": "CI=true PLAYWRIGHT_BASE_URL=https://restoreassist.app playwright test --grep @smoke --no-deps --reporter=line",
    "test:smoke:sandbox": "CI=true PLAYWRIGHT_BASE_URL=https://restoreassist-sandbox.vercel.app playwright test --grep @smoke --reporter=line",
    "render:tutorials": "tsx remotion/render-all.ts",
    "studio": "npx remotion studio",
    "preview:tutorials": "npx remotion preview"
  },
```
