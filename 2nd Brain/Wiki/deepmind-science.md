---
type: wiki
updated: 2026-07-08
description: "Google DeepMind science systems (AlphaFold, AlphaGenome, AlphaProteo, AlphaMissense, GenCast, GraphCast, Co-Scientist, DolphinGemma, Genesis AI, Gemini for Science) — what each is, its core technique, source, and correlations to our projects. Part of [[deepmind-research]]."
---

# DeepMind Science

Google DeepMind's science systems represent a coordinated push to accelerate discovery across structural biology, genomics, molecular design, medicine, and weather forecasting — foundation models trained on decades of experimental data, literature, and high-fidelity simulation that compress research timelines from years to days. Part of [[deepmind-research]]; project correlations consolidated in [[deepmind-project-correlations]].

## AlphaFold
- **What it is:** Predicts protein 3D structure from amino-acid sequence alone, solving a 50-year grand challenge. Five years on, the AlphaFold Protein Database has served 3M+ researchers; over 30% of citing work targets disease understanding.
- **Core technique:** Evoformer attention over multiple-sequence alignments plus a structure module that predicts 3D coordinates directly; pairwise attention captures long-range interactions, refinement optimises geometry. Trained on PDB structures and evolutionary sequence relationships.
- **Source:** https://deepmind.google/blog/alphafold-five-years-of-impact/
- **Correlations to our projects:**
  - **RestoreAssist** — variant screening (via AlphaMissense) relevant to health-outcome and material-biology questions in restoration compliance research.
  - **Pi-Dev-Ops** — the iterate-and-refine pipeline (propose structure → score → refine) is a structural parallel to the planner→generator→evaluator loop.
  - Honest fit: narrow. Primarily structural prediction, not operational or forecasting domains.

### AlphaFold for heat-tolerant crops
- AlphaFold + molecular-dynamics under thermal stress identified unstable loops in glycerate kinase; a hybrid plant/thermophile-algae enzyme stayed stable at 65°C. **Correlation:** climate-resilience evidence for **Disaster-Recovery** and **DR-NRPG** long-horizon community-recovery narratives; weak direct build fit.
- **Source:** https://deepmind.google/blog/engineering-more-resilient-crops-for-a-warming-climate/

## AlphaGenome
- **What it is:** Unified DNA-sequence model predicting regulatory-variant effects across the non-coding genome at base precision over up to 1M DNA letters; multimodal outputs (expression, splicing, chromatin accessibility, protein binding).
- **Core technique:** Convolutional layers detect short motifs; transformer layers carry long-range context; output heads map to regulatory modalities. Trained on ENCODE, GTEx, 4D Nucleome, FANTOM5.
- **Source:** https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome/
- **Correlations to our projects:**
  - **RestoreAssist / CARSI** — variant-effect scoring informs occupational-health standards (e.g. genetic susceptibility to environmental/respiratory exposure) for at-risk trades.
  - Honest fit: narrow outside health/standards content.

## AlphaProteo
- **What it is:** Generative system designing novel protein binders de novo; 88% experimental success rate, 3–300× better binding affinity than prior methods across viral, cancer, and inflammatory targets.
- **Core technique:** Trained on 100M+ AlphaFold-predicted structures plus PDB; learns binding-interface grammar, generates candidate binder sequences for a target, wet-lab verified.
- **Source:** https://deepmind.google/blog/alphaproteo-generates-novel-proteins-for-biology-and-health-research/
- **Correlations to our projects:**
  - **RestoreAssist / CARSI** — biosensor and rapid-detection assays for workplace contaminants and damage/health markers.
  - Honest fit: specialised biotech; no near-term product line.

## AlphaMissense
- **What it is:** Classifies all 71M possible human missense mutations as pathogenic/benign/uncertain; 89% covered with high confidence, released as a free catalogue.
- **Core technique:** AlphaFold fine-tuned with population-frequency labels (common → benign, unseen → pathogenic), combining structural context with protein language modelling; continuous 0–1 pathogenicity score.
- **Source:** https://deepmind.google/blog/a-catalogue-of-genetic-mutations-to-help-pinpoint-the-cause-of-diseases/
- **Correlations to our projects:**
  - **RestoreAssist / CARSI** — genetic risk stratification for occupational-health guidelines and injury-susceptibility profiling.
  - Honest fit: clinical genetics; limited elsewhere.

## AI Co-Clinician
- **What it is:** Multi-agent clinical system under physician authority (clinician + AI + patient triad); zero critical errors on 97/98 primary-care queries; at/above physician level on 68/140 consultation skills; multimodal for telemedicine.
- **Core technique:** Dual-agent Planner (safety monitor) + Talker (conversational) architecture, RAG citation grounding, a NOHARM error-detection framework, on a Gemini/Project-Astra backbone.
- **Source:** https://deepmind.google/blog/ai-co-clinician/
- **Correlations to our projects:**
  - **Pi-Dev-Ops** — the Planner/Talker safety-supervision split maps directly onto our evaluator + board + kill-switch oversight; the triadic-authority model is a clean analogue of the decision-rights/HITL gates.
  - **RestoreAssist** — evidence-grounded reasoning transfers to damage-severity assessment and injury-compliance protocols.
  - **DR-NRPG / Disaster-Recovery** — real-time multimodal guidance scales to emergency triage.

