---
title: "Behavior Trees in Robotics and AI: An Introduction"
slug: colledanchise-behavior-trees
domain: game-development
subtopic: npc-decision-making
source_type: textbook
institution: "Chapman & Hall/CRC (arXiv preprint)"
authors: ["Michele Colledanchise", "Petter Ogren"]
url: "https://arxiv.org/abs/1709.00084"
published: 2018
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [staff-skill, client-trait]
apprentice_year: 3
grounds: [restoration-world]
tags: [behavior-trees, npc-ai, decision-making, stochastic-bt]
status: draft
---
# Behavior Trees in Robotics and AI: An Introduction

> **Source:** Chapman & Hall/CRC · textbook (arXiv preprint) · [arXiv:1709.00084](https://arxiv.org/abs/1709.00084) · retrieved 2026-10-22
> **Evidence grade:** B2 — textbook by the field's reference authors; only the arXiv abstract page was read, not the chapters.

## Why this matters
Behaviour trees are the usual way to give staff and contractors readable, debuggable behaviour (check site, wait for supplier, escalate). The abstract confirms the technique's roots in games.

## Key claims
- The arXiv record shows v1 submitted 31 August 2017 and v6 revised 25 October 2022, in cs.RO and cs.AI, with the reference Chapman & Hall/CRC Artificial Intelligence and Robotics Series, 2018.
- Abstract: behaviour trees (BTs) are a way to structure switching between tasks in an autonomous agent such as a robot or a virtual entity in a computer game.
- The abstract says BTs are presented in relation to, and as a generalisation of, earlier switching structures or control architectures.
- The abstract says BTs spread from computer game programming to other branches of AI and robotics.
- Design principles and formal analysis tools for safety, robustness and efficiency are covered, along with uses in planning and machine learning.
- It ends with Stochastic BTs, which model action outcomes as probabilities to compute success probabilities and completion times.
- Jurisdiction note: international technical text; no legal content.

## Durable principles
1. A tree of conditions and actions is readable by non-programmers, so a designer can audit staff behaviour.
2. Keep behaviours modular so a new skill is a new subtree.
3. Stochastic outcomes let the game state a success probability honestly instead of hiding dice rolls.

## In the game
- **Staff routines, build team year 3 (our design):** technician NPCs run a tree such as arrive, check PPE, check hazards, set equipment, log readings; skill level changes which branches succeed and how often.
- **Client personalities (our design):** a client's tree reacts to updates, delays and cost shocks (calm, anxious, litigious), so the player's communication choices change the branch taken.
- **Debuggable by trainers (our design):** show a trainer the branch an NPC took after a run, as an explainable log.

## Links
- Source: [arXiv abstract](https://arxiv.org/abs/1709.00084)
- Related: [[booth-ai-systems-of-left-4-dead]], [[park-generative-agents]]
