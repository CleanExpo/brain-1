---
title: "Fable Playbook Technique — Research Dossier"
type: research-dossier
created: 2026-06-15
topic: "Make ANY model behave like Claude Fable 5 by mining Claude Code JSONL sessions"
primary_source: "[[Make ANY Model Think Like Fable in Minutes]]"
status: corroborated
feeds: "Fabel-Prompt-Engineer repo — fable-playbook-generator project"
---

# Fable Playbook Technique — Research Dossier

Consolidated investigation behind the build spec for the **Fable Playbook
Generator** feature in `CleanExpo/Fabel-Prompt-Engineer`. Evidence-tagged per
the repo's Evidence Standard.

## 1. The core claim (primary source)

[VERIFIED] Mark Kashef, *"Make ANY Model Think Like Fable in Minutes"*
(YouTube `B95cu7seTm8`). Thesis: you cannot clone Fable 5's weights, but you can
recover much of its *behaviour* by:

1. Claude Code / Codex conversations live as **JSONL files** on disk
   (`~/.claude/projects/{escaped-path}/*.jsonl`). [VERIFIED — confirmed by
   multiple independent sources below]
2. Each JSONL line carries metadata: timestamps, **the model that produced each
   message** (`message.model`), the prompt, the assistant response, the plan,
   and the **tool calls in order**.
3. Strip the bloat (tool results, echoed file contents, command output) down to
   a lightweight transcript: timestamp · model · ask · response · tool calls.
4. Filter by model → pull every turn from `claude-fable-5` into one corpus;
   do the same for your fallback model (e.g. `claude-opus-4-8`).
5. Compute **behavioural metrics as real numbers**, not impressions: message
   volume, tool-use counts, action-sequence order, ratios like
   *reads-before-edits* and *tests-after-edits*, turns-per-task.
6. Put the two models **side by side** to measure the delta (Fable plans before
   acting, fewer turns, tighter tool rhythm).
7. Distill findings into a **playbook.md** and inject it via a **hook**
   (SessionStart), a **skill**, or **CLAUDE.md**.

[INFERENCE] The technique is essentially a behavioural-cloning-by-prompt loop:
the playbook is a system-prompt overlay, not a weight change — so it lifts
weaker/cheaper/open-source models toward Fable's *rhythm*, never its raw
capability.

## 2. The HuggingFace datasets he references (second/third mentions)

[VERIFIED] Open-sourced Fable 5 Claude Code session traces exist publicly:

- `armand0e/claude-fable-5-claude-code` — community Fable-5 Claude Code traces;
  JSONL, native Claude Code transcript format. README recommends the **`teich`**
  package to convert to OpenAI-style chats and to extract/anonymise
  (`teich extract claude --model fable-5`).
- `armand0e/fable-5-claude-code-preview` — preview cut of the same.
- `victor/fable-5-boeing-747-trace` — full session transcript of Fable 5
  building a procedural Boeing 747 in Three.js with a headless-screenshot vision
  self-verification loop (~30 min). Canonical "working rhythm" exemplar.
- `sakmkmk2/Vibe-Coding-Claude-Fable-5` — additional vibe-coding traces.

[INFERENCE] These are the "go to this link in HuggingFace" the video points at,
and the fallback corpus for anyone who lacks their own Fable history. They
provide a ready-made `claude-fable-5` corpus for step 4 above.

## 3. Corroborating tooling (third mentions)

- [VERIFIED] **`teich`** — parses Claude Code JSONL, filters out limit-hits and
  model switches, knows the exact tool schemas/descriptions, converts to
  OpenAI-style chats, and anonymises. The canonical extractor for this corpus.
- [VERIFIED] `kropdx/unofficial-claude-code-prompt-playbook` (GitHub) —
  production-grade LLM system-prompt architecture *derived from local analysis
  of Claude Code prompt patterns*. Independent instance of the same "mine the
  agent, distill a playbook" method.
- [VERIFIED] `Piebald-AI/claude-code-system-prompts` (GitHub) — full extracted
  Claude Code system prompts + 27 tool descriptions + subagent prompts, updated
  per CC version. Ground truth for what "good agent" prompting looks like.
