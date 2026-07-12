---
title: "Dead Code Shouldn't Exist! How We Removed 28k Lines of Code, One Knip at a Time"
slug: dorfmeister-dead-code-knip-jsnation-2026
domain: agent-engineering
subtopic: dead-code
source_type: video
institution: "JSNation / GitNation"
authors: ["Dominik Dorfmeister"]
url: "https://www.youtube.com/watch?v=B5EQHjtfudY"
published: 2026
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [dead-code, knip, dependency-bloat, case-study, conference-talk]
status: verified
---

# Dead Code Shouldn't Exist! How We Removed 28k Lines of Code, One Knip at a Time

> **Source:** JSNation / GitNation · video (conference talk) · [link](https://www.youtube.com/watch?v=B5EQHjtfudY) · retrieved 2026-07-12
> **Evidence grade:** B2 — usually reliable named speaker (Sentry engineer, TanStack Query core maintainer) presenting a real production case study at a named, verifiable conference (JSNation 2026, June 11 2026); single-source practitioner account, not independently audited, hence not A-grade.

## Why this matters
This is a concrete, real-world (not theoretical) production case of removing 28,000 lines of dead code at Sentry using Knip, giving the fleet-eng cleanup effort a proof-of-outcome reference and practical gotchas (e.g., dynamic `require.context` imports, human-review balance) rather than just tool docs.

## Key claims
- **28k lines removed.** Dorfmeister's team at Sentry used Knip to strip approximately 28,000 lines of unused code from their frontend codebase.
- **TypeScript alone is insufficient.** The talk highlights TypeScript's limitations in cross-module unused-code analysis — the compiler doesn't reliably catch cross-file dead exports, which is why a dedicated tool (Knip) was needed.
- **Dynamic imports are the hard edge case.** Patterns like `require.context` (webpack dynamic imports) break static analysis and require manual handling/allowlisting.
- **Automation needs a human-review layer.** The team balanced automated Knip output with human review before deleting code, rather than auto-deleting on tool signal alone.
- **Unused code has a real cost — especially now.** The talk frames dead code as an accelerating maintenance liability in an AI-assisted development environment, where agents can multiply cruft faster than humans review it.

## Durable principles (the teaching)
1. Static-typing alone (TypeScript) does not substitute for dedicated dead-code/unused-export analysis across module boundaries.
2. Dynamic import patterns are the recurring blind spot for automated dead-code tools and need an explicit handling strategy, not silent false-negatives.
3. Large-scale dead-code removal is safe and durable when automation surfaces candidates but a human gate confirms deletion — pure automation risks removing live-but-hard-to-trace code paths.

## Key quotes (fair use — short)
> "Unused code has a real cost." — talk description (GitNation), on the maintenance burden in an AI-assisted development environment

## Applicability
- **Fleet engineering (multi-repo cleanup)** — Direct precedent: run Knip fleet-wide, expect dynamic-import edge cases to need manual allowlisting, and gate deletions behind human review rather than auto-merge, matching the merge-gate discipline already used across the estate.
- **Synthex** — Synthex's webpack/edge bundle work (crypto stubbing, edge breaks caught only in local builds) means dynamic-import blind spots called out in this talk are directly relevant before trusting Knip output there.

## Links & further reading
- [GitNation — talk page](https://gitnation.com/contents/dead-code-shouldnt-exist-how-we-removed-28k-lines-of-code-one-knip-at-a-time)
- [Knip — official docs](https://knip.dev/)
