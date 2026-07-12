---
title: "Running Jobs in a Container — GitHub Actions Documentation"
slug: github-actions-running-jobs-in-container
domain: agent-engineering
subtopic: ci-cd
source_type: documentation
institution: "GitHub, Inc."
authors: ["GitHub, Inc."]
url: "https://docs.github.com/en/actions/using-jobs/running-jobs-in-a-container"
published: 2026
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex]
tags: [github-actions, ci, reproducible-builds, containers, docker]
status: verified
---

# Running Jobs in a Container — GitHub Actions Documentation

> **Source:** GitHub, Inc. · documentation · [link](https://docs.github.com/en/actions/using-jobs/running-jobs-in-a-container) · retrieved 2026-07-12
> **Evidence grade:** A1 — primary, official vendor documentation, completely reliable; defines the exact YAML surface used to pin CI execution to a container image.

## Why this matters
This page defines how to pin a GitHub Actions job's execution environment to a specific container image rather than the ambient runner image — the mechanism that makes CI runs reproducible across time and across the fleet's many repos, and the concrete place where container-based testing/build work can execute given the founder's Mac has no local container runtime.

## Key claims
- **Default behavior.** "If you do not set a container, all steps will run directly on the host specified by runs-on" unless a step invokes an action that itself runs in a container — containerization is opt-in per job.
- **Image selection.** `jobs.<job_id>.container.image` sets the Docker image for the job, accepting either a Docker Hub image name or a registry reference.
- **Full container config surface.** Supports `container.env` (env vars), `container.ports` (exposed ports), `container.volumes` (named volumes, anonymous volumes, or host bind mounts for sharing data between steps/services), and `container.options` (arbitrary `docker run`-style options, e.g. resource limits).
- **Private registry auth.** `container.credentials` accepts username/password — the same values one would pass to `docker login` — for pulling from authenticated registries.
- **Shell default changes inside containers.** The default shell for `run` steps switches from `bash` to `sh` when running inside a container, which can break bash-specific scripts unless overridden via `defaults.run` or a step-level `shell` key.
- **Service containers.** Related service-container support lets a job attach sidecar containers (e.g., a database) that are networked alongside the containerized job automatically.

## Durable principles (the teaching)
1. Pinning CI jobs to a specific container image is what makes "green on CI" mean the same thing every run — the alternative (ambient runner image) drifts silently as GitHub updates default toolchains.
2. Reproducibility in CI is a configuration choice, not a default — teams must explicitly opt into `container:` per job, and every job that skips it inherits runner-image drift risk.
3. Small platform differences (default shell = `sh` not `bash` inside containers) are exactly the kind of silent breakage that reproducible-environment specs must be tested against, not assumed away.

## Applicability
- **Fleet engineering** — This is the concrete mechanism for running Testcontainers-style integration tests, Dockerfile builds, or dev-container validation in CI across CARSI/RestoreAssist/Synthex repos, since no local Docker exists on the founder's Mac; any "run this in a real Postgres/Redis container" test job should pin `container.image` here rather than relying on the runner's ambient tools.
- **Synthex** — Directly applicable to hardening the CI path for the Railway ffmpeg media worker — pinning the build/test job to a container image matching the Railway deploy image closes the gap between "passes in CI" and "works in production."

## Links & further reading
- [Running jobs in a container — GitHub Docs](https://docs.github.com/en/actions/using-jobs/running-jobs-in-a-container)
- [Customizing the containers used by jobs — GitHub Docs](https://docs.github.com/actions/hosting-your-own-runners/customizing-the-containers-used-by-jobs)
