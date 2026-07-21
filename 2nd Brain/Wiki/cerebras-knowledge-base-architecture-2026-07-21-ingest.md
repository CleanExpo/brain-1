---
type: wiki
source: "How We Built Our Knowledge Base — Cerebras Engineering blog (https://www.cerebras.ai/blog/how-we-built-our-knowledge-base, pub 2026-07-15)"
integrated: 2026-07-21
tags: [knowledge-base, rag, retrieval, pgvector, rrf, reranking, distillation, mcp, second-brain, authority-intelligence, ingest]
updated: 2026-07-21
---

# Cerebras — How We Built Our Knowledge Base

**Tier 1** — production reference architecture from a company running an internal RAG knowledge base at 15,000 queries/day, live 3 months, used by humans + automations + agents. This is the closest published blueprint to what the estate's [[authority-intelligence-engine-template]] and [[second-brain-standard]] are reaching for. Read it as the target architecture for the Nexus knowledge layer.

## Thesis

Don't force everyone into "one source of truth" — **meet data where it already lives** and extract from each platform directly. One connector per source; every source lands in **one shared embeddings table**; everything in that table is queryable through the same interface. The value is not the ingest — it's what an agent can do once all the connected context is one query away.

## The five-layer pipeline

`SOURCES → DISTILLATION → EMBEDDINGS → RETRIEVAL → FUSION+RERANK → SYNTHESIS`

