---
ingest_id: aa6c29cecacd5d08
title: Partition, Prompt, Aggregate: Statistical Self-Consistency in Language Models
source_url: https://arxiv.org/abs/2607.15277v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-16
trust_level: med
product_tags: ['Unite-Group', 'Synthex']
suggested_action: feature
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-17T15:00:43.951363+10:00
---

# Partition, Prompt, Aggregate: Statistical Self-Consistency in Language Models

Source: https://arxiv.org/abs/2607.15277v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-16  
Trust level: med  
Product tags: Unite-Group, Synthex  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.15277v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- In-context learning is commonly interpreted as a form of conditional inference, in which the prompt specifies a context and the model's output is treated as an estimate of the corresponding conditional distribution.
- If this interpretation holds, then LLM estimates should satisfy basic probabilistic identities.
- In particular, the law of total probability asserts that prior-weighted conditional distributions aggregate into population-level marginals over any valid partition of the population.
- In this work, we investigate to what extent LLM estimates adhere to this self-consistency principle.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> In-context learning is commonly interpreted as a form of conditional inference, in which the prompt specifies a context and the model's output is treated as an estimate of the corresponding conditional distribution. If this interpretation holds, then LLM estimates should satisfy basic probabilistic identities. In particular, the law of total probability asserts that prior-weighted conditional distributions aggregate into population-level marginals over any valid partition of the population. In this work, we investigate to what extent LLM estimates adhere to this self-consistency principle. We use binary trees as an evaluation scaffold to recursively partition a population into increasingly fine-grained subpopulations. We then prompt LLMs with verbalized subpopulation descriptions in context, aggregate the resulting estimates back into population-level estimates, and compare them across p
