---
ingest_id: 35c6bffeffe16cee
title: Teacher Supervision over Representation Equivalence Classes
source_url: https://arxiv.org/abs/2607.03572v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-03
trust_level: med
product_tags: ['RestoreAssist']
suggested_action: feature
priority_score: 70
product_relevance: 0.51
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-07T11:08:57.665000+10:00
---

# Teacher Supervision over Representation Equivalence Classes

Source: https://arxiv.org/abs/2607.03572v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-03  
Trust level: med  
Product tags: RestoreAssist  
Priority score: 70  
Product relevance: 0.51  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.03572v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Knowledge distillation is usually framed as a choice of what to match in the teacher - its logits, hidden features, or sample relations - which presupposes that the teacher's representation has absolute coordinates to match.
- It does not: a pretrained representation is identifiable only up to an orthogonal-and-isotropic-scaling equivalence class, so a student should learn the teacher's equivalence class, not its features.
- The organizing fact is that capability is the teacher's output function, a class invariant that factors through the quotient by the class action, so an objective recovers capability exactly when it is defined there.
- We validate our framework on Qwen2.5 and Llama-3.1.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for RestoreAssist; do not publish or ship without human/product review.

## Source summary excerpt
> Knowledge distillation is usually framed as a choice of what to match in the teacher - its logits, hidden features, or sample relations - which presupposes that the teacher's representation has absolute coordinates to match. It does not: a pretrained representation is identifiable only up to an orthogonal-and-isotropic-scaling equivalence class, so a student should learn the teacher's equivalence class, not its features. The organizing fact is that capability is the teacher's output function, a class invariant that factors through the quotient by the class action, so an objective recovers capability exactly when it is defined there. This makes absolute feature matching ill-posed, and admissible supervision a matter of targeting class invariants (Gram structure, CKA, principal subspaces) or aligning coordinates first, unifying feature matching, relational distillation, alignment, and graf
