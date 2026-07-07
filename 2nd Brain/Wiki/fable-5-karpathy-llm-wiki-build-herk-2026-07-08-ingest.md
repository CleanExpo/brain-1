---
type: wiki
source: "Fable 5 + Karpathy's LLM Wiki is Basically Cheating — Nate Herk | AI Automation (YouTube: https://www.youtube.com/watch?v=hQvwMj7IJe4, pub 2026-07-04). Karpathy gist: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f"
integrated: 2026-07-08
tags: [fable-5, llm-wiki, karpathy, obsidian, routing, second-brain, ingest-workflow]
updated: 2026-07-08
---

# Fable 5 — Building a Karpathy-style LLM Wiki (Nate Herk)

**Tier 3** — creator build tutorial implementing Andrej Karpathy's "use LLMs to build personal
knowledge bases" idea, with Obsidian as the front-end. Companion how-to to our own Karpathy-pipeline
audit.

## Thesis

Ingest your raw sources (transcripts, PDFs, URLs) into an **LLM wiki**: the AI reads each source and
splits it into many **cross-linked markdown wiki pages**, maintained with **routing rules** so an
agent can crawl the index/log/backlinks and find anything fast. The value isn't the ingest — it's
what the model can *do* once it has all the connected context. Because it's **just markdown files
with routing**, you're not locked to Claude Code: connect Hermes, Codex, or anything to the same
vault.

## Setup (Karpathy's method, ~5 min)

1. Install **Obsidian**, create a new vault (Herk keeps his vaults *inside* his "Herk 2" AI-OS
   project so the OS can see multiple topic-split wikis).
2. Open the vault folder in Claude Code (terminal or VS Code).
3. Copy **Karpathy's LLM-wiki gist** verbatim into Claude, plus a screenshot of the setup, with:
   *"You are now my LLM wiki agent. Implement this exact idea file as my complete second brain. Guide
   me step by step. Create the CLAUDE.md schema with my full rules, set up the index, the log, define
   folder conventions, and show me the first ingest example. From now on, every interaction follows
   the schema."*

## Vault anatomy (what the schema builds)

- **`raw/`** — where you drop sources; the AI reads everything here and ingests it into the wiki.
- **`wiki/`** — the split pages; one source can become 5–10+ (or 50) cross-linked pages. May
  auto-organize into subfolders (comparisons / concepts / entities / sources / techniques / tools /
  topics).
- **`index`** — table-of-contents of tools/techniques/pages with backlinks.
- **`log`** — every batch/single ingest recorded so the AI can incrementally build & maintain.
- **CLAUDE.md** — holds the schema + routing rules; acts as the **router** telling agents where to
  look. This is the whole trick: CLAUDE.md-as-router (mirrors what Claude Code itself is doing over
  your projects/context).

## Flat vs structured (the real decision)

- **Structured** (subfolders by concept/tool/technique) suits diverse content like his YouTube-
  transcript wiki.
- **Flat** (everything at one level) is often *better* for homogeneous content like meeting
  transcripts — so the AI can search all of it easily; let it stay flat until sweeps find natural
  folders. Rule: **make the structure make sense to the AI *and* to you.**

## Ingest demo + the payoff

Ingested two sources — a Fable 5 / Mythos 5 **system-card PDF** (dropped into `raw/`) and an
**OpenAI GPT-5.6 Soul URL** (pasted, "read and ingest") — one prompt. ~10–12 min → **20 fully
cross-linked wiki pages**. The payoff was an emergent cross-source link (both sources referenced each
other; it flagged that OpenAI benchmarked GPT-5.6 against a Mythos *preview*/April predecessor with a
*different harness*, so the numbers don't line up — an insight easy to miss reading them separately).

Multiple wikis in one AI-OS (YouTube-transcript wiki + "Herk Brain" meeting-recordings wiki) let
Fable pull cross-context stats and one-shot artifacts (e.g. a branded "6-month journey" visual).

## Fable vs Opus note

Fable is overkill for the *ingest* itself (switch to Opus for ingesting to save cost). Fable earns
its price on what it does *after* the data is there — e.g. turning a messy transcript-connection blob
into a beginner-friendly HTML explorer from one emotionally-phrased prompt; Opus "doesn't understand
what that means as well as Fable" (Herk spent nearly a full day with Opus on a version he wouldn't
ship). Caveat noted in-video: a tweet (Thor) says Anthropic plans to bring Fable back into
subscriptions after the July 7 window, timing unspecified.

## Why it matters to the estate

This *is* our vault's operating model (Sources/ → raw ingest → cross-linked Wiki/ pages → index/log
+ routing). Confirms our design choices and the "markdown + routing = portable across agents" thesis
behind [[second-brain-standard]]. The flat-vs-structured heuristic is directly actionable for our
Wiki/ organization. See our stack-specific critique in
[[_archive-may-2026/spec-karpathy-pipeline-audit-2026-05-15]] (Phill already runs ~85% of this; the
one gap was L1 auto-scrape).

## Related

- [[second-brain-standard]]
- [[fable-5-second-brain-arms-robonuggets-2026-07-08-ingest]]
- [[_archive-may-2026/spec-karpathy-pipeline-audit-2026-05-15]]
- [[synthex-karpathy-research-council-2026-05-19]]
