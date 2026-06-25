---
ingest_id: dbdd73226b0172a3
title: When to Write and When to Suppress: Route-Specialized Dual Adapters for Memory-Assisted Knowledge Editing
source_url: https://arxiv.org/abs/2606.14668v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-12
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 67
product_relevance: 0.0
actionability: 0.68
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-15T13:36:30.949766+10:00
---

# When to Write and When to Suppress: Route-Specialized Dual Adapters for Memory-Assisted Knowledge Editing

Source: https://arxiv.org/abs/2606.14668v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-12  
Trust level: med  
Product tags: Unite-Group  
Priority score: 67  
Product relevance: 0.0  
Actionability: 0.68  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.14668v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Knowledge editing systems must update selected facts while preserving nearby but irrelevant behavior.
- This paper studies this problem in a memory-assisted setting where an edit memory is retrieved at inference time and a parameter-efficient adapter corrects the model's object preference.
- We argue that the central design question is not only how to write an edit, but also when to suppress it.
- We introduce \method{}, a route-specialized dual-adapter editor.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Knowledge editing systems must update selected facts while preserving nearby but irrelevant behavior. This paper studies this problem in a memory-assisted setting where an edit memory is retrieved at inference time and a parameter-efficient adapter corrects the model's object preference. We argue that the central design question is not only how to write an edit, but also when to suppress it. We introduce \method{}, a route-specialized dual-adapter editor. A relevance router first decides whether a prompt should receive an edit memory. Routed prompts use an edit adapter trained to prefer the new object over the original object; unrouted non-direct prompts use a separate locality adapter trained to preserve or restore the original-object preference. We evaluate \method{} on three 1,000-case protocols, \cf{}, \zsre{}, and \mquake{}, under the same memory protocol and two 7B/8B base models. 
