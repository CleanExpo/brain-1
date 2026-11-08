---
type: wiki
source: "Opus 5.5 + Jev Might Be the Ultimate AI Combo — Zubair Trabzada / AI Workshop (YouTube _0RRAUw-mT0, published 2026-09-27)"
integrated: 2026-09-27
tags: [routing, classification, jev, typesafe-ai, opus-5-5, cost, youtube]
updated: 2026-09-27
---

# Opus 5.5 + Jev — cheap decision model in front of the expensive writer

**Idea in one line:** put a fast, cheap *decision-only* model in front of Opus. It answers "what is this, is it urgent, does it need a written reply?" and only hands to Opus when words actually have to be written.

## What the video shows (creator's demo — UNVERIFIED)

- Support-desk demo: 12 incoming messages (receipts, refund request, "site down", "give Jordan admin access", a pricing enquiry…) run through two lanes.
- Lane A: Opus 5.5 does everything. Lane B: Jev classifies first; Opus only writes drafts.
- Creator's figures: single checkout complaint 0.29 s (Jev) vs 1.85 s (Opus); 12-message set ~19.7 s with **4** Opus calls vs 33.9 s with **12**. One run, his own dashboard, no variance reported.
- Wiring shown: Claude Code desktop → Zapier MCP → "TypeSafe Jev" app (API key from typesafe.ai). Same pattern inside his "Jarvis" assistant: Jev decides "is this a vault question / needs a tool / addressed to me" before Opus is called.
- The prompt pack and Jarvis are behind his Skool community (upsell) — not needed to use the pattern.

## What was verified (2026-09-27, web + docs)

| Claim | Status |
|---|---|
| Jev exists — TypeSafe AI "System One Model", returns typed decisions with confidence, no generated text | VERIFIED typesafe.ai |
| Direct HTTP API, not only Zapier: `POST api.typesafe.ai/v1/systemone`, bearer key, `state` + `questions` | VERIFIED docs.typesafe.ai/api.md |
| Question types: `noul` (yes/no probability), `choice` (up to 255 options), `score` (ordered levels) | VERIFIED |
| Price $0.042 per million input tokens, output free; 64k context; English best | VERIFIED docs.typesafe.ai/models.md |
| "193x faster / 244x cheaper" | Vendor's own claim — no independent benchmark found |
| Latency 70–500 ms | Zapier blog figure |
| Not trained on customer data; zero-retention for **enterprise only**; US entity; hosting region **not stated** | VERIFIED / UNVERIFIED region |
| Zapier app "TypeSafe Jev" with one action "Ask Questions" | VERIFIED |

## Estate relevance

- **Pattern is sound and we already do a version of it.** RestoreAssist has `lib/ai/model-router.ts` (RA-404, cheapest-capable tier) and several classifiers (`lib/ai/auto-classify.ts`, `lib/agents/routing/classifier.ts`). The new angle is a *non-LLM* classifier that is ~100x cheaper per decision.
- **Good candidates:** inbound job/email triage (`app/api/cron/process-emails`, `inspections/inbound-jobs`), support-ticket routing, Margot intent routing ("is this a standards question / a tool call / chit-chat").
- **Hard stop — data residency.** Hosting region is not published and zero-retention is enterprise-only. **No Australian claim, customer or insurer data goes to Jev** until TypeSafe confirms region and retention in writing. Non-customer text (our own content, public pages) is fine to trial.
- **How to test it honestly:** run Jev and the current classifier side by side on a labelled set (≥200 real, de-identified items), report agreement, cost and p95 latency. Don't adopt on a one-run demo. See test IDs `AI-ROUTE-*` in [[test-catalogue-100-2026-09-27]].

## Related

- [[test-catalogue-100-2026-09-27]]
- [[nine-claude-skills-dubibubi-2026-09-27-ingest]]
- [[claude-skills-patterns-2026-06]]
