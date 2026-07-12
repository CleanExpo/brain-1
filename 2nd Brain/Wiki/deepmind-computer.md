---
type: wiki
updated: 2026-07-08
description: "Google DeepMind computing & agent systems (RT-2 vision-language-action, SIMA 2 Gemini 3D-world agent, AlphaEvolve coding agent, AlphaQubit quantum error correction, AlphaZero/MuZero RL-planning lineage) — technique, source, correlations to our projects. Part of [[deepmind-research]]."
---

# DeepMind Computing & Agents

Vision-language-action models emitting actions as tokens; embodied 3D agents reasoning across environments; self-improving code-generation loops; and the AlphaZero/MuZero RL-planning lineage bridging game-tree search to real problems. Part of [[deepmind-research]]; correlations consolidated in [[deepmind-project-correlations]].

## RT-2
- **What it is:** A vision-language-action (VLA) model that outputs robot actions as tokens, co-trained on web-scale vision-language data and robot trajectories; 62% success on unseen tasks vs RT-1's 32%.
- **Core technique:** Actions represented as text tokens (termination flag, 6-DoF pose change, gripper state), so a standard VLM emits control sequences with no architecture change; web-scale semantics transfer to control. Emergent chain-of-thought enables multi-stage semantic planning and abstract reasoning.
- **Source:** https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/
- **Correlations to our projects:**
  - **Pi-Dev-Ops computer-use + browser-harness** — "actions-as-tokens" is exactly grounding natural-language UI instructions into discrete browser/keyboard actions; the same semantics-to-control bridge.
  - **autonomy-ladder** — RT-2's transfer from single-skill to general instruction-following exemplifies the scaling trajectory the ladder governs.

## SIMA 2
- **What it is:** A Gemini-powered generalist agent that follows instructions, reasons about goals, and acts across many 3D worlds (Valheim, Minecraft, No Man's Sky, …); closes much of the human gap on held-out games and transfers concepts across them.
- **Core technique:** Gemini as reasoning core, trained on human-demo videos + Gemini-generated labels; accepts multimodal prompts, reasons before acting, and self-improves via self-directed play generating its own experience data — later versions improve without human demos. Acts in novel Genie-3-generated environments.
- **Source:** https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/
- **Correlations to our projects:**
  - **Pi-Dev-Ops orchestrator + senior agents** — multi-environment generalisation + reasoning-before-action mirrors orchestrator coordination across heterogeneous projects and GUI/browser automation.
  - **Self-improvement loop** — self-play → experience bank → next-gen training is the conceptual twin of the planned eval-healer self-optimizer (RA-7014 slice 5).

## AlphaEvolve
- **What it is:** A Gemini coding agent that evolves algorithms by iterative proposal + automated evaluation; real wins include optimising DeepConsensus DNA error-correction (30% fewer variant errors), lifting a grid AC-OPF GNN solver from 14%→88% feasibility, and improving Earth-AI disaster-risk models ~5% across 20 hazard categories.
- **Core technique:** Generator (Gemini) proposes code/config variants; a problem-specific evaluator scores against ground-truth metrics; best survives and seeds the next iteration. Requires a fast, well-defined evaluation function.
- **Source:** https://deepmind.google/blog/alphaevolve-impact/
- **Correlations to our projects:**
  - **Pi-Dev-Ops (HEADLINE MATCH)** — generator→evaluator→best-selection is the operational twin of our existing loop: LLM proposes → evals/golden scores → tao-judge selects → results feed the next iteration. AlphaEvolve is external proof this pattern scales to real scientific/infrastructure problems.
  - **eval-healer (RA-7014 slice 5)** — failing tests → LLM proposes fixes → re-evaluate → iterate is the exact feedback structure to model the healer on.
  - **DR-NRPG / Disaster-Recovery** — the Earth-AI disaster-risk result is a direct, credible template: generate risk-model/recovery-script variants, evaluate against synthetic/canary incidents, keep winners.

## AlphaQubit
- **What it is:** A transformer decoder for surface-code quantum error correction; ingests syndrome data and predicts logical-qubit errors at SOTA accuracy; trained on 100M+ simulated examples, fine-tuned on Sycamore data; holds up to simulated 100k-round chains.
- **Core technique:** Neural decoding of stabiliser-syndrome sequences; beats tensor-network (6% fewer errors, but slow) and correlated-matching (30% fewer). Still too slow for real-time superconducting-processor correction.
- **Source:** https://blog.google/innovation-and-ai/models-and-research/google-deepmind/alphaqubit-quantum-error-correction/
- **Correlations to our projects:**
  - Honest fit: weak/near-zero for near-term products. Value is **CARSI / thought-leadership** science-authority evidence and long-horizon technique tracking, not a build.

## AlphaZero & MuZero (lineage)
- **What it is:** AlphaZero masters chess/shogi/Go from rules alone via self-play + MCTS; MuZero drops the rules, learning a latent model of dynamics and planning over it (also generalises to Atari). Descendants discovered faster sorting/hashing/matrix-mult and optimise YouTube compression.
- **Core technique:** Self-play RL with MCTS over a neural value/policy; MuZero predicts only decision-relevant quantities (value, action, reward) over a *learned* model rather than a given simulator.
- **Source:** https://deepmind.google/research/alphazero-and-muzero/
- **Correlations to our projects:**
  - **Pi-Dev-Ops (conceptual ancestor)** — MuZero's plan-over-a-learned-model prefigures the planner reasoning over a repo/context model before acting (agentic-loop, tao-context); the predict-outcome → evaluate → backtrack shape is the judge-gated loop.
  - **autonomy-ladder** — MCTS-style deep-horizon action search informs compound-development-loop task decomposition.
