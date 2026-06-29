---
ingest_id: b7bd991d2f4e57af
title: DanceOPD: On-Policy Generative Field Distillation
source_url: https://arxiv.org/abs/2606.27377v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-25
trust_level: med
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.15
route: READY_FOR_DRAFT
ingested_at: 2026-06-26T14:41:03.515936+10:00
---

# DanceOPD: On-Policy Generative Field Distillation

Source: https://arxiv.org/abs/2606.27377v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-25  
Trust level: med  
Product tags: Unite-Group, Synthex  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.15  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.27377v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Modern image generation demands a single model that unifies diverse capabilities, including text-to-image (T2I), local editing, and global editing.
- However, these capabilities are rarely naturally aligned and often conflict.
- For instance, editing tends to degrade T2I performance, while global and local editing interfere with each other.
- Consequently, effectively composing these capabilities has become a central challenge for image generation model training.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> Modern image generation demands a single model that unifies diverse capabilities, including text-to-image (T2I), local editing, and global editing. However, these capabilities are rarely naturally aligned and often conflict. For instance, editing tends to degrade T2I performance, while global and local editing interfere with each other. Consequently, effectively composing these capabilities has become a central challenge for image generation model training. To tackle this, we introduce DanceOPD, an on-policy generative field distillation framework for flow-matching models that routes each sample to one capability field, queries one low-noise student-induced state, and trains with a simple velocity MSE objective. With each capability source defined as a velocity field over the shared flow state space, the student learns from fields queried on its own rollout states to compose expert capab
