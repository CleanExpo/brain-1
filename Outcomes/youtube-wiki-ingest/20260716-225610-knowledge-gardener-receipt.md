# Nexus YouTube Wiki Knowledge Gardener Receipt — 20260716-225610

## Scope
- Mode: bounded local-first knowledge gardening pass.
- Safety boundary: local Obsidian/Wiki + Outcomes writes only. No cron mutation, deploy, PR merge, production DB/env change, credential inspection, billing, client comms, public publishing, new vendor/account, OAuth, or Nango use.
- Primary evidence: `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260716-225610-manifest.json`, `/Users/phillmcgurk/.hermes/state/nexus_youtube_wiki_ingest.json`, latest Nexus work-discovery/Shipit/research-ingest reports.

## Ingestion verification
- Script compile: PASS (`/Users/phillmcgurk/.hermes/scripts/nexus_youtube_wiki_ingest.py`).
- State run id: `20260716-225610`.
- Records promoted: 12.
- Manifest: `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260716-225610-manifest.json`.
- Promoted page count: 5/5 existed on read-back.
- Temporary staging path removed: PASS (`/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260716-225610` did not exist; state `stage_removed: true`).
- Wiki index reference: PASS — `Wiki/index.md` references `[[sources/youtube-intelligence-2026-07-16]]`.
- Wiki log reference: PASS — `Wiki/log.md` includes the `youtube-wiki-ingest-20260716-225610` entry.

## Pages touched
| Path | Action | Notes |
|---|---:|---|
| `/Users/phillmcgurk/2nd-brain/Wiki/sources/youtube-intelligence-2026-07-16.md` | verified | 12 Chrome-history YouTube metadata records; transcript text unavailable. |
| `/Users/phillmcgurk/2nd-brain/Wiki/knowledge/ai-llm/youtube-history-ai-agent-signals-2026-07-16.md` | verified | AI/agent/second-brain signal page exists. |
| `/Users/phillmcgurk/2nd-brain/Wiki/knowledge/video-editing/viral-video-production-youtube-research-2026-07-16.md` | verified | Video-production gap page exists. |
| `/Users/phillmcgurk/2nd-brain/Wiki/knowledge/remediation-restoration/professional-carpet-cleaning-youtube-research-2026-07-16.md` | verified | CARSI/professional carpet-cleaning gap page exists. |
| `/Users/phillmcgurk/2nd-brain/Wiki/knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16.md` | updated | Refreshed from work-discovery 22:52, Shipit 21:19, and research-ingest 22:15 evidence. |
| `/Users/phillmcgurk/2nd-brain/Wiki/log.md` | updated | Added this knowledge-gardener update entry. |
| `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260716-225610-knowledge-gardener-receipt.md` | created | This receipt. |

## Missing knowledge elements identified
1. **Pipeline smoke failure evidence packet template** — grounded in Pi-Dev-Ops Pipeline Smoke (E2E) run `29498526623` / job `87621257585` from work-discovery 22:52.
2. **Live-evidence precedence rule for Shipit/Nexus** — grounded in the mismatch between Shipit 21:19 (`gh` missing / older Pi evidence) and work-discovery 22:52 (`gh version 2.92.0` / fresher Pi evidence).
3. **Repo authority registry** — grounded in Unite-Hub local path missing + GitHub Not Found, with Unite-Group `apps/web` as canonical after wind-down.
4. **Approval-gated security/config repair playbooks** — grounded in RestoreAssist Supabase advisor, Deepsec, Synthex Codecov/config, and draft PR disposition blockers.
5. **Research-ingest promotion rubric** — grounded in research-ingest 22:15: 114 candidates, 7 source notes, 7 queue records; useful items should become wiki syntheses/content drafts/tasks only after adoption decisions.

## Blocked / partial items
- YouTube transcripts were unavailable for all 12 current records due the transcript helper/API failure reported in the manifest (`AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`). Claims from the videos remain metadata-only.
- Safari history was not scanned; catalog says it was inaccessible from the sandbox.
- No security/config repair, GitHub label, env, provider, workflow rerun, PR, deploy, or cron mutation was attempted because those are outside this gardener lane and/or require explicit operator approval.
- University/Wikipedia expansion page includes several `fetch_error:HTTPError` sources; these remain partial and should be retried later rather than treated as verified source content.

## Next gaps for the knowledge library
- Convert the five missing elements above into reusable wiki/skill pages once another pass has enough official docs or primary evidence.
- Fix or replace the YouTube transcript helper before treating future video ingests as transcript-grounded.
- Promote research-ingest source notes through a local approval/adoption rubric; do not publish externally.
- Keep raw source staging temporary; manifests and synthesis pages are the durable artifacts.

## Counts
- Records in current manifest/state: 12.
- Promoted wiki paths verified: 5.
- Wiki pages updated by gardener: 1.
- Wiki log entries appended by gardener: 1.
- Local receipt files created: 1.
- External/public actions: 0.
