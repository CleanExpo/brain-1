---
ingest_id: 0879faaa92d7bc1e
title: Mixture of Frames Policy: Multi-Frame Action Denoising for Bimanual Mobile Manipulation
source_url: https://arxiv.org/abs/2607.11884v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-13
trust_level: med
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.15
route: READY_FOR_DRAFT
ingested_at: 2026-07-14T18:38:35.376509+10:00
---

# Mixture of Frames Policy: Multi-Frame Action Denoising for Bimanual Mobile Manipulation

Source: https://arxiv.org/abs/2607.11884v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-13  
Trust level: med  
Product tags: Unite-Group, Synthex  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.15  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.11884v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Robotic manipulation is inherently multi-frame: local actions may be simple in an end-effector frame, while transport, upright-object handling, and whole-body coordination are better represented in a base-aligned frame.
- However, modern diffusion-based visuomotor policies typically commit to a single predefined action frame, forcing one denoiser to model action distributions that are often unnecessarily complex in that frame.
- We propose Mixture of Frames Policy (MoF), a diffusion policy that performs synchronized action denoising across multiple coordinate frames.
- MoF maintains a single canonical diffusion state, re-expresses it in several task-relevant frames, applies frame-specialized denoisers, and fuses their noise predictions back in the canonical frame.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> Robotic manipulation is inherently multi-frame: local actions may be simple in an end-effector frame, while transport, upright-object handling, and whole-body coordination are better represented in a base-aligned frame. However, modern diffusion-based visuomotor policies typically commit to a single predefined action frame, forcing one denoiser to model action distributions that are often unnecessarily complex in that frame. We propose Mixture of Frames Policy (MoF), a diffusion policy that performs synchronized action denoising across multiple coordinate frames. MoF maintains a single canonical diffusion state, re-expresses it in several task-relevant frames, applies frame-specialized denoisers, and fuses their noise predictions back in the canonical frame. To make this possible for intermediate noisy diffusion states, we introduce a column-based 6D rotation representation within an SE(