- [VERIFIED] Simon Willison, *"A new way to extract detailed transcripts from
  Claude Code"* (simonwillison.net, 2025-12-25) — independent confirmation of
  the JSONL transcript-extraction workflow.
- [VERIFIED] Pattern-mining precedent: promote a pattern once seen **3+ times**
  (memory-mcp pattern-mining docs) — a concrete threshold for the distiller.

## 4. The authoritative behaviour set (strongest source of all)

[VERIFIED] Anthropic's official **"Prompting Claude Fable 5"** doc
(`platform.claude.com/docs/.../prompting-claude-fable-5`) publishes the exact
behaviours the video tries to reverse-engineer. These are verbatim,
copy-pasteable prompt blocks and are the **ground truth** the generated playbook
should converge on:

- **Act when you have enough info** — no over-planning, no re-deriving settled
  facts, recommend don't survey.
- **No unrequested tidying/refactor** — simplest thing that works; validate only
  at system boundaries.
- **Lead with the outcome** — brevity by selection, not by fragment/arrow-chains.
- **Pause only when genuinely blocked** — destructive/irreversible action, real
  scope change, or input only the user has.
- **Ground progress claims** — audit each claim against a tool result before
  reporting; never fabricate status.
- **State the boundaries** — when the user is thinking out loud, deliver
  assessment and stop; don't act until asked.
- **Parallel subagents** — delegate independent subtasks, keep working.
- **Memory system** — one lesson per file, record corrections *and* confirmed
  approaches, don't duplicate, delete what's wrong.
- **Communication-style addendum** — terse shorthand fine between tool calls;
  the final summary is a *re-grounding* for a reader who saw none of the work:
  outcome first, complete sentences, no invented vocabulary or arrow chains.
- **send-to-user tool** — for long async runs, surface verbatim content mid-turn.

[INFERENCE] This is the decisive design move for the build: the generator does
**not** invent behaviours from scratch. It mines the user's JSONL to *measure
the gap* between their fallback model and Fable, then renders the relevant
official Fable behaviours into a targeted, personalised playbook. Measured delta
(from JSONL) + verified behaviour catalogue (from Anthropic) = the playbook.

## 5. So what — the build implication

The Fable System repo already *injects* engine prompts; what it lacks is the
**generator** that turns a user's own session history into the injectable
playbook. That is the additive feature: `fable-playbook-generator`.

- Local CLI (`scripts/fable-distill.mjs`): scan `~/.claude/projects/**/*.jsonl`,
  strip to lightweight transcripts, compute per-model metrics, emit a corpus.
- Pure lib (`lib/playbook.ts`): parser + metrics + model-vs-model diff + the
  synthesis prompt.
- Serverless route (`app/api/playbook`): corpus + verified Fable behaviours →
  Claude → `FABLE_PLAYBOOK.md`.
- UI tab: upload/paste corpus → view → copy/download the playbook.
- Knowledge: the §4 behaviour catalogue as the grounding file.

## Sources

- [Make ANY Model Think Like Fable in Minutes](https://www.youtube.com/watch?v=B95cu7seTm8) — Mark Kashef (primary)
- [armand0e/claude-fable-5-claude-code](https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code)
- [armand0e/fable-5-claude-code-preview](https://huggingface.co/datasets/armand0e/fable-5-claude-code-preview)
- [victor/fable-5-boeing-747-trace](https://huggingface.co/datasets/victor/fable-5-boeing-747-trace)
- [sakmkmk2/Vibe-Coding-Claude-Fable-5](https://huggingface.co/sakmkmk2/Vibe-Coding-Claude-Fable-5)
- [Anthropic — Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
- [kropdx/unofficial-claude-code-prompt-playbook](https://github.com/kropdx/unofficial-claude-code-prompt-playbook)
- [Piebald-AI/claude-code-system-prompts](https://github.com/Piebald-AI/claude-code-system-prompts)
- [Simon Willison — extracting transcripts from Claude Code](https://simonwillison.net/2025/dec/25/claude-code-transcripts/)
