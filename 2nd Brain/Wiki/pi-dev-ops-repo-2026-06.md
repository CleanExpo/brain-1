---
type: wiki
updated: 2026-06-30
tier: tier-2
tags: [source-ingest, repo-extraction, ingested-2026-06-30]
---

# Pi-Dev-Ops — Repo (CleanExpo/Pi-Dev-Ops)

Repo ground-truth ingested from GitHub extraction (2026-06-30). Core Unite-Group portfolio IP — Pi CEO is the autonomous DevOps agent / Second Brain execution engine; high-value, keep in knowledge base.


## Repo-confirmed facts (ingested 2026-06-30 — from GitHub extraction)

_Source: `Sources/Completed/github-pi-dev-ops-*.md` — Tier 2 (vendor's own repo), captured 2026-06-29/30._


### Pi CEO — Autonomous DevOps Agent (CleanExpo/Pi-Dev-Ops)  ·  _README_

Pi CEO is a private agentic engineering system that turns a GitHub repo URL plus a plain-English brief into an autonomous Claude Code execution session — cloning the repo, running Claude against it, streaming live output to the browser, and pushing results back to GitHub at zero API cost on Claude Max. It is built on a Tiered Agent Orchestrator (TAO) model spanning four Claude tiers (Fable 5 flagship, Opus 4.8 orchestrator, Sonnet 4.6 specialist, Haiku 4.5 worker) and ships 33 skills across Core/Frameworks/Strategic/Foundation layers encoding engineering methodology. It comprises three components: a FastAPI backend on Railway (auth, build sessions, WebSocket streaming), a Next.js dashboard on Vercel (CLI or SDK execution modes), and a stdio MCP server bridging Claude Desktop/Cowork to its analysis outputs. The system includes a Linear-todo autonomy poller, Pi-SEO scanning, and Telegram alerting.

**Stack:**
- Backend: Python 3.11+, FastAPI, Uvicorn, WebSockets
- Dashboard: Next.js 16, React 19, TypeScript, Tailwind CSS, Octokit
- AI: Claude Max via claude_agent_sdk — Fable 5 (claude-fable-5), Opus 4.8 (claude-opus-4-8), Sonnet 4.6 (claude-sonnet-4-6), Haiku 4.5 (claude-haiku-4-5-20251001)
- Integrations: @anthropic-ai/sdk, @octokit/rest, MCP (stdio JSON-RPC 2.0), Linear, Supabase, Telegram
- Deployment: Vercel (dashboard at dashboard-unite-group.vercel.app), Railway (backend Docker at pi-dev-ops-production.up.railway.app)
- Dual-mode execution: CLI (Claude Max, zero cost) or SDK (Anthropic API key)

**Key facts:**
- Repo: CleanExpo/Pi-Dev-Ops, private, all rights reserved
- TAO = Tiered Agent Orchestrator, three/four Claude tiers
- Backend decomposed into modules <=300L: app_factory.py, models.py, routes/ (8 modules: auth, sessions, webhooks, triggers, scan_monitor, pipeline, utils, health)
- MCP server (mcp/pi-ceo-server.js) exposes 6 tools: get_last_analysis, generate_board_notes, get_sprint_plan, get_feature_list, list_harness_files, get_zte_score
- 33 skills: Core(7), Frameworks(6), Strategic(5), Pi-SEO(3), Ship Chain(2), Foundation+Ops(10)
- Linear todo autonomy poller (TAO_AUTONOMY_ENABLED, default on), Pi-SEO live scans gated by PI_SEO_ACTIVE
- Security: HMAC-signed HttpOnly cookies, 30 req/min rate limit, bcrypt with SHA-256 migration, HMAC webhook verification, CSP/X-Frame headers
- Key env: TAO_PASSWORD, ANTHROPIC_API_KEY, LINEAR_API_KEY (backend); PI_CEO_URL, PI_CEO_PASSWORD (dashboard)
- Captured 2026-06-29 from GitHub README

## Board Directives Log

### 2026-07-08 — ADR-006 kill-date review: drop Langfuse, keep in-repo eval harness
**Decision:** DROP Langfuse and close ADR-006 a week early — in-repo harness wins on demonstrated sufficiency plus forfeit (0.944 full-set / 0.917 dev-split; DSPy zero-lift 0.917=0.917=0.917; Langfuse half never stood up, workflow value unmeasured); DSPy likewise not adopted; Prove-It slice 4 redefined to in-repo redacted sampled JSONL, /judge-gated. Closure merged as Pi-Dev-Ops PR #537.
**Directive to:** Engineering (ADR closure — done); Pi-Dev (widen golden set to a second agent, /judge-scoped — dispatched).
**Condition for revisit:** ≥3 gated agents with judge-scored golden suites and measurable run-comparison friction → fresh market scan (Langfuse/Braintrust/LangSmith/Phoenix), no grandfathering.
