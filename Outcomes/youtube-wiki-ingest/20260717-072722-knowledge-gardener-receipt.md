# YouTube Wiki Knowledge Gardener Receipt — 20260717-072722

Created: 2026-07-17 07:27 AEST  
Scope: local Obsidian/Wiki updates only; no deploys, PRs, DB/env/secret changes, client comms, billing, public publishing, new vendors, OAuth, or Nango.

## Ingestion verification

- State file: `/Users/phillmcgurk/.hermes/state/nexus_youtube_wiki_ingest.json`
- Manifest: `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260717-072722-manifest.json`
- Records: **12**
- Promoted paths expected: **5**
- Promoted paths existing: **5/5**
- Temporary stage path removed: **PASS** (`/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260717-072722` absent; state `stage_removed: true`)
- Script compile: **PASS** (`python3 -m py_compile /Users/phillmcgurk/.hermes/scripts/nexus_youtube_wiki_ingest.py`)
- Wiki log ingest entry present: **PASS** (`2026-07-17 | ingest | sources/youtube-intelligence-2026-07-17.md + 4 knowledge pages | youtube-wiki-ingest-20260717-072722...`)
- Wiki index source reference present: **PASS** (`[[sources/youtube-intelligence-2026-07-17]]`)

## What changed this pass

Updated the Nexus gap map to reflect the newest run evidence:

- `/Users/phillmcgurk/2nd-brain/Wiki/knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16.md`
  - Added latest evidence pass for run `20260717-072722`.
  - Replaced stale/no-source capture section with current source handles.
  - Refreshed top 5 Nexus topics from `Outcomes/work-discovery/2026-07-17-0715.md`, `Outcomes/shipit-control/2026-07-17-0720.md`, and `Outcomes/research-ingest/2026-07-17-0700-digest.md`.
  - Added 5 missing knowledge elements for future wiki/skill expansion.

Created this receipt:

- `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260717-072722-knowledge-gardener-receipt.md`

## Pages/evidence touched or read

- Read: `/Users/phillmcgurk/2nd-brain/Wiki/index.md`
- Read: `/Users/phillmcgurk/2nd-brain/Wiki/log.md`
- Read: `/Users/phillmcgurk/2nd-brain/Wiki/sources/youtube-intelligence-2026-07-17.md`
- Read: `/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-07-17-0715.md`
- Read: `/Users/phillmcgurk/2nd-brain/Outcomes/shipit-control/2026-07-17-0720.md`
- Read: `/Users/phillmcgurk/2nd-brain/Outcomes/research-ingest/2026-07-17-0700-digest.md`
- Read: `/Users/phillmcgurk/2nd-brain/Outcomes/research-ingest/2026-07-17-0659-scan.md`
- Updated: `/Users/phillmcgurk/2nd-brain/Wiki/knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16.md`
- Created: `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260717-072722-knowledge-gardener-receipt.md`

## Missing knowledge elements identified

1. Credential-failure triage without secret inspection — GitHub/Linear 401 evidence packets and approval-gated repair paths.
2. Shipit vs Work-Discovery status reconciliation — prevent quiet Shipit ticks from masking live red/blocked discovery signals.
3. Unite-Hub authority/source-of-truth doctrine — handling wound-down repos, local non-git paths, GitHub 404s, and prompt/list drift.
4. Generated-output containment for the 2nd-brain — append-only queue/report hygiene and local artifact boundaries.
5. CARSI ADAS / agentic-insurance product-source packet — grounded draft evidence for Mobile Tech RX Connected ADAS Workflow and Duck Creek/Send agentic solution.

## Blocked or partial items

- YouTube transcripts are still blocked by helper/library API drift: every current record reports `AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`. The current source catalog is metadata-only; no transcript claims were fabricated.
- Safari history was not verified; source catalog states Safari history was inaccessible from the sandbox.
- Pi-Dev-Ops Linear Evidence Audit 401 repair remains approval/credential-gated; no secret/API key inspection or rotation was performed.
- Stale approvals and Unite-Hub authority mismatch remain human-decision blocked.
- No new university/Wikipedia/official-doc expansions were added this pass because current accessible evidence was sufficient for a gap-map refresh but not enough for new evergreen source pages.

## Next gaps

- Fix or update the YouTube transcript helper/API usage in a separate safe maintenance task, then rerun ingestion to promote transcript-grounded summaries.
- Build the credential-failure triage playbook from the Pi-Dev-Ops 401 evidence without reading secrets.
- Write a Shipit/discovery reconciliation note so the control plane cannot report all-clear while current discovery has blocked items.
- Promote CARSI ADAS and Duck Creek/Send research into draft-only product/source packets after reading the source notes/articles.

## Verification

- `py_compile`: PASS
- State records: 12
- Promoted files exist: 5/5
- Stage removed: PASS
- Ad-hoc verifier: PASS (`AD_HOC_VERIFY=PASS`; `run_id=20260717-072722`; `records=12`; `promoted_existing=5/5`; `stage_removed=true`; `scoped_diff_check=PASS`; `verifier_exit=0`; `cleanup_ok=true`)
