---
type: wiki
name: Knowledge — second brain and agent docs retrieval best practice (D5)
description: Best practice for agent docs retrieval in 2026 — llms.txt versus RAG, MCP docs servers (Context7, OpenAI Docs MCP), agentic index-first search, second brain retrieval one section at a time (brain.js), one canonical wiki tree, and cross-machine sync via git.
updated: 2026-10-22
council: D5
---

# Knowledge — second brain and agent docs retrieval (D5)

## Bottom line

Our "score the index, open one file, return one section, drop it" design is the same shape the field converged on: index first, then just-in-time reads, nothing preloaded. It does not need replacing. It needs three fixes: one canonical tree, one docs fetcher, and one sync path.

- The 15 GB "second tree" is not text. Almost all of it is `Wiki/knowledge/remediation-restoration`, which holds thousands of HEIC and JPG photos. The text is about 659 markdown files. Measured locally on 22/10/2026 (`du`, `find`). The two-tree problem is a path problem, not a size problem.
- Keep `~/2nd-brain/"2nd Brain"/Wiki` (brain.js, OKF, nexus-recall) as canonical. Move the photos out of the wiki tree.
- Keep one docs fetcher: the vault `Wiki/vendor-docs` one, fed by official per-vendor sources.
- Reach the brain from all machines through the brain-1 git repo plus a local read-only brain.js call. Do not build a new server.

## What the field does now

