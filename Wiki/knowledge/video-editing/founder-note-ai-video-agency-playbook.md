---
title: "AI Video Agency Playbook — 5 Critical Things + The Dream Team"
slug: founder-note-ai-video-agency-playbook
domain: video-editing
subtopic: production-strategy
source_type: note
institution: "Unite-Group (founder note)"
authors: ["Founder"]
url: ""
published: 2026
retrieved: 2026-07-12
evidence_grade: C3
grounds: [synthex, nexus]
tags: [ai-video, i2v, lora, ip-adapter, comfyui, vfx, sound-design, copyright, team, agency, founder-note]
status: verified
---

# AI Video Agency Playbook — 5 Critical Things + The Dream Team

> **Source:** Unite-Group · founder note · internal · retrieved 2026-07-12
> **Evidence grade:** C3 — founder/practitioner operating knowledge (first-hand agency-building synthesis); directive, not peer-reviewed. Anchors the domain; corroborate specifics against the university/technical sources in this domain.

## Why this matters
This is the founder's operating thesis for a premium AI-video capability. It frames what "good" means (the 80/20 reality, I2V over text prompts, character continuity, audio parity, copyright), and the hyper-lean specialist team required. It's the north star the rest of the `video-editing` domain sources should support and detail.

## Key claims — the 5 critical things
- **The 80/20 rule.** AI models get you ~80% of the way; the final 20% is intensive manual human post-production to fix glitches, morphing, and pacing. AI output is a starting point, not a finished asset.
- **Prompting is overrated — I2V wins.** World-class video relies on Image-to-Video: generate highly detailed, *consistent* static reference images first, then animate them, rather than unpredictable Text-to-Video.
- **The continuity trap.** Standard AI video engines can't remember a character from Shot A to Shot B. You must master custom **LoRAs** and tools like **IP-Adapter** to lock in faces, clothing, and environment design.
- **Sound is half the video.** Audiences tolerate average visuals but abandon bad audio. Sound design, voice synthesis, and spatial audio layering must be indistinguishable from Hollywood mixing.
- **Legal & copyright.** Pure AI-generated content often can't be copyrighted; layer enough human modification (VFX, editing, rotoscoping) so enterprise clients legally own the final commercial asset.

## Durable principles (the teaching)
1. Treat AI generation as the *first 80%* — budget the majority of craft time for the human 20% (cleanup, pacing, audio).
2. Consistency is engineered upstream (reference images + LoRA/IP-Adapter), not prompted downstream.
3. Audio quality is a hard gate on perceived quality — never ship on visuals alone.
4. Human authorship is a legal requirement, not just a quality one — bake demonstrable human modification into every deliverable.
5. Staff hyper-lean but hyper-specialised — four distinct roles, not a big team.

## The dream team (four roles)
- **AI Technical Director** (prompt engineer & model trainer) — trains custom models on client brand assets, fine-tunes LoRAs, builds node-based (ComfyUI) automated workflows. Look for: Python, Stable Diffusion architecture depth, GitHub, cloud compute (RunPod/Replicate).
- **VFX / Compositing Artist** (Blender/Nuke specialist) — removes "AI jank": fixes morphing hands, cleans background glitches, tracks cameras, adds realistic lighting/reflections. Tools: After Effects, Blender, Foundry Nuke. Look for: Hollywood-style VFX, rotoscoping, 3D tracking portfolio.
- **Master Video Editor & Sound Designer** (the orchestrator) — strings 4–10s AI clips into a cohesive narrative in DaVinci Resolve/Premiere; owns pacing, colour grading, dialogue timing, SFX layering. Look for: commercial/cinematic editing + advanced sound mixing.
- **Creative Director / AI Concept Artist** (the visionary) — bridge between client and tools; writes scripts, sets visual style, designs concept art in Midjourney, guards emotional/premium tone. Look for: filmmaking/agency art-direction + AI cinematography portfolio.

## Applicability
- **Synthex** — directly informs the Remotion/HeyGen/media-worker video pipeline: adopt I2V-first, engineer continuity, gate on audio, and enforce human-modification for copyrightability.
- **Nexus** — the agency operating model (four lean specialist roles) is the staffing template for any portfolio brand offering premium AI video.

## Links & further reading
- Related domain sources on I2V, LoRA/IP-Adapter, ComfyUI, VFX, sound, and AI copyright (this domain).
