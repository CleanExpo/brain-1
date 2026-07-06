---
type: outcome
component: self-hosted-llm-feasibility
status: shaped
created: 2026-07-06
---

# Outcome — Self-hosted Ollama (Mac Mini / Docker / Hostinger) vs frontier subscriptions

**Question:** Can we run our own always-on system "as powerful as Anthropic/OpenAI/Gemini at a fraction of the cost" on Mac Mini + Docker + Hostinger, using the Codacus Fable-5 llama.cpp optimizations, and discontinue Claude accounts?

**Verdict: NO for replacement; YES for a complement layer.** Two independent research agents (Exa + web), tiered sources.

## Load-bearing facts

- **Hostinger is CPU-only.** No GPU on any plan (T1, verified by absence across 4 official pages + T2 corroboration). Ceiling = KVM 8: 8 vCPU / 32GB / $25.99 promo, $49.99 renewal. Official Ollama Docker template exists (T1); Hostinger publishes zero tokens/sec figures and itself admits Ollama "works best on discrete GPU systems" (T1).
- **CPU VPS throughput kills agentic use:** ~8-15 tok/s decode on 8-14B models; prefill of a 30-50K-token agent context = minutes-to-tens-of-minutes per turn (T2/T3, coherent across sources). Fine for batch/background jobs, not for a Claude-Code-class agent.
- **Quality gap is a full tier:** best 32GB-runnable open model (Qwen3.6-35B-A3B) ≈ 73 SWE-bench Verified / 49.5 Pro (vendor-scaffold, unquantized) vs ~88-95 / ~69-80 for Opus/GPT-5.5-class; Q4 quant + truncated context costs more points; standardized re-runs come in 10-30 points below vendor numbers (T1 Scale leaderboard).
- **Codacus optimizations don't transfer:** they fix a RAM→VRAM PCIe expert-streaming bottleneck that exists only on discrete-GPU rigs — absent on CPU-only VPS and on Apple-Silicon unified memory (T1/T2). Also: direct inspection of github.com/thecodacus/llama.cpp shows a vanilla-looking fork README with no documented patches — the "patches are up" claim is **unverified**.
- **Genuinely frontier open models (DeepSeek V4/R1, GLM-5.2 class) need ~8-10 H100/H200 ≈ $18-26k/month** rented — 90-250× the Claude Max plans they'd replace (T2). The cheap route to open-weight frontier is serverless APIs (DeepInfra/OpenRouter ~$0.55/$2.19 per M tokens R1-class) — an API swap, not self-hosting.
- Mac Mini (M4 Pro class, 64GB) IS usable locally: ~50-130 tok/s decode, 1-3 min prefill on big agent turns; + Tailscale = free always-on-from-anywhere. Docker on macOS can't use Metal — run inference natively.

## What this shapes

- Complement layer (worth doing): Mac Mini native llama.cpp/MLX + Tailscale for privacy-sensitive / bulk-cheap / offline tasks; Hostinger KVM 8 only as an always-on *orchestrator* host (Hermes-class agents calling APIs), never as the model host.
- Discontinuing Claude accounts = strategic substrate change → Board escalation per decision-rights matrix; also contradicts locked [[feedback-anthropic-first]].

Evidence: session research 2026-07-06 (two subagent sweeps). Related: [[fable-llamacpp-local-ai-loop]], [[reference-llm-max-plans]].

**Still missing / next action:** if cost reduction is the real goal, the shaped move is a Board memo on routing bulk/background workloads to open-weight APIs via OpenRouter (already wired into Hermes) and measuring quality deltas — not infrastructure purchase.
