---
type: wiki
source: "How to build a PREMIUM Hermes Agent Mission Control Dashboard 2.0 (Step-by-Step Guide) — Komputer Mechanic (Larry) https://www.youtube.com/watch?v=Iup815Xz_ZU"
integrated: 2026-07-14
tags: [mission-control, dashboard, multi-agent, hermes, telegram-routing, agent-logging, kanban, cron, observability]
updated: 2026-07-14
---

# Hermes Mission Control Dashboard 2.0 — the build recipe

## Thesis
A five-agent Hermes fleet (Orchestrator + Scout/research, Scribe/writing, Reach/growth, Dev/engineering) operated from Telegram, watched by a **read-only Mission Control dashboard where nothing on screen is fake — every metric traces to a real database on the server**. The dashboard is the payoff; the agent-logging database is the load-bearing part.

## The three layers
1. **Fleet** — persistent Hermes profiles, each with its own `soul.md`, isolated workspace/memory, explicit role boundaries ("that's Dev's department"), and shared team awareness so agents delegate to each other by name.
2. **Telegram command centre** — ONE group with per-agent topics. Telegram binds one bot token to one identity, so a small **router plugin** maps topic/thread ID → profile and replies land in the originating topic. Gotcha that cost an hour: after enabling the router, `/new` + approve in every topic to reset the session, or the old orchestrator session keeps answering.
3. **Mission Control dashboard** — read-only web app on the same VPS, accessed over Tailscale HTTPS (mobile-friendly). Tabs: **Overview** (gateway status, recent activity feed: agent/task/model/timestamp, live CPU/RAM/disk, token allocation per model), **Agents** (per-agent cards with latest activity + success rate + per-agent model dropdown, activity heatmap by hour, task-distribution pie), **Office** (3D city; tower glows orange = idle, cyan = working — ambient at-a-glance fleet state), **Chat** (talk to any agent without Telegram; strip CLI working-directory prefixes from replies), **Tasks** (drag-drop kanban persisted to DB — a drop must change DB status, not just the visual), **Content library** (agents write long-form output to per-agent content folders rendered in-dashboard — never dump reports into chat, it poisons the context window and burns tokens), **Schedule** (live cron list + manual trigger + delete), **Docs** (self-documentation of every tab).

## Operating discipline worth stealing
- **Agent-logging DB first**: every agent logs {agent, task, model, status, timestamp} to SQLite before responding; the dashboard only ever renders from it. Weekly pg-style prune cron (Sun 3am) so the log never bloats.
- **Backup-before-edit + version stamp**: agent must copy the dashboard to a dated backup and bump a visible version number before ANY edit — one bad edit once destroyed days of template work.
- **Template as design source of truth**: agent hydrates live data INTO a locked template and removes hardcoded placeholder values as each metric goes live; it never redesigns.
- **Plan-before-execute + step announcements** ("step 3 of 10") baked into orchestrator's rules; owner interview to seed `user.md`.

## Why it matters to the estate
This is an external mirror of Unite-Group Nexus's intended command centre, and the estate already owns richer primitives than the tutorial's SQLite: `nexus_routing_audit`/`operator_events` (activity feed), `operator_agent_presence` (idle/active), `provider_quota_events` + the new `cost_source`/`cost_record` (token/cost allocation), the just-shipped `kanban_task` board, Margot chat, `wiki_pages`/`nexus_pages` (content library), Vercel crons (schedule tab). The recipe's two non-negotiables — *every pixel traces to a real row* (= No-Invaders rule 1) and *read-only rendering from a logging substrate* — are the blueprint for the CRM Mission Control 2.0 build. The 3D office is optional garnish; the heatmap, per-agent cards, and content library are the high-value tabs.

## Related
- [[agent-operating-system-5-layers-2026-07-08-ingest]]
- [[hermes-agent-100-hours-lessons-2026-07-14-ingest]]
- [[hermes-agent]]
- [[nexus-operating-model]]
- [[second-brain-standard]]
