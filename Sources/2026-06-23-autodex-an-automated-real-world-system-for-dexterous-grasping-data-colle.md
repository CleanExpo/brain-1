---
ingest_id: e8f9ae16c2b0bed6
title: AutoDex: An Automated Real-World System for Dexterous Grasping Data Collection
source_url: https://arxiv.org/abs/2606.23689v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-22
trust_level: med
product_tags: ['CARSI']
suggested_action: content
priority_score: 72
product_relevance: 0.51
actionability: 0.25
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-23T15:31:52.483830+10:00
---

# AutoDex: An Automated Real-World System for Dexterous Grasping Data Collection

Source: https://arxiv.org/abs/2606.23689v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-22  
Trust level: med  
Product tags: CARSI  
Priority score: 72  
Product relevance: 0.51  
Actionability: 0.25  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.23689v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Learning robust dexterous grasping requires real-world data that records the physical outcomes of grasp attempts.
- Such data is hard to obtain at scale: teleoperation yields valid physical outcomes but is slow and operator-biased, while simulation-based generation is cheap and scalable but cannot certify contact validity.
- A natural solution is to generate candidate grasps and verify them on real hardware, but this scales only if the entire collection loop (perception, execution, labeling, and reset) runs without human intervention.
- The result is a reusable database of physically labeled grasp trials that downstream systems can query by retrieval and feasibility filtering.

## Suggested Nexus action
- Type: content
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for CARSI; do not publish or ship without human/product review.

## Source summary excerpt
> Learning robust dexterous grasping requires real-world data that records the physical outcomes of grasp attempts. Such data is hard to obtain at scale: teleoperation yields valid physical outcomes but is slow and operator-biased, while simulation-based generation is cheap and scalable but cannot certify contact validity. A natural solution is to generate candidate grasps and verify them on real hardware, but this scales only if the entire collection loop (perception, execution, labeling, and reset) runs without human intervention. We present AutoDex, an automated real-world data-collection system that closes this loop: for each candidate from a replaceable generator, it localizes the object under severe hand-object occlusion with dense 20-camera perception, executes collision-monitored robot motions, labels lift-and-hold success or failure, and actively resets the object between trials t
