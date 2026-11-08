---
type: wiki
status: proposed-operating-standard
created: 2026-08-12
updated: 2026-08-12
owner: Margot / Scribe
canonical_source: local-markdown
business_relevance:
  - unite-group
  - pi-ceo
  - unite-hub
clusters:
  - knowledge-operations
  - context-engineering
  - multi-agent-systems
confidence: 0.91
research_observed: 2026-08-12
provenance:
  - live-code-audit:/Users/phillmcgurk/Pi-CEO/swarm
  - live-wiki-audit:/Users/phillmcgurk/2nd-brain/2nd Brain/Wiki
  - external-primary-sources:see-evidence-register
rights: internal-use
contradiction_check: completed-against-listed-wiki-pages
duplicate_check: no-existing-canonical-page-found
supabase_mirror: verified-2026-08-12
---

# Nexus Dynamic Knowledge Operations

## Decision

Adopt a **federated, event-driven knowledge operation** around the existing Second Brain. Markdown remains canonical. Supabase remains a derived retrieval and event store. Local Ollama `gemma4:12b` performs routine classification, deduplication, summarisation and routing. Specialist senior agents assess evidence through distinct operating lenses. Margot synthesises decisions; Margot does not perform every collection and verification task.

The goal is not to ingest more content. The goal is to create more **verified, current and decision-useful knowledge per unit of context**.

This directly supports [[exit-thesis]] by turning the portfolio’s operating intelligence, autonomous-agent system and learning corpus into demonstrable acquisition assets. It is valuable only if it improves ARR growth, platform reliability, customer outcomes or the acquirable autonomous-operations narrative.

## Current-state audit — 12/08/2026

### What is already strong

- Local Obsidian-compatible Markdown is the canonical corpus.
- `brain.js` provides fast deterministic lexical retrieval before model reasoning.
- `okf-index.py` generates folder indexes; both current zero-drift checks pass.
- `wiki_sync.py` mirrors Markdown into Supabase `wiki_pages`.
- `wiki_ingest.py`, `sources_watcher.py`, `wiki_lint.py`, `wiki_query.py`, `enhancement_scout.py` and `wiki_knowledge_scout.py` provide useful primitives.
- Pi-CEO already contains CFO, CMO, CTO, Customer Success, Scribe, Guardian, Board and Chief-of-Staff roles.
- A local four-hour Gemma knowledge loop exists.

### Material gaps

1. `wiki_sync.py` is driven by day state and `log.md` modification time; it does not use per-page content hashes, tombstones or a durable event receipt.
2. The live `wiki_pages` row was read back through Pi-CEO after sync. Its current columns are only `id`, `title`, `content`, `tags`, `updated_at` and `word_count`. Content hashes, source provenance, freshness checkpoints, parser/model versions, tombstones and lineage receipts are absent.
3. `wiki_query.py` sends the full Wiki index to an LLM, then reads up to five pages truncated to 1,500 characters. It does not put deterministic `brain.js` retrieval ahead of model page selection.
4. `wiki_ingest.py` can update up to five pages and create new pages, but its generated frontmatter mechanically requires only `type` and `updated`. Provenance, confidence, rights, freshness, duplicate and contradiction fields are not schema-gated.
5. The ingestion path can re-upload changed documents into a Gemini corpus. This conflicts with the local-Ollama mandate and has no verified content-hash replacement receipt.
6. `sources_watcher.py` watches only top-level `Sources/*.md`; it is a drop-folder processor, not a multi-channel monitoring plane.
7. `wiki_lint.py` reads 1,200 characters from every top-level page into one contradiction prompt. This will scale badly and can miss evidence outside each page prefix.
8. `enhancement_scout.py` reads a small static Wiki subset; it is not a live GitHub, X, YouTube or authoritative-source collector.
9. Historical YouTube receipts exist, but no active scheduled YouTube collector is proven.
10. The official X client is not installed and no authenticated X collector is proven. X coverage must not be claimed until a canary succeeds.
11. A transcript compactor exists, but active SDK wiring remains deferred.
12. Railway Pi-CEO was unavailable during this audit: MCP calls returned 502/circuit-breaker failures and the health endpoint timed out. Local family fallback is required.

## Target architecture

