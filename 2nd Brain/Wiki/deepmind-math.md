---
type: wiki
updated: 2026-07-08
description: "Google DeepMind math & algorithm-discovery systems (AlphaGeometry neuro-symbolic proof, AlphaDev RL algorithm discovery, AlphaCode competitive-program synthesis) — technique, source, correlations to our projects. Part of [[deepmind-research]]."
---

# DeepMind Math & Algorithms

Neuro-symbolic reasoning (a language model proposes, a symbolic engine verifies), reinforcement-learning algorithm discovery at assembly level, and large-scale program sampling with intelligent filtering. All three map onto Pi-Dev-Ops's judge-gated architecture — the propose-then-verify and sample-and-filter patterns are already embedded in our harness. Part of [[deepmind-research]]; correlations consolidated in [[deepmind-project-correlations]].

## AlphaGeometry
- **What it is:** Solves Olympiad-level geometry proofs — 25/30 benchmark problems within competition time (prior SOTA: 10; human gold-medal average: 25.9).
- **Core technique:** A neuro-symbolic loop — a language model predicts which auxiliary constructs (points, lines, circles) to add; a symbolic deduction engine derives conclusions by formal rules. Trained on 100M synthetic theorems via symbolic deduction and traceback (1B random diagrams → exhaustive relationships → reverse-engineered which constructs a proof needs), sidestepping the human-demonstration data bottleneck.
- **Source:** https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry/
- **Correlations to our projects:**
  - **Pi-Dev-Ops (HEADLINE)** — LM-proposes / symbolic-engine-verifies is a direct parallel to generator-proposes / tao-judge + deterministic evals-verifies. Auxiliary constructs ≈ generated code; symbolic deduction ≈ the golden gates. The two-speed split (fast model intuition + slow rational verification) mirrors model-routing policy + evals gating.
  - **evals/golden** — the synthetic-data + machine-verifiable-proof discipline matches gating proposals on deterministic, checkable criteria before latency.

## AlphaDev
- **What it is:** RL system that discovered faster sorting and hashing routines at assembly level — now in LLVM libc++ (up to 70% faster for short sequences; ~30% faster hashing in the 9–16 byte range). Its counterintuitive "swap and copy" moves are AlphaGo-Move-37-style: surprising yet provably correct.
- **Core technique:** Algorithm discovery framed as a single-player assembly game — state is the current program + CPU info, each move adds one instruction, reward combines correctness (output matches expected) and latency. Searches a combinatorial space comparable to chess/Go with early correctness checks; winners are reverse-engineered to C++.
- **Source:** https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/
- **Correlations to our projects:**
  - **Pi-Dev-Ops** — per-step correctness checks are micro-gates; the outer RL loop samples-and-filters. Same shape as generator → tao-judge + evals filter → kill-switch disables bad patterns. A reference for hot-path performance work in the harness.

## AlphaCode
- **What it is:** Reaches median human rank (~top 54%) on live Codeforces contests, solving 34% of novel problems — genuine reasoning + algorithm design, not retrieval.
- **Core technique:** Pre-train on public GitHub, fine-tune on competitive-programming data; at eval, generate a massive candidate set (orders of magnitude larger than prior work), then filter, cluster, and re-rank down to ~10 submissions — replacing human trial-and-error with large-scale sampling + intelligent filtering.
- **Source:** https://deepmind.google/blog/competitive-programming-with-alphacode/
- **Correlations to our projects:**
  - **Pi-Dev-Ops (HEADLINE)** — the sampling phase is the generator; clustering/re-ranking/filtering is evals gating; the 10-solution shortlist is the filtered set passed to tao-judge. External problem tests ≈ our golden evals. Validates that propose-filter-verify scales to hard problem-solving, exactly the harness thesis.
  - **Synthex** — sample-many-then-rank-deterministically is the same discipline as the governed signal/opportunity ledger.
