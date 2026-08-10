---
ingest_id: a7baaacc1385d527
title: Read It Back: Pretrained MLLMs Are Zero-Shot Reward Models for Text-to-Image Generation
source_url: https://arxiv.org/abs/2607.11886v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-13
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 65
product_relevance: 0.0
actionability: 0.39
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-14T17:36:05.063981+10:00
---

# Read It Back: Pretrained MLLMs Are Zero-Shot Reward Models for Text-to-Image Generation

Source: https://arxiv.org/abs/2607.11886v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-13  
Trust level: med  
Product tags: Unite-Group  
Priority score: 65  
Product relevance: 0.0  
Actionability: 0.39  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.11886v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- In this paper, we propose SpectraReward, a training-free reward function that turns pretrained MLLMs into off-the-shelf reward models for image-generation reinforcement learning.
- Instead of asking the MLLM to judge a generated image or answer decomposed verification questions, SpectraReward measures how well the original prompt can be recovered from the generated image through a single image-conditioned, teacher-forced forward pass.
- We use the average image-conditioned prompt log-likelihood as the reward, directly reusing the MLLM's pretrained image-text alignment ability without preference labels, reward-model fine-tuning.
- Results show that both SpectraReward and Self-SpectraReward significantly and consistently improve generation performance and outperform prior MLLM-derived reward training methods.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> In this paper, we propose SpectraReward, a training-free reward function that turns pretrained MLLMs into off-the-shelf reward models for image-generation reinforcement learning. Instead of asking the MLLM to judge a generated image or answer decomposed verification questions, SpectraReward measures how well the original prompt can be recovered from the generated image through a single image-conditioned, teacher-forced forward pass. We use the average image-conditioned prompt log-likelihood as the reward, directly reusing the MLLM's pretrained image-text alignment ability without preference labels, reward-model fine-tuning. We further introduce Self-SpectraReward, a special case for unified multimodal models where the policy's own understanding branch serves as the reward model for its generation branch, forming a closed-loop self-improving framework without external reward models or ext
