---
title: "Knip — Find Unused Files, Dependencies and Exports in JavaScript/TypeScript Projects"
slug: knip-unused-dependencies-dead-code
domain: agent-engineering
subtopic: dead-code
source_type: documentation
institution: "Knip (open-source project, maintained by Lars Kappert)"
authors: ["Lars Kappert"]
url: "https://knip.dev/"
published: 2026
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex]
tags: [dead-code, unused-dependencies, static-analysis, javascript, typescript]
status: verified
---

# Knip — Find Unused Files, Dependencies and Exports in JavaScript/TypeScript Projects

> **Source:** Knip project · documentation · [link](https://knip.dev/) · retrieved 2026-07-12
> **Evidence grade:** A1 — official, actively maintained documentation for the tool itself; corroborated by wide production adoption (40M downloads/month, 15,000+ public projects including Adobe, Microsoft, Shopify per the docs).

## Why this matters
Fleet-eng repos accumulate unused files, exports, and orphaned package.json entries over time from iterative agent-driven builds; Knip is a maintained, plugin-rich (150+ framework plugins) tool purpose-built to detect exactly this class of bloat automatically, complementing dependency-update tooling like Renovate.

## Key claims
- **Three detection classes.** Knip finds unused dependencies (listed in package.json but never imported), unused exports (exported but never consumed), and unused files (never referenced from any entry point).
- **Also finds unlisted/unresolved issues.** It flags unlisted dependencies (imported but missing from package.json) and unresolved imports pointing to non-existent paths/modules — catching both bloat and breakage.
- **Concrete cost of unused dependencies.** Per the docs, unused deps can end up in production bundles (size/load-time cost), bloat `node_modules` and install time, slow down linters/bundlers, and add noise to upgrade work.
- **Graph-based analysis.** Knip builds a graph of code usage starting from framework-aware entry points, rather than naive text search, which reduces false positives across monorepos.
- **Low-config by default.** Most projects need zero configuration — Knip auto-detects the tooling in use (Next.js, Vite, Jest, Storybook, GitHub Actions, etc. via 150+ plugins).

## Durable principles (the teaching)
1. Dead code and unused dependencies are not cosmetic — they carry compounding costs in bundle size, install time, tooling speed, and audit/upgrade burden.
2. Effective dead-code detection requires understanding the project's real entry points and framework conventions, not just grepping for imports.
3. Automated "unused code" scanning should run continuously (e.g., in CI) rather than as a one-off cleanup, since agentic/iterative development reintroduces cruft quickly.

## Key quotes (fair use — short)
> "Knip creates a graph of code use and highlights dead code for you to snip." — knip.dev homepage

## Applicability
- **Fleet engineering (multi-repo cleanup)** — Run Knip as a scheduled or pre-merge CI check across fleet repos to catch orphaned files, exports, and package.json entries before they compound — the natural complement to Renovate's version-bump automation.
- **Synthex** — Knip's plugin support for Next.js, Vite, and monorepo tooling maps directly onto Synthex's stack, giving an automatable way to keep the edge/app bundle free of dead exports contributing to bundle bloat.

## Links & further reading
- [Knip — Unused dependencies (TypeScript)](https://knip.dev/typescript/unused-dependencies)
- [Knip — Resolve reported issues](https://knip.dev/guides/handling-issues)
