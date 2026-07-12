---
ingest_id: 965618c0123d8a71
title: The Key to Going Linear: Analysis-Driven Transformer Linearization
source_url: https://arxiv.org/abs/2607.07706v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-08
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-09T18:00:41.056996+10:00
---

# The Key to Going Linear: Analysis-Driven Transformer Linearization

Source: https://arxiv.org/abs/2607.07706v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-08  
Trust level: med  
Product tags: Unite-Group  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.07706v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- The quadratic cost of causal self-attention severely bottlenecks long-context transformer inference.
- While numerous post hoc linearization pipelines exist, it is difficult to identify which components preserve model quality.
- This work isolates the effect of state update design in a strict frozen-backbone regime.
- We show that softmax relies on key-dependent, rank-1 orthogonal projections, elucidating why delta-style networks outperform purely gated accumulation.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> The quadratic cost of causal self-attention severely bottlenecks long-context transformer inference. While numerous post hoc linearization pipelines exist, it is difficult to identify which components preserve model quality. This work isolates the effect of state update design in a strict frozen-backbone regime. We show that softmax relies on key-dependent, rank-1 orthogonal projections, elucidating why delta-style networks outperform purely gated accumulation. We identify a potential source of approximation errors and introduce structural interventions, specifically sink tokens, short convolutions, and fixed-budget cache routing, which reduces the remaining gap. We scale this linearization approach across LLaMA and Qwen models up to 32B parameters, outperforming prior post hoc baselines on MMLU and matching the long-context retrieval of complex adaptive-caching frameworks.