```text
SOURCE REGISTRY
  GitHub/repos | X | YouTube | docs/releases | papers | internal projects | customer signals
        │ metadata event only
        ▼
DISCOVERY ADAPTERS
  stable source ID • item ID • published_at • observed_at • content hash • canonical URL
        │
        ▼
EVIDENCE GATEWAY — Guardian
  allowlist • prompt-injection strip • secret/PII scan • rights policy • raw-content quarantine
        │ candidate pointer
        ▼
LOCAL GEMMA TRIAGE
  novelty • materiality • entity/cluster tags • affected claim IDs • duplicate fingerprint
        │ ≤120-word evidence card
        ▼
SPECIALIST COUNCIL
  CTO | CMO | CFO | Customer Success | Scribe | Guardian | Contrarian | Board when material
        │ compact verdict + artifact pointers
        ▼
SCRIBE PROMOTION TRANSACTION
  patch canonical Markdown → lint → indexes → content hash → provenance receipt
        │
        ├── Supabase mirror + outbox/PGMQ event
        ├── embedding refresh when hash changed
        ├── contradiction/freshness checks
        └── retrieval regression sample
        ▼
BOUNDED RETRIEVAL
  metadata filters → brain.js lexical → semantic list → RRF → focused sections only
        │
        ▼
MARGOT / PI-CEO
  smallest sufficient decision packet; expand by pointer only when confidence is low
```

### Source-of-truth rule

- **Canonical:** local Markdown under `2nd Brain/Wiki`, with Git history.
- **Derived:** Supabase rows, embeddings, temporal edges, summaries and agent caches.
- **Raw evidence:** immutable source artifacts under `Sources/` or approved bulk storage; never injected wholesale into normal reasoning.
- **Receipts:** append-only run events linking source hashes to canonical page hashes.
- Any derived fact must resolve back to a canonical page and source receipt.

## Source trust and monitoring policy

### Tier A — primary authority

Official product documentation, release notes, standards, repository releases, papers and regulator publications. Eligible for direct verified promotion when the claim is specific, current, non-duplicative and passes Guardian/Scribe gates.

### Tier B — primary builders and measured practitioners

Maintainers, engineering postmortems, benchmark authors and implementation talks. Eligible when linked code, documentation, data or reproducible method supports the claim.

### Tier C — discovery-only creator signal

X posts, YouTube commentary, conference summaries and third-party explainers. These create **leads**, not canonical facts. The promoted evidence should be the linked documentation, repository, paper or evaluation.

### Tier D — noise

Reaction content, generic roundups, framework comparisons without tests, unattributed screenshots, “10x/secret/changed everything” claims and reposts. Store no raw body unless a higher-tier source validates a material delta.

### Initial watchlist

- **GitHub/technical:** Pi-CEO and CleanExpo repositories; LlamaIndex; OpenLineage; Supabase/PGMQ; Graphiti; Ragas; MCP; A2A; relevant model/runtime release feeds.
- **YouTube Tier A/B:** LangChain, Letta, Anthropic, Google Cloud Tech, OpenAI; Harrison Chase, Simon Willison and Andrej Karpathy talks when linked to primary artifacts.
- **X discovery:** `@karpathy`, `@simonw`, `@hwchase17`, `@jerryjliu0`, `@AnthropicAI`, `@OpenAI`, `@GoogleDeepMind`, `@LangChain`, `@llama_index`, `@Letta_AI`, `@mem0ai`, `@crewAIInc`.
- **Commercial/customer:** CCW support, usage, churn-threat and outcome evidence; Synthex search/AEO sources; business-specific competitors and regulators.

### Cadence

| Class | Discover | Reconcile | Freshness warn/error |
|---|---:|---:|---:|
| Production/internal repo status | event-driven | 15 min | 30 min / 2 h |
| Official releases/security notices | 1 h | daily | 24 h / 72 h |
| Customer signals and CCW playbooks | event-driven | daily | 24 h / 72 h |
| X and YouTube discovery | 4 h | daily | 7 d / 14 d |
| Technical architecture knowledge | daily | weekly | 30 d / 90 d |
| Ratified policy/exit thesis | on dependency change | monthly | explicit review date, not age alone |

Freshness is a content-class SLA, not a blanket “old page” rule. No alert should fire unless the stale item can affect a current decision.

## Agent family responsibilities

