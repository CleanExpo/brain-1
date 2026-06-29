---
ingest_id: d5b234298ca8cb8b
title: World Action Models Enable Continual Imitation Learning with Recurrent Generative Replays
source_url: https://arxiv.org/abs/2606.27374v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-25
trust_level: med
product_tags: ['Unite-Group']
suggested_action: content
priority_score: 62
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-26T16:19:20.991026+10:00
---

# World Action Models Enable Continual Imitation Learning with Recurrent Generative Replays

Source: https://arxiv.org/abs/2606.27374v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-25  
Trust level: med  
Product tags: Unite-Group  
Priority score: 62  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.27374v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Going beyond predicting robot actions, World Action Models (WAMs) can also generate future visual observations.
- During continual adaptation, REGEN recursively queries the WAM to synthesize pseudo-replay trajectories conditioned only on prior task instructions and current-task observations.
- Finally, we analyze the factors limiting generated replay, identifying long-horizon visual degradation and action-observation inconsistency as the primary bottlenecks.
- Our results establish WAMs as a promising foundation for continual robot learning without stored demonstrations.

## Suggested Nexus action
- Type: content
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Going beyond predicting robot actions, World Action Models (WAMs) can also generate future visual observations. We build on this generative capability to propose Recurrent Generative Replay (REGEN), a continual imitation learning framework that synthesizes pseudo-replay trajectories, enabling a robot policy to rehearse previously learned tasks without storing their original human demonstrations. During continual adaptation, REGEN recursively queries the WAM to synthesize pseudo-replay trajectories conditioned only on prior task instructions and current-task observations. Experiments in both simulation and real-world manipulation settings show that REGEN reduces catastrophic forgetting by up to $50\%$ relative to sequential fine-tuning, while approaching the performance of privileged experience replay methods that require access to real replay data. Finally, we analyze the factors limitin
