# RECON.md — Pantheon Engine & Skill Forge, Phase 0

Run 2026-07-06 (AEST), four parallel recon subagents + local estate verification.
Every line below is backed by a fetch or command executed this session. Grades:
**VERIFIED** (fetched, does what the brief claims) · **VERIFIED*** (fetched, claim needs
correction — correction stated) · **UNVERIFIED / NOT-FOUND**.

## 1. Skill authoring / meta-skills

| # | Source | Status | Pattern taken | Correction / caveat |
|---|---|---|---|---|
| 1 | anthropics/skills | VERIFIED | Self-contained skill folders, SKILL.md metadata + progressive disclosure | 158k★, active — primary reference |
| 2 | valorisa/Claude-Skill-Creator | VERIFIED* | Interview intent → draft → smoke-test immediately → refine loop | 1★ hobby project, dormant since 2026-05 — pattern only |
| 3 | rotorstar/agent-skill-creator-ts | VERIFIED* | 8-phase pipeline confirmed; 3-layer OWASP-mapped scanner + CycloneDX AI-BOM per skill | 1★, dormant since 2026-02 — adapt phases, don't import code |
| 4 | agentskills.io | VERIFIED | Formal SKILL.md layout spec (SKILL.md required; scripts/references/assets optional); 3-stage disclosure | Multi-vendor standard; no injection content found |

## 2. Council of minds

| # | Source | Status | Pattern taken | Correction / caveat |
|---|---|---|---|---|
| 5 | karpathy/llm-council | VERIFIED* | Anonymise identities before peer review so judges can't play favourites | 22k★ but author calls it an unsupported "Saturday hack" |
| 6 | unhingged/council | VERIFIED* | Advisors as isolated subagents, no shared context — single-session role-play yields only cosmetic disagreement (their blind A/B/C test) | 0-1★, tiny |
| 7 | 0xNyk/council-of-high-intelligence | VERIFIED | Multi-provider routing so personas run on genuinely different models, not one model in costumes | 3.3k★, healthiest council repo |
| 8 | jacob-bd/the-ai-counsel | VERIFIED | Anonymous-peer-review and named-persona-debate as two explicit modes of one engine | — |
| 9 | OliWoods-Org/llm-council | VERIFIED* | full/fast/single tiered run modes trading cost for rigour | 0★, promo vehicle for author's stack — pattern only |

## 3. Research engine

| # | Source | Status | Pattern taken | Correction / caveat |
|---|---|---|---|---|
| 10 | stanford-oval/storm | VERIFIED | Multi-perspective researcher interviews grounded in retrieval, before outlining | 29.9k★; last push 2025-09; estate already has local `/storm` skill reproducing the method — use ours |

## 4. Second brain / memory

| # | Source | Status | Pattern taken | Correction / caveat |
|---|---|---|---|---|
| 11 | AgriciDaniel/claude-obsidian | VERIFIED* | Hybrid retrieval (contextual prefix + BM25 + cosine rerank); per-file advisory locking for multi-writer safety | 8.8k★ active; README carries promo funnel links (content-only, no injection) |
| 12 | neverprepared/mcp-obsidian-second-brain | VERIFIED* | Per-folder staleness windows (30/90/180/365d) + dry-run-default cleanup | 0★; repo pitch says one structure, README documents another (PARA) |
| 13 | noesskeetit/second-brain-mcp | VERIFIED | **Read-only-by-default memory with a single human-approved write path** — the §A ASI06 mitigation, first-party pattern | 0★; 2.3GB embedder — pattern only |

## 5. Security (OWASP)

| # | Source | Status | Pattern taken | Correction / caveat |
|---|---|---|---|---|
| 14 | OWASP Top 10 for LLM Apps 2025 | VERIFIED | LLM01–LLM10 2025 list confirmed (canonical home is genai.owasp.org/llm-top-10) | owasp.org page shows v1.1 and links to 2025 |
| 15 | OWASP agentic top-10 | VERIFIED* | ASI01–ASI10 real, published 2025-12-09, final not draft. All 7 ASI items the brief cites match the published taxonomy | **Exact title: "OWASP Top 10 for Agentic Applications for 2026"**; ASI04's full name adds "Vulnerabilities" |

## 6. Fresh-evidence / anti-skeleton verification