## DolphinGemma
- **What it is:** ~400M-param audio model on Wild Dolphin Project data that identifies vocalisation patterns and generates synthetic dolphin-like sound; runs on-device (Pixel 9) for field research.
- **Core technique:** SoundStream tokeniser encodes clicks/whistles; a transformer predicts next acoustic token (next-token prediction over sound), on-device for real-time analysis.
- **Source:** https://blog.google/innovation-and-ai/products/dolphingemma/
- **Correlations to our projects:**
  - Honest fit: none direct. Method interest only — on-device next-token audio modelling is the same family as our TTS/voice-intake stack (see [[deepmind-audio]]).

## Genesis AI (DOE partnership)
- **What it is:** National initiative orchestrating Co-Scientist, AlphaEvolve, AlphaGenome, WeatherNext, and Gemini for Government across all 17 US DOE national labs on accelerated cloud.
- **Core technique:** Not a single model — an orchestration layer routing existing DeepMind/Google tools with government-grade security and a unified API.
- **Source:** https://deepmind.google/blog/google-deepmind-supports-us-department-of-energy-on-genesis/
- **Correlations to our projects:**
  - **Pi-Dev-Ops** — model-orchestration-over-specialist-tools is the same shape as the TAO engine + senior-agent routing; a real-world reference architecture for our fleet.
  - **DR-NRPG / Disaster-Recovery** — the WeatherNext component is an early-warning/response-planning input.

## Gemini for Science
- **What it is:** Interactive tool suite (Literature Insights, Hypothesis Generation, Computational Discovery, Deep Think) synthesising literature, generating testable hypotheses via multi-agent reasoning, and optimising algorithms; embedded in the Antigravity workbench.
- **Core technique:** Orchestrates Gemini with specialised skills — literature retrieval/synthesis, multi-agent hypothesis tournament, code-variation generation (AlphaEvolve), and extended reasoning.
- **Source:** https://ai.google/gemini-for-science/
- **Correlations to our projects:**
  - **Pi-Dev-Ops** — the multi-agent hypothesis tournament mirrors the generator→evaluator→board structure; structured debate to surface candidates is exactly ceo-board's mechanic.
  - **RestoreAssist / CARSI** — literature synthesis accelerates standards/compliance research and training-curriculum development.

## GenCast
- **What it is:** Diffusion-based ensemble weather model — probabilistic 15-day forecasts at 0.25°, beating ECMWF ENS on 97.2% of 1320 variables; 50-member ensemble in ~8 min on one TPU v5.
- **Core technique:** Generative diffusion on spherical Earth geometry learning the conditional distribution of future weather; trained on 40 years of ERA5; ensemble encodes calibrated uncertainty.
- **Source:** https://deepmind.google/blog/gencast-predicts-weather-and-the-risks-of-extreme-conditions-with-sota-accuracy/
- **Correlations to our projects:**
  - **DR-NRPG / Disaster-Recovery (HEADLINE)** — probabilistic 15-day extreme-event warning (cyclone/flood/heat) drives response planning and resource pre-positioning; the uncertainty ensemble is exactly what a response-planning surface needs.
  - **Synthex** — seasonal/storm-window signals for regional campaign and opportunity ranking.

## GraphCast
- **What it is:** Graph-neural-network model — deterministic 10-day global forecasts at 0.25°, beating HRES on 99.7% of tropospheric variables; runs in under a minute on one TPU v4.
- **Core technique:** GNN over the globe (grid points as nodes, physical relations as edges); ingests two 6-hour-apart states to predict the next, rolled forward iteratively; trained on ERA5.
- **Source:** https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/
- **Correlations to our projects:**
  - **DR-NRPG / Disaster-Recovery** — fast, high-confidence deterministic forecasts for tactical response: evacuation timing, supply routing, deployment.
  - Pairs with GenCast: GraphCast for the single best estimate, GenCast for the risk distribution.

## Co-Scientist
- **What it is:** Multi-agent hypothesis-generation partner orchestrating seven roles (Generation, Proximity, Reflection, Ranking, Evolution, Meta-Review, Supervisor); cuts literature synthesis from months to days; validated in antimicrobial resistance, ALS, liver fibrosis, cellular aging.
- **Core technique:** A coalition of Gemini agents — Generation proposes, Reflection peer-reviews, Ranking runs a tournament, Evolution refines; the Supervisor routes adaptively; grounded via AlphaFold, ChEMBL, UniProt, and web search. Tournament-of-ideas draws on AlphaGo/AlphaStar game-tree methods.
- **Source:** https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/
- **Correlations to our projects:**
  - **Pi-Dev-Ops (HEADLINE)** — the Supervisor + specialist agents (Generator, Reflection/Evaluator, Ranking) is a near-exact map of the TAO engine and ceo-board; tournament ranking to pick high-confidence candidates is directly adoptable.
  - **RestoreAssist / CARSI** — literature synthesis and gap-finding for protocols and standards.
