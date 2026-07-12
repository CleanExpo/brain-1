---
title: "How to Use ComfyUI (Step-by-Step Tutorial)"
slug: comfyui-step-by-step-tutorial-stratvert
domain: video-editing
subtopic: comfyui
source_type: video
institution: "Kevin Stratvert (YouTube)"
authors: ["Kevin Stratvert"]
url: "https://www.youtube.com/watch?v=hl7kwMwkLJU"
published: 2026
retrieved: 2026-07-12
evidence_grade: C3
grounds: [synthex, nexus]
tags: [comfyui, node-based-workflow, tutorial, stable-diffusion, beginner]
status: verified
---

# How to Use ComfyUI (Step-by-Step Tutorial)

> **Source:** Kevin Stratvert (YouTube) · video · [link](https://www.youtube.com/watch?v=hl7kwMwkLJU) · retrieved 2026-07-12
> **Evidence grade:** C3 — credible independent tech-tutorial creator (large established channel, non-academic), reasonably up to date; verified via YouTube oembed (title "How to Use ComfyUI (Step-by-Step Tutorial)", author_name "Kevin Stratvert", published 2026-06-12); not a primary/official source hence capped at C.

## Why this matters
This is a current, verified walkthrough of ComfyUI's node-based interface — the same visual graph paradigm Synthex's own ComfyUI-driven image/video generation nodes are built on — making it a practical onboarding reference for anyone extending or debugging those workflows.

## Key claims
- **Installation and setup.** Walks through installing ComfyUI and setting up the environment from scratch.
- **First model + first generation.** Covers downloading/setting up an initial checkpoint model and generating a first AI image from a text prompt.
- **Node/graph fundamentals.** Explains how nodes connect into a workflow graph — the core mental model needed to read or modify any ComfyUI workflow, including video-generation graphs.
- **Upscaling node.** Demonstrates adding an image-upscaling node to an existing workflow, an example of graph extension by composition.
- **Saving and reusing workflows.** Shows how to save a custom node graph and load built-in workflow templates for reuse.

## Durable principles (the teaching)
1. ComfyUI workflows are directed graphs of composable nodes (loader → conditioning → sampler → output); understanding this graph model transfers to any ComfyUI pipeline, video or image.
2. Templates and saved workflows are the unit of reuse — build once, adapt by swapping/adding nodes rather than rebuilding from scratch.
3. Incremental graph extension (e.g., bolting on an upscale node) is the standard way ComfyUI users layer new capability onto a working base pipeline.

## Applicability
- **Synthex** — Directly onboards engineers/operators to the node-graph paradigm underlying Synthex's ComfyUI-based generation nodes, easing maintenance and workflow debugging.
- **Nexus** — Lowers the bar for non-specialist Nexus team members to understand and safely modify AI video-generation workflow graphs used in content production.

## Links & further reading
- [How to Use ComfyUI (Step-by-Step Tutorial) — YouTube](https://www.youtube.com/watch?v=hl7kwMwkLJU)
- [Kevin Stratvert YouTube channel](https://www.youtube.com/@KevinStratvert)
