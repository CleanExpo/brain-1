---
type: wiki
source: "If you're building with AI, watch this (System Design Overview) — Ras Mic https://www.youtube.com/watch?v=4jy0T98dYoI"
integrated: 2026-07-08
tags: [system-design, monorepo, agent-infrastructure, convex, abstractions, tradeoffs, vibe-coding]
updated: 2026-07-08
---

# AI System Design Overview — Building Pluto

## Thesis
AI makes it easy to ship *prototypes*, not robust apps — vibe-coded apps crash at ~10 users because the builder doesn't know system design. A developer using AI out-builds a non-developer using AI for exactly this reason. **Engineering is all about trade-offs; there is no perfect system.** Walkthrough is grounded in how the author built "Pluto" (a business-facing agent product).

## Core system-design axes (evaluate every tool/stack against these)
- **Scalability** — can it absorb traffic growth (autoscale or one-dashboard-add-servers)?
- **Reliability** — how likely is it to go down / how reliable is the provider?
- **Performance** — is it fast?
- **Cost** — arm, arm-and-a-leg, or nothing?

## The abstraction ladder (why modern stacks are easy)
Own metal (racks + IT/DevOps, hard to predict/scale, expensive) → cloud providers (AWS/GCP/Azure/Cloudflare abstract the physical server; "developer experience sucks", Azure/GCP painful) → **infra abstraction layer** (Convex, Vercel, Supabase, Neon, PlanetScale — wrap the clouds with great DX/agent-experience, easy scale). Ras Mic deploys on Vercel, backend on Convex, Postgres on PlanetScale — never touches raw AWS/GCP.

## Architecture patterns
- **Monorepo first, always** (Turborepo, since he deploys on Vercel). One repo holds web (SvelteKit) + mobile (Expo + React Native) + desktop (Electron wrapping the site) + one unified backend + shared UI/component library. The reason is **agent context**: the agent (Fable 5) sees the entire codebase; separate repos = separated contexts a human can't manage. Pluto has 4 client surfaces (web, desktop, mobile, internal admin).
- **Client / Server / Database** — the golden rule: **the client must NEVER talk to the database directly.** Client → Server → Database → Server → Client. (His main critique of Supabase: people read from client + rely on RLS, "a fool's game" — inspect element → network tab → read the API key → cooked.)
- **Convex as control plane** — marries backend + database in one box: queries (read), mutations (write), actions (external services), everything real-time, **everything is code** (so the agent can build features). Copy a Convex *component* link (workflow, workpool, R2 storage, Autumn, Stripe, Resend) and paste it to the agent to integrate. Convex components used: **workflow** (durable processes — a chat/AI process survives tab-close/refresh; you need this for an AI agent that can't stop when the user leaves), **workpool** (queues + coordinated parallel tasks — replaces AWS SQS/RDS/EC2 with far better DX).
- **Services** = self-contained, reusable blocks touching one surface area, no deep foothold in the rest of the codebase, cleanly separable ("experience/vibes, not a formula"). Pluto has two: **iMessage** (isolated, effect-TS) and **inference/payments** (effect-TS + Postgres/PlanetScale, split off because the Convex backend got big and a future dedicated dev would own it).
- **Effect TS** for the inference/payments + iMessage services — because AI writes effect code well AND it gives the strongest error handling (payments/inference must fail loudly and cleanly).

## Concrete tool picks & reasons
- **Auth**: WorkOS — enterprise-ready (SOC2, company invites, compliance), targets small-medium businesses (15–60 employees, manager sets up + invites); agents work well with it.
- **Billing**: Stripe for straight subscriptions; **Autumn** for credit-based top-up systems (Pluto uses credits, has a Convex Autumn component). Also mentioned: Polar.
- **Agent hosting/sandbox**: **Daytona** — great sandbox provider; every agent also gets its own computer + browser (self-heals a broken screenshot, then sends it). "Something I can't build myself — I need an abstraction layer."
- **Inference**: OpenRouter as underlying provider; OpenClaw as the agent; a Postgres wallet/ledger (effect) for the inference/payments service.
- **Observability**: Sentry + PostHog for analytics, error logging, build-failure tracking — "you need robust logging."
- **Honest trade-off he made**: cost. On the $20/mo Vercel plan but has spent $100+; medium-large Daytona boxes; separate services cost more than dumping everything in Convex. Chose "make sure it doesn't break" over cost optimization for now. Every tool he picks is one the *agents already know how to use* and that *can handle scale*.

## Why it matters to the estate
The most operator-grade, non-hype system-design mental model in this batch — a checklist (scalability/reliability/performance/cost + client-never-touches-DB + monorepo-for-agent-context + services-as-clean-boundaries) directly usable when shaping/reviewing any Nexus or portfolio build. Note: this stack (Convex/SvelteKit/Daytona) diverges from our canonical stack (Next.js + FastAPI + Supabase + Vercel/Railway — [[project_stack]]); adopt the *principles*, not the tools. The "client must never talk to the DB / RLS-only is a fool's game" line is a useful counterweight to our Supabase-RLS-heavy posture ([[unite-group-rls-audit-2026-05-12]]) — our backends being service_role-dominant is the safer shape. "Monorepo so the agent has full context" mirrors our own repo consolidation instinct.

## Related
- [[unite-group-nexus-architecture]]
- [[docker-agentic-substrate-2026-06-30]]
- [[service-layer-architecture-2026-05-18]]
- [[production-readiness-checklist]]
- [[restoreassist-engineering-patterns-2026-06-15]]
