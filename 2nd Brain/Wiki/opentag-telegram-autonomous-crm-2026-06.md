---
type: wiki
updated: 2026-06-30
tier: tier-2
tags: [agentic-substrate, telegram, crm, autonomy, setup]
---

# OpenTag × existing Telegram bots × Nexus CRM — autonomous setup

Build/setup design for running [[copilotkit-opentag-telegram-2026-06|OpenTag]] on the Telegram bots **already** in place, wired into the Unite-Group Nexus CRM, with the **human approval gate replaced by an autonomous reversibility gate + 15–20-move lookahead planner**. Grounded in a live map of the substrate (2026-06-30).

## Decision held (safety boundary)
Per locked `feedback-autonomy` ("pause only for destructive/irreversible"): the human is removed from the loop for **all reversible work**; for **irreversible/high-blast-radius** actions the gate becomes *autonomous evidence + founder-only escalation + edge-triggered notify*, with `TAO_HARD_STOP` above everything. Literally zero-gating spend >$1k / prod-data-delete remains a founder sign-off to change the locked doctrine.

## What already exists (reuse, don't rebuild)

**Telegram — two stacks:**
- **Send-only swarm:** `swarm/telegram_alerts.py` (`send()`, raw `urllib` → `api.telegram.org`, HTML). Hard-disabled by fail-closed flag `SWARM_TELEGRAM_ALERTS` (founder directive 2026-06-15 — stays off until edge-triggering lands). Tokens: `TELEGRAM_BOT_TOKEN` + `TELEGRAM_ALERT_CHAT_ID`.
- **Edge-triggered reference (the pattern to copy):** `app/server/autonomy.py:_send_watchdog_telegram` — fires only at error count == 1 and == 10, never per-cycle.
- **Interactive Margot:** inbound lives in the **Hermes gateway daemon**; entry `swarm/margot_bot.py:handle_turn(chat_id, user_text, ...)`. Persona + `channel_prompts` in `~/.hermes/config.yaml`; live target chat `8792816988` (`channel_directory.json`).
- **Official telegram plugin** (`~/.claude/plugins/.../telegram/`): Bun MCP server; tools `reply` / `react` / `edit_message`; inbound forwards DMs into the Claude Code session. Approval surface today = **emoji reactions** read by `swarm/draft_review.py`.

**Autonomy + safety substrate:**
- Inner kill-switch: `app/server/kill_switch.py` (`LoopCounter`, `TAO_HARD_STOP_FILE=~/.claude/HARD_STOP`, MAX_ITERS/MAX_COST).
- Loop: `app/server/tao_loop.py:run_until_done` (one step/iter, `judge()` every N) — **planner slot**.
- Per-state scorer: `app/server/tao_judge.py:judge` (Sonnet evaluator; the scalar a search maximises).
- Outer operator stop: `swarm/kill_switch.py` (`/panic` `/resume`, Telegram-wired, audit + history).
- **Reversibility vocabulary already built:** `swarm/nexus/types.py` (`Reversibility`, `PolicyLevel`), `swarm/nexus/approvals.py` (state machine + SLA sweep + audit).
- Human gates to replace: `swarm/cfo.py:approve_spend` (dual-key), `swarm/draft_review.py` (emoji HITL).

**CRM target = Unite-Group Nexus** (`unite-group.in`, `apps/web`, Supabase `crm_contacts`; NOT CCW-CRM, which is a client product). Server-route precedent: `GET /api/cron/import-contacts` (`CRON_SECRET`-auth; Vercel cron `0 15 * * 1`). Hard rules ([[nexus-crm-contact-import]]): cron routes export **GET**; paginate past the 1000-row PostgREST cap. Live state: 1,887 contacts.

## Built this session
- **`swarm/nexus/policy.py` — the autonomous reversibility gate** (commit `6958458a`, 12 tests, ruff clean). `classify_policy(reversibility) -> PolicyLevel` and `auto_gate(request, *, approvals, actor)`:
  - `reversible` / `low` → **auto-approve, no human**, audit-only.
  - `medium` / `high` → route to HITL (Telegram emoji/inline gate).
  - `irreversible` → escalation, founder-only; never auto.
  - Fails closed on unknown reversibility + non-pending. Pure logic, sits under `TAO_HARD_STOP`.

## Setup steps (sliceable, in order)

1. **Wire the auto-gate into the call sites (S).** Re-point `swarm/cfo.py:approve_spend` and `swarm/draft_review.post_draft` producers to call `policy.auto_gate` first: auto tier executes immediately (audit row only); approval tier posts to Telegram; escalation pings the founder. Removes the human from every reversible action today.
2. **Edge-triggered Telegram notify (S).** Implement edge-triggering in `telegram_alerts.send` (state-change only, mirroring `_send_watchdog_telegram`), then flip `SWARM_TELEGRAM_ALERTS=1`. The auto-gate emits "auto-approved X / escalated Y" notifications — notify, not ask.
3. **15–20-move lookahead planner (L).** Insert into `tao_loop.py:run_until_done`: expand candidate action sequences depth 15–20, score nodes with `tao_judge.judge` (planner may use Opus per `model_policy.select_model`), classify each node's actions via `policy.classify_policy`, prune any path containing an un-evidenced irreversible action. Commit only the first action of the best evidenced sequence, then re-plan. This is the "thinking/planning/diagnosing ahead" layer and the safety mechanism that replaces human foresight.
4. **OpenTag agent on Telegram (M).** Stand up `@copilotkit/bot` + `@copilotkit/bot-telegram` + `@copilotkit/runtime` (Anthropic Max model) + `@copilotkit/bot-store-redis`, reusing the **existing bot token** and chat `8792816988`. `runtime.ts` system prompt = the planner+gate contract; mount MCP tools (Linear first). Approve gate renders as Telegram inline keyboard for the approval tier only.
5. **CRM integration (M).** Add a `CRON_SECRET`-auth **GET** route in Nexus `apps/web` (e.g. `/api/agent/act`) that the agent calls to read/write `crm_contacts` and log actions; paginate past 1000 rows. The agent's CRM writes flow through `auto_gate` (contact update = reversible → auto; bulk delete = irreversible → escalation).

## Flow (end state)
Telegram DM → OpenTag bot (`bot-telegram`) → AG-UI runtime (Anthropic Max) → **15–20-move planner** → each action `classify_policy`'d → reversible auto-runs (audit) · medium/high → Telegram inline-keyboard approve · irreversible → founder escalation → CRM/Linear/tool writes → edge-triggered Telegram notify. `TAO_HARD_STOP` drains everything; `/panic` is the operator e-stop.
