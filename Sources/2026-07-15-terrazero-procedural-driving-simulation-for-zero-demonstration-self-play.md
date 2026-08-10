---
ingest_id: 13920c7606064f65
title: TerraZero: Procedural Driving Simulation for Zero-Demonstration Self-Play at Scale
source_url: https://arxiv.org/abs/2607.13028v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-14
trust_level: med
product_tags: ['Unite-Group', 'Synthex']
suggested_action: feature
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-15T14:46:57.592029+10:00
---

# TerraZero: Procedural Driving Simulation for Zero-Demonstration Self-Play at Scale

Source: https://arxiv.org/abs/2607.13028v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-14  
Trust level: med  
Product tags: Unite-Group, Synthex  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.13028v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- We present TerraZero, a procedural driving simulator and self-play training stack.
- Every reported policy trains from scratch by reinforcement learning alone on a compute-efficient self-play recipe across GPUs, with zero human demonstrations and no fallback planner at inference.
- Policies generalize zero-shot across cities and datasets, including emergent left-hand-traffic driving without explicit supervision.
- As an ego policy, TerraZero is the first fully learned policy to top the InterP

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> Training robust autonomous driving agents requires a simulator that is fast enough for reinforcement learning at scale, realistic enough to ground behavior in real-world map structure, and diverse enough to cover the safety-critical long tail that logged data rarely contains. We present TerraZero, a procedural driving simulator and self-play training stack. A configurable C engine runs simulation on the CPU and policy inference on the GPU over a zero-copy path, sustaining 1.3M agent-steps per second on a single server-grade GPU, far faster than existing object-level simulators, while keeping fidelity lighter single-agent systems omit: heterogeneous agents, multiple dynamics models, and full traffic-rule enforcement. TerraZero treats logged data only as a source of real-world map geometry, populating each map with randomized rule-based road users and signal controllers and randomizing age
