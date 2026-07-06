---
type: wiki
updated: 2026-07-06
---

# Fable 5 × llama.cpp — the local-AI self-improvement loop (Codacus experiment)

Source: [[Codacus]] YouTube, "I Asked Claude Fable 5 to Improve llama.cpp.. and It Did" (2026-07-06, https://www.youtube.com/watch?v=VytSYCDhWQ0). Patches public at github.com/thecodacus/llama.cpp. Rig: RTX 3060 12GB · Ryzen 5 5600X · 32GB DDR4 · Ubuntu 24.04 · Qwen3.6 35B-A3B MoE, `--n-cpu-moe 26`.

## What happened

Codacus pointed Fable 5 at the llama.cpp codebase freehand ("find optimizations for mid-range local LLM rigs"). Fable SSH'd into the rig, profiled the real workload, wrote patches, benchmarked each before/after, diffed outputs for token-identical results, and caught a bug in its own patch. **Honest code gain: +64.5% prefill (1143 → 1880 tok/s), same GPU, token-identical output.** Config tuning kept separate from code gain.

## The bottleneck (why this worked)

On a big-MoE / small-GPU setup, experts live in system RAM. In **decode** the CPU executes RAM-resident experts directly. In **prefill**, past a batch threshold, llama.cpp streams expert weights RAM→VRAM over PCIe and lets the GPU execute — and the GPU sits **idle 41.7%** of the time waiting on the bus. The villain is PCIe, not the GPU.

## The four optimizations

1. **Dead-code memory pinning (+21%)** — found an existing-but-never-called path that pins mmapped paged memory for expert weights: no-mmap transfer speed while keeping instant mmap model loads/swaps.
2. **Upload/compute overlap (the headline)** — in prefill nearly all experts get selected anyway, so prefetch the whole layer to VRAM *while* attention computes instead of waiting for router IDs. GPU idle 41.7% → 2.8%. Zero quality loss.
3. **Adaptive speculative-draft controller (failed honestly)** — rebuilt 5×, always lost to a dumb fixed cap; decision space too flat. Durable tip: on an offloaded MoE, **cap speculative draft at 2-3 tokens ≈ +23%**; long drafts balloon the expert-union and get slower (explains Codacus's earlier Dflash collapse).
4. **CPU+GPU split of same-layer expert work (failed on hardware)** — mechanism worked but ran 14× slower: PCIe Gen 4 transfer costs more than RAM reads. Would pay off on PCIe 5 / NVLink. "The wall was physics."

Bonus: surfaced latent bugs in mainline llama.cpp along the way.

## Durable lessons for our estate

- **Fable's best use is improving existing infrastructure, not demos** — point it at tuned, load-bearing code with a profiler and a benchmark loop and it finds real wins (matches our [[research-anthropic-engineers-prompting-2026-07-05]] verification-environment thesis: the benchmark-before/after loop is what made this safe).
- llama.cpp upstream **rejects predominantly-AI-generated PRs**; private forks are the route.
- The optimizations are **specific to GPU+PCIe expert-offload rigs** — they do not transfer to CPU-only VPS or Apple-Silicon unified memory (no PCIe expert streaming there).
- The closing thesis: the loop closes when a locally-runnable model is good enough to improve its own engine. Not there yet — this was a cloud frontier model improving the local stack.

Related: [[claude-fable-5-launch-2026-06-10]], [[prompting-claude-fable-5]].
