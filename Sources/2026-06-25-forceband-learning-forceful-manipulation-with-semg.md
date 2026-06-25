---
ingest_id: 64989ef1bab9a5ab
title: ForceBand: Learning Forceful Manipulation with sEMG
source_url: https://arxiv.org/abs/2606.26093v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-24
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 64
product_relevance: 0.0
actionability: 0.35
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-25T14:36:22.551946+10:00
---

# ForceBand: Learning Forceful Manipulation with sEMG

Source: https://arxiv.org/abs/2606.26093v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-24  
Trust level: med  
Product tags: Unite-Group  
Priority score: 64  
Product relevance: 0.0  
Actionability: 0.35  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.26093v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Human demonstrations are a scalable data source for learning robot manipulation policies.
- However, common sources of human demonstration data, such as motion-capture trajectories and internet videos, capture mostly motion and appearance while missing the contact forces that are critical for force-sensitive manipulation.
- In this paper, we introduce ForceBand, a low-cost wrist-worn sEMG system that turns human muscle activity into force-enriched demonstrations.
- We first collect a 10-hour multimodal dataset containing egocentric video, sEMG, IMU, and fingertip force measurements across diverse actions and objects.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Human demonstrations are a scalable data source for learning robot manipulation policies. However, common sources of human demonstration data, such as motion-capture trajectories and internet videos, capture mostly motion and appearance while missing the contact forces that are critical for force-sensitive manipulation. In this paper, we introduce ForceBand, a low-cost wrist-worn sEMG system that turns human muscle activity into force-enriched demonstrations. We first collect a 10-hour multimodal dataset containing egocentric video, sEMG, IMU, and fingertip force measurements across diverse actions and objects. Using this dataset, we pre-train an EMG2Force model that predicts per-finger forces from sEMG and IMU signals. After a short user-specific calibration, users can collect target-task demonstrations using only ForceBand and video; EMG2Force then labels these demonstrations with per-
