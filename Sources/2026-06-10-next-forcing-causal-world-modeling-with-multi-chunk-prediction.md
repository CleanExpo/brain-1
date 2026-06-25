---
ingest_id: 38b0bb5b4d614399
title: Next Forcing: Causal World Modeling with Multi-Chunk Prediction
source_url: https://arxiv.org/abs/2606.11187v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-09
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-10T20:25:01.296417+10:00
---

# Next Forcing: Causal World Modeling with Multi-Chunk Prediction

Source: https://arxiv.org/abs/2606.11187v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-09  
Trust level: med  
Product tags: Unite-Group  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.11187v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Autoregressive video generation has emerged as a powerful paradigm for World Action Models (WAMs).
- In this paper, we present Next Forcing, a multi-chunk prediction (MCP) framework for causal world modeling that enables faster training, higher accuracy, and accelerated inference.
- During training, the MCP modules significantly accelerate convergence and improve converged accuracy, especially at high frame rates: at 50 fps, Next Forcing achieves a 93.1% relative improvemen

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Autoregressive video generation has emerged as a powerful paradigm for World Action Models (WAMs). However, existing approaches suffer from slow training convergence and limited converged accuracy, particularly at high frame rates, as the training supervision is confined to the current chunk without explicit signals about future dynamics; they also suffer from slow inference due to iterative video denoising. In this paper, we present Next Forcing, a multi-chunk prediction (MCP) framework for causal world modeling that enables faster training, higher accuracy, and accelerated inference. Inspired by multi-token prediction in large language models, Next Forcing introduces an MCP training objective that augments the main model with lightweight auxiliary MCP modules to simultaneously denoise video chunks at multiple future temporal horizons (next$^1$, next$^2$, next$^3$ chunks). These MCP mod
