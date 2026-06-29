---
type: wiki
updated: 2026-05-20
---

# Nexus Schema Layer – 2nd Brain Wrapper

**Purpose:** Full semantic wrapper around the Obsidian 2nd Brain (Brain-1).

This page connects the file-system Wiki with the live Supabase vector layer (`document_embeddings` + `document_chunks`).

## Architecture Overview

- **File System Layer (Obsidian)**
  - `Wiki/` – 187+ authoritative pages (markdown + frontmatter)
  - `CLAUDE.md` – Operating rules (INGEST / QUERY / LINT)
  - `Sources/` – Immutable source material

- **Semantic Layer (Supabase – Nexus)**
  - `wiki_pages` – Source of truth for page metadata
  - `document_embeddings` – One row per Wiki page (title, truncated content, embedding_model)
  - `document_chunks` – 800-char overlapping chunks with 1536-dim embeddings (text-embedding-3-large)

As of 2026-05-20:
- 61 documents embedded
- 951 chunks with real vectors
- All pages from the Wave 3 backfill now have semantic representation

## How Agents Must Use This Wrapper

### For Margot & Pi-CEO

**Preferred order when answering questions:**

1. **Semantic Search First** (fast grounding)
   - Use the `semantic_search` RPC or tool with the user query
   - Retrieve top 8–12 chunks with similarity scores
   - Read the linked full Wiki page only if needed for depth

2. **File System (CLAUDE.md rules)**
   - Fall back to direct `Wiki/` reads using the classic INGEST/QUERY/LINT process when semantic results are insufficient or contradictory

3. **Synthesis**
   - Combine semantic results with wiki facts
   - Run INGEST if a valuable new synthesis emerges

### Ingestion Flow (Updated)

When a new source arrives or a meeting/note is processed:

1. Run the classic CLAUDE.md INGEST on the Obsidian side.
2. Trigger the embedding pipeline (or wait for the next backfill cron) so new/updated pages get vectors in `document_chunks`.
3. Log both the file change and the chunk count in `Wiki/log.md`.

### LINT Rules (Extended)

In addition to the existing lint rules in `CLAUDE.md`:

- Check for pages that exist in `Wiki/` but have zero chunks in Supabase
- Flag pages where the last embedding is older than 30 days
- Ensure `document_embeddings.embedding_model` stays consistent (`text-embedding-3-large`)

## Key Tables (for Agent Reference)

| Table                  | Purpose                              | Key Columns                              |
|------------------------|--------------------------------------|------------------------------------------|
| `wiki_pages`           | Source metadata                      | id, title, content, updated_at           |
| `document_embeddings`  | Page-level vector                    | id, source_id, title, embedding_model    |
| `document_chunks`      | Searchable chunks with vectors       | document_id, chunk_index, content, embedding |

## Usage Notes for Agents

- Always prefer `semantic_search` for discovery questions.
- Use direct file reads for authoritative rules or current status.
- When creating new Wiki pages, add them to both the Obsidian file and the embedding queue.
- Never bypass the schema layer when doing research — it is now the primary retrieval surface for speed and relevance.

## Linked Pages

- [[CLAUDE.md]]
- [[nexus-semantic-search-pipeline]]
- [[operational-priorities-q2-2026]]
- [[pi-dev-ops]]

_Last sync: 2026-05-20 (Wave 3 repair completed – 951 chunks live)_