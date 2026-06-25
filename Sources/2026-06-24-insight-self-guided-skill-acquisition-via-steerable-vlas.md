---
ingest_id: dc5f14e9c7771962
title: InSight: Self-Guided Skill Acquisition via Steerable VLAs
source_url: https://arxiv.org/abs/2606.24884v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-23
trust_level: med
product_tags: ['Unite-Group']
suggested_action: content
priority_score: 62
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-24T18:24:52.094766+10:00
---

# InSight: Self-Guided Skill Acquisition via Steerable VLAs

Source: https://arxiv.org/abs/2606.24884v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-23  
Trust level: med  
Product tags: Unite-Group  
Priority score: 62  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.24884v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Vision-language-action (VLA) models can learn manipulation skills from demonstrations, but their capabilities are bounded by the skills in the training data.
- We present InSight, a framework that unlocks autonomous skill acquisition by rendering VLAs steerable at the primitive-action level (e.g., "move gripper to the bowl", "lift upward", "pour the bottle").
- We evaluate InSight across simulation and real-world manipulation tasks, including block flipping, drawer closing, sweeping, twisting, and pouring, without any human demonstrations of these target skills.
- Once learned, these primitives can be composed to execute novel, long-horizon tasks without additional human demonstrations.

## Suggested Nexus action
- Type: content
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Vision-language-action (VLA) models can learn manipulation skills from demonstrations, but their capabilities are bounded by the skills in the training data. We present InSight, a framework that unlocks autonomous skill acquisition by rendering VLAs steerable at the primitive-action level (e.g., "move gripper to the bowl", "lift upward", "pour the bottle"). InSight consists of two primary stages: (1) an automated segmentation pipeline that partitions demonstrations into labeled primitives via VLM plan decomposition and end-effector poses to enable VLA primitive steerability, and (2) a VLM-guided data flywheel that identifies missing primitives required to accomplish a novel task, autonomously attempts demonstrations of the missing primitives with VLM-proposed low-level control, and automatically labels, stores, and integrates successful demonstrations into the VLA training set. We evalua
