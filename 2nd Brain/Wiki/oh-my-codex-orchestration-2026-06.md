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


## Repo-confirmed facts (ingested 2026-06-30 — from GitHub extraction)

_Source: `Sources/Completed/github-oh-my-codex-*.md` — Tier 2 (vendor's own repo), captured 2026-06-29/30._


### oh-my-codex — CHANGELOG.md (CleanExpo fork of Yeachan-Heo/oh-my-codex)  ·  _CHANGELOG_

oh-my-codex (OMX) is a CLI orchestration layer wrapped around the OpenAI Codex CLI that adds multi-agent "team mode", autonomous "Ralph" loops, consensus planning ("ralplan"), deep-interview requirement intake, and an autonomous research mode. It coordinates parallel Codex workers in isolated git worktrees over tmux/psmux panes, with a HUD, notify-hook auto-nudge system, and fallback watcher for stalled-turn recovery. The changelog (versions 0.7.x through 0.11.12, dated Mar–Apr 2026) is dominated by team-runtime supervision fixes, Windows/cross-platform hardening, and prompt-contract tuning for GPT-5.4-class models. The captured file is a Sources/ import of the upstream repo's CHANGELOG; the source-of-truth repo is CleanExpo/oh-my-codex, a fork of Yeachan-Heo/oh-my-codex.

**Stack:**
- Language: TypeScript (Node CLI, ESM) — dist/ compiled output; Node 20/22 CI matrix
- Native components in Rust: omx-explore-harness + omx-sparkshell binaries (cargo workspace, cargo check --workspace); musl-preferred-over-glibc Linux asset resolution
- Distributed via npm (global install, `omx` bin); release via softprops/action-gh-release
- Wraps OpenAI Codex CLI (e.g. Codex 0.107.0 / 0.114.0 startup behavior); default models gpt-5.4 (DEFAULT_FRONTIER_MODEL) / gpt-5.3-codex-spark, gpt-5.4-mini workers
- Multi-CLI worker support: Codex native subagents, Gemini CLI workers (--approval-mode yolo), Claude bypass; `omx ask <claude|gemini>` advisor
- MCP: centralized stdio MCP lifecycle bootstrap (state, memory, code-intel, trace, team MCP servers); `omx cleanup` for orphaned MCP servers
- Terminal multiplexers: tmux (POSIX) + psmux (Windows); HUD pane rendering
- Integrations: bidirectional Telegram/Discord reply listeners (polling); OpenClaw hook integration; OMX SDK facade
- Dev/test: biome lint, c8@11 coverage, @types/node@25.5.0, node --test, packed-install smoke gate

**Key facts:**
- Upstream author is @Yeachan-Heo; the captured repo field is CleanExpo/oh-my-codex (Phill's GitHub org) — a fork, with all PR/issue links still pointing at the Yeachan-Heo upstream
- Core feature surfaces: team mode (orchestrator/executor lanes, worktree-per-worker), Ralph autonomous loop, ralplan consensus planning, deep-interview intake gate, omx autoresearch (experimental), omx explore/sparkshell read-only native harness, omx exec wrapper, session-history search
- Heavy investment in stall/nudge correctness: notify-hook auto-nudge, fallback watcher cooldowns, leader/worker stale-nudge dedupe — a recurring fix theme across nearly every release
- Cross-platform a constant battle: Windows ESM file:// import fix, psmux, windowsHide flicker reductions, BSD/macOS find/cat incompatibilities, musl vs glibc
- anti-slop / ai-slop-cleaner skill and prompt-guidance XML-contract migration are part of the catalog


### oh-my-codex (OMX) — workflow layer for OpenAI Codex CLI  ·  _README_

OMX (oh-my-codex) is an npm-distributed workflow layer that wraps the OpenAI Codex CLI without replacing it — Codex stays the execution engine while OMX adds stronger default prompts, reusable role keywords, canonical skills, agent teams, HUDs, and durable runtime state. The canonical workflow runs in-session via four skill keywords: $deep-interview (clarify scope), $ralplan (approve plan/tradeoffs), then $team (coordinated parallel execution) or $ralph (persistent completion loop). All project guidance, plans, logs, memory, and mode state persist under a .omx/ directory plus scoped AGENTS.md files. It is an open-source community project (creator Yeachan Heo) captured from the CleanExpo fork; the canonical npm package is oh-my-codex.

**Stack:**
- Language/runtime: Node.js >=20
- Distribution: npm package oh-my-codex (installed with @openai/codex)
- Engine: OpenAI Codex CLI (npm install -g @openai/codex)
- Team runtime backend: tmux (macOS/Linux), psmux on native Windows / tmux on WSL2
- State store: .omx/ directory (plans, logs, memory, mode tracking) + scoped AGENTS.md
- License: MIT
- Operator surfaces: omx setup, omx doctor, omx hud --watch, omx explore, omx sparkshell, omx team
- Integrations doc references OpenClaw / notification gateway

**Key facts:**
- Captured 2026-06-29 from CleanExpo/oh-my-codex fork; upstream is Yeachan-Heo/oh-my-codex
- Recommended launch: npm install -g @openai/codex oh-my-codex; omx setup; omx --madmax --high
- In-session surfaces: $deep-interview, $ralplan, $ralph, $team, /skills
- Known issue: Intel Mac syspolicyd/trustd CPU spike during --madmax --high startup (Gatekeeper); mitigate with xattr -dr com.apple.quarantine
- Built around OpenAI Codex — NOT an Anthropic/Claude tool; tooling for ChatGPT/Codex precision use only per portfolio anthropic-first policy
- Localized README in 15 languages; Discord community
