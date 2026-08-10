---
ingest_id: 0ca98805681839e2
title: Requential Coding: Pushing the Limits of Model Compression with Self-Generated Training Data
source_url: https://arxiv.org/abs/2607.11883v1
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
ingested_at: 2026-07-14T17:36:05.064427+10:00
---

# Requential Coding: Pushing the Limits of Model Compression with Self-Generated Training Data

Source: https://arxiv.org/abs/2607.11883v1  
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
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.11883v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- A model that can represent its training data as a short code has discovered regularities that enable generalization.
- Large neural networks may learn functions far simpler than their parameter counts suggest, but it is challenging to construct codes that realize this simplicity.
- Parameter-based methods such as quantization produce code lengths that scale with model size, insensitive to how much information the parameters store.
- Prequential coding bypasses this issue by compressing the training trajectory, but codes the exact data sequence regardless of how much the model learns, yielding large codes when the data has high entropy.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Compression is fundamental to intelligence. A model that can represent its training data as a short code has discovered regularities that enable generalization. Large neural networks may learn functions far simpler than their parameter counts suggest, but it is challenging to construct codes that realize this simplicity. Parameter-based methods such as quantization produce code lengths that scale with model size, insensitive to how much information the parameters store. Prequential coding bypasses this issue by compressing the training trajectory, but codes the exact data sequence regardless of how much the model learns, yielding large codes when the data has high entropy. We introduce requential coding, where a teacher model selects training samples drawn from the student's own distribution. The student's code records only these selections, which cost bits only where teacher and student
