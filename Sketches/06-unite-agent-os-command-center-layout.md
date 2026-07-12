---
title: Mission Control Agent OS Layout
created: 2026-06-24
status: ready-for-build
source: Sources/2026-06-24-agent-os-obsidian-command-center-research.md
---

# Mission Control Agent OS Layout

## Intent

Build the Chase/Sakana-style Agent OS command-center layout, but with Unite colours and existing Hermes/Mission Control infrastructure.

No Sakana Fugu logic. No new vendors. No Nango. No new external accounts.

## Visual shell

- OLED black canvas: `#050505`.
- Compact 3-zone command center.
- Thin cyan borders, subtle glow, small uppercase labels.
- Dense dashboard, but not cluttered.
- Terminal/Obsidian-inspired, not SaaS pastel.

## Layout

```text
┌────────────────────────────────────────────────────────────────────┐
│ UNITE AGENT OS  Hermes ●  Obsidian ●  Video ●  GitHub ●  Linear ●  │
│ 5h / 24h / 7d  Model: MiniMax → Kimi  Dry-run: ON                 │
├───────────────────────────────┬────────────────────────────────────┤
│                               │ Inspector                          │
│     Intelligence Graph         │ - selected domain/node             │
│     / Mission Map              │ - status/evidence                  │
│                               │ - next safe action                 │
│                               │ - approvals                         │
├───────────────────────────────┴────────────────────────────────────┤
│ Productivity | Research | Content | Community | Agency | Sales     │
│ Finance | Video | RestoreAssist | DR/NRPG                          │
├────────────────────────────────────────────────────────────────────┤
│ Command composer + skill buttons + recent run feed                  │
└────────────────────────────────────────────────────────────────────┘
```

## Panels

### 1. Command rail

Shows connection status for:

- Hermes
- Obsidian vault
- Video Command Center
- GitHub
- Linear
- Supabase
- Telegram
- Google integrations

### 2. Intelligence graph

Graph nodes are generated from local state, not fabricated:

- Obsidian folders/files
- Mission Control projects
- Video Command Center projects
- GitHub repo status
- Linear issues
- local task/evidence JSONL where available

### 3. Domain cards

Each domain card has:

- title
- health/status dot
- 3-5 action buttons
- last run timestamp
- blocker/approval count

Initial domains:

- Productivity
- Research
- Content
- Community
- Agency
- Sales
- Finance
- Video
- RestoreAssist
- Disaster Recovery / NRPG

### 4. Inspector

Selected domain/node opens:

- status summary
- evidence paths
- connected source files
- last tool output summary
- safe next action
- operator-gated actions

### 5. Command composer

Buttons should map to real Hermes actions/skills, not placeholder prompts:

- Research vault
- Build implementation packet
- Run video packet
- Create approval draft
- Daily priority brief
- Cleanup Obsidian indexes

## Build default branch

If asked to implement, default safe path:

1. Add a new `/agent-os` or `/command-center` screen in `apps/workspace`.
2. Reuse existing Unite theme variables from `src/styles.css` `[data-theme='unite']`.
3. Create static layout first using live local status endpoints already available.
4. Wire Video Command Center card from `/api/video-command-center`.
5. Add Obsidian vault scan endpoint reading `/Users/phillmcgurk/2nd-brain` with read-only metadata.
6. Add skill/action buttons as dry-run packets first.
7. Verify with `pnpm run build` and browser screenshot.

## Non-goals

- Do not install Sakana Fugu.
- Do not add Nango or third-party connector platforms.
- Do not create external accounts.
- Do not perform DB writes, deploys, PRs, client comms, billing, or secret entry without operator approval.
