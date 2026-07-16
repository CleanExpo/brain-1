---
type: wiki
updated: 2026-07-15
source: Sources/Completed/How I Turned Claude Into My Personal Assistant (Complete System)
---

# Claude Personal-Assistant System (Chase AI, 2026-07-15)

## Why this matters

Chase AI's complete personal-assistant setup — the skills and automations running his agency, research, and content — claims 5–10 hours/week saved. The architecture is three buckets (productivity/sales, research, content) of low-decision grunt work turned into skills, organised through an Obsidian vault the estate already exceeds (OKF + brain.js). The transferable value is the concrete skill designs: email triage with per-bucket actions, a daily multi-source intel brief, and a publish-triggered content cascade.

## Productivity / sales bucket

- **Email triage (daily 8am)**: Gmail via the Claude connector; classifies last-24h mail into **leads / urgent / warm / sponsors / meetings / noise**. Per-bucket actions: sponsors → auto-draft boilerplate reply + media-kit link; leads → validate the website form data (budget, timeline, coherence), run background web research on the company, return a go/no-go recommendation, and on "go" draft a reply with a calendar link; urgent → drafted reply; everything else just marked. Output: a markdown summary report into the Obsidian vault. Human stays the arbiter on leads.
- **Proposals**: post-discovery-call recap (from the call-recorder tool) → Claude generates a branded PDF (engagement, timeline, investment, signature block) + a Drive link + a draft email to the client.

## Research bucket

- **Daily brief** (combined with email triage into one local morning routine inside Claude Code): GitHub API trending AI repos (top-10 of the week, top-5 created in last 30d, fastest-growing 24h/30d), X headlines, YouTube trending with creator/views/subs — the signal is views *disproportionate to* subscriber count — plus a general web search. Raw data is the value; AI's "content opportunity" analysis is hit-or-miss.
- **X-pulse**: a Railway app running 24/7 that pushes the top trending AI tweet to Telegram roughly hourly, tracking key accounts (Claude/OpenAI team) — immediate awareness without refreshing feeds.
- **On-demand**: `/deep-research` (built-in dynamic workflow, up to ~100 adversarial sub-agents — powerful, token-heavy, underused) and a **YT-pipeline skill**: search YouTube for a topic → send URLs to NotebookLM via the unofficial `notebooklm-py` CLI → NotebookLM does transcript synthesis on Google's servers (zero Claude tokens) → returns throughline, disagreements, and why-care.

## Content bucket

- **Hooks/outlines + packaging**: skills trained on an exemplar creator's (Callaway) hook/transition/title patterns; used as a brainstorming counterpart, never a ghost-writer — "taste" tasks stay mixed-initiative.
- **Content cascade** (noon + 8pm daily): detects a newly published YouTube video by the author → fetches transcript → rewrites it as a blog post, LinkedIn post, and tweet in the author's own voice, per-format voice variants.
- **Voice-skill training method**: give Claude your own writing examples → have it draft the skill → it generates → you eviscerate the output line-by-line → it updates the skill → repeat ~10 cycles, then keep correcting live. Explicit warning: there is no one-shot self-improving voice skill; the human-in-the-loop destruction cycle IS the method.

## Obsidian layer ("Karpathy method")

Vault → `raw` / `wiki` / `output` subfolders, each with an `index.md` table-of-contents so Claude navigates by map, not keyword grep. Framing: Obsidian is a filing cabinet for Claude, not intelligence — the payoff is lower token cost and sustained accuracy as the corpus grows. Dashboards/command centers are the observability layer on top (run automations, read briefs in one place).

## Estate mapping

- The Obsidian layer is already implemented and exceeded here: [[second-brain-standard]] (OKF indexes + brain.js deterministic retrieval + prove-it gate).
- NotebookLM off-token synthesis: estate has `nlm-skill` / `notebooklm-overlay`; the YT-dive→NotebookLM pipeline is a composition worth naming.
- X-pulse's hourly ping violates the estate's edge-trigger alert doctrine — adopt the source concept but fire on state CHANGE only.
- Gaps worth building as skills: morning inbox triage with per-bucket actions, daily multi-source intel brief, publish-triggered content cascade (voice gated through `nexus-copywriter`).
- Voice-training destruction cycle matches how `nexus-copywriter` was calibrated; reusable for per-brand voice packs.

## Related

- [[agentic-engineering-harness-2026-05-21]] — same lean-rules/scoped-skills doctrine.
- [[fable-5-loops-ship-75-prs-rasmic-2026-07-11-ingest]] — build-the-loop-manually-then-codify meta-lesson applies to every skill above.
