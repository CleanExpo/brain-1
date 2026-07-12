# Design — Academy: Brain-1 evergreen knowledge layer

**Date:** 2026-07-12
**Status:** Approved (founder confirmed all 4 kickoff decisions)
**Repo:** `~/2nd-brain` → `CleanExpo/brain-1`

## Problem
Brain-1 has a strong *Signals* layer (`Wiki/sources/`) — perishable daily news classified
by brand — but no *evergreen curriculum* layer. The founder wants a highly advanced "2nd
brain" that pulls the best university lectures (Stanford, Harvard, Oxford, Adelaide, Monash…),
papers, studies, whitepapers, and talks across 9 domains, so we can **self-learn** and
**ground/train our LLMs** (RestoreAssist, CARSI, Synthex, Nexus).

## Decision record (founder, 2026-07-12)
1. **Home** — inside Brain-1 as a new `Wiki/knowledge/` tree (reuse corpus + wiki-ingest/query + git backup).
2. **First cluster** — Restoration + Indoor-Environmental + Cleaning-chemistry (feeds RA + CARSI, highest ROI).
3. **Capture mode** — evidence-graded structured notes (claims + principles + short fair-use quotes + link). No wholesale copyright dumps.
4. **Kickoff depth** — curated gold seed (~6–12 canonical sources per sub-domain), quality-first.

## Architecture
- **Taxonomy:** 9 domains under `Wiki/knowledge/`; `remediation-restoration/` splits into
  `water-damage` `fire-smoke` `mould` `biohazard` `crime-scene-trauma`.
- **Unit:** one markdown page per source (`_TEMPLATE.md`): YAML frontmatter (source meta +
  `evidence_grade` Admiralty/NATO + `grounds` = which LLMs) → key claims (citation-anchored)
  → durable principles → short fair-use quotes → applicability → links.
- **Index:** `Wiki/knowledge/index.md` (Academy page map); also surfaced in the main `Wiki/index.md`.
- **Corpus:** each page chunked into the existing Gemini grounding corpus via `wiki-ingest`
  = the practical meaning of "train our LLMs" (RAG grounding). Optional later: JSONL fine-tune export.

## Pipeline
`deep-research`/`storm` (grounded briefings) → `analyst` (evidence grade) → `wiki-ingest`
(write page + update index + push to corpus) → `wiki-query` (retrieval-first). Source discovery
via WebSearch/WebFetch/exa. YouTube lectures → transcript/metadata → distil to principles.

## Quality bar
Cite-or-cut · evidence-graded · AU-localised where relevant · **no COACH8** · CARSI content
framed Australian-produced (never claims IICRC designation without founder-confirmed approval).

## Rollout
- **Phase 0 (now):** scaffold + templates + gold-seed ingest of first cluster (6 parallel research agents).
- **Phase 1 tail:** property-durability.
- **Phase 2:** business / selling / marketing / branding (feeds Synthex + Nexus).
- **Phase 3:** ai-llm (feeds fleet engineering).
- **Ongoing:** scheduled ingest loop widens each domain; `wiki-query` cache-hit before external calls.

## Non-goals
- Not a second brain beside Brain-1 (one brain, two layers).
- Not a verbatim archive of copyrighted material.
- Not the daily news pipeline (that stays in `Wiki/sources/`).
