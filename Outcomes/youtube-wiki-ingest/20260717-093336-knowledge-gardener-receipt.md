# YouTube Wiki Knowledge Gardener Receipt — 20260717-093336

Created: 2026-07-17 09:33-09:40 AEST  
Scope: local Obsidian/Wiki updates only; no deploys, PRs, DB/env/secret changes, client comms, billing, public publishing, new vendors, OAuth, or Nango.

## Ingestion verification

- State file: `/Users/phillmcgurk/.hermes/state/nexus_youtube_wiki_ingest.json`
- Manifest: `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260717-093336-manifest.json`
- Records: **12**
- Promoted paths expected: **5**
- Promoted paths existing: **5/5**
- Temporary stage path removed: **PASS** (`/Users/phillmcgurk/2nd-brain/Sources/youtube-intelligence/20260717-093336` absent; state `stage_removed: true`)
- Script compile: **PASS** (`python3 -m py_compile /Users/phillmcgurk/.hermes/scripts/nexus_youtube_wiki_ingest.py`)
- Wiki log ingest entry present: **PASS** (`youtube-wiki-ingest-20260717-093336`)
- Wiki index source reference present: **PASS** (`[[sources/youtube-intelligence-2026-07-17]]`)

## What changed this pass

Updated the current Nexus gap map from the newest evidence bundle:

- `/Users/phillmcgurk/2nd-brain/Wiki/knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16.md`
  - Refreshed evidence handles for YouTube ingest `20260717-093336`, work-discovery `2026-07-17-0921`, Shipit `2026-07-17-0926`, and research-ingest `2026-07-17-0700`.
  - Replaced the prior stale top-5 list with current Nexus topics: Unite-Group dirty command-centre branch containment, GitHub/Actions/Linear credential visibility degradation, Shipit/live-state reconciliation, PR disposition watches, and Unite-Hub source-of-truth drift.
  - Recorded five grounded missing knowledge elements for future wiki/skill expansion.
  - Kept YouTube-derived claims at metadata-only confidence because transcripts failed.

Created this receipt:

- `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260717-093336-knowledge-gardener-receipt.md`

Updated wiki log:

- `/Users/phillmcgurk/2nd-brain/Wiki/log.md`

## Pages/evidence touched or read

- Read: `/Users/phillmcgurk/2nd-brain/Wiki/index.md`
- Read/updated: `/Users/phillmcgurk/2nd-brain/Wiki/log.md`
- Read: `/Users/phillmcgurk/.hermes/state/nexus_youtube_wiki_ingest.json`
- Read: `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260717-093336-manifest.json`
- Read: `/Users/phillmcgurk/2nd-brain/Wiki/sources/youtube-intelligence-2026-07-17.md`
- Read: `/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-07-17-0921.md`
- Read: `/Users/phillmcgurk/2nd-brain/Outcomes/shipit-control/2026-07-17-0926.md`
- Read: `/Users/phillmcgurk/2nd-brain/Outcomes/research-ingest/2026-07-17-0700-digest.md`
- Updated: `/Users/phillmcgurk/2nd-brain/Wiki/knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16.md`
- Created: `/Users/phillmcgurk/2nd-brain/Outcomes/youtube-wiki-ingest/20260717-093336-knowledge-gardener-receipt.md`

## Missing knowledge elements identified

1. Credential-failure triage without secret inspection — GitHub/Linear 401/503 evidence packets and approval-gated repair paths.
2. Shipit vs Work-Discovery reconciliation guard — prevent quiet Shipit ticks from masking live red/blocked discovery signals.
3. Repository authority/source-of-truth doctrine — Unite-Group canonical vs legacy/missing Unite-Hub handling.
4. Dirty-branch containment packet template — branch/head/status evidence, changed-path inventory, and explicit no-stage/no-commit/no-push boundaries.
5. CARSI/RestoreAssist product-source packet pattern — draft-only source packets for ADAS workflow and agentic-insurance findings after reading source articles.

## Blocked or partial items

- YouTube transcripts remain blocked by helper/library API drift: every current record reports `AttributeError: type object 'YouTubeTranscriptApi' has no attribute 'get_transcript'`. The source catalog is metadata-only; no transcript claims were fabricated.
- Safari history was not verified; the source catalog states Safari history was inaccessible from the sandbox.
- GitHub credential/API repair, Linear secret repair, approval queue disposition, PR merge/draft disposition, and Unite-Hub source-of-truth decisions remain human/approval-gated.
- CARSI/RestoreAssist article-level product packets were not promoted because this pass read the digest, not the full source articles; next pass should extract official/source pages first.

## Next gaps

- Fix/update the YouTube transcript helper API usage in a separate safe maintenance task, then rerun ingestion for transcript-grounded summaries.
- Build the credential-failure triage playbook from Pi-Dev-Ops 401/GitHub 503 evidence without reading secrets.
- Write a Shipit/discovery reconciliation note so the control plane cannot report all-clear while discovery has current blocked items.
- Create a repo-authority doctrine note for Unite-Group vs Unite-Hub prompt/path drift.
- Promote CARSI ADAS and Duck Creek/Send research into draft-only product/source packets only after reading the source articles.

## Verification

- `py_compile`: PASS
- State records: 12
- Manifest records: 12
- Promoted files exist: 5/5
- Stage removed: PASS
- Wiki gap map updated: PASS
- Wiki log updated: PASS
- Ad-hoc verifier: PASS (`AD_HOC_VERIFY=PASS`; `run_id=20260717-093336`; `helper_compile=PASS`; `records=12`; `promoted_existing=5/5`; `stage_removed=true`; `gap_map_updated=true`; `log_updated=true`; `scoped_diff_check=PASS`; `verifier_exit=0`; `cleanup_ok=true`)