1. **Sources** — Slack, wiki/Confluence, code repos, incidents, custom DBs. One connector per source; each defines *what the data is*, *how to connect*, *how often to fetch*.
2. **Distillation** — an LLM extracts a **normalized structured artifact** from raw content before embedding. The raw transcript is *not* embedded directly; accuracy rose significantly when normalized to a consistent format (question + summary + resolution + systems + code_refs).
3. **Embeddings** — single Postgres table, **pgvector, 3072-dim, HNSW index**. One row shape regardless of source. A GIN full-text index sits over raw content so it's keyword-searchable the instant it lands.
4. **Retrieval** — a planner LLM chooses which tools/sources matter, then fans out **six ranked lists in parallel** (vector, full-text, thread-summaries, graph, wiki-vector, slack-fts, ripgrep, who_knows…).
5. **Fusion + rerank** — **Reciprocal Rank Fusion (RRF), K=60**: `score(d) = Σ weight / (60 + rank_L(d))` across every list a doc appears in. Consensus beats a single strong vote. Dedup to source, cap per-file contribution, take top ~20 → small **reranker model** scores 0–10 → keep top 10 → **re-expand context** (pull neighboring sections so headings/preconditions/caveats chunking split apart aren't lost).
6. **Synthesis** — final LLM turns the typed evidence bundle + original question into an **answer with citations, caveats, cross-source synthesis**.

## The four ranking signals (why hybrid beats pure vector)

Vector search alone was insufficient. Each signal covers another's weakness:
- **Full-text** — exact tokens: error strings, flag names, host names. A pasted literal error should never be outranked by semantic similarity.
- **Embedding** — paraphrase across vocabularies ("restore hangs after manifest load" ≡ "checkpoint stalls on the NFS mount").
- **IDF** — rare tokens beat filler. "sounds good, thanks!" scores near zero; an obscure config flag ranks.
- **Age decay** — answers expire; when relevance ties, the newer thread wins.

## Techniques worth stealing

- **Distill-then-embed, never embed raw.** Normalize each unit into a consistent JSON doc; embed *that*, keep metadata (source, source_id, authors, timestamps) for extra semantic signal.
- **Bursting** — for long threads, also embed each *burst* (run of consecutive same-author messages) with the thread topic prepended (contextual retrieval), so a one-off tangent stays findable. Gate on quality: IDF ≥ 4.0, ≥ 200 chars, or has reactions — keeps low-signal noise out of the store.
- **Re-fetch the whole thread on any reply** so stored content/participants/last-activity always reflect the complete conversation (upsert one row per thread).
- **Language-aware code chunking** (CocoIndex): coarse→fine regex boundaries (class → method → block); one file → multiple embeddings at different specificity; re-embed only changed chunks per commit; sync state and vectors in the **same DB**.
- **Custom sources = plugin scripts.** A team PRs a small Python module that emits rows in the shared schema + a data-source entry. Nothing else in the stack changes.
- **Projects = scoped search.** "Search everything" stops being useful fast. A project is a named bundle of sources (channels + repos + docs). Same source can be referenced by many projects (no duplication). New users pick a default project at onboarding → high-signal answers without learning which channels matter.
- **MCP tools are thin retrieval primitives, LLM-free where possible** (`search`, `search_slack`, `search_code`, `who_knows`, `recent_prs`, `subsystem_index`). The *agent* (Claude Code / web UI) is the orchestration engine — planner → executor → synthesizer. Retrieval doesn't depend on LLM decisions to serve a request.

## Mapping to the Unite-Group / Nexus estate

| Cerebras piece | Estate equivalent (today) | Gap / action |
|---|---|---|
| One shared embeddings table (pgvector) | [[second-brain]] MCP (`*_capture`/`*_search`/`*_find_similar`/`*_import_page`); RA prod Supabase pgvector reachable | No single cross-source table spanning Plaud + Obsidian + repos + Linear. This is the missing core. |
| One connector per source | ad-hoc: Plaud MCP, Gmail, Linear, GitHub, Obsidian vault | Formalize as uniform connectors emitting one row shape. |
| Distill-then-embed | OKF/[[second-brain-standard]] "Sources immutable → ingest findings into Wiki artefacts" — already the right instinct, done by hand | Automate the distill step (LLM extractor per source type). |
| Slack as primary live source | estate has **no Slack** — live discussion is Telegram (Margot), Gmail, **Plaud** voice, Linear threads | Plaud transcripts are the estate's "Slack": distill question+summary+resolution+refs, exactly like a thread. |
| Projects = scoped search | portfolio businesses (CARSI / RestoreAssist / Synthex / DR-NRPG / CCW / Unite-Group) | Each business = a project bundle; [[authority-intelligence]]/{sector} folders already partition this way. |
| `who_knows` (expertise) | not built | Derive from authorship/ownership metadata once rows carry authors. |
| RRF + rerank + context re-expand | not built — Wiki retrieval is grep/OKF-index today | Highest-leverage retrieval upgrade; RRF is ~20 lines, no model needed. |
| MCP thin primitives + agent orchestration | matches estate doctrine exactly (Claude Code as orchestrator over MCP) | Already aligned — extend the second-brain MCP with `search_*`/`who_knows` primitives. |

## Load-bearing lessons

1. **Single source of truth is a mirage** — the [[authority-intelligence-engine-template]]'s "copy everything into the vault" model fights this. Cerebras' answer: leave data in Plaud/Gmail/Linear/GitHub; unify at the *index*, not the storage.
2. **Normalize before you embed** — the estate already believes this (OKF); the win is automating it per source.
3. **Hybrid retrieval + RRF is the cheap, high-impact upgrade** — no new model, big recall gain, directly applicable to the current grep-only Wiki.
4. **Scope by project or drowning is guaranteed** — the portfolio's 6+ businesses make this non-optional.

## Provenance

Vendor engineering blog, first-party (they run the system). Concrete numbers and named techniques (RRF K=60, pgvector 3072-dim/HNSW, IDF≥4.0 burst gate) grounded and cross-referenced (HNSW arXiv:1603.09320, RRF SIGIR 2009, Contextual Retrieval / Anthropic 2024). High confidence for architecture; the specific thresholds are Cerebras-tuned, not universal — treat as starting defaults to re-tune on estate data.

See also: [[second-brain-standard]] · [[authority-intelligence-engine-template]] · [[fable-5-karpathy-llm-wiki-build-herk-2026-07-08-ingest]] · [[mcp-ecosystem]] · [[nexus-operating-model]]
