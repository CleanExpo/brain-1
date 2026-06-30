---
type: wiki
updated: 2026-06-30
tier: tier-2
tags: [source-ingest, ingested-2026-06-30]
---

# oh-my-codex — Multi-Agent Orchestration Layer (June 2026)

Reference architecture (MCP + agents/skills/prompts) for a Codex CLI orchestration layer, forked into CleanExpo. Codex remains precision-only per [[feedback-anthropic-first]]; this is a pattern reference, not a substrate change.

## oh-my-codex Tech Stack (package.json)

**Source:** `Sources/Completed/github-oh-my-codex-tech-stack.md` — tier-2 — ingested 2026-06-30

**Relevance:** A real multi-agent orchestration layer for Codex CLI (forked into CleanExpo) showing an MCP + agents/skills/prompts architecture and Claude/Gemini ask-hooks — a reference pattern for Pi-CEO's own agentic substrate, though Codex is precision-only per the Anthropic-first mandate.

### Summary
A captured package.json snapshot of oh-my-codex, a "Multi-agent orchestration layer for OpenAI Codex CLI" (v0.11.12, MIT, author Yeachan Heo), clipped from the CleanExpo/oh-my-codex fork on 2026-06-29. It ships an `omx` CLI binary, is an ES-module TypeScript project (Node >=20) with a hybrid Node + Rust build (cargo crate `omx-explore-harness`, plus a "sparkshell" native component). Dependencies are minimal: @iarna/toml, @modelcontextprotocol/sdk ^1.26.0, and zod ^4.3.6; tooling uses Biome for lint and node --test + c8 for coverage. The project bundles agents/, skills/, prompts/, and templates/ directories and includes helper scripts to ask Claude and Gemini (ask:claude / ask:gemini). It enforces coverage gates on "team-critical" code (lines=78, functions=90, branches=70, statements=78).

### Key facts
- name oh-my-codex, version 0.11.12, license MIT, author Yeachan Heo
- Description: Multi-agent orchestration layer for OpenAI Codex CLI; keywords codex, openai, cli, agents, orchestration, multi-agent
- CLI binary: omx -> dist/cli/omx.js; type module; engines node >=20
- Dependencies: @iarna/toml ^2.2.5, @modelcontextprotocol/sdk ^1.26.0, zod ^4.3.6
- Hybrid build: Rust cargo crate omx-explore-harness + sparkshell native (build:full = build + build:explore:release + build:sparkshell)
- Coverage gate team-critical via c8: lines=78, functions=90, branches=70, statements=78
- Lint via @biomejs/biome ^2.4.4; tests via node --test
- Bundled dirs: agents/, skills/, prompts/, templates/, crates/, dist/, src/scripts/
- Helper scripts ask:claude (ask-claude.sh) and ask:gemini (ask-gemini.sh)
- Captured 2026-06-29 from fork CleanExpo/oh-my-codex; upstream repo Yeachan-Heo/oh-my-codex

### Entities
oh-my-codex, OpenAI Codex CLI, CleanExpo, Yeachan Heo, Model Context Protocol SDK, Biome, zod, Rust/cargo, Claude, Gemini, Node.js
