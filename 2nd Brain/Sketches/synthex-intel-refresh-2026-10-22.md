---
type: sketch
component: synthex-intel-refresh
status: draft
appetite: 1w
rabbit_holes: [x-and-discord-access, scrape-licensing, false-positive-staleness, polling-cost]
no_gos: [agents-editing-synthex-code, paid-api-sign-ups, public-posting, raw-scrapes-inside-synthex]
created: 2026-10-22
---

# Synthex intelligence refresh: keep the knowledge current without bloating the system

Fat-marker sketch. Words only. Needs a `/grill-me` before any build.

## The problem, in one day's evidence

On 22/10/2026 the research for [[synthex-intel-00-hub]] found:
- OpenAI shut down Sora 2 and its video API on 24/09/2026, and `gpt-image-1`, `o1`, `o3-mini` and `o4-mini` shut down on 23/10/2026.
- Synthex still names `dall-e-3` (shut down 12/05/2026) as a default in its campaign concept studio, and names retired `claude-3-*` models about 30 times in its config.
- Anthropic's newest API version removes `temperature`. That is harmless today but breaks on an SDK upgrade.

Model and platform facts now go stale in weeks. Nobody re-reads 300 wiki pages. Loading the whole wiki into every Synthex agent would bloat every prompt.

## The shape: three loops and one rule

```
 vendor docs ──weekly──▶ Loop 1 watcher ──diff──▶ 05 page + "stale ID" finding
 market sources ─fortnightly─▶ Loop 2 digest ──distil──▶ 02/03/06 pages
 Synthex agent ──asks──▶ Loop 3 lookup ──one section──▶ agent; results ──▶ Outcomes/
```

**Rule:** raw material lands in `Sources/`, gets distilled into a cited wiki page, and the raw file is archived. Synthex only ever reads distilled page sections by name. Nothing raw enters Synthex.

### Loop 1: vendor-docs watcher (first slice)
- Weekly. It reads the deprecation, changelog and models pages listed in [[synthex-intel-05-llm-vendor-docs-2026-10]] (Anthropic, OpenAI, Google, DeepSeek, plus the video and image vendors in [[synthex-intel-03-ai-marketing-platforms]]).
- It compares each page with last week's copy and writes only the changes into the 05 page under a dated heading.
- It searches Synthex's code for any model ID that a vendor page now lists as retired, or that retires within 60 days. Each hit becomes a finding for the Synthex backlog: file, line, retire date and suggested replacement.
- It never edits Synthex code. A human or a gated build agent does the fix.

### Loop 2: market digest
- Fortnightly. It polls the tracking list in [[synthex-intel-06-trends-and-signals]] (newsletters, public X posts surfaced by search, YouTube channels, vendor blogs and trade press).
- It uses the existing `source-ingest` skill to capture with a credibility rating, and the `wiki-ingest` skill to update pages in place.
- It caps the run at a fixed number of sources and pages, and states in the digest what it did not reach (X and Discord have no API access here).

### Loop 3: lookup on demand (Synthex side)
- A Synthex agent that needs context asks for a named page section (for example "the video row of the build, buy or call table"), through the existing deterministic wiki retrieval.
- It gets back that section and its sources, not the whole page.
- Campaign results go back to `Outcomes/` so the next brief learns from what happened.

## What already exists (reuse, do not rebuild)
- **`academy-weekly-llm-monitor`** already writes vendor model launches into the agent wiki (`Wiki/knowledge/ai-llm`). Its last log entry is 06/09/2026, so it has stalled. Loop 1 should revive and extend it, not replace it.
- The research pages live in the agent wiki at `Wiki/synthex-intelligence/` (moved 22/10/2026), where `second-brain-mcp` serves them. Obsidian sees them through a symlink.
- `source-ingest`, `wiki-ingest`, `wiki-query` and `wiki-lint` skills; the `claude-api` skill for model facts.
- The scheduled-task runners on the Mini.
- Synthex's image registry already carries `deprecated` flags. Loop 1 should feed it rather than duplicate it.

## Rabbit holes
- **X and Discord:** there is no API access. Either stay with search-surfaced public posts, or the founder decides on access. No scraping behind logins.
- **Licensing:** store summaries and links, never full copies of paywalled or copyrighted material.
- **False positives:** a model ID inside a test fixture or a historical changelog is not a live call. Findings must say where they found the ID.
- **Cost:** the watcher must run on a cheap model with a hard cap per run.

## No-gos
- Agents editing Synthex code directly from a refresh run.
- Signing up for paid APIs or data feeds.
- Posting anything publicly.
- Raw scrapes or transcripts inside Synthex.

## First slice, if the grill agrees
Loop 1 for OpenAI and Anthropic only. Done means: one weekly run writes a dated change list into the 05 page, and lists every retired or soon-retiring model ID in Synthex with file and line. It is proven by planting a retired ID in a scratch copy and watching the run flag it.
