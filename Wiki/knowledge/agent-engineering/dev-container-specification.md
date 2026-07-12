---
title: "Development Container Specification (containers.dev)"
slug: dev-container-specification
domain: agent-engineering
subtopic: dev-containers
source_type: documentation
institution: "Dev Container spec maintainers (Microsoft / devcontainers.github.io)"
authors: ["devcontainers/spec maintainers"]
url: "https://containers.dev/implementors/spec/"
published: 2026
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex]
tags: [dev-containers, reproducible-environments, devcontainer-json, vscode, spec]
status: verified
---

# Development Container Specification (containers.dev)

> **Source:** Dev Container spec maintainers · documentation · [link](https://containers.dev/implementors/spec/) · retrieved 2026-07-12
> **Evidence grade:** A1 — primary specification document maintained on the official containers.dev site (backed by the devcontainers/spec GitHub org, Microsoft-copyrighted); the authoritative definition of the dev container format used by VS Code, GitHub Codespaces, and other tools.

## Why this matters
The Dev Container spec is the standard way to make a reproducible, shareable, containerized development environment portable across machines and tools (VS Code, Codespaces, CLI) — a direct answer to "how do we give every fleet contributor (human or agent) an identical, containerized dev/test environment" when the founder's own Mac cannot run containers locally and any container-backed dev environment must live remotely (Codespaces-style) or in CI.

## Key claims
- **Purpose.** The spec "enriches containers with the content and metadata necessary to enable development inside them," so environments are "easy to use, create, and recreate" across tools and teams.
- **devcontainer.json.** The core configuration file, written as JSON-with-comments (JSONC), stores all metadata a tool needs to build/attach a development container; it can live in one of several standardized locations in a repo.
- **Features.** "Dev Container Features" are self-contained, reusable chunks of metadata plus install scripts that let a project add tooling/runtimes/libraries to a container as secondary build steps, without hand-editing a base Dockerfile each time.
- **Environment vs. container distinction.** The spec explicitly separates a single "development container" from a full "environment," which may be one or more containers plus supporting services (e.g., via Docker Compose).
- **Multiple build paths supported.** A dev container can be defined via a direct image reference, a Dockerfile build, or Docker Compose for multi-container setups — one spec, three provisioning strategies.

## Durable principles (the teaching)
1. A development environment should be defined declaratively and version-controlled alongside the code it serves, not documented in a README and manually reproduced by each contributor.
2. Separating "base environment" (image/Dockerfile) from "add-on tooling" (Features) lets teams compose environments instead of maintaining one monolithic Dockerfile per variant.
3. Portability across tools (editor-agnostic spec, not VS-Code-only) is what makes an environment format durable — a spec any client can implement outlives any single vendor's tool.

## Applicability
- **Fleet engineering** — Adopting a `.devcontainer/devcontainer.json` per repo would give every agent/worktree a reproducible build+test environment definition, independent of what's installed on the founder's Mac; this is the standard mechanism to formalize "run this repo's tests in a known-good container" without requiring local Docker.
- **Synthex** — Could standardize the dev/test environment for the Synthex codebase (and its Railway media worker) so contributors get an identical toolchain (ffmpeg, Node version, etc.) via one committed config rather than ad hoc setup instructions.

## Links & further reading
- [Development Container Specification](https://containers.dev/implementors/spec/)
- [containers.dev — Overview](https://containers.dev/overview.html)
- [VS Code — Developing inside a Container](https://code.visualstudio.com/docs/devcontainers/containers)
