---
type: wiki
updated: 2026-10-24
sources: [https://www.anthropic.com/research/redesigning-source-control]
---

# Redesigning source control at Anthropic (published 2026-10-13, updated 2026-10-15)

Phill named this article. Source: https://www.anthropic.com/research/redesigning-source-control. Summary in own words.

## The problem

Once Claude wrote code quickly, the slow part moved to tools built for human pace: source control, builds, CI. Merged changes per day went from about 2,500 in May 2026 to over 30,000 by September. The main repository history is close to 100 GB and CI does about 25 million checkouts a day. Git's workarounds (shallow clones, sparse checkouts, hundreds of mirrors, snapshots) got harder to keep running.

## The idea

Git assumes offline, fully copied clones. Nearly all Anthropic clients are agents and jobs that are always online, so that assumption cost them. They built an in-house system called Scion and moved the monorepo in five months with a seven-person team, alongside a review tool (Antique), code search and permissions.

## How it works

- Thin clients, strong server: history, blame, merges and rebases run server side; clients keep a small cache.
- Fetch on demand by asking for the exact trees and blobs missing; objects are immutable so any cache can serve them.
- Cheap, lock-free commits on the server; branches discouraged except main and release.
- API-first: many CI jobs need no checkout at all.
- Tiered caches (per-node daemon, regional cache, authoritative store) with over 99% hit rates; about 200 times less CPU and memory than the old git mirrors; checkouts fell from minutes to seconds and CI gained about 25% CPU capacity.

## Lessons they report

- The engineers' most valuable act was often telling Claude "no" when it broke system constraints or over-built for imagined risks; review moved toward intent.
- Claude rewrote a prototype ingestion pipeline to use 20 times less memory and run 4 times faster while keeping ordering rules.
- Long-running "superfan" agents watch single components' telemetry and catch what fixed alerts miss.
- A global merge queue does not work at agent scale; they rely on post-merge and pre-deploy testing.
- Scion is not for release; the point is to push git platforms toward server-side APIs and better sparse/shallow checkouts.

## What this means for us (opinion, not from the article)

We are a small estate, not a 100 GB monorepo, so nothing to adopt wholesale. The portable ideas: give agents narrow, sparse checkouts (worktrees already do this); prefer API queries (`gh api`) over cloning for history questions; put checking after the merge as well as before; keep humans reviewing intent. See [[opportunities-2026-10-24]] for the one item that touches this.
