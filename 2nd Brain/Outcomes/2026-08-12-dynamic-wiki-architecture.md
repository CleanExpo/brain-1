---
type: outcome
status: completed-design
created: 2026-08-12
updated: 2026-08-12
component: nexus-dynamic-knowledge-operations
---

# Outcome — Dynamic Wiki architecture and family-bot operating model

## What was done

- Audited the live Second Brain/Wiki architecture and Pi-CEO ingestion, sync, retrieval, linting, scouting, model-routing and context-compaction code.
- Used two independent research specialists for current knowledge-system patterns and X/YouTube/community monitoring.
- Attempted the production Pi-CEO family route; MCP returned 502/circuit-breaker failures and Railway health timed out.
- Ran local Gemma family lenses. CEO, CFO, Scribe, Guardian and Contrarian returned usable assessments. CMO, CTO and Customer Success returned empty outputs after retry, so their deterministic senior-bot contracts were inspected instead of fabricating opinions.
- Created [[../Wiki/nexus-dynamic-knowledge-operations]] with the target architecture, source tiers, agent roster, compact contracts, direct-write gates, 20-move sequence and verification gates.
- Updated the canonical Wiki catalogue.

## Evidence

- Architecture: `Wiki/nexus-dynamic-knowledge-operations.md`
- Current implementation: `/Users/phillmcgurk/Pi-CEO/swarm/wiki_sync.py`, `wiki_ingest.py`, `wiki_query.py`, `sources_watcher.py`, `wiki_lint.py`, `enhancement_scout.py`, `app/server/tao_context_vcc.py`, `swarm/bots/`
- Research summaries: `/Users/phillmcgurk/.hermes/profiles/empire/cache/delegation/subagent-summary-0-20260812_213441_391816.txt` and `subagent-summary-1-20260812_213441_392737.txt`
- External sources and observed dates are listed in the architecture evidence register.

## Still missing

- Live Supabase read-back is verified through Pi-CEO: the new page exists and `wiki_pages` currently exposes only `id`, `title`, `content`, `tags`, `updated_at` and `word_count`. The migration/history audit is still required before adding lineage and freshness fields.
- X collection is not operational; `xurl` is absent and no authenticated canary has passed.
- YouTube monitoring is not proven as an active scheduled collector.
- Pi-CEO’s remote family route is degraded.
- The architecture is proposed, not yet implemented in production code.

## Next action

Run Move 1: inspect the real Supabase schema and migrations, then shape Phase 0–1 into a grill/pitch before implementation. The first code slice should add contracts, hashes and lineage receipts—before adding any external collector.

## Approval boundary

No merge, production deployment, paid X access, credential change, customer contact or external communication was performed or authorised by this design task.
