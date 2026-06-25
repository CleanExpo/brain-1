---
ingest_id: fedd21a0f9dd0e75
title: On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity
source_url: https://arxiv.org/abs/2606.26091v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-24
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-25T22:31:15.071478+10:00
---

# On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity

Source: https://arxiv.org/abs/2606.26091v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-24  
Trust level: med  
Product tags: Unite-Group  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.26091v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- On-policy self-distillation achieves strong pass@1 accuracy by using a single model as both teacher and student, with the teacher conditioned on a correct demonstration to provide dense token-level feedback.
- We show that this could come at a hidden cost: rollout diversity decreases and pass@k curves flatten (i.e., generating more rollouts fails to improve accuracy).
- We trace this to compounding biases in the design of self-distillation with sampled demonstrations.
- The teacher scores each student rollout while conditioned on a sampled correct rollout, channeling its feedback through the model's own biases.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> On-policy self-distillation achieves strong pass@1 accuracy by using a single model as both teacher and student, with the teacher conditioned on a correct demonstration to provide dense token-level feedback. We show that this could come at a hidden cost: rollout diversity decreases and pass@k curves flatten (i.e., generating more rollouts fails to improve accuracy). We trace this to compounding biases in the design of self-distillation with sampled demonstrations. The teacher scores each student rollout while conditioned on a sampled correct rollout, channeling its feedback through the model's own biases. We theoretically analyze the optimal self-distillation policy and show that it tilts the base distribution by a pointwise conditional mutual information score between the student's rollout and the correct rollout used as context. Unlike the ideal optimal on-policy reinforcement learning
