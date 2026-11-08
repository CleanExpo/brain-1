---
title: Nexus 08:52 YouTube Agent-Infrastructure Source Intake 2026-07-19
created: 2026-07-19
updated: 2026-07-19
type: query
tags: [agent-engineering, nexus, youtube, control-plane]
sources:
  - ../../Outcomes/youtube-wiki-ingest/20260719-085248-manifest.json
  - sources/youtube-intelligence-2026-07-19.md
  - ../../Outcomes/work-discovery/2026-07-19-0743.md
  - ../../Outcomes/shipit-control/2026-07-19-0748.md
  - ../../Outcomes/research-ingest/2026-07-19-0733-scan.md
confidence: medium
---

# Nexus 08:52 YouTube Agent-Infrastructure Source Intake — 2026-07-19

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Evidence bundle

- YouTube/wiki ingest `20260719-085248` captured `12` Chrome-history YouTube metadata records and promoted them into [[sources/youtube-intelligence-2026-07-19]] plus the configured synthesis pages. Temporary staging was removed and the durable manifest is preserved at `Outcomes/youtube-wiki-ingest/20260719-085248-manifest.json`.
- The full record set is still metadata-only: every video reports `transcript unavailable: AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`, so this note records source-intake/routing signal only and does not claim transcript-grounded findings.
- The newest accessible Nexus work-discovery evidence for this gardener pass is `2026-07-19-0743`; it reported `17` candidates and ranked RestoreAssist pilot canary, Pi-Dev-Ops Vercel blocked, RestoreAssist dirty workspace, Pi Linear Evidence Audit, and Pi Pipeline Smoke as the top five.
- Shipit/control `2026-07-19 07:48` was quiet (`DONE/BLOCKED/NEED APPROVAL/Next 3` all None), so the work-discovery packet remains fresher and more specific for blocker routing.
- Research ingest `2026-07-19 07:33` collected `112` candidates, wrote `0` source notes/queue rows, and hit an arXiv timeout for water-damage restoration. This is a source-health caveat, not a proof that restoration research is exhausted.

## Source-intake signals from the 08:52 manifest

1. **Hermes/mobile-agent operations** — `Run Hermes Agent From Your iPhone` is relevant to existing Hermes/Nexus remote-control and unattended operations patterns, but needs transcript repair or manual review before becoming a durable implementation guide. Cross-check with [[youtube-transcript-helper-repair-spec-2026-07-19]] and [[nexus-0743-current-work-discovery-gap-refresh-2026-07-19]].
2. **Agentic coding model-routing watchlist** — Kimi K3, Fable + Sol, Anthropic prompt tricks, Codex, cloud agents, and rate-limit videos are all model/tool-routing leads. Keep them as low-confidence metadata leads until verified against official model/provider docs; do not mutate providers or routing from video titles alone. See [[agentic-coding-model-routing-watchlist-2026-07-18]].
3. **Personal-assistant / second-brain systems** — `How I Turned Claude Into My Personal Assistant` maps to Phill's local Obsidian/Hermes operating-brain work, but should be translated into existing in-house infrastructure only. No new OAuth/account/vendor/Nango connector should be introduced. See [[second-brain-agent-system-source-intake-2026-07-18]].
4. **AI policy/regulatory awareness** — the Albanese AI-framework video is a potential Australian AI-governance lead for CARSI/RestoreAssist/Synthex risk notes, but requires official government/framework sources before any business claim is saved as fact.
5. **RestoreAssist scope-of-works AI** — `AI Can't Write an IICRC Scope of Works? Watch This.` is directly relevant to RestoreAssist scope-generation research, but remains metadata-only until transcript repair or official/IICRC source corroboration. See [[ai-restoration-scope-of-works-source-intake-2026-07-18]].

## Current missing knowledge elements connected to Nexus work

1. **Transcript helper repair acceptance evidence** — The ingestion pipeline still preserves metadata but cannot fetch transcripts. Missing element: a local repair note/test proving at least one `transcript_chars > 0` while retaining metadata-only fallback and staging cleanup.
2. **RestoreAssist pilot canary tsconfig/Vitest evidence packet** — Work-discovery keeps run `29651836006` as highest-priority failed canary while production smoke/Vercel are green. Missing element: a report-only spec that separates canary failure from production-health closure.
3. **Pi-Dev-Ops provider-vs-CI split** — Pi main Vercel deployment remains blocked while Railway and later scheduled runs are green; Linear Evidence Audit and Pipeline Smoke remain distinct failed-run packets. Missing element: one decision map that keeps provider approval, audit repair, and smoke E2E repair separate.
4. **Local workspace-drift disposition map** — RestoreAssist (`1225` dirty entries), Pi-Dev-Ops (behind/dirty), Unite-Group (feature branch ahead/behind dirty), and Synthex (behind clean) still need operator disposition before any cleanup/sync.
5. **Official-docs / source-of-truth authority split** — Unite-Group official-docs PR-permission failure, weekly material-change evidence failure, Unite-Hub 404/missing local path, and sandbox Vercel failure remain separate approval-gated lanes.

## Blocked / do-not-cross lines

- Chrome YouTube history was used only because the scheduled job explicitly requested YouTube history ingestion. Safari history was not scanned.
- No Google password entry, secret/API-key inspection, provider/env/DB/billing mutation, deploy, PR merge, branch/commit/push, client comms, public publishing, new vendor/account/OAuth, or Nango use occurred.
- Video-title intelligence remains metadata-only until transcript repair or official documentation corroborates the claim.

## Cross-links

[[knowledge/agent-engineering/_domain]] · [[youtube-transcript-helper-repair-spec-2026-07-19]] · [[nexus-0743-current-work-discovery-gap-refresh-2026-07-19]] · [[daily-brief-freshness-correction-gate-2026-07-18]] · [[local-workspace-drift-containment-2026-07-18]]
