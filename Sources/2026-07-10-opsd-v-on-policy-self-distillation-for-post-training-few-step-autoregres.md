---
ingest_id: b83a01020280cf89
title: OPSD-V: On-Policy Self-Distillation for Post-Training Few-Step Autoregressive Video Generators
source_url: https://arxiv.org/abs/2607.08766v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-09
trust_level: med
product_tags: ['Unite-Group']
suggested_action: content
priority_score: 62
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-10T18:12:58.254699+10:00
---

# OPSD-V: On-Policy Self-Distillation for Post-Training Few-Step Autoregressive Video Generators

Source: https://arxiv.org/abs/2607.08766v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-09  
Trust level: med  
Product tags: Unite-Group  
Priority score: 62  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.08766v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- We propose OPSD-V, an on-policy self-distillation paradigm for post-training few-step autoregressive (AR) video diffusion models.
- Existing few-step AR video generators can produce long videos with low latency, but still suffer from error accumulation and weakened motion dynamics during long autoregressive rollout.
- OPSD-V reduces long-horizon degradation while preserving the original few-step inference path.
- The key idea is to introduce real long-video data as temporal context during training and use it to provide dense trajectory-level supervision.

## Suggested Nexus action
- Type: content
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> We propose OPSD-V, an on-policy self-distillation paradigm for post-training few-step autoregressive (AR) video diffusion models. Existing few-step AR video generators can produce long videos with low latency, but still suffer from error accumulation and weakened motion dynamics during long autoregressive rollout. OPSD-V reduces long-horizon degradation while preserving the original few-step inference path. The key idea is to introduce real long-video data as temporal context during training and use it to provide dense trajectory-level supervision. Specifically, the student follows the exact inference-time rollout, generating each chunk conditioned on its own previously generated KV cache. In parallel, the teacher is evaluated at the same student-visited denoising states, but uses a cleaner AR-consistent temporal cache in which older history can be replaced by real-video context. This pr
