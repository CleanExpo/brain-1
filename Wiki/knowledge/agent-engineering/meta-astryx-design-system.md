---
title: "Astryx — Meta's agent-first open source design system"
slug: meta-astryx-design-system
domain: agent-engineering
subtopic: design-systems
source_type: documentation
institution: "Meta"
authors: ["Meta"]
url: "https://astryx.atmeta.com/blog/introducing-astryx"
published: 2026-06-18
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [astryx, meta, design-system, mcp, react, stylex, agent-first, open-source]
status: verified
---

# Astryx — Meta's agent-first open source design system

> **Source:** Meta · announcement + repo + agent docs · [announcement](https://astryx.atmeta.com/blog/introducing-astryx) · [repo](https://github.com/facebook/astryx) · [working with AI](https://astryx.atmeta.com/docs/working-with-ai) · retrieved 2026-08-15
> **Evidence grade:** A1 — first-party announcement and source repository.

## Why this matters
Astryx is the first major design system built on the premise that **the primary consumer is an agent, not a human reading docs**. Even if CARSI never adopts Astryx (it is React 19 + StyleX; CARSI is Tailwind 4 + Radix), the *pattern* is directly transferable and is the reason agents stop hallucinating component props.

## Key claims
- Announced **18 June 2026**: "an open source design system that's fully customizable and built for how we build now: by people and the agents working alongside them." Built internally at Meta over eight years, used across **"over 13,000 apps."**
- Explicit rationale: **"Design systems have historically been designed for human consumption but as more code is written by agents, we have to rethink how design systems are structured."**
- `facebook/astryx`, **MIT**, beta (v0.1.6, 15 July 2026). 150+ accessible components, full TypeScript, seven themes, React 19+ and StyleX; documented as compatible with Next.js, Tailwind, Vite and CDN, "no build plugin required."
- **The agent layer — the transferable part** (note: verified present today; secondary coverage dates the CLI + MCP server to ~27 June 2026, so it may be a post-launch addition rather than part of the 18 June release):
  - An MCP server at `https://astryx.atmeta.com/mcp` exposing `search(query)` and `get(name)`, with identical config for Claude Desktop / Cursor / Windsurf / Cline.
  - A CLI designed for agents: `astryx component --list`, `astryx component <Name>`, `astryx template <name> --skeleton`, `astryx docs tokens --dense` (`--dense` = token-optimised output).
  - `npx @astryxdesign/cli init --features agents` generates `.claude/CLAUDE.md`, `.cursorrules` or `AGENTS.md` **from the design system itself**.
  - Every command supports `--json`, returning typed envelopes (`{"type":"component.detail","data":{…}}`) with stable error codes (`ERR_UNKNOWN_COMPONENT`); `astryx manifest --json` self-describes every command, flag, type and response discriminator.
- Traction at one month (22 July 2026): 10.3K GitHub stars, 758 forks, peak #2 on GitHub Trending; 190K `@astryxdesign/core` npm downloads.

## The transferable lesson
**Agents pick correct props when a design system is *queryable* rather than *readable*.** The three cheap moves any codebase can copy without adopting Astryx: (1) a machine-readable component inventory the agent must consult before authoring UI, (2) token-dense docs output rather than prose, (3) generate the agent rule file from the design system rather than hand-maintaining it.

## Related
[[anthropic-claude-design]] · [[agent-skills-open-standard]]
