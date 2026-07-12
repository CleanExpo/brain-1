---
title: "Renovate Docs — Automated Dependency Updates"
slug: renovate-automated-dependency-updates
domain: agent-engineering
subtopic: dependencies
source_type: documentation
institution: "Mend.io (Renovate OSS project)"
authors: ["Renovate maintainers (Mend.io)"]
url: "https://docs.renovatebot.com/"
published: 2026
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex]
tags: [dependency-updates, automation, pull-requests, monorepo, package-managers]
status: verified
---

# Renovate Docs — Automated Dependency Updates

> **Source:** Mend.io (Renovate OSS project) · documentation · [link](https://docs.renovatebot.com/) · retrieved 2026-07-12
> **Evidence grade:** A1 — official, actively maintained vendor documentation for the tool itself; primary source, internally consistent, corroborated by the linked GitHub repository (renovatebot/renovate).

## Why this matters
Fleet-eng and Synthex both run many repos with drifting lockfiles and stale packages; Renovate is the de facto open-source standard for turning "someone eventually bumps versions" into an automated, reviewable PR stream, directly addressing dependency-bloat and staleness at the source.

## Key claims
- **Automated PRs.** Renovate opens pull requests to update dependencies and lock files automatically rather than requiring manual version bumps.
- **Multi-platform, multi-language.** It supports over 90 package managers and works across GitHub, GitLab, Bitbucket, and Azure DevOps.
- **Monorepo-aware.** Renovate finds relevant package files automatically, including in monorepos — relevant to the fleet's multi-repo/multi-package structure.
- **Config-as-code.** Behavior is controlled entirely through a versioned configuration file (`renovate.json`), making update policy auditable and repeatable across repos.
- **Distribution flexibility.** Available as a self-hosted npm package, Docker image, or hosted GitHub App — no forced SaaS lock-in.
- **Deprecation migration.** Can open "replacement PRs" that migrate a deprecated dependency to its community-suggested successor, not just bump versions.

## Durable principles (the teaching)
1. Dependency currency should be a scheduled, automated background process, not a manual audit task — humans review diffs, machines generate them.
2. Update policy (schedule, grouping, auto-merge rules) belongs in version-controlled config, so it is consistent and reviewable across every repo in a fleet.
3. Treating deprecated dependencies as a first-class migration target (not just a "keep it green" version bump) prevents debt from re-accumulating after a nominal update.

## Applicability
- **Fleet engineering (multi-repo cleanup)** — Standardize a single Renovate config (or shared preset) across all fleet repos so dependency staleness is caught and PR'd automatically instead of discovered during an incident or ad hoc audit.
- **Synthex** — Renovate's monorepo package-file detection and grouped-update PRs reduce the manual toil of tracking Synthex's dependency graph across its media-worker/edge/app packages.

## Links & further reading
- [Renovate Docs — How Renovate works](https://docs.renovatebot.com/key-concepts/how-renovate-works/)
- [Renovate Docs — Configuration Options](https://docs.renovatebot.com/configuration-options/)
- [GitHub — renovatebot/renovate](https://github.com/renovatebot/renovate)
