---
ingest_id: 3c2280369603704e
title: VideoRAE: Taming Video Foundation Models for Generative Modeling via Representation Autoencoders
source_url: https://arxiv.org/abs/2607.14088v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-15
trust_level: med
product_tags: ['Unite-Group']
suggested_action: content
priority_score: 62
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-16T18:14:02.057188+10:00
---

# VideoRAE: Taming Video Foundation Models for Generative Modeling via Representation Autoencoders

Source: https://arxiv.org/abs/2607.14088v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-15  
Trust level: med  
Product tags: Unite-Group  
Priority score: 62  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.14088v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Video generative models commonly rely on latent spaces learned by 3D Variational Autoencoders (3D-VAEs).
- However, conventional 3D-VAEs are mainly optimized for pixel-level reconstruction, which can limit the semantic and spatio-temporal structure captured by their latents.
- We answer this question with VideoRAE, a representation autoencoder that leverages multi-scale hierarchical features from a frozen video foundation encoder and compresses them with a lightweight 1D self-attention projector.
- VideoRAE supports both continuous latents for Diffusion Transformers and discrete tokens for autoregressive models via multi-codebook high-dimensional quantization.

## Suggested Nexus action
- Type: content
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Video generative models commonly rely on latent spaces learned by 3D Variational Autoencoders (3D-VAEs). However, conventional 3D-VAEs are mainly optimized for pixel-level reconstruction, which can limit the semantic and spatio-temporal structure captured by their latents. Meanwhile, Video Foundation Models (VFMs) such as V-JEPA 2 and VideoMAEv2 show strong video understanding capabilities, yet whether their frozen representations can be transformed into compact, reconstruction-capable, and generation-friendly video latents remains largely unexplored. We answer this question with VideoRAE, a representation autoencoder that leverages multi-scale hierarchical features from a frozen video foundation encoder and compresses them with a lightweight 1D self-attention projector. VideoRAE supports both continuous latents for Diffusion Transformers and discrete tokens for autoregressive models via
