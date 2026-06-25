---
ingest_id: e39a5dc44b46c753
title: Reroute, Don't Remove: Recoverable Visual Token Routing for Vision-Language Models
source_url: https://arxiv.org/abs/2606.12412v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-10
trust_level: med
product_tags: ['Unite-Group']
suggested_action: content
priority_score: 62
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-12T00:30:42.859283+10:00
---

# Reroute, Don't Remove: Recoverable Visual Token Routing for Vision-Language Models

Source: https://arxiv.org/abs/2606.12412v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-10  
Trust level: med  
Product tags: Unite-Group  
Priority score: 62  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.12412v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Vision-language models (VLMs) project images into hundreds to thousands of visual tokens, making decoder inference expensive in both attention computation and KV-cache memory.
- Existing visual-token reduction methods largely follow a rank-and-remove paradigm: they score visual tokens, keep a compact subset, and permanently discard the rest.
- We show that this irreversible action is fragile because visual-token importance changes across decoder depth; tokens ranked low at one stage may become relevant in later layers, especially for grounding-sensitive queries.
- We propose Reroute, a training-free plug-in that replaces removal with recoverable routing.

## Suggested Nexus action
- Type: content
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Vision-language models (VLMs) project images into hundreds to thousands of visual tokens, making decoder inference expensive in both attention computation and KV-cache memory. Existing visual-token reduction methods largely follow a rank-and-remove paradigm: they score visual tokens, keep a compact subset, and permanently discard the rest. We show that this irreversible action is fragile because visual-token importance changes across decoder depth; tokens ranked low at one stage may become relevant in later layers, especially for grounding-sensitive queries. We propose Reroute, a training-free plug-in that replaces removal with recoverable routing. At each routing stage, selected vision tokens pass through decoder blocks, while deferred tokens bypass the stage and re-enter the candidate pool at the next routing decision. Reroute reuses existing attention-score ranking rules and stage-wis
