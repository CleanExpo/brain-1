---
ingest_id: 5cf3ec4c8bc01c55
title: Modality Forcing for Scalable Spatial Generation
source_url: https://arxiv.org/abs/2606.13676v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-11
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 60
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-14T22:17:03.716167+10:00
---

# Modality Forcing for Scalable Spatial Generation

Source: https://arxiv.org/abs/2606.13676v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-11  
Trust level: med  
Product tags: Unite-Group  
Priority score: 60  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.13676v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Text-to-image (T2I) models contain rich spatial priors.
- Synthesizing photorealistic, cluttered scenes requires an understanding of geometry, including perspective and relative scale.
- Prior works adapt T2I models to leverage this prior for depth prediction, but they require dense depth data and involve complex recipes.
- We propose Modality Forcing, a simple, scalable post-training recipe for joint image-depth generation using a single DiT trained on sparse depth data.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Text-to-image (T2I) models contain rich spatial priors. Synthesizing photorealistic, cluttered scenes requires an understanding of geometry, including perspective and relative scale. Prior works adapt T2I models to leverage this prior for depth prediction, but they require dense depth data and involve complex recipes. We propose Modality Forcing, a simple, scalable post-training recipe for joint image-depth generation using a single DiT trained on sparse depth data. Modality Forcing enables conditional and joint generation of image and depth in any permutation by assigning separate noise levels per modality. Per-modality decoders let us train on sparse, real-world depth and achieve strong, generalizable depth prediction. We further show that Modality Forcing inherits the scalability of T2I pre-training: by training a set of T2I models from scratch (370M to 3.3B parameters), we find that 