| # | Source | Status | Pattern taken | Correction / caveat |
|---|---|---|---|---|
| 16 | vnmoorthy/groundtruth | VERIFIED | Stop hook returns `{"decision":"block","reason":…}` forcing verify-or-retract; 153 tests | Installer is `curl \| bash` — review, never pipe blind |
| 17 | Charpup/verification-before-completion | VERIFIED* | Claim→verification mapping table ("tests pass"→run fresh) | Prompt-discipline only, no enforcement; estate already has `superpowers:verification-before-completion` — largely redundant |
| 18 | dakshjain-1616/AgentLiar | VERIFIED* | Scope-narrowing lexical detection ("only", "for now", TODO = silent de-scoping) | 1★ auto-generated demo; "production-ready" overstated; README doubles as product marketing |
| 19 | walkinglabs/learn-harness-engineering | VERIFIED | Verification/control belong in the HARNESS layer (deterministic, outside the model), not the prompt layer | 9.9k★, active 2026-06 — load-bearing design principle |

## 7. Anthropic platform docs (all 12 checks fetched)

| # | Source / claim | Status | Note |
|---|---|---|---|
| 20 | Effective context engineering | VERIFIED | Exact wording: "smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome" |
| 21 | Agent Skills engineering post | VERIFIED | 3-level progressive disclosure exactly as briefed |
| 22 | Multi-agent research system | VERIFIED | Subagents condense to lead agent — as briefed |
| 23 | Advanced tool use | VERIFIED | defer_loading ≈85% token reduction; Programmatic Tool Calling real (37% reduction cited) |
| 24 | Prompt caching | VERIFIED | 0.1× cache reads; hierarchical invalidation tools→system→messages |
| 25 | Fable 5 / Mythos 5 intro | VERIFIED | Adaptive thinking only; `effort` param; `stop_reason:"refusal"` real. Classifier domains detailed on the prompting page, not the intro |
| 26 | Prompting Claude Fable 5 | VERIFIED | Restraint block verbatim; over-gathering at high effort documented |
| 27 | Memory tool | VERIFIED* | Client-side, ZDR-eligible, GA (no beta header). **~39% figure is NOT on this page** — cite the context-management announcement instead |
| 28 | Tool reference | VERIFIED | defer_loading, allowed_callers, cache_control, strict all documented |
| 29 | API release notes | VERIFIED* | Structured outputs GA (`output_config.format`). **`context-management-2025-06-27` header string is not on the release-notes page** — attribute to the Fable 5 intro / context-editing doc. URL 301s to platform.claude.com |
| 30 | Claude API skill | VERIFIED | Bundled with Claude Code; migrates away temperature/top_p/top_k on recent Opus; budget_tokens→adaptive |
| 31 | Batch API pricing | VERIFIED | 50% of standard prices, stacks with caching discounts |

## 8. Estate-reality contradictions (local, command-verified)

Full detail in [ESTATE-NOTES.md](ESTATE-NOTES.md). Load-bearing items:

1. **`spec-design` does not exist** — brief lists it as an existing skill. Real
   candidates: `new-spec` (command), `define-spec`, `grill-with-docs`. PLAN maps forge's
   spec gate to `new-spec`.
2. **`second-brain-adopt` is mischaracterised** — it is the knowledge-tree adoption
   skill (OKF/brain.js/PR lane), not a PARA/Obsidian memory layer. The memory role maps
   to the estate memory system + brain-1 vault + `wiki-ingest`.
3. **A Stop-hook quality gate already runs on this machine**
   (`hooks/Stop/03_quality_gate.py` + `discipline/reviewer.py`; it vetoed two emits
   today — live evidence it works). §C's groundtruth gate must extend it, not duel it.
4. **Council overlap:** `ceo-board` (9 personas), `specialist-council`, `boardroom`
   already exist. Pantheon's genuine delta = sourced real-thinker emulations with graded
   citations, ACH matrix, attested-vs-extrapolated labels — the deliberation SHELL is
   not novel here and must reuse, not rebuild.
5. **`~/.claude/CLAUDE.md` is not, and should not become, a ≤50-line router** — the
   estate router is `skills/index.md` (≤60 lines, enforced). PLAN reconciles.
6. **Standing constraints:** Max-plan workhorse (no API-credit loop work; Batch API only
   for genuinely non-interactive runs), classifier-gated pushes/merges (matches the
   brief's human-executes rule), new skills quarantine in `in-progress/` until human
   promotion (this IS the §A registration gate, already enforced by convention).
