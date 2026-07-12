---
type: wiki
updated: 2026-06-30
tier: tier-2
tags: [source-ingest, repo-extraction, ingested-2026-06-30]
---

# nodejs-starter — Full-stack Starter Template (CleanExpo)

Repo ground-truth ingested from GitHub extraction (2026-06-30). Generic full-stack starter template (nodejs-starter) under CleanExpo — reusable scaffold/IP, not a named Unite-Group portfolio product; low knowledge-base value beyond noting the canonical stack pattern.


## Repo-confirmed facts (ingested 2026-06-30 — from GitHub extraction)

_Source: `Sources/Completed/github-nodejs-starter-*.md` — Tier 2 (vendor's own repo), captured 2026-06-29/30._


### nodejs-starter — CHANGELOG.md (CleanExpo/NodeJS-Starter-V1)  ·  _CHANGELOG_

CleanExpo/NodeJS-Starter-V1 is a full-stack monorepo starter template combining a Next.js frontend, FastAPI backend, PostgreSQL, and Redis. Its v1.0.0 release (2026-03-13) ships JWT/Supabase auth, 12 API routers, a multi-agent coordination harness, and a complete CI/CD + security-scanning pipeline. It is a reusable scaffold ("blueprint-first architecture") rather than a deployed product. The CHANGELOG documents a single 1.0.0 release following Keep a Changelog / SemVer conventions.

**Stack:**
- Next.js 16 (frontend)
- FastAPI (Python backend)
- PostgreSQL 15
- Redis 7
- JWT authentication with Supabase PKCE
- 12 API routers (agents, chat, webhooks, PRD, workflows, RAG, analytics, contractors, search, documents, health, jobs)
- 516 test files with coverage thresholds
- CI/CD via GitHub Actions
- Security scanning: CodeQL + dependency audit
- Docker Compose local dev (PostgreSQL + Redis)
- Rate limiting + auth middleware

**Key facts:**
- Repo: CleanExpo/NodeJS-Starter-V1; single release v1.0.0 dated 2026-03-13
- Includes a multi-agent coordination harness with an 8-phase convergence loop (AI/agent wiring) plus RAG router
- Describes itself as 'outcome translation and blueprint-first architecture' — a scaffold/template
- Owner CleanExpo is Phill's GitHub org, but the artifact is a generic reusable starter, not a named portfolio product


### NodeJS-Starter-V1 — Self-Contained AI Application Template  ·  _README_

NodeJS-Starter-V1 (CleanExpo/NodeJS-Starter-V1) is a self-contained, offline-first full-stack AI application template designed to build AI-powered apps with no required API keys, cloud accounts, or external dependencies. It pairs a Next.js 15 / React 19 frontend with a FastAPI Python backend, PostgreSQL + pgvector and Redis data layer, and a provider-abstraction AI layer that defaults to local Ollama (free) but can switch to the Claude API. It ships heavy Claude Code tooling: 70 agent skills, hooks, a Beads git-backed task memory, an Obsidian-style Vault Index wiki-link system, LangGraph multi-agent orchestration, and Anthropic feature-flag wiring. It is one-command bootstrapped (pnpm run setup) and Docker Compose orchestrated, MIT-licensed, last updated 20/03/2026.

**Stack:**
- Frontend: Next.js 15 (App Router), React 19 Server Components, Tailwind CSS v4, shadcn/ui, TypeScript 5.7 strict mode, Vitest + Playwright
- Backend: FastAPI 0.115 (async Python, ASGI middleware), Python 3.12, LangGraph agent orchestration, SQLAlchemy 2.0 ORM, Alembic migrations, JWT ASGI auth (HS256), SSE streaming, Pytest (343+ tests)
- Data: PostgreSQL 15 + pgvector, Redis 7 cache, optional Supabase state backend (NullStateStore fallback)
- AI provider layer: Ollama (default, local/free — llama3.1:8b, nomic-embed-text) with provider abstraction; optional Claude API (Opus 4.6 $5/$25 per 1M, Sonnet 4.6 $3/$15, Haiku 4.5 $1/$5)
- Anthropic features: Adaptive Thinking, Fast Mode, Web Search v2 (GA Feb 2026), token counting, prompt caching, Agent Skills beta, MCP Connector beta
- Agent infra: Claude Code hooks, .skills/ (70 installed incl. anthropic-features/streaming/web-search), Beads git-backed task memory, Vault Index O(1) wiki-link system, Linear integration
- Tooling/deploy: pnpm 9+, Turborepo, uv (Python), Docker Compose; Node 20+; monorepo apps/web + apps/backend

**Key facts:**
- Repo is CleanExpo/NodeJS-Starter-V1 — Phill's own GitHub org (CleanExpo), positioned as a reusable starter template, not a named portfolio product
- Self-contained / offline-first selling point: no API keys, no accounts, runs entirely on local Ollama by default; Claude API and Supabase are both opt-in
- Designed to be merged into downstream projects via git upstream merge to pull in the latest framework/agents/skills/Anthropic integrations
- Includes a 'Scientific Luxury' design system (OLED black, spectral colour, physics-based animations) and Claude Code slash commands (/vault-init, /verify, /audit, /new-feature, /minion, /skill-manager)
- Default login admin@local.dev / admin123; services on :3000 (web), :8000 (api), :5432 (pg), :6379 (redis), :11434 (ollama)


### nodejs-starter (CleanExpo/NodeJS-Starter-V1) — Tech Stack  ·  _tech-stack_

CleanExpo/NodeJS-Starter-V1 is a production-ready monorepo starter template (internally named "claude-agent-orchestration-template") for building AI-powered applications with Next.js, LangGraph, and Claude. The captured artifact is the root package.json, which configures a Turbo-driven pnpm monorepo with TypeScript, ESLint/Prettier, Husky + lint-staged, and Docker Compose dev orchestration. Beyond standard scaffolding it ships custom "starter" tooling — adopt-project, full-audit, and sync-linear scripts — plus an Obsidian-style "vault" toolchain (vault:index/validate/adopt) for knowledge-base adoption. Cross-platform setup/verify is provided via both bash and PowerShell scripts. Runtime deps are minimal at the root (brave-search, prettier-plugin-tailwindcss), with the real app code living in workspace packages.

**Stack:**
- Monorepo build: turbo ^2.3.3 (turbo run dev/build/lint/type-check/test)
- Package manager: pnpm@9.15.0 (engines: pnpm >=9.0.0)
- Language: TypeScript ^5.7.2
- Node engine: >=20.0.0
- Lint/format: @eslint/eslintrc ^3.3.3, @rushstack/eslint-patch 1.16.1, prettier ^3.4.2, prettier-plugin-tailwindcss ^0.7.2
- Git hooks: husky ^9.1.7 + lint-staged ^15.2.10
- Types: @types/node ^22.10.0
- Runtime deps (root): brave-search ^0.9.0, prettier-plugin-tailwindcss ^0.7.2
- Dev orchestration: Docker Compose (docker:up/down/restart/reset/logs scripts)
- Stated app frameworks (description): Next.js, LangGraph, Claude
- License: MIT; private: true

**Key facts:**
- GitHub: CleanExpo/NodeJS-Starter-V1; package name claude-agent-orchestration-template; v1.0.0; captured 2026-06-29
- Custom starter scripts: starter:adopt (adopt-project.mjs), starter:audit (full-audit.mjs), starter:sync-linear (sync-linear.mjs) — compiles src via tsc first
- Vault tooling: vault:index, vault:validate, vault:adopt (+ --dry-run) via *.mjs scripts — knowledge-base/Obsidian adoption built into the template
- Cross-platform: bash setup.sh/verify.sh AND PowerShell setup.ps1/verify.ps1; dependency-checks.sh + deps:sync/clean
- Only the root package.json was captured; app frameworks (Next.js, LangGraph, Claude) are asserted in the description, not pinned here
