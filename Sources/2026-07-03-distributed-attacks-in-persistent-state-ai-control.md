---
ingest_id: 402d2b6a6b6cbc52
title: Distributed Attacks in Persistent-State AI Control
source_url: https://arxiv.org/abs/2607.02514v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-02
trust_level: med
product_tags: ['Unite-Group', 'Synthex']
suggested_action: feature
priority_score: 67
product_relevance: 0.0
actionability: 0.54
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-03T13:15:11.715229+10:00
---

# Distributed Attacks in Persistent-State AI Control

Source: https://arxiv.org/abs/2607.02514v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-02  
Trust level: med  
Product tags: Unite-Group, Synthex  
Priority score: 67  
Product relevance: 0.0  
Actionability: 0.54  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.02514v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- As AI coding agents become more autonomous, they increasingly ship code iteratively, with the codebase persisting across sessions.
- This persistence creates a new attack surface: a misaligned or prompt-injected agent can distribute attacks across pull requests (PRs) and time its payload for the PR with the best natural cover.
- To study the resulting dynamics, we introduce Iterative VibeCoding, a setting for AI control, the study of safely deploying capable but potentially untrusted AI.
- In Iterative VibeCoding, a coding agent builds software over a sequence of PRs in a persistent codebase while pursuing a covert side task.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> As AI coding agents become more autonomous, they increasingly ship code iteratively, with the codebase persisting across sessions. This persistence creates a new attack surface: a misaligned or prompt-injected agent can distribute attacks across pull requests (PRs) and time its payload for the PR with the best natural cover. To study the resulting dynamics, we introduce Iterative VibeCoding, a setting for AI control, the study of safely deploying capable but potentially untrusted AI. In Iterative VibeCoding, a coding agent builds software over a sequence of PRs in a persistent codebase while pursuing a covert side task. Our benchmark includes two task families: CLI tools and Flask web services, across 20 total task variations. We use Claude Sonnet 4.5 as the attack agent and GPT-4o as the monitor. We compare gradual attacks, which distribute the side task across PRs, against non-gradual 
