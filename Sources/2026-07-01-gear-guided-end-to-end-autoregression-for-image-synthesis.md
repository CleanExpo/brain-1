---
ingest_id: 5ebde2a443de1ea5
title: GEAR: Guided End-to-End AutoRegression for Image Synthesis
source_url: https://arxiv.org/abs/2606.32039v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-30
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 68
product_relevance: 0.0
actionability: 0.59
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-01T12:53:23.051445+10:00
---

# GEAR: Guided End-to-End AutoRegression for Image Synthesis

Source: https://arxiv.org/abs/2606.32039v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-30  
Trust level: med  
Product tags: Unite-Group  
Priority score: 68  
Product relevance: 0.0  
Actionability: 0.59  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.32039v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Visual generative models are typically trained in two stages.
- A tokenizer is first trained for reconstruction and then frozen, after which a generator is trained on its discrete indices or continuous latents.
- This decoupling leaves the tokenizer unaware of what the generator finds easy to model.
- We present GEAR (Guided End-to-end AutoRegression), which trains a vector-quantized (VQ) tokenizer and an autoregressive (AR) generator jointly and end-to-end, guided by representation alignment.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Visual generative models are typically trained in two stages. A tokenizer is first trained for reconstruction and then frozen, after which a generator is trained on its discrete indices or continuous latents. This decoupling leaves the tokenizer unaware of what the generator finds easy to model. We present GEAR (Guided End-to-end AutoRegression), which trains a vector-quantized (VQ) tokenizer and an autoregressive (AR) generator jointly and end-to-end, guided by representation alignment. The key obstacle is that the VQ index fed to the AR model is non-differentiable, so gradients cannot reach the tokenizer, and a straight-through estimator collapses. GEAR resolves this with a dual read-out of the codebook assignment. A hard, one-hot branch trains the AR with next-token prediction, while a differentiable soft branch carries a representation-alignment loss that flows back to guide only the
