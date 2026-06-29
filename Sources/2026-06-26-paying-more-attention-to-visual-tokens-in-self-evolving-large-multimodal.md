---
ingest_id: 14c9bff65ab81750
title: Paying More Attention to Visual Tokens in Self-Evolving Large Multimodal Models
source_url: https://arxiv.org/abs/2606.27373v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-25
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 65
product_relevance: 0.0
actionability: 0.39
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-26T12:18:08.088145+10:00
---

# Paying More Attention to Visual Tokens in Self-Evolving Large Multimodal Models

Source: https://arxiv.org/abs/2606.27373v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-25  
Trust level: med  
Product tags: Unite-Group  
Priority score: 65  
Product relevance: 0.0  
Actionability: 0.39  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.27373v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Recently, self-evolving large multimodal models (LMMs) have received attention for improving visual reasoning in a purely unsupervised setting.
- This leads to a persistent failure mode we term visual under-conditioning, where the decoder relies on language priors rather than the image during generation, manifesting as insufficient attention to visual tokens.
- As a result, current self-evolving LMMs struggle on vision--language understanding tasks such as image captioning and visual question answering.
- VISE operates within a single model without specialist roles, external reward models, or annotations, and is trained on raw unlabeled

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Recently, self-evolving large multimodal models (LMMs) have received attention for improving visual reasoning in a purely unsupervised setting. However, multi-role self-play and self-consistency reward schemes in existing self-evolving LMMs optimize answer agreement without ensuring the decoder attends to visual content, relying instead on statistical language priors to produce self consistent outputs. This leads to a persistent failure mode we term visual under-conditioning, where the decoder relies on language priors rather than the image during generation, manifesting as insufficient attention to visual tokens. As a result, current self-evolving LMMs struggle on vision--language understanding tasks such as image captioning and visual question answering. To address this, we propose VISE (Visual Invariance Self-Evolution), a purely unsupervised self-evolving framework that directly regu