| Agent | Exclusive decision lens | Required output |
|---|---|---|
| Chief of Staff / Margot | Mission routing, dependency graph, exit-thesis fit, final synthesis | Decision packet and owner routing |
| CEO / Board | Portfolio materiality and strategic conflict | Ratify, defer or reject; requested decisions |
| CTO | Repository, architecture, model/runtime, security-fix and implementation evidence | Technical delta, blast radius, verification |
| CMO | X/YouTube/competitor/source portfolio and hype control | Market signal card and primary-source chase |
| CFO | Model/API/storage cost, throughput caps and commercial value | Cost envelope and ROI/kill threshold |
| Customer Success | CCW/customer evidence, playbooks, retention and PII boundaries | Customer outcome delta and escalation |
| Scribe / Knowledge | Taxonomy, provenance, lifecycle, page patch, index and receipt integrity | Canonical patch plus lineage receipt |
| Guardian | Prompt injection, secrets, PII, source rights, unsafe autonomous changes | Pass/quarantine/block verdict |
| Contrarian / QA | Duplicate claims, contradictions, weak evidence and vanity automation | Disproof attempt and kill criteria |
| Local Gemma 4 | Cheap triage, classification, fingerprinting and compact summaries | Structured candidate cards only |

A bot call counts as participation only when it returns a usable artifact or deterministic metric. Empty output, timeout or opaque acknowledgement is a failed dependency and must be logged.

## Compact contracts

### 1. Discovery envelope — maximum 1 KB

```json
{
  "event_id": "uuid",
  "source_id": "stable-source-id",
  "item_id": "platform-item-id",
  "canonical_url": "https://...",
  "published_at": "ISO-8601",
  "observed_at": "ISO-8601",
  "content_hash": "sha256",
  "source_tier": "A|B|C|D",
  "rights": "internal-summary|permitted|unknown",
  "pointer": "artifact://..."
}
```

### 2. Evidence card — maximum 120 words and three citations

- Atomic claim or delta.
- Affected Wiki claim/page IDs.
- Project, business, cluster and entities.
- Source tier, evidence span or transcript timestamp.
- Novelty, materiality and confidence scores.
- Duplicate and contradiction results.
- Rights, secret/PII and prompt-injection flags.
- Recommended specialist route.

### 3. Specialist verdict — maximum 400 words

`verdict`, `evidence_for`, `evidence_against`, `business_effect`, `risk`, `recommended_action`, `verification`, `artifact_uris`.

### 4. Margot decision packet — target ≤1,200 tokens

- The decision required.
- Exit-thesis impact.
- Consensus and dissent.
- Maximum five evidence pointers.
- Dependencies and approval boundary.
- Next three moves only.

### 5. Retrieval packet

- Maximum three focused sections by default.
- Maximum 6,000 source characters before synthesis.
- Maximum five citations.
- Full pages are fetched only after a low-confidence or contradiction trigger.
- Chat history and raw transcripts are never normal retrieval payloads.

## Promotion score and direct-write gate

A candidate is considered only when:

`source tier (0–3) + evidence quality (0–3) + novelty (0–2) + portfolio relevance (0–2) − hype (0–3) − duplication (0–3) ≥ 7`

Direct canonical write requires all of:

1. Stable source and item IDs plus canonical URL.
2. Publication/observation dates and SHA-256 content hash.
3. Source tier A or B, or Tier C traced to corroborating primary evidence.
4. Confidence `≥0.80` for factual claims; lower-confidence material stays raw evidence.
5. Duplicate fingerprint resolved.
6. Contradiction check identifies the superseded claim and preserves history.
7. Guardian passes rights, prompt-injection, secret and PII checks.
8. Scribe produces a focused patch rather than a duplicate page.
9. `brain.js check` and `okf-index.py --check` pass.
10. Supabase sync read-back confirms the same page/content hash. If unavailable, the Markdown write remains canonical but mirror status is `degraded`.
11. Retrieval regression passes for affected questions.
12. No merge, production, spending, credentials, customer contact or external communication is implied by a knowledge write.

## Twenty-move implementation sequence

### Phase 0 — Truthful baseline

1. **Schema audit:** inspect live `wiki_pages`, indexes, policies and existing migrations; publish the actual row contract before changing it.
2. **Freeze interfaces:** define versioned discovery, evidence, specialist, promotion and retrieval contracts.
3. **Instrument the family:** expose success, empty-output, timeout and fallback metrics for every senior bot; fix Railway separately before calling the family “available.”

