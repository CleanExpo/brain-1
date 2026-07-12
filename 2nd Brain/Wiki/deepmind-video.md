---
type: wiki
updated: 2026-07-08
description: "Google DeepMind video & world-model systems (Phenaki text-to-video, Genie 2 foundation world model, PaLM-SayCan language-grounded action) — technique, source, correlations to our projects. Part of [[deepmind-research]]."
---

# DeepMind Video & World Models

Text-to-video synthesis for long-form narrative, playable foundation world models for agent training, and language-grounded action gated by feasibility affordances. Together: generate worlds → simulate diverse scenarios → let agents act only within their capabilities. Part of [[deepmind-research]]; correlations consolidated in [[deepmind-project-correlations]].

## Phenaki
- **What it is:** Generates variable-length, story-length video conditioned on a *sequence* of text prompts rather than one caption.
- **Core technique:** A C-ViViT tokeniser compresses video into discrete tokens with causal attention (variable length); a bidirectional masked transformer conditioned on text token embeddings generates video tokens, then de-tokenises. Joint image-text + video-text training generalises beyond video-only data.
- **Source:** https://sites.research.google/phenaki/
- **Correlations to our projects:**
  - **Video/marketing pipeline** — sequential-prompt narrative is the generative frontier our brand-video / faceless-video / video-director reels approximate via scene stitching. Honest boundary: Remotion is deterministic/code-driven (frame-perfect, brand-safe, explicit); Phenaki-class generation trades that control for creative flexibility. The estate uses both — Remotion for the branded scaffold, generative tools for enhancement.

## Genie 2
- **What it is:** A foundation *world* model that turns a single image into a playable, action-controllable 3D environment, holding consistent world state for up to ~60s; emergent object interaction, physics, NPC behaviour, and long-horizon memory (renders occluded geometry when revisited).
- **Core technique:** Autoregressive latent diffusion (encoder → causally-masked latent transformer → decoder) with classifier-free guidance for action controllability; Imagen-3 image input seeds the latent frames.
- **Source:** https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/
- **Correlations to our projects:**
  - **Pi-Dev-Ops** — generating unlimited diverse, unseen environments is structurally the same as an evals harness synthesising varied scenarios to test agent robustness across decision-rights boundaries. Genie 2 is a world-model analogue of our scenario harness — a lens for the autonomy-ladder's test-scenario generation.

## PaLM-SayCan
- **What it is:** Grounds an LLM's suggested actions in what a robot can actually do — "say" (LLM relevance) is gated by "can" (learned affordance value), so infeasible suggestions are filtered out.
- **Core technique:** For each candidate action, a language score (goal relevance) is multiplied by an affordance score (executability given state — reachability, grasp success, joint limits); the highest combined score executes. Chain-of-thought decomposes the request into steps; multiple safety layers (hardware limits, e-stop) sit underneath.
- **Source:** https://sites.research.google/palm-saycan
- **Correlations to our projects:**
  - **Pi-Dev-Ops autonomy-ladder / decision-rights (HEADLINE — strongest match in the batch)** — the autonomy ladder *is* a "say × can" gate: a suggested next action executes only if it aligns with the agent's decision-rights tier AND operational constraints. Where SayCan *learns* affordances from robot data, we *encode* them as role-based decision rights + kill-switch. This is a first-principles justification for the gating architecture and a design vocabulary for extending it.
  - **Orchestrator action-selection** — each orchestrator step already scores a candidate action against capabilities (permissions, resource limits, state) and runs the feasible one — an explicit "say × can".
  - **Unite-Group / RestoreAssist / DR-NRPG** — operator and recovery/onboarding agents must gate suggestions by what the data model/API and current state actually support; a direct affordance analogy.
