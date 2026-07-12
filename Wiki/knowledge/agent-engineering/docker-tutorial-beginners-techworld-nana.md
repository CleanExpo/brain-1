---
title: "Docker Tutorial for Beginners [FULL COURSE in 3 Hours]"
slug: docker-tutorial-beginners-techworld-nana
domain: agent-engineering
subtopic: docker
source_type: video
institution: "TechWorld with Nana (YouTube)"
authors: ["Nana Janashia"]
url: "https://www.youtube.com/watch?v=3c-iBn73dDE"
published: 2020
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [docker, containers, fundamentals, video-course, devops]
status: verified
---

# Docker Tutorial for Beginners [FULL COURSE in 3 Hours]

> **Source:** TechWorld with Nana (YouTube) · video · [link](https://www.youtube.com/watch?v=3c-iBn73dDE) · retrieved 2026-07-12
> **Evidence grade:** B2 — usually reliable independent instructional source, widely cited/forked (dozens of public GitHub notes repos reference this exact video ID), technically accurate against official Docker docs at time of publication; not an official vendor source and dated 2020 so some CLI/UX details may have drifted.

## Why this matters
This is the most widely-referenced free video walkthrough of Docker fundamentals (images, containers, Dockerfiles, volumes, Docker Compose, private registries) and is a fast on-ramp for anyone on the fleet who needs working Docker literacy before touching Testcontainers, dev containers, or CI container jobs — directly relevant given no container runtime exists on the founder's Mac, so any hands-on practice from this course must run on a cloud VM, Codespace, or CI runner rather than locally.

## Key claims
- **Course structure.** The video combines animated theoretical explanations with hands-on terminal demos across ~3 hours, moving from container basics to a full deployable project.
- **Core Docker workflow.** Covers Docker installation, essential CLI commands, debugging a running container, and building custom images via a Dockerfile.
- **Multi-container orchestration.** Demonstrates Docker Compose for running and networking multiple services together (e.g., app + database) from one config file.
- **Image distribution.** Covers pushing/pulling images to both public Docker Hub and private registries.
- **State persistence.** Covers Docker volumes as the mechanism for persisting data beyond a container's lifecycle.
- **Real-world project.** Closes with an end-to-end project applying the concepts, rather than isolated command demos.

## Durable principles (the teaching)
1. Containers package an application plus its dependencies into one portable, isolated runtime unit — the "works on my machine" problem is solved by shipping the machine, not just the code.
2. Images are immutable, layered build artifacts; containers are the running, mutable instances created from them — conflating the two is the most common beginner error.
3. State that must survive a container's death (databases, uploads) belongs in a named volume or bind mount, never in the container's writable layer.
4. Multi-service systems should be defined declaratively (Compose) so the whole stack is reproducible from one file, not assembled by hand with sequential `docker run` calls.

## Applicability
- **Fleet engineering** — Baseline literacy for any agent-authored Dockerfile, Compose stack, or CI container job across the portfolio (CARSI, RestoreAssist, Synthex); use as the reference when reviewing agent-generated Docker configs for correctness.
- **Synthex** — Underpins the Railway media worker's containerized ffmpeg pipeline; volume/persistence and Compose patterns from this course map directly onto how Synthex's cloud container services are provisioned and debugged.

## Links & further reading
- [Docker Tutorial for Beginners [FULL COURSE in 3 Hours] — TechWorld with Nana](https://www.youtube.com/watch?v=3c-iBn73dDE)
- [Docker Docs — official documentation](https://docs.docker.com/)
