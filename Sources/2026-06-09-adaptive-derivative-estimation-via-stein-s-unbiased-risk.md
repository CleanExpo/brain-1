---
ingest_id: 579b79ab01cf8853
title: Adaptive Derivative Estimation via Stein's Unbiased Risk
source_url: https://arxiv.org/abs/2606.09829v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-08
trust_level: med
product_tags: ['CARSI', 'Synthex']
suggested_action: feature
priority_score: 73
product_relevance: 0.51
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-09T16:17:16.920878+10:00
---

# Adaptive Derivative Estimation via Stein's Unbiased Risk

Source: https://arxiv.org/abs/2606.09829v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-08  
Trust level: med  
Product tags: CARSI, Synthex  
Priority score: 73  
Product relevance: 0.51  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.09829v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Estimating derivatives from noisy sampled data is fundamental to control, human--computer interaction, and biomedical engineering.
- Causal FIR derivative filters offer a natural approach for this challenge, yet their performance depend on their length.
- While short filters amplify noise, long filters introduce smoothing bias.
- We prove a minimax-optimal oracle inequality for the soft-combined estimator and use it to derive the optimal weighting temperature in closed form.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for CARSI, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> Estimating derivatives from noisy sampled data is fundamental to control, human--computer interaction, and biomedical engineering. Causal FIR derivative filters offer a natural approach for this challenge, yet their performance depend on their length. While short filters amplify noise, long filters introduce smoothing bias. We present SURDE (SURE Derivative Estimator), which addresses this tradeoff at each time step by evaluating a data-driven cost derived from Stein's Unbiased Risk Estimator (SURE) across a bank of candidate lengths and soft-combining their outputs via exponential weighting. We prove a minimax-optimal oracle inequality for the soft-combined estimator and use it to derive the optimal weighting temperature in closed form. Thus, the only tuning parameter for SURDE is the noise variance. Via numerical simulations we show that SURDE consistently outperforms alternative adapt
