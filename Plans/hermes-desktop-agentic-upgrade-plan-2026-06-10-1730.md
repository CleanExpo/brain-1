# Hermes Desktop Agentic Upgrade Plan — 2026-06-10 17:30

## Source docs captured
Fetched current Hermes docs from https://hermes-agent.nousresearch.com/docs/ for Desktop, Web Dashboard, Dashboard Extensions, Kanban, Cron, Delegation, Goals, Code Execution, Hooks, and Batch Processing. Local readable docs under `~/.hermes/hermes-agent/website/docs` match the same feature set and were used for implementation detail.

## Gap found
Hermes Desktop already has chat, agents, cron, command center, skills, profiles, terminal, and usage panels, but Command Center only exposes Sessions/System/Usage. It does not present a docs-aligned agentic operations map tying together:
- Kanban multi-agent board
- Subagent delegation
- Persistent goals
- Scheduled cron loops
- Code execution tool loops
- Event hooks
- Batch processing
- Dashboard extensions / remote dashboard

## Safe first upgrade batch
Add a read-only Agentic section to Desktop Command Center that:
1. Surfaces docs-backed agentic capability cards.
2. Labels each feature by surface: desktop, dashboard, CLI, API, or filesystem.
3. Shows automation role and next action without creating jobs, DB writes, vendors, PRs, or deployments.
4. Links/navigates to existing Desktop surfaces where available: Agents, Cron, Skills/Tools, System, Usage.
5. Leaves deeper write paths as future gated lanes.

## Acceptance gates
- RED: add a failing unit test for the capability inventory.
- GREEN: implement helper + Command Center Agentic UI.
- VERIFY: focused Vitest for helper, Desktop type-check, and diff hygiene.
- AUDIT: write final outcome note under `2nd-brain/Outcomes/`.

## Remaining lanes after first batch
- Live backend status probes for Kanban/Goals/Hooks/Batch when first-class endpoints exist.
- Agentic action templates that prefill safe prompts into composer.
- Portfolio-specific Kanban rollup for Unite-Group / NRPG / CARSI / Synthex / ATO-APP / CCW / ITR Button / RestoreAssist.
- Optional dashboard-extension bridge from Desktop into the web dashboard.
