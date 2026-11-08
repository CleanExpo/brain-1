---
title: YouTube Transcript Helper API Drift 2026-07-17
created: 2026-07-17
updated: 2026-07-19
type: query
tags: [agent-engineering, youtube, nexus, automation]
sources:
  - sources/youtube-intelligence-2026-07-17.md
  - sources/youtube-intelligence-2026-07-19.md
  - ../../Outcomes/youtube-wiki-ingest/20260717-180043-manifest.json
  - ../../Outcomes/youtube-wiki-ingest/20260719-011150-manifest.json
  - ../../.hermes/state/nexus_youtube_wiki_ingest.json
confidence: high
---

# YouTube Transcript Helper API Drift — 2026-07-17

## Evidence
The 18:00 YouTube/wiki ingest captured 12 Chrome-history YouTube records and promoted them into [[sources/youtube-intelligence-2026-07-17]], but every record has the same transcript failure:

> `AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`

Local verification after the run compiled `/Users/phillmcgurk/.hermes/scripts/nexus_youtube_wiki_ingest.py`, confirmed `records=12`, `stage_removed=true`, all promoted paths exist, and the temporary staging directory no longer exists. It also introspected the installed `youtube_transcript_api` package and found the public methods on `YouTubeTranscriptApi` are `fetch` and `list`, while `get_transcript` is absent.

## 2026-07-18 recurrence
The 04:44 run (`20260718-044433`) again captured 12 Chrome-history YouTube records and every record had `transcript_chars=0` with the same `AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`. The manifest and state still verify promotion succeeded (`records=12`, all promoted paths exist, `stage_removed=true`), so this remains a helper/library API drift blocker rather than a content-specific transcript absence finding.

The 07:57 run (`20260718-075758`) repeated the same pattern: 12 Chrome-history YouTube metadata records were promoted to [[sources/youtube-intelligence-2026-07-18]], every transcript status carried the same `get_transcript` AttributeError, and the manifest/state preserved `stage_removed=true`. Treat the titles as interest/gap signals only: Kimi/Fable/Sol/Codex/Claude Code/second-brain/IICRC topics are not detailed evidence until transcript extraction is repaired or official/source documentation is read.

The 10:07 run (`20260718-100712`) again verified the same failure class: 12 Chrome-history records were promoted, all 12 have `transcript_chars=0`, the manifest records `stage_removed=true`, and the state file points to `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260718-100712-manifest.json`. This confirms the blocker is still helper/library API drift during this gardener tick; no video-specific transcript claims were promoted.

The 14:25 run (`20260718-142536`) repeated the same failure class and cleanup success: 12 Chrome-history records, all metadata-only with `transcript_chars=0`, manifest `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260718-142536-manifest.json`, state `records=12`, and `stage_removed=true`. A focused live check also confirmed `/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260718-142536` was absent and the ingestion helper still compiles. Continue to treat current YouTube titles as triage/source-intake leads only.

The 15:29 run (`20260718-152944`) repeated the same failure class and cleanup success: 12 Chrome-history records were promoted to [[sources/youtube-intelligence-2026-07-18]], all 12 are metadata-only with `transcript_chars=0`, the manifest is `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260718-152944-manifest.json`, the state file records `records=12`, and live verification confirmed `/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260718-152944` is absent. Continue to treat current titles — Kimi K3, Fable/Sol, Claude Code prompting, Codex, cloud agents, Australian AI framework, IICRC scope-of-works, and second-brain videos — as metadata-only leads until transcript extraction or official evidence is recovered. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

The 16:33 run (`20260718-163352`) again preserved the same safe degraded posture: state and manifest both record `records=12`, all current records are metadata-only with `transcript_chars=0` and the same `YouTubeTranscriptApi.get_transcript` AttributeError, promoted paths include [[sources/youtube-intelligence-2026-07-18]], and the temporary staging path `/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260718-163352` is recorded as removed. Do not treat the new Kimi K3 / Fable+Sol / Claude Code / Codex / cloud agents / Australian AI-framework / IICRC scope-of-works / second-brain titles as factual source evidence until transcript repair or official documentation verifies them. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