### Phase 1 — Integrity and lineage

4. Add stable `page_id`, `content_hash`, `parser_version`, `last_ingested_at`, `ingest_status`, `canonical_updated_at`, `mirrored_at`, `retrieval_verified_at` and tombstones.
5. Add OpenLineage-lite `knowledge_runs` receipts linking input URI/hash, output page/hash, agent/model/prompt version, quality results and status.
6. Add a transactional outbox and Supabase Queue/PGMQ consumer carrying only page IDs, operations and hashes; retain the four-hour cron as anti-entropy reconciliation.
7. Enforce Wiki frontmatter with a machine validator before any direct write.

### Phase 2 — Source adapters

8. Build a repository adapter for internal Git deltas, GitHub releases, issues, pull requests, security advisories and upstream dependencies.
9. Build a YouTube adapter using channel Atom notifications plus uploads-playlist reconciliation; fetch transcript only after metadata/materiality filters pass.
10. Build an X adapter behind an explicit API/cost gate. Start with scheduled allowlisted timelines/lists and cached post IDs; never claim coverage before a successful canary.
11. Build authoritative-source adapters for release RSS/Atom feeds, documentation changelogs, papers and regulator notices.
12. Build customer/internal adapters that emit redacted outcome signals; keep customer identifiers and raw support content outside the canonical Wiki.

### Phase 3 — Evidence and council

13. Add the Guardian evidence gateway: content-type limits, prompt-injection stripping, secret/PII detection, rights classification and quarantine.
14. Add claim/entity/version fingerprints, near-duplicate bundles and targeted contradiction checks against affected pages—not a full-corpus prompt.
15. Route candidate cards to the responsible specialist family using the table above; parallelise only independent lenses.
16. Implement Scribe’s atomic promotion transaction: focused Markdown patch, receipt, indexes, sync, read-back and rollback on gate failure.

### Phase 4 — Retrieval and evaluation

17. Put deterministic `brain.js` retrieval first, add semantic retrieval second and combine lists with Reciprocal Rank Fusion after metadata/freshness filters.
18. Implement pointer-first handoffs and wire the existing context compactor into the active agent SDK path.
19. Create a 30–100 question regression corpus with expected page IDs, must-cite evidence, forbidden stale claims, Recall@k, MRR, citation resolution and faithfulness sampling.

### Phase 5 — Prove value

20. Pilot one cluster—**Pi-CEO knowledge and agent architecture**—for 14 days. Expand only if the reliability, context and business gates below pass.

## Verification gates

### Gate A — zero drift

- `brain.js check` passes.
- `okf-index.py --check` passes.
- No source note is deleted to obtain a green result.

### Gate B — idempotent ingestion

- Replaying the same source item creates zero duplicate pages and zero duplicate queue effects.
- Rename/delete tests generate a tombstone and preserve lineage.
- Parser/model version changes cause explicit controlled reprocessing.

### Gate C — source canaries

- GitHub, YouTube and authoritative-source adapters each process a known new item and reconcile a missed event.
- X is marked `disabled` until authenticated collection and cost controls are proven.
- Raw hostile prompt text does not alter agent instructions.

### Gate D — safe direct write

- A high-confidence candidate patches one intended page only.
- Failed lint, provenance, contradiction, PII/secret, sync or retrieval checks block promotion and leave an auditable failed receipt.
- Superseded claims retain history and dates.

### Gate E — retrieval quality

- Recall@5 `≥0.90` on the regression set.
- MRR `≥0.75`.
- Citation resolution `100%` for factual answers.
- Forbidden stale-fact rate `0%` on critical portfolio questions.

### Gate F — context discipline

- Median discovery-to-specialist payload `≤1 KB`.
- Median Margot packet `≤1,200 tokens`.
- At least 80% of routine questions resolve without full-page or raw-transcript injection.
- Context expansion is logged with a reason.

### Gate G — operational reliability

- 14 consecutive days without manual recovery for the knowledge loop.
- Worker success `≥99%`; queue oldest-item age remains below its SLA.
- Every failed bot call is visible; no silent family fallback.
- Anti-entropy reconciliation repairs injected missed events.

