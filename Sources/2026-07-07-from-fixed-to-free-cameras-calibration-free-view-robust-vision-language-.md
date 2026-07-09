---
ingest_id: 3df162d16c331baa
title: From Fixed to Free Cameras: Calibration-Free View-Robust Vision-Language-Action Model
source_url: https://arxiv.org/abs/2607.05396v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-06
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 65
product_relevance: 0.0
actionability: 0.39
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-07T13:44:54.374470+10:00
---

# From Fixed to Free Cameras: Calibration-Free View-Robust Vision-Language-Action Model

Source: https://arxiv.org/abs/2607.05396v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-06  
Trust level: med  
Product tags: Unite-Group  
Priority score: 65  
Product relevance: 0.0  
Actionability: 0.39  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.05396v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Real-world robot deployment rarely maintains the training-stage camera setup, where cameras often experience repositioning or remounting depending on actual scenarios.
- Existing view-robust Vision-Language-Action (VLA) policies tolerate such camera variations only when the camera extrinsics are explicitly provided, making them fragile and hard to use especially when view robustness is critical.
- We argue that the policy should not be told where the camera is, but rather figure it out by itself.
- A deterministic geometric transformation composes the two predictions into a robot base-frame action.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Real-world robot deployment rarely maintains the training-stage camera setup, where cameras often experience repositioning or remounting depending on actual scenarios. Existing view-robust Vision-Language-Action (VLA) policies tolerate such camera variations only when the camera extrinsics are explicitly provided, making them fragile and hard to use especially when view robustness is critical. We argue that the policy should not be told where the camera is, but rather figure it out by itself. To this end, we introduce Camera-Centric VLA (CamVLA), a new VLA model that decouples manipulation controls from camera geometry by predicting (i) a camera-centric end-effector action expressed in the local camera frame, and (ii) a 6-DoF hand-eye matrix relating cameras to the robot base. A deterministic geometric transformation composes the two predictions into a robot base-frame action. This disen
