---
type: wiki
source: "$100M AI Companies Are Officially Cooked (Fable 5) — Nick Puru | AI Automation (YouTube: https://www.youtube.com/watch?v=qD2Bi8oXN1g, pub 2026-07-03)"
integrated: 2026-07-08
tags: [fable-5, one-shot-builds, capability-demo, pricing, guardrails, hybrid-orchestration]
updated: 2026-07-08
---

# Fable 5 — What One Prompt Actually One-Shots (Puru builds)

**Tier 3** — creator capability demo, not a citable benchmark. Distilled from Nick Puru's four
unhand-held one-prompt builds on Ultra Code (highest effort). Evidence for "the bottleneck stopped
being the model and started being me."

## Thesis

Fable 5 is the first model that runs a whole messy job start-to-finish from a single paragraph
without step-by-step decomposition. You hand it one goal and walk away; it holds ~a million tokens
of one project in its head for ~2 hours. Opus 4.8 and GPT-5.5 got "moderately close" but not to this
level.

## The four builds (evidence)

- **Go-to-market machine** — one prompt → a real 6-page Next.js funnel (sales page, opt-in, Stripe
  test checkout, order bump/upsell, thank-you), a real 8-page PDF lead magnet in code, 11
  generated images (via ArKads/Arcads), 6 UGC-style video ads, and 30 personalised cold emails
  written into Gmail as drafts off a Clay-sourced verified list. Self-QA'd garbled image text and
  wrote its own honest disclaimer unprompted.
- **Minecraft ("Voxel Craft")** — own world-gen, chunk system, lighting engine, day-night cycle,
  block textures, all from scratch. Debugged the user's own complaint ("I can't play") by tracing
  it to the embedded preview stealing mouse capture. ~1.5h, few hundred K tokens.
- **GTA-style open world ("Neon Bay")** — 12×8 block city, ~600 buildings, procedural meshes/
  textures (no Rockstar assets), arcade vehicle physics, traffic + pedestrian AI, a wanted system
  with up to 7 police cars, day-night cycle. It ran its own 90-second 5-star chase as a stress test
  (60fps, zero errors) before handing it over.
- **Kaya coffee launch campaign** (inside HyperAgent) — real market research, 16 images, a 30s
  cinematic ad film cut from generated clips, 4 social ads, pitch deck, creative brief, and a
  published showcase webpage — in ~30 min before hitting the session cap.

## The honest labels (do not overstate)

- **Fable directs, other tools render.** In the Kaya build Fable did research/strategy/script/art-
  direction and *called* the render tools; the campaign page self-labelled that footage came from
  Google VEO, images from Gemini, voiceover from synthesized speech. The intelligence is Fable; the
  pixels are other models.
- **Rough edges are real:** hit rate limits mid-build (re-kicked prompts twice), lost some task IDs
  to context compaction (redid a batch), a review-agent swarm of 5 all died at their session rate
  limit — so Fable did the code review by hand and found 4 real bugs (memory leak, flipped-sign
  traffic bug, wanted-level bug, walk bug) and fixed them. The differentiator: it tells you when it
  fails, then fixes it.
- Cold emails were addressed to Puru's own inbox with "do not send" notes because verified-only was
  set and Clay lookup was off — a loaded engine one toggle from live, not a machine that emailed the
  world.

## Pricing / guardrail facts stated

- ~**$10 / M input, ~$50 / M output** — roughly **double Opus** cost.
- Ultra Code big jobs burn ~1M tokens each; a single Ultra run can cost tens of dollars. Puru blew
  past his limit ~3× making the video (~4 hours, several million tokens in one day).
- Free window: Pro/Max/Team got Fable for up to **half weekly usage free through July 7**, then
  pay-as-you-go credits.
- **Guardrails came back turned up** after the security-driven pull-and-restore: the new safety
  system flags normal coding/debugging more often than it should and will **quietly hand the task to
  Opus** when nervous (answer feels "a notch dumber" — that's the silent downgrade, not user error).

## Why it matters to the estate

Independent field confirmation of the estate's own doctrine: **use Fable only for the big, hard,
one-shot jobs**, and prefer the **hybrid** — Fable plans/orchestrates, Opus executes, Fable reviews.
Matches [[fable-5-usage-cost-cheat-codes-chase-2026-07-08-ingest]] and the "specialist not daily
driver" verdict already in [[fable-5-three-use-cases-kochel-2026-07-03]]. The silent Opus-downgrade
under jumpy guardrails is a live operational gotcha for any Fable-dependent routine — reinforces the
[[fable-free-orchestration-2026-07-08]] thesis (don't build a Fable-only substrate).

## Related

- [[fable-5-three-use-cases-kochel-2026-07-03]]
- [[fable-5-usage-cost-cheat-codes-chase-2026-07-08-ingest]]
- [[fable-free-orchestration-2026-07-08]]
- [[claude-fable-5-launch-2026-06-10]]
- [[prompting-claude-fable-5]]
