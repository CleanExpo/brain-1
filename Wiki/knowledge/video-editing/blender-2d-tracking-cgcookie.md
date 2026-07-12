---
title: "Intro to 2D Compositing and Tracking in Blender"
slug: blender-2d-tracking-cgcookie
domain: video-editing
subtopic: tracking
source_type: video
institution: "CG Cookie"
authors: ["Sean Kennedy"]
url: "https://www.youtube.com/watch?v=GpQX2SpRlIk"
published: 2015
retrieved: 2026-07-12
evidence_grade: B2
grounds: [synthex, nexus]
tags: [camera-tracking, matchmoving, blender, compositing, youtube, tutorial]
status: verified
---

# Intro to 2D Compositing and Tracking in Blender

> **Source:** CG Cookie · video tutorial · [link](https://www.youtube.com/watch?v=GpQX2SpRlIk) · retrieved 2026-07-12
> **Evidence grade:** B2 — usually reliable source (established, long-running Blender education platform; instructor-led practitioner tutorial); publish year approximate (CG Cookie's 2D tracking curriculum dates to circa 2013-2015 per platform community records), content technically verifiable against Blender's own tracking documentation.

## Why this matters
AI video-generation and object-insertion tools frequently place synthetic elements in a shot with a camera motion that doesn't match the plate — sliding, swimming, or drifting relative to real geometry. 2D/camera tracking (matchmoving) is the specific technical discipline that solves this by deriving real camera motion or planar surface motion from footage, and it's the step that must be manually verified (not just AI-estimated) before any inserted element is trusted.

## Key claims
- **2D tracking solves for on-screen motion of a point/patch** (useful for screen replacements, planar tracking) while full camera tracking/matchmoving solves for 3D camera position, rotation, and lens data across the whole shot.
- **Tracking marker placement matters more than marker count** — high-contrast, stable, non-occluded features produce far more reliable solves than blanketing a frame with trackers.
- **Solve error (reprojection error) is the objective metric for a good track** — a visually "locked" composite can still have unacceptable solve error that manifests as slippage under scrutiny.
- **Lens distortion must be accounted for before solving**, or straight lines in inserted CG elements will visibly bow relative to the live-action plate.
- **Compositing and tracking are taught as one continuous pipeline** in Blender's Movie Clip Editor and Compositor — the track feeds directly into 3D placement and node-based compositing.

## Durable principles (the teaching)
1. Track quality is judged by reprojection/solve error, not by how convincing the preview looks — always check the numeric solve quality.
2. Correct lens distortion before solving camera motion; undistorted footage produces cleaner, more stable solves.
3. Choose the simplest tracking method that fits the shot (planar 2D track for a flat surface vs. full 3D camera solve for a moving handheld shot) — over-engineering the track wastes time and introduces more failure points.

## Applicability
- **Synthex** — Any AI-inserted graphic, product, or overlay into existing video footage needs a verified camera/planar track underneath it; this is the reference discipline for catching "swimming" AI overlays before publish.
- **Nexus** — On-site restoration/training footage (RestoreAssist, CARSI) that adds tracked annotations or hazard call-outs to handheld phone/drone footage should be reviewed against these solve-quality principles, not accepted on visual impression alone.

## Links & further reading
- [CG Cookie: Camera Tracking and Solving](https://cgcookie.com/lessons/camera-tracking-and-solving)
- [CG Cookie: 2D Camera Tracking in Blender](https://cgcookie.com/courses/2d-camera-tracking-in-blender)
