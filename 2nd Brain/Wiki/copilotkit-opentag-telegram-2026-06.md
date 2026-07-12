---
type: wiki
updated: 2026-06-30
tier: tier-2
tags: [source-ingest, ingested-2026-06-30, telegram, agentic-substrate]
source: "https://github.com/CopilotKit/OpenTag"
---

# CopilotKit OpenTag → Telegram for Pi-CEO

**Source:** `Sources/Completed/CopilotKitOpenTag OpenTag.md` — Tier-2 (vendor's own repo/docs), captured 2026-06-30. Studied for: implementing OpenTag (or aspects) on **Telegram bots instead of Slack**.

## What OpenTag is

An open-source, self-hosted alternative to "Claude in Slack": an AI agent that lives in a chat workspace, reads a thread, answers, calls your tools, and renders rich results inline. You own the runtime, bring your own model, and wire your own tools — no per-seat pricing, no lock-in. It's a thin starter on top of CopilotKit's **`@copilotkit/bot`** engine, which is **platform-agnostic** — Slack first, but the same code runs on Discord, **Telegram**, and WhatsApp.

## Architecture (two processes)

- **Agent** — `@copilotkit/runtime`: the AG-UI backend running one `BuiltInAgent` (an LLM + optional MCP tools — **no Python, no LangGraph**), served over AG-UI. Behaviour steered by a single system prompt in `runtime.ts`.
- **Bot** — `@copilotkit/bot`: the platform-agnostic engine (threading, tool calls, the **human-in-the-loop Approve gate**) + a platform adapter.

### Packages
| Package | Role | Telegram note |
|---|---|---|
| `@copilotkit/bot` | engine: threading, tool calls, HITL gate | reusable as-is |
| `@copilotkit/runtime` | AG-UI agent backend (LLM + MCP tools) | bring Anthropic model (mandate-fit) |
| `@copilotkit/bot-ui` | cross-platform JSX for rich messages | renders **HTML on Telegram** (Block Kit on Slack) |
| `@copilotkit/bot-slack` | Slack adapter | **swap for `@copilotkit/bot-telegram`** |
| `@copilotkit/bot-telegram` | Telegram adapter (optional) | the swap that answers the question |
| `@copilotkit/bot-store-redis` | durable thread persistence (else in-memory) | recommended for Pi-CEO |

`createBot` takes an **array of adapters** — set Telegram secrets and it starts a Telegram adapter; you can run Slack + Telegram simultaneously.

## Verdict: YES — directly implementable on Telegram

The Telegram swap is first-class, not a port. Replace `@copilotkit/bot-slack` with `@copilotkit/bot-telegram`, set the Telegram bot token instead of `SLACK_BOT_TOKEN`/`SLACK_APP_TOKEN`, keep `runtime.ts` (Anthropic model) and the tool layer unchanged. The agent reads a Telegram chat, answers, calls MCP tools, and **gates side-effectful actions behind an Approve button** before executing.

### Why this fits Pi-CEO specifically
- **Telegram is already the primary mobile command surface** (the telegram plugin: reply/react/edit/download; Margot alerts; the founder channel). OpenTag upgrades that from ad-hoc reply-bot to a structured agent-in-Telegram with tool-calling and approvals.
- **The HITL Approve gate maps exactly onto the decision-rights matrix**: auto-run reversible work, render an inline-keyboard **Approve/Reject** for irreversible/destructive actions (PR merge, invoice send, deploy, data delete). This is the spec's bounded-assistant/approval pattern, on mobile.
- **Anthropic Max as the model** keeps `feedback-anthropic-first` intact (runtime takes `ANTHROPIC_API_KEY`).
- **MCP tools = existing portfolio servers** (Linear, etc.) — `BuiltInAgent` mounts MCP tools directly, no LangGraph/Python rewrite.

### Honest limitations on Telegram vs Slack
- **Generative UI is thinner on Telegram.** Slack gets Block Kit, Discord Components V2; Telegram gets **HTML + inline keyboards**. Inline bar charts/tables aren't native interactive blocks — they render as an image or a text/HTML table. Acceptable for ops use; not pixel-equal to the Slack demo.
- **No channel-history backfill.** Telegram's Bot API exposes no history/search (consistent with the telegram plugin constraints) — "summarize this thread" works on messages the bot receives, not arbitrary backfill.
- **`@copilotkit/bot-*` packages were still finishing npm publish** at capture time; the dependable path today is running from the CopilotKit monorepo `examples/slack` and swapping the adapter, per `setup.md`.

## Recommendation — implement these aspects

Adopt as a **Pi-CEO "Margot-on-Telegram" agent** build candidate (study output; not built this session):
1. `@copilotkit/bot` + `@copilotkit/bot-telegram` + `@copilotkit/runtime` (Anthropic Max) + `@copilotkit/bot-store-redis`.
2. Wire the **Approve gate to the decision-rights matrix** — reversible = auto, irreversible = inline-keyboard Approve. This is the highest-value aspect: founder approves PR merges / invoices / deploys from Telegram.
3. Mount the existing **MCP tool servers** (Linear first) into the `BuiltInAgent`.
4. Use Telegram **HTML render** for results; skip Slack Block Kit generative UI.

**Skip:** the managed CopilotKit service (waitlist — self-host instead); Slack-specific UI.

**Next step if greenlit:** this becomes a Shape-Up pitch / spec addendum to the Mission Control build — it complements the spec's P1 bounded-assistant + per-client approval surface by giving those approvals a mobile Telegram home. Relates to [[unite-group-nexus-architecture]], the existing Telegram substrate, and `feedback-autonomy` (pause only for destructive — the Approve gate is exactly that boundary).
