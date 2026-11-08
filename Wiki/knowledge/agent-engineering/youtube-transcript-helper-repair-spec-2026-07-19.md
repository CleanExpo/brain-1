---
title: YouTube Transcript Helper Repair Spec 2026-07-19
created: 2026-07-19
updated: 2026-07-19
type: query
tags: [agent-engineering, youtube, automation, nexus]
sources:
  - sources/youtube-intelligence-2026-07-19.md
  - ../../Outcomes/youtube-wiki-ingest/20260719-021856-manifest.json
  - ../../Outcomes/work-discovery/2026-07-19-0124.md
  - ../../Outcomes/youtube-wiki-ingest/20260719-032404-manifest.json
  - ../../Outcomes/work-discovery/2026-07-19-0246.md
  - ../../Outcomes/youtube-wiki-ingest/20260719-042913-manifest.json
  - knowledge/agent-engineering/youtube-transcript-helper-api-drift-2026-07-17.md
confidence: high
---

# YouTube Transcript Helper Repair Spec — 2026-07-19

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Evidence

The 02:18 YouTube/wiki ingestion run (`20260719-021856`) promoted 12 Chrome-history YouTube metadata records into [[sources/youtube-intelligence-2026-07-19]] and five wiki paths, then removed temporary source staging. The manifest records `record_count=12`, `promoted_paths=5`, and all current records have `transcript_chars=0` with the same failure class:

> `AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`

Work-discovery `nexus-work-discovery-2026-07-19-0124` ranks **Knowledge Gardener transcript-helper repair spec after PASS receipt** as the top non-mutating action (`nwd-20260719-0124-001`, priority `121`, L2). It explicitly frames the next action as report/spec only: no OAuth, browser credential entry, Nango, new vendor/account, transcript fabrication, publishing, cron change, Google/env mutation, or external comms.

The 03:24 run (`20260719-032404`) reproduced the same helper/library drift cleanly: `records=12`, `promoted_paths=5`, `stage_removed=true`, and all 12 manifest records are metadata-only with `transcript_chars=0` and the same `YouTubeTranscriptApi.get_transcript` `AttributeError`. Work-discovery `nexus-work-discovery-2026-07-19-0246` keeps the repair acceptance pack as the highest-ranked current lane (`nwd-20260719-0246-001`, priority `121`, L2) while preserving the same non-mutating boundary.

The 04:29 run (`20260719-042913`) again promoted `12` Chrome-history YouTube metadata records, removed temporary staging, and recorded `transcript_chars=0` plus the same `AttributeError` for every record. This further confirms a persistent helper/library API drift blocker rather than a one-off video availability issue.

## Problem statement

The ingestion pipeline is structurally healthy enough to preserve metadata and wiki surfaces, but currently cannot create transcript-grounded synthesis because the installed `youtube_transcript_api` interface no longer exposes the helper method the script calls. This is a helper/library API drift problem, not evidence that the individual videos lack transcripts.

## Repair lane scope

Allowed in a future approved script-repair lane:

1. Compile and inspect `/Users/phillmcgurk/.hermes/scripts/nexus_youtube_wiki_ingest.py` for the transcript fetch call site.
2. Adapt the helper to the installed `youtube_transcript_api` API (`fetch`/`list`) or pin the dependency only if tested and safer.
3. Add a small fixture/live-safe transcript fetch check that proves non-empty transcript extraction for at least one accessible video.
4. Preserve metadata-only fallback behaviour for videos without accessible transcripts.
5. Preserve manifest fields: `transcript_status`, `transcript_chars`, `sha256`, stage path, promoted paths, and `stage_removed=true`.

Not allowed without separate operator approval: Google password entry, new OAuth/account/vendor setup, Nango, credential/secret inspection, cron mutation, public publishing, repo deploys, provider/env mutation, fabricated transcripts, or bulk browser-account actions.

## Acceptance checks

- `python3 -m py_compile /Users/phillmcgurk/.hermes/scripts/nexus_youtube_wiki_ingest.py` passes.
- A controlled transcript fetch through the repaired helper returns `transcript_chars > 0` for an accessible video.
- A negative/failure case still writes explicit metadata-only status instead of failing the whole run.
- A full ingestion run writes a manifest with `records > 0`, `promoted_paths` that exist, `stage_removed=true`, and no remaining temporary staging directory.
- The resulting source catalog distinguishes transcript-grounded summaries from metadata-only interest signals.

## Missing knowledge elements connected to current Nexus work

1. **Transcript-helper repair spec** — this page; top-ranked current work-discovery gap because YouTube intelligence is stuck at metadata-only.
2. **Provider-status red packet separation** — keep Pi-Dev-Ops Vercel blocked, Unite-Group sandbox Vercel failed, and green production/Railway evidence separate in [[pi-devops-and-unite-group-vercel-red-status-evidence-2026-07-18]].
3. **Deploy waiting approval gate** — Synthex Deploy Production remains waiting and must not be inferred from green PR/Vercel status; see [[synthex-deploy-waiting-release-gate-2026-07-18]].
4. **Local-only compliance assessment scope** — CISA ICS local assessment is approved only for local notes/receipts, not client/public/remediation action; see [[cisa-ics-local-assessment-approval-gate-2026-07-18]].
5. **Cited-content draft intake** — CARSI/RestoreAssist Gulf attacks source is ready for draft prep but remains publication/client-facing gated; see [[knowledge/business/carsi-restoreassist-gulf-attacks-content-intake-2026-07-19]].

## Cross-links

[[youtube-transcript-helper-api-drift-2026-07-17]] · [[sources/youtube-intelligence-2026-07-19]] · [[nexus-top-5-project-gap-research-2026-07-16]] · [[shipit-work-discovery-reconciliation-2026-07-17]]
