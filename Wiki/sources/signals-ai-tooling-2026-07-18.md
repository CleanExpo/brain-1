---
type: wiki
updated: 2026-08-10
---

# AI tooling & agent-engineering signals — 2026-07-08 → 2026-07-18 ingest

Research and security items from the 8–18 July sweep with bearing on how the estate builds
and gates agents. Zero-loss listing in [[sources/catalog-2026-07c]] +
[[sources/catalog-2026-07d]].

Note: these arrived tagged `Unite-Group`/`Synthex` by the pipeline, not `ai-tooling` — the
classifier has no AI-engineering tag. See [[sources/ingest-classifier-quality-2026-07-18]].

## Directly load-bearing on estate architecture

- **"Inside the Unfair Judge: A Mechanistic Interpretability Account of LLM-as-Judge Bias"**
  (2026-07-13). Existing work on judge bias operates at the input-output level — perturb the
  input, measure the score delta, patch the prompt. This paper goes inside the mechanism. The
  estate leans on LLM-as-judge in `tao-judge`, `opus-adversary`, the gauntlet loops and the
  Board reviewer, so prompt-level mitigations are load-bearing infrastructure here. **Read
  this before the next change to any judge prompt.**
- **Co-LMLM: Continuous-Query Limited Memory Language Models** (2026-07-08). Externalises
  factual knowledge to a knowledge base during *pretraining* rather than memorising it in
  weights. Sits directly alongside the Cerebras-derived knowledge-layer target
  ([[cerebras-knowledge-base-architecture-2026-07-21-ingest]], UNI-2442) — same
  externalise-don't-memorise premise, applied a layer lower.
- **"Do AI Agents Know When a Task Is Simple? Toward Complexity-Aware Reasoning and
  Execution"** (2026-07-14). LLM agents automate multi-step workflows but rarely ask how much
  effort a task warrants. This is the research statement of the estate's effort-tiering and
  model-routing problem (`nexus`, `context-cockpit`, the `effort` parameter on workflow
  agents). Worth mining for a routing heuristic that isn't hand-tuned.
- **"Partition, Prompt, Aggregate: Statistical Self-Consistency in Language Models"**
  (2026-07-16). Reframes in-context learning as conditional inference and aggregates over
  partitions. Relevant to the multi-vote adversarial-verify pattern already used in workflows
  — it suggests the aggregation, not just the count, is where the reliability comes from.
- **ConceptSMILE: Auditing the Trustworthiness of Concept-Based Explainable AI**
  (2026-07-10). Concept-level explanations are not automatically trustworthy. The generalised
  form of the estate's own repeated finding: an explanation of a control is not evidence the
  control fires.
- **"Software Supply Chains are Dead: Use-Case-Oriented Regeneration"** (2026-07-14). Argues
  the premise that up-front savings from adopting a dependency outweigh maintenance cost is
  increasingly false, and proposes regenerating narrow use-case code instead. A provocation
  worth grilling rather than adopting — but it names the trade the estate keeps making.

## Agent capability and evaluation

- **Building Shor's Algorithm in Lean: An Agentic Formalization of Quantum Attacks on
  RSA-2048 and P-256** (2026-07-15) — agentic theorem-proving grounded in a machine-checked
  library. Machine-checkable output is the interesting property, not the crypto.
- **AdvancedMathBench** (2026-07-13) — proof generation *and verification* on advanced
  mathematics, where LLMs remain poor despite olympiad-level performance.
- **Requential Coding: model compression with self-generated training data** (2026-07-13) —
  "compression is fundamental to intelligence"; a model that can code its training data
  short has found the regularities.
- **Evolution of Accuracy and Visual-Cognitive Errors in a Decade of Vision-Language Models**
  (2026-07-10) — most VLM evaluation uses simple scenes; error modes persist under complexity.
- **The Key to Going Linear: Analysis-Driven Transformer Linearization** (2026-07-08) —
  post-hoc linearisation of causal self-attention for long-context inference.
- DeepMind + Isomorphic Labs published a joint **bioresilience** approach (2026-07-16);
  **SensorFM** proposes a general interface for wearable health data (2026-07-09).

## Offensive-agent and OT/ICS security wave

The single largest cluster in the sweep by volume, and the reason the "gate the agent"
argument is getting easier to make.

- **VEXAIoT: Autonomous IoT Vulnerability EXploitation using AI Agents** (2026-07-10) —
  scalable agent-driven exploitation of constrained, outdated, insecurely-defaulted devices.
- **Sysdig documented a ransomware attack that ran end-to-end with no human in the loop**
  (2026-07-17). Research capability and field capability have converged.
- **CISA KEV catalog additions on 07-10 (2), 07-13 (1), 07-14 (4), 07-15 (2) and 07-16 (3)**
  — twelve actively-exploited vulnerabilities added in seven days.
- **CISA urged SharePoint hardening after new exploitations** of CVE-2026-32201, -45659 and
  -56164 (2026-07-14).
- **Russian FSB-sponsored targeting of poorly-configured routers across critical sectors** —
  joint advisory urging router hygiene (2026-07-13).
- ICS/OT advisories, near-continuous: Rockwell Automation ×5 (ControlLogix/CompactLogix/
  GuardLogix, 1756-EN2/EN3/ENBT, Flex 5000, Arena, FactoryTalk DataMosaix), Siemens SICAM 8,
  ABB ×3 (Ability Edgenius, Advant Master Online Builder, T-MAC Plus), Schneider Electric ×3
  (Easergy MiCOM Px40, PowerChute Serial Shutdown), SALTO ProAccess Space, AutomationDirect
  Productivity Suite, NASA Core Flight System, OpenPLC v3 (2026-07-09 → 07-16).
- **CISA/NSA + international partners published guidance on establishing a Coordinated
  Vulnerability Disclosure program** (2026-07-15) — the defensive counterpart; relevant if any
  estate product ever ships to third parties.

## Generative-media research (watch-only, no estate action)

Video and 3D generation was the densest research theme: OPSD-V (few-step AR video
distillation), OpenCoF (reasoning through video generation), VideoRAE, MeanFlowNFT,
Hierarchical Denoising for multi-step visual reasoning, **The Seriality Gap in Video
Diffusion Models** (models fail to chain consequences across sequential collisions),
PanoWorld / Canvas360 / geometry-based panoramic reconstruction, ZipDepth (on-device
zero-shot monocular depth), Latent-Identity Tuning for face personalisation, SpectraReward
(training-free MLLM reward models), TerraZero and OpenLongTail (driving simulation),
DenseReward and Mixture-of-Frames and RoboTTT (robot policy learning). Relevant to
[[video-director]] / Remotion work only as capability drift; nothing to act on.
