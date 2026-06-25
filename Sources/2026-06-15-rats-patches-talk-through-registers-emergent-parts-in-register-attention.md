---
ingest_id: 2011a9a48cc761fb
title: RATS! Patches Talk Through Registers: Emergent Parts in Register Attention Transformers
source_url: https://arxiv.org/abs/2606.14701v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-12
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 60
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-15T18:36:52.269863+10:00
---

# RATS! Patches Talk Through Registers: Emergent Parts in Register Attention Transformers

Source: https://arxiv.org/abs/2606.14701v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-12  
Trust level: med  
Product tags: Unite-Group  
Priority score: 60  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.14701v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- When humans see a bird, they recognize far more than just "bird" -- they see a head, wings, and talons, a structured assembly of reusable parts that can be identified across every bird they have ever seen.
- We ask whether a self-supervised visual model can discover the same compositional structure on its own.
- To this end, we propose RATS (Register Attention Transformers), which decomposes the classification token into N learnable register tokens that route patch information through an L->N->N->L bottleneck via a three-step compress-communicate-broadcast attention.
- The N registers are partitioned across the H attention heads, so that registers assigned to different heads do not interact with each other.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> When humans see a bird, they recognize far more than just "bird" -- they see a head, wings, and talons, a structured assembly of reusable parts that can be identified across every bird they have ever seen. We ask whether a self-supervised visual model can discover the same compositional structure on its own. To this end, we propose RATS (Register Attention Transformers), which decomposes the classification token into N learnable register tokens that route patch information through an L->N->N->L bottleneck via a three-step compress-communicate-broadcast attention. The N registers are partitioned across the H attention heads, so that registers assigned to different heads do not interact with each other. Without auxiliary losses or part annotations, each register spontaneously specializes into a proto-semantic region whose emerging structure resembles object parts. RATS surpasses all baseli