The 18:43 run (`20260718-184310`) repeated the same helper drift class: state and manifest record `records=12`, promoted paths count `5`, and all 12 current records are metadata-only with `transcript_chars=0` because `YouTubeTranscriptApi.get_transcript` is absent. Temporary staging `/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260718-184310` was removed after promotion. Current video titles are useful as interest/gap leads only — Kimi K3, Fable/Sol, Claude Code prompting, Codex, cloud agents, Australian AI framework, IICRC scope-of-works, and second-brain system content must not become transcript-derived claims until the helper is repaired or official evidence is read. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

The 19:47 run (`20260718-194718`) repeated the same helper drift class: state and manifest record `records=12`, promoted paths count `5`, and all 12 current records are metadata-only with `transcript_chars=0` because `YouTubeTranscriptApi.get_transcript` is absent. Temporary staging `/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260718-194718` was removed after promotion. Current video titles remain interest/gap leads only — Kimi K3, Fable/Sol, Claude Code prompting, Codex, cloud agents, Australian AI framework, IICRC scope-of-works, and second-brain system content must not become transcript-derived claims until the helper is repaired or official evidence is read. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

The 23:00 run (`20260718-230036`) repeated the same helper drift class and cleanup success: state and manifest record `records=12`, promoted paths count `5`, all 12 current records are metadata-only with `transcript_chars=0`, and every transcript status reports `AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`. Temporary staging `/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260718-230036` is absent after promotion. The current titles remain source-intake leads only, not transcript-derived evidence. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

The 01:11 run (`20260719-011150`) repeated the same helper drift class and cleanup success: state and manifest record `records=12`, promoted paths count `5`, all 12 current records are metadata-only with `transcript_chars=0`, and every transcript status reports `AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`. Temporary staging `/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260719-011150` is absent after promotion. Current titles — Kimi K3, Fable/Sol, Claude Code prompting, Codex, cloud agents, Australian AI framework, Anthropic rate limits, Agentic Coding School, IICRC scope-of-works, and second-brain systems — remain source-intake leads only, not transcript-derived evidence. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

The 02:18 run (`20260719-021856`) repeated the same helper drift class and cleanup success: state and manifest record `records=12`, promoted paths count `5`, all 12 current records are metadata-only with `transcript_chars=0`, and every transcript status reports `AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`. Temporary staging `/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260719-021856` is absent after promotion. Work-discovery `nexus-work-discovery-2026-07-19-0124` now ranks the separate [[youtube-transcript-helper-repair-spec-2026-07-19]] as the top report-only next lane; do not convert the current title list into transcript-derived claims until that repair is tested. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Interpretation
This is helper/library API drift, not evidence that the individual videos lack transcripts. The safe knowledge posture is:

1. Preserve metadata-only source entries and manifests.
2. Do not fabricate video-specific summaries, tactics, or timestamps.
3. Keep existing same-day transcript-grounded manifests/pages if present; do not degrade them with weaker metadata-only entries.
4. Schedule a focused script repair outside gardener mode: update transcript fetch logic to the installed library API or pin the dependency to the helper's expected API after testing.
5. After repair, re-run ingestion and only then promote transcript-derived synthesis.

## Nexus relevance
This protects the operating brain from learning false claims from title-only YouTube metadata. It directly supports [[knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16]] and the broader local-first ingestion rule: metadata can identify interests and gaps, but it cannot support detailed claims without transcript, official docs, or other grounded sources.

## Next repair acceptance checks
- Script compiles with `py_compile`.
- A fixture or live-safe video fetch proves non-empty transcript extraction through the installed API.
- Metadata-only fallback still works when transcript fetch fails.
- Manifest keeps `transcript_status` and `transcript_chars` explicit per video.
- Temporary source staging is removed after promotion.

## Cross-links
[[sources/youtube-intelligence-2026-07-17]] · [[knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16]] · [[knowledge/agent-engineering/shipit-work-discovery-reconciliation-2026-07-17]]
