---
type: wiki
updated: 2026-06-30
tier: tier-3
tags: [source-ingest, ingested-2026-06-30]
---

# Model Stacking: GLM-5.2 vs MiniMax-M3 vs Opus (June 2026)

Informs the Max-first-but-resilient model substrate for [[hermes]]/[[margot]] routing. **Image gap:** the Artificial Analysis Intelligence-Index-vs-cost benchmark chart is referenced but not captured — flagged for Playwright capture (Phase 3).

## GLM-5.2 vs MiniMax-M3: Opus Has REAL Competition (Model Stacking)

**Source:** `Sources/Completed/GLM-5.2 vs MiniMax-M3 Opus Has REAL COMPETITION (Model Stacking).md` — tier-3 — ingested 2026-06-30

**Relevance:** Directly informs Pi-CEO's Max-first-but-resilient model substrate (Hermes/Margot routing): adopt the three-tier model-stack framing and de-leverage workhorse agents onto GLM-5.2/MiniMax-M3 via OpenRouter so no single closed-model rug-pull can kill autonomous loops.

### Summary
IndyDevDan (YouTube, published 2026-06-29) argues open-weight LLMs have caught up enough that Opus 4.8 now has real competition: GLM-5.2 became the leading open-weights model on the Artificial Analysis Intelligence Index (a top-5 model on pure intelligence, just above Gemini 3.5 Flash), with MiniMax-M3 right behind, both at roughly 1/5 the price of Opus. His core framework: don't pick a single model, build a MODEL STACK across three tiers — state-of-the-art (Opus 4.8, Fable 5, GPT-5.5/5.6), workhorse (GLM-5.2, MiniMax-M3), and lightweight/local (Qwen3.6-35B-A3B, Gemma 4). Each tier drop is ~5x cheaper while only marginally less capable, and the trade-off triangle (performance, speed, cost) means you only ever get two. The strategic thesis is substitutability/resiliency: closed models can be 'rug-pulled' overnight (as happened with Fable), so owning or de-leveraging across open-weight workhorses protects your agents and products. He stresses GLM 'calls tools like Opus but doesn't ship like Opus' on long-horizon agentic coding — it is a competitor, not a replacement.

### Key facts
- GLM-5.2 is the new leading open-weights model on the Artificial Analysis Intelligence Index; top-5 on pure intelligence, ~1 point above Gemini 3.5 Flash
- MiniMax-M3 is also top-5 (on the edge); priced as the better deal — GLM wins performance, MiniMax wins price
- Both GLM-5.2 and MiniMax-M3 run at roughly 1/5 the price of Opus 4.8
- Each capability tier drop ≈ 5x cheaper for only marginally less capability (GLM → MiniMax → Qwen); MiniMax tier framed as up to 20x cheaper than state-of-the-art
- A-to-B tier gap (GLM-5.2 → MiniMax-M3) ≈ 5-10 points / 5-10% drop on Artificial Analysis benchmarks, in the 40-50 range
- GLM-5.2 spends most of its output tokens on reasoning — more than Opus in max mode — so it isn't as fast as raw tok/s suggests; wall time is what matters
- MiniMax-M3 is ~400B parameters running ~23B active; smaller and closer to local-runnable than GLM-5.2
- Local ownership of GLM-5.2: $2-4k home lab = unusably slow 6-11 tok/s; usable 4-bit quant needs ~$50-100k of 6x RTX Pro Blackwell (500GB RAM); realistic local ownership ~mid-2027
- Tier list: Fable 5 (S+), Opus 4.8 / GPT-5.5 (S), GLM-5.2 / Qwen Max / Gemini 3.1 Pro / DeepSeek Pro (A), MiniMax-M3 / Gemini 3.5 Flash / DeepSeek Flash / Kimi K2.6 (B), Qwen3.6-35B / Gemma 4 (lightweight/local)
- Four ways to run open weights: home lab, rent GPU by the hour, hosted open-weight providers via OpenRouter, or scale-to-zero serverless; GLM hosted on ~10-20 providers
- Rule for 2026 agentic engineering: the right model is the cheapest one that clears your bar; trade-off triangle = pick two of performance/speed/cost
- Closed models can be rug-pulled overnight (cited Fable being switched off); substitutability is the whole strategy; 3 of the 4 compared models can't be switched off

### Entities
IndyDevDan, GLM-5.2, MiniMax-M3, Opus 4.8, Fable 5, GPT-5.5, Qwen3.6-35B-A3B, Gemma 4, Gemini 3.5 Flash, Gemini 3.1 Pro, DeepSeek Pro, DeepSeek Flash, Kimi K2.6, Qwen Max, Artificial Analysis, Anthropic, OpenRouter, RTX Pro Blackwell, Claude Code

## AA-verified figures (captured 2026-06-30 — Tier-2/primary)

**Source:** Artificial Analysis — https://artificialanalysis.ai/models (captured 2026-06-30, "Highlights" charts). Upgrades the tier-3 video's narrated claims to AA's own methodology figures. _Chart screenshotted during ingest (Phase 3)._

**Artificial Analysis Intelligence Index (higher = better):**
- Claude Fable 5 (with fallback): **60** (top)
- GPT-5.5 (xhigh): **55**
- GLM-5.2 (max): **51**
- Gemini 3.1 Pro Preview: **46**
- MiniMax-M3: **44**
- DeepSeek V4 Pro (Max): **44**
- Muse Spark / Kimi K2.6: **43**

**Cost per Task (weighted avg USD per Intelligence-Index task, lower = better):**
- DeepSeek V4 Pro: $0.04 · gpt-oss-120b: $0.06 · **MiniMax-M3: $0.12** · Grok 4.3: $0.16 · Nemotron 3 Ultra: $0.24 · Gemini 3.1 Pro: $0.29 · Kimi K2.6: $0.31 · **GLM-5.2 (max): $0.48** · GPT-5.5: $1.03 · Claude Fable 5: $2.75

**What this confirms for the failover spec (P0-1):** GLM-5.2 (Index 51 @ ~$0.48/task) and MiniMax-M3 (Index 44 @ $0.12) are genuinely close to the SOTA tier on intelligence at a fraction of cost — validating them as a dormant failover tier. Note the AA Cost-per-Task order differs from the video's "1/5 the price" framing; cite **these AA figures**, not the video's. Fable 5 tops intelligence (60) but is the most expensive per task ($2.75).
