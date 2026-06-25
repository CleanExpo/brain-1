---
ingest_id: b556c52fa8f71f27
title: Gaze Heads: How VLMs Look at What They Describe
source_url: https://arxiv.org/abs/2606.14703v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-12
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 62
product_relevance: 0.0
actionability: 0.39
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-15T14:35:52.002067+10:00
---

# Gaze Heads: How VLMs Look at What They Describe

Source: https://arxiv.org/abs/2606.14703v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-12  
Trust level: med  
Product tags: Unite-Group  
Priority score: 62  
Product relevance: 0.0  
Actionability: 0.39  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.14703v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- How a vision-language model internally solves the task of describing an image is far from obvious.
- We find that the model develops a specific mechanism for this: a small set of attention heads in its language-model backbone, which we call gaze heads, whose attention tracks the image region the model is currently describing.
- We find them with a simple correlation score from a few forward passes, using comic strips as a controlled testbed where narrative order is laid out spatially.
- These gaze heads do not just track the image tokens being described: redirecting their attention to a chosen region forces the VLM to describe that region instead.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> How a vision-language model internally solves the task of describing an image is far from obvious. We find that the model develops a specific mechanism for this: a small set of attention heads in its language-model backbone, which we call gaze heads, whose attention tracks the image region the model is currently describing. We find them with a simple correlation score from a few forward passes, using comic strips as a controlled testbed where narrative order is laid out spatially. These gaze heads do not just track the image tokens being described: redirecting their attention to a chosen region forces the VLM to describe that region instead. A single attention-mask intervention on the top-100 gaze heads, fewer than 9% of all heads, steers the model's answer to any chosen comic panel at 83.1% accuracy, while the same intervention on random heads fails to redirect the answer, and interveni
