---
title: "Model-Stack Doctrine — IndyDevDan (distilled + cross-checked)"
source: "[[GLM-5.2 vs MiniMax-M3 Opus Has REAL COMPETITION (Model Stacking)]]"
origin_video: "https://www.youtube.com/watch?v=cFYdiynrxpQ"
author: "[[IndyDevDan]]"
published: 2026-06-29
distilled: 2026-06-30
tags: [authority-intelligence, model-routing, agentic-architecture, distilled]
cross_checked_against: "STORM model-options research 2026-06-30 (verified primary sources)"
---

# Model-Stack Doctrine — the operating frame for our model routing

**One-line:** *Don't pick a model — pick a model **stack**.* Organise every model onto three capability tiers and route each job to **the cheapest tier that clears its bar**, trading off the performance/speed/cost triangle per job, and de-leveraging across multiple providers so no single model going down can stop the business.

## The three tiers (IndyDevDan's stack, mapped to our verified facts)

| Tier | Models (his stack) | Our verified equivalent (STORM 2026-06-30) | Use for |
|---|---|---|---|
| **State-of-the-art (S/S+)** | Fable 5 (S+, currently rug-pulled), Opus 4.8 / GPT-5.5 (S) | Opus 4.8 (Fable 5 UNREACHABLE — export control) | Hardest work, long-horizon agentic **shipping**, high-stakes synthesis |
| **Workhorse (A/B)** | GLM-5.2 (A), MiniMax-M3 / Gemini-3.5-Flash / DeepSeek-Flash / Kimi-K2.6 (B), Qwen-Max / Gemini-3.1-Pro / DeepSeek-Pro (A) | GLM-5.2 ($0.94/$3.00, 1M, MIT); MiniMax-M3 (our OWNED plan); DeepSeek V4-flash ($0.054/$0.242) | High-volume daily-driver + product agents; **gathering** |
| **Lightweight / local** | Qwen3.6-35B-A3B, Gemma 4 | Ornith-9B / Qwen-class on the 24GB M4 mini | Private/on-device, unlimited overflow, confidential data |

## The four big ideas (the value, not the benchmarks)

1. **Trade-off triangle — pick TWO of {performance, speed, cost}.** Opus = performance. MiniMax = cost(+perf). Qwen = speed+cost. GLM = speed+performance (the closest to all three). Place every model on this triangle before routing.
2. **The 5x cost cliff.** Each tier down ≈ **5x cheaper for only ~5–10 index points less capability** (GLM → MiniMax → Qwen). Cross-checked: GLM-5.2 ~$0.94 in → MiniMax-M3 ~$0.30 pay-go → DeepSeek V4-flash ~$0.054 ≈ the 5x-per-step shape holds. This is the core cost math of the stack.
3. **"Workhorses call tools like Opus, but they don't SHIP like Opus."** GLM-5.2 calls tools comparably yet loses across the board on long-horizon agentic coding — the 5-point index gap is large, not small. **Implication for us: workhorses GATHER; SOTA SHIPS.** Validates our Anthropic-first + Tier-0-gathering-only split.
4. **Substitutability is the whole strategy.** Closed models can be rug-pulled overnight (Fable proved it). Open weights = ownership + resiliency. **Run 2–3 providers per workhorse model; never depend on one.** Local ownership of a GLM-class model isn't realistic until ~mid-2027 (needs ~$50–100k of 6× RTX Pro Blackwell; M-series can't); lightweight models (Qwen3.6-35B, Gemma 4) are ownable today.

## Two more operating insights
- **Engineering agents vs product agents.** Engineering agents (unlocked by Claude Code) can spend loosely — experimentation, ROI hard to measure. **Product agents live or die on tokenomics** → route to the cheapest model that clears the user's bar.
- **"A B-tier with great prompt + context + harness engineering performs like an A-tier."** The harness is leverage: specialising a workhorse (system prompt, retrieval, tight task) bumps its effective capability and drops cost further. Validates investing in our skills/harness layer.

## Four ways to run open weights (resiliency options)
home lab · rent GPU by the hour · **hosted open-weight providers via OpenRouter** (where we are now) · scale-to-zero serverless (burst). Use 2–3 hosted providers per critical model to de-leverage.

## How this enhances OUR Architect (actions taken)
1. Re-frame our routing explicitly as the **3-tier stack + trade-off triangle + 5x cliff** (folded into `tier0-model-routing-openrouter.md` / blueprint §7).
2. Add the **"workhorses gather, SOTA ships"** caveat as a hard routing rule — long-horizon shipping never goes to a workhorse.
3. Add **multi-provider de-leverage** (2–3 providers per workhorse) as a first-class resiliency requirement, beyond a single fallback chain.
4. Carry the **engineering-vs-product-agent** distinction into the autonomous operating model (tokenomics discipline for anything user-facing).

Links: [[autonomous-operating-model]] · related source [[GLM 5.2 Is Free And Beats Claude On Most Work. So Why Can't Companies Switch?]] · [[minimax-max-plan-agent-routing-2026-06-09]].
