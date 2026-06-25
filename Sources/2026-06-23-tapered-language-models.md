---
ingest_id: 0683537ca4d76a38
title: Tapered Language Models
source_url: https://arxiv.org/abs/2606.23670v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-22
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 65
product_relevance: 0.0
actionability: 0.44
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-23T15:59:04.098871+10:00
---

# Tapered Language Models

Source: https://arxiv.org/abs/2606.23670v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-22  
Trust level: med  
Product tags: Unite-Group  
Priority score: 65  
Product relevance: 0.0  
Actionability: 0.44  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.23670v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Modern language models, including transformer, recurrent, and memory-based variants, share a common chassis: a stack of identical layers in which parameters are allocated uniformly across depth.
- This is a default inherited from the original transformer and largely unchanged since, yet a growing body of evidence suggests that layers contribute non-uniformly to the final output, with later layers refining the residual stream rather than transforming it.
- We ask whether parameter capacity should reflect this asymmetry.
- Our controlled experiment shows that, under a fixed budget, allocating more capacity to earlier layers and less to later layers improves perplexity over a uniform-width baseline, while the reverse allocation hurts.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Modern language models, including transformer, recurrent, and memory-based variants, share a common chassis: a stack of identical layers in which parameters are allocated uniformly across depth. This is a default inherited from the original transformer and largely unchanged since, yet a growing body of evidence suggests that layers contribute non-uniformly to the final output, with later layers refining the residual stream rather than transforming it. We ask whether parameter capacity should reflect this asymmetry. Our controlled experiment shows that, under a fixed budget, allocating more capacity to earlier layers and less to later layers improves perplexity over a uniform-width baseline, while the reverse allocation hurts. Building on this result, we introduce Tapered Language Models (TLMs), an architectural principle in which a parameter-bearing component is monotonically tapered acr
