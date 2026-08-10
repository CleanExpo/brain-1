---
ingest_id: 31294b766ae079c6
title: RoboTTT: Context Scaling for Robot Policies
source_url: https://arxiv.org/abs/2607.15275v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-16
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-17T18:27:53.988255+10:00
---

# RoboTTT: Context Scaling for Robot Policies

Source: https://arxiv.org/abs/2607.15275v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-16  
Trust level: med  
Product tags: Unite-Group  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.15275v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Recent robot foundation models operate with single-step or short-history visuomotor context.
- We introduce Test-Time-Training Robot Policies (RoboTTT), a robot model and training recipe that scale visuomotor context to 8K timesteps, three orders of magnitude beyond state-of-the-art policies, without growing inference latency.
- At this context length, we unlock new robot capabilities: one-shot in-context imitation from human video demonstrations, on-the-fly policy improvement, robustness to perturbations, and stronger performance on multi-stage, long-horizon tasks.
- We also observe, for the first time, steady gains in closed-loop performance as pretraining context length scales.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Recent robot foundation models operate with single-step or short-history visuomotor context. We introduce Test-Time-Training Robot Policies (RoboTTT), a robot model and training recipe that scale visuomotor context to 8K timesteps, three orders of magnitude beyond state-of-the-art policies, without growing inference latency. At this context length, we unlock new robot capabilities: one-shot in-context imitation from human video demonstrations, on-the-fly policy improvement, robustness to perturbations, and stronger performance on multi-stage, long-horizon tasks. We also observe, for the first time, steady gains in closed-loop performance as pretraining context length scales. At its core, RoboTTT integrates Test-Time Training into robot foundation models such as Vision-Language-Action policies, yielding a sequence model whose recurrent state consists of fast weights, parameters updated by