**llms.txt is a navigation aid, not a retrieval system.** Jeremy Howard proposed it on 3 Sep 2024. It is a markdown index with links to clean markdown pages, meant for agents to read "on demand" ([llmstxt.org](https://llmstxt.org/)). Evidence that big AI systems read it is weak. Google's Mueller said no AI system uses it ([seroundtable](https://seroundtable.com/google-ai-llms-txt-39607.html)). Reported log studies say about 97% of files got zero requests ([digitalapplied](https://www.digitalapplied.com/blog/llms-txt-in-practice-adoption-evidence-2026)), but that is vendor research [UNVERIFIED]. The useful case is narrow: an agent already on a site uses it to find pages. That is our use (fetch a vendor's index, then pull one page) as an input to our own index, not as a ranking signal.

**MCP docs servers are the mainstream way to get current vendor docs.**
- Context7 resolves a library name to an ID, then returns version-specific docs for a query. It also works as a CLI with no MCP, and a free key raises rate limits ([github.com/upstash/context7](https://github.com/upstash/context7)). Its backend is private and the docs are community-contributed, so accuracy is not guaranteed. Its token cap is not stated on that page [UNVERIFIED].
- OpenAI runs an official read-only Docs MCP at `https://developers.openai.com/mcp` ([developers.openai.com](https://developers.openai.com/learn/docs-mcp)).
- I found no official Anthropic docs MCP in one search, only a third-party one ([glama.ai](https://glama.ai/mcp/servers/julianoczkowski/anthropic-docs-mcp-ts)). One search only, not exhaustive.
- Pattern: do not mirror vendor docs yourself when a vendor-run endpoint exists.

**Agentic search beat vector RAG for code in the tools themselves.** Boris Cherny said early Claude Code used RAG with a local vector database and the team found agentic search generally works better. Reasons given: no index lag, no index to secure, fewer moving parts ([smartscope](https://smartscope.blog/en/ai-development/practices/rag-debate-agentic-search-code-exploration/)). Cursor is the counterexample: it kept a semantic index (turbopuffer) with a claimed accuracy gain. The same source says embeddings still win for concept search, huge repos and non-code knowledge. The Cherny quote is secondhand through blogs [UNVERIFIED].

**Memory is files plus an index, read just in time.** Anthropic's memory tool is a client-side `/memories` directory. Claude views it first, reads what it needs, and writes back. Your app owns the storage. It is available on Claude 4 and later models and needs no beta header ([platform.claude.com memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)). The doc pairs it with compaction so facts survive summarisation. This is a pattern for our own agents, not a replacement for a shared estate library.

**The Karpathy "LLM wiki" is the same idea as our vault.** Raw sources, an LLM-maintained markdown wiki, a schema file (CLAUDE.md or AGENTS.md), an `index.md` catalogue updated on every ingest, an append-only `log.md`, and periodic lint. Queries read the index first, then the relevant articles ([starmorph](https://blog.starmorph.com/blog/karpathy-llm-wiki-knowledge-base-guide)). Details are secondhand; I did not read the gist itself [UNVERIFIED]. Our Wiki, OKF index, `wiki-ingest` and `brain.js check` map one to one.

**Anthropic's own guidance** is just-in-time context: keep light references and load on demand ([Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), linked from the memory doc; I did not open it).

## Our design vs best practice

| Practice | Ours | Verdict |
|---|---|---|
| Index first, read one thing, drop it | brain.js scores about 5,500 index lines, opens one file, returns one section | Matches. Strong. |
| Lexical, no embeddings | Yes, with Margot corpus as tier 2 | Matches agentic-search findings. Weak on synonyms; tier 2 covers that. |
| A miss means fix the index | Standard says add the missing line | Matches Karpathy's lint idea. |
| Use vendor MCP/llms.txt rather than mirror | Three fetchers mirror docs | Fails. Duplication. |
| Freshness | Mini clone a month stale | Fails. A stale index is worse than none. |
| One store | Two trees, one holding 15 GB of photos | Fails. |
| One entry point | `second-brain-mcp` serves one tree, brain.js the other | Inconsistent. |

Known weakness to test, not assume: one-section return can truncate multi-file questions. `brain.js bench` exists; extend it with vendor-docs questions rather than guess.

## Recommendations

**(1) Canonical tree: `~/2nd-brain/"2nd Brain"/Wiki`** (10 MB, brain.js and OKF indexed, the wiki-ingest and nexus-recall target). Retire `~/2nd-brain/Wiki` as a knowledge store.
- Move the `Wiki/knowledge/remediation-restoration` photos to the Mini external SSD or an asset store. Leave a markdown stub with a path pointer. Binary assets should not sit in the text vault agents index.
- Merge any of the roughly 659 markdown files from the old tree that are missing from the canonical tree. Git lists about 619 and 626 tracked files under the two paths, so overlap is likely but not measured [UNVERIFIED]. Diff before moving.
- Re-point `second-brain-mcp` at the canonical tree or retire it. Moves and deletes need Phill's go-ahead.

**(2) The one docs fetcher: the vault `Wiki/vendor-docs` fetcher, sourcing from official vendor endpoints.** Priority per vendor: official docs MCP or `llms.txt`, then the vendor sitemap. Write each fetched page as markdown with a one-line OKF index entry and a `fetched:` date, so brain.js serves it. Retire the Mission Control `llm_docs_sync` copy and fold the Mini weekly scout into this one (scheduling is its only job). Use Context7 live as a fallback query tool for third-party libraries, not as a stored copy. Never take vendor pricing or limits from it; those come from the vendor page with a date.

**(3) All three machines reach the same brain.**
- The vault is a git repo (`CleanExpo/brain-1`). Every machine pulls at session start and the Mini pulls on a launchd schedule. brain.js refuses to answer from an index older than a set age and says so (a stale answer must look stale).
- Reads: `node brain.js find` on each machine from the local pull. About 10 ms, no network.
- Writes: only through `wiki-ingest` to one branch, then push. One writer rule avoids merge pain.
- Do not add a vector database or a hosted server. If a remote entry point is later needed, wrap `brain.js find` in a small read-only MCP; same code.

**(4) Extend nexus-recall; add nothing new.** Three small extensions:
- Add a freshness warning if the index or a vendor-doc page is older than 7 days.
- Return the source file path and fetched date with every section so each answer is citable.
- Add vendor-docs questions to `brain-bench.json` and gate on it. Consider a top-3-sections fallback only if the bench shows truncation.
An embeddings tier is not justified now; Margot already covers synonym queries.

## Musk lens

Delete first: the second text tree, two of three docs fetchers, the idea of a server. Simplify: photos leave the vault, indexes stay. Speed up: pull at session start so the 10 ms lookup is never stale. Automate last: only the weekly vendor-docs refresh.

## Trump lens

The win is one headline: "one brain, same answer on every machine, with a date on it." Leverage: vendors already host their own docs MCP or llms.txt, so we borrow their freshness instead of paying to mirror it. We lose nothing by skipping a vector database; Claude Code itself dropped one.

## Open questions

1. Are the 659 markdown files in the old tree a subset of the canonical one? Needs a diff.
2. Who calls `second-brain-mcp` today (it exposes `foo_*` and `unite_group_*` tools), and what breaks if it is retired?
3. Does `brain.js check` pass on the canonical tree today, and what does each of the three fetchers cover that the others do not?
4. Is there an official Anthropic docs endpoint (one search found none)?
5. Where should the photos live (Mini SSD per founder rule; the MacBook must stay clear)?

## Sources (accessed 2026-10-22)

- https://llmstxt.org/
- https://seroundtable.com/google-ai-llms-txt-39607.html
- https://www.digitalapplied.com/blog/llms-txt-in-practice-adoption-evidence-2026
- https://github.com/upstash/context7
- https://developers.openai.com/learn/docs-mcp
- https://glama.ai/mcp/servers/julianoczkowski/anthropic-docs-mcp-ts
- https://smartscope.blog/en/ai-development/practices/rag-debate-agentic-search-code-exploration/
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- https://blog.starmorph.com/blog/karpathy-llm-wiki-knowledge-base-guide
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Local measurements 22/10/2026: `du`/`find` on `~/2nd-brain/Wiki` and `~/2nd-brain/2nd Brain/Wiki`; `brain.js` header.
