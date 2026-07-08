---
type: wiki
updated: 2026-07-08
description: "Master index for the Google DeepMind research batch (31 clippings ingested 2026-07-08) across science, math, audio, video, computer. Links the five domain hubs + the project-correlation matrix. Source of truth for how DeepMind techniques map onto the 9 portfolio projects."
---

# DeepMind Research

Thirty-one Google DeepMind research clippings ingested from the Obsidian *Sources* inbox on 2026-07-08, organised into five domain hubs plus a correlation matrix. Each hub section keeps its original DeepMind source URL, so every page is a verifiable clipping-of-record; the raw clippings are retained in `Sources/Completed/deepmind-2026-07-08/`.

## Why this batch matters

These systems are the current external state of the art in the exact capabilities our estate is building: multi-agent orchestration (Co-Scientist, Gemini for Science, Genesis AI), propose-then-verify loops (AlphaGeometry, AlphaEvolve, AlphaCode), affordance-gated autonomy (PaLM-SayCan), disaster forecasting (GenCast, GraphCast), and the audio/video production stack (WaveNet, USM, Phenaki). The single strongest theme: **DeepMind's generator→evaluator→select loops are the same architecture as Pi-Dev-Ops's judge-gated TAO engine** — external validation that our core bet scales to real scientific and infrastructure problems.

## The five domain hubs

- [[deepmind-science]] — AlphaFold, AlphaGenome, AlphaProteo, AlphaMissense, AI Co-Clinician, DolphinGemma, Genesis AI (DOE), Gemini for Science, GenCast, GraphCast, Co-Scientist. Strongest fits: weather models → DR-NRPG/Disaster-Recovery; multi-agent research → Pi-Dev-Ops orchestrator.
- [[deepmind-math]] — AlphaGeometry, AlphaDev, AlphaCode. Theme: propose-then-verify and sample-and-filter map onto tao-judge + evals/golden.
- [[deepmind-audio]] — WaveNet, Universal Speech Model, PaLM 2. Theme: the neural-TTS + multilingual-ASR stack behind our voice/video pipeline and provider_router.
- [[deepmind-video]] — Phenaki, Genie 2, PaLM-SayCan. Theme: text-to-video for marketing; world models as an evals-scenario analogue; SayCan affordance-gating ≡ our autonomy-ladder.
- [[deepmind-computer]] — RT-2, SIMA 2, AlphaEvolve, AlphaQubit, AlphaZero/MuZero. Theme: actions-as-tokens ≡ computer-use/browser-harness; AlphaEvolve ≡ our evolve-via-evals loop.

## The correlation matrix

- [[deepmind-project-correlations]] — DeepMind technique × the 9 portfolio projects, each cell naming a concrete, load-bearing mechanism with a confidence tag. The build backlog is derived from this page.

## The 31 clippings (provenance)

Science (13): AlphaFold (five-years), AlphaGenome, AlphaProteo, AlphaMissense, AI Co-Clinician, AlphaFold heat-tolerant crops, DolphinGemma, Genesis AI (DOE), Gemini for Science, GenCast, GraphCast, Co-Scientist, Science Workflows. Math (3): AlphaGeometry, AlphaDev, AlphaCode. Audio (3): WaveNet, Universal Speech Model, PaLM 2. Video (3): Phenaki, Genie 2, PaLM-SayCan. Computer (4): RT-2, SIMA 2, AlphaEvolve, AlphaQubit. Lineage/reference (5): AlphaZero & MuZero, Research, Science. All originate from deepmind.google / blog.google / research.google (URLs on each hub section).
