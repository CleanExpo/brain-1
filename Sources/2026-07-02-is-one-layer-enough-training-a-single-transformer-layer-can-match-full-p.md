---
ingest_id: 9fa1fc8e8d4537f5
title: Is One Layer Enough? Training A Single Transformer Layer Can Match Full-Parameter RL Training
source_url: https://arxiv.org/abs/2607.01232v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-01
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 65
product_relevance: 0.0
actionability: 0.39
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-02T17:04:07.514234+10:00
---

# Is One Layer Enough? Training A Single Transformer Layer Can Match Full-Parameter RL Training

Source: https://arxiv.org/abs/2607.01232v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-01  
Trust level: med  
Product tags: Unite-Group  
Priority score: 65  
Product relevance: 0.0  
Actionability: 0.39  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.01232v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Reinforcement learning (RL) has become a central component of post-training large language models (LLMs), yet little is understood about how RL adaptation is distributed across transformer layers.
- Existing approaches typically update all model parameters uniformly, implicitly assuming that every layer contributes similarly to the gains obtained during RL post-training.
- In this work, we challenge this assumption through a systematic layer-wise study of RL training.
- Surprisingly, we find that training a single transformer layer can recover most of the gains achieved by full-parameter RL training, and in some cases even surpass it.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Reinforcement learning (RL) has become a central component of post-training large language models (LLMs), yet little is understood about how RL adaptation is distributed across transformer layers. Existing approaches typically update all model parameters uniformly, implicitly assuming that every layer contributes similarly to the gains obtained during RL post-training. In this work, we challenge this assumption through a systematic layer-wise study of RL training. Surprisingly, we find that training a single transformer layer can recover most of the gains achieved by full-parameter RL training, and in some cases even surpass it. To quantify this phenomenon, we introduce the quantity layer contribution, which measures the fraction of full RL improvement recovered by training a layer in isolation. Across seven models spanning two model families (Qwen3, Qwen2.5), three RL algorithms (GRPO, 
