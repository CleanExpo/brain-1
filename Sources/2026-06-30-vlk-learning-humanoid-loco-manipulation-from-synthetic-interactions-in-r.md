---
ingest_id: 0c8db21863e58b98
title: VLK: Learning Humanoid Loco-Manipulation from Synthetic Interactions in Reconstructed Scenes
source_url: https://arxiv.org/abs/2606.30645v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-29
trust_level: med
product_tags: ['Synthex']
suggested_action: content
priority_score: 62
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-30T21:16:30.628538+10:00
---

# VLK: Learning Humanoid Loco-Manipulation from Synthetic Interactions in Reconstructed Scenes

Source: https://arxiv.org/abs/2606.30645v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-29  
Trust level: med  
Product tags: Synthex  
Priority score: 62  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.30645v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Perception-based humanoid loco-manipulation requires connecting egocentric observations and task instructions to whole-body motion.
- Learning this mapping requires synchronized egocentric images, language commands, and robot-compatible kinematic trajectories, yet no existing data source provides this complete tuple at scale.
- We address this bottleneck by generating vision-language-kinematics (VLK) supervision synthetically in reconstructed scenes.
- Our pipeline leverages 3D Gaussian Splatting to reconstruct metric-scale indoor environments, synthesizes navigation and object-interaction trajectories using privileged scene information, and renders paired egocentric observations after the fact.

## Suggested Nexus action
- Type: content
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> Perception-based humanoid loco-manipulation requires connecting egocentric observations and task instructions to whole-body motion. Learning this mapping requires synchronized egocentric images, language commands, and robot-compatible kinematic trajectories, yet no existing data source provides this complete tuple at scale. We address this bottleneck by generating vision-language-kinematics (VLK) supervision synthetically in reconstructed scenes. Our pipeline leverages 3D Gaussian Splatting to reconstruct metric-scale indoor environments, synthesizes navigation and object-interaction trajectories using privileged scene information, and renders paired egocentric observations after the fact. We produce 48,000 paired trajectories with no human intervention and train a VLK policy that predicts short-horizon whole-body kinematic trajectories. A whole-body tracker converts these predictions in
