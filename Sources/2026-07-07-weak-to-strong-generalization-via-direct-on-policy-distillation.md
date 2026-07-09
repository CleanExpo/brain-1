---
ingest_id: 400ff6cce46dfd19
title: Weak-to-Strong Generalization via Direct On-Policy Distillation
source_url: https://arxiv.org/abs/2607.05394v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-06
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-07T17:46:16.910490+10:00
---

# Weak-to-Strong Generalization via Direct On-Policy Distillation

Source: https://arxiv.org/abs/2607.05394v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-06  
Trust level: med  
Product tags: Unite-Group  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.05394v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Reinforcement learning with verifiable rewards (RLVR) is a powerful recipe for improving language-model reasoning, but it is expensive to repeat on every new strong model because the target model must generate many rollouts during training.
- As models scale, post-training itself becomes a bottleneck.
- We study a weak-to-strong alternative: run RL on a smaller model where rollouts are cheaper, then reuse what that RL run learned to improve a stronger target model.
- Directly distilling the post-RL weak teacher is not enough, because the teacher's final policy mixes useful RL gains with the limitations of the smaller model.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Reinforcement learning with verifiable rewards (RLVR) is a powerful recipe for improving language-model reasoning, but it is expensive to repeat on every new strong model because the target model must generate many rollouts during training. As models scale, post-training itself becomes a bottleneck. We study a weak-to-strong alternative: run RL on a smaller model where rollouts are cheaper, then reuse what that RL run learned to improve a stronger target model. Directly distilling the post-RL weak teacher is not enough, because the teacher's final policy mixes useful RL gains with the limitations of the smaller model. We propose Direct On-Policy Distillation (Direct-OPD), which transfers the teacher's RL-induced policy shift instead. Direct-OPD compares the post-RL teacher with its own pre-RL reference and treats their log-ratio as a dense implicit reward for the student. In plain terms,