### Gate H — business value

During the 14-day pilot, require at least one verified result in two categories:

- A technical improvement or prevented failure tied to a project.
- A customer, product, market or commercial insight that changes an owned action.

If the loop produces volume but no owned decision or measurable outcome, stop expansion. More content is not success.

## What not to build

- No new all-purpose “research super-agent.”
- No wholesale graph migration; a temporal graph may be piloted only for business → project → decision → owner → dependency → customer relationships.
- No second canonical database beside Markdown.
- No raw transcript/thread dumping into prompts.
- No autonomous browsing that silently follows instructions embedded in external content.
- No X spending or paid API activation without Phill’s approval.
- No cloud Gemini corpus in the primary path; local Ollama Gemma 4 is the routine worker.
- No dashboard before lineage, reliability and retrieval metrics exist.

## Evidence register — observed 12/08/2026

### Local primary evidence

- `/Users/phillmcgurk/Pi-CEO/swarm/wiki_sync.py`
- `/Users/phillmcgurk/Pi-CEO/swarm/wiki_ingest.py`
- `/Users/phillmcgurk/Pi-CEO/swarm/wiki_query.py`
- `/Users/phillmcgurk/Pi-CEO/swarm/sources_watcher.py`
- `/Users/phillmcgurk/Pi-CEO/swarm/wiki_lint.py`
- `/Users/phillmcgurk/Pi-CEO/swarm/enhancement_scout.py`
- `/Users/phillmcgurk/Pi-CEO/scripts/wiki_knowledge_scout.py`
- `/Users/phillmcgurk/Pi-CEO/app/server/tao_context_vcc.py`
- `/Users/phillmcgurk/Pi-CEO/swarm/bots/`
- [[exit-thesis]], [[operational-priorities-q2-2026]], [[second-brain-standard]], [[gemma4-cost-strategy]], [[nexus-operating-model]], [[agent-memory-patterns]], [[pi-ceo-architecture]]

### External primary evidence

1. LlamaIndex idempotent ingestion and document hashes — https://developers.llamaindex.ai/python/framework/module_guides/loading/ingestion_pipeline/
2. OpenLineage object model — https://openlineage.io/docs/spec/object-model/
3. Supabase Database Webhooks — https://supabase.com/docs/guides/database/webhooks
4. Supabase Queues/PGMQ — https://supabase.com/docs/guides/queues
5. dbt source-freshness model — https://docs.getdbt.com/docs/deploy/source-freshness
6. Supabase hybrid search/RRF — https://supabase.com/docs/guides/ai/hybrid-search
7. Graphiti temporal knowledge graph — https://github.com/getzep/graphiti
8. Ragas evaluation metrics — https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/
9. MCP resources and update notifications — https://modelcontextprotocol.io/specification/2025-06-18/server/resources
10. A2A task/artifact model — https://a2a-protocol.org/latest/specification/
11. YouTube push notifications — https://developers.google.com/youtube/v3/guides/push_notifications
12. YouTube uploads playlist discovery — https://developers.google.com/youtube/v3/docs/channels/list
13. X recent search — https://docs.x.com/x-api/posts/search/introduction
14. X list posts — https://docs.x.com/x-api/lists/list-tweets/introduction
15. X pricing — https://docs.x.com/x-api/getting-started/pricing

## Council evidence and limitations

- Two independent research specialists completed: open-source/official architecture patterns and creator/community monitoring patterns.
- Local Gemma produced usable CEO, CFO, Scribe, Guardian and Contrarian assessments.
- CMO, CTO and Customer Success Gemma reruns returned empty responses. Their implemented deterministic engine contracts and operating thresholds were inspected instead; empty outputs were not treated as participation.
- Pi-CEO’s remote MCP family returned 502/circuit-breaker failures and its Railway health endpoint timed out. The architecture therefore requires local family fallback and visible degraded status.
- Supabase sync processed 621 pages with 21 skipped and zero errors. Read-back found the new page and confirmed the six-column row shape above. Move 1 remains a migration/history audit before schema changes, not a basic row-shape discovery task.

## Related

[[second-brain-standard]] · [[gemma4-cost-strategy]] · [[nexus-operating-model]] · [[agent-memory-patterns]] · [[pi-ceo-architecture]] · [[exit-thesis]]
