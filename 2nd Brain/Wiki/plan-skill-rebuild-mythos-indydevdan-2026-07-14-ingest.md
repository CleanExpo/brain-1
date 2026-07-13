---
type: wiki
updated: 2026-07-14
creator: IndyDevDan
source_url: https://www.youtube.com/watch?v=DzbqeO_diOQ
---

# Plan F3: Rebuilding the /plan Meta Skill for Mythos-Class Models

**Why this matters:** IndyDevDan rebuilds his year-old /plan spec prompt from scratch as "plan F3" (Plans For Fable 5), arguing the planning skill is the single highest-leverage prompt an agentic engineer owns and must never be outsourced to the model's default planner. The rebuild deliberately trades speed and cost for performance (perf > speed >= cost), producing HTML-first, image-embedded, self-updating plans treated as living artifacts in the codebase. Directly applicable to upgrading the estate's spm/technical-plan skills for Fable 5.

## Core thesis

- Great planning is great engineering. The two constraints of agentic engineering are **planning and reviewing**; upfront plan investment improves both, and the payoff grows with every new Mythos-class model.
- Handing planning to a built-in /plan (Claude Code, Codex, OpenCode) forces the model to guess your intent — you lose end-to-end control of results.
- "Template your engineering": encode your domain expertise into a plan format the agent must reproduce. The templated sections get filled; everything else stays verbatim. This is what pulls results out of the normal distribution.
- Trade-off trifecta: perf / speed / cost. For state-of-the-art results, explicitly sacrifice speed and tokens ("spending to win"). Priorities stated in the spec itself.

## Audience trifecta

- Every plan has three consumers: **you, your engineering team, your AI agents.** Most engineers over-index on one. HTML + images serve all three (visual for humans, richer tokens for agents).
- Counter to the "templating limits the model" critique: a strict format PLUS a free-form Notes section ("let the agent run free") beats unstructured planning ~9/10 times — the agent added an unprompted feature-parity matrix there.

## Plan F3 template properties (the new sections)

- **HTML-first output** — HTML gives agents more useful tokens (cites an Anthropic piece); easier to read, update, and consume than markdown for large plans.
- **Embedded images** — hero image, one image per problem/solution, one per phase, optional in Q&A/notes. Generated via a ~200-line Astral UV single-file script wrapping GPT Image 2 (create + edit), run in parallel, wide format, high quality. Image rules: professional, 1-2 ideas max, under ~10 words of text in the image, synced visual identity with the HTML styling, theme derived from the original user prompt.
- **Rich updatable header metadata** — created (single value) plus append-only comma-separated lists for: modified times, commits, agent names, session IDs, back references, forward references. Rendered as a collapsible details block.
- **Purpose / Problem / Solution** — with sentence-count restrictions (problem 2-8 sentences, solution ~4); be careful which restrictions you place on the model.
- **Existing files / New files** sections for the builder agent.
- **Implementation phases** — always phased, executed top-to-bottom, each phase self-contained and validatable, with nested step-by-step tasks and an embedded live checklist. Task states: idle (empty), work-in-progress, X = complete, F = failed (explicit failure mode: mark F and move on if truly blocked).
- **Per-phase testing strategy + validation commands** — closed loop: "do not exit this phase until every box is checked and every command passes"; final validation commands at plan level mirror the per-phase tests.
- **Questionable (Q&A) section** — togglable interactive question session, default false; keep pushing toward ZTE (zero-touch engineering) but allow stepping into the loop when stakes warrant.
- **Amendments section** — append-only running history of changes made after the plan was executed (fed by update workflows).
- **Notes** — free-form agent space, rich HTML allowed.

## Workflow architecture (one unified skill, five workflows)

- No cross-skill dependencies — a stand-alone skill deployable to any codebase. Workflows live as five files in a `workflows/` directory, dispatched via a routing table in SKILL.md (when to call each + which file to read) — the "meta skill cookbook" pattern.
- **create-plan** — parse prompt, explore codebase + `ai_docs`/`app_docs` variable dirs, design, write HTML plan, generate images (parallelized), optional questionable step, final step opens the plan in IDE (variable, default `code`) and browser (variable, default Chrome).
- **update-plan** — surgical edits, update metadata lists, record the change in Amendments.
- **update-references** — maintain back/forward references as future plans and AI docs appear; the plan is a living artifact the agents keep current.
- **build-plan** — fresh-context builder agent (one agent, one prompt, one purpose): read the plan, all images, back references depth 1; execute phases top-to-bottom; announce each phase; update task/phase statuses live; loop until tests pass; never start the next phase early; final validation; update metadata; report per phase.
- **image-generation** — split into create and update sub-workflows; shared output dir keyed by plan name; extracted as a sub-workflow because other workflows call it.

## Process meta-lessons (how he built it)

- Start by hand-writing `raw.md` (often paper first): what/why, priorities, audience, then a **property list** — the sections/behaviors the system must have — then order them. This primes your own thinking and becomes agent context. Bring the agent in only after the vision exists.
- Investment rule: the more a skill/resource/harness will be reused, the more upfront time it deserves; a meta skill (a prompt that creates other prompts) used thousands of times deserves the most.
- `git init` immediately, even for a skill repo — cheap rollback.
- Corrective prompt that sticks: "All future prompts: be surgical. Do only what was asked for" — models blow up single requests into extra work.
- Information-dense keywords: KISS (simplify to the core), ultra-think (maxes thinking for one execution in Claude Code); QQQ as a jump-to search marker in long prompts.
- Opus 4.8 on **high** effort covers ~90% of work; bump to extra-high when more intelligence is needed. The template works on lower-class models (80-90% of results) but is designed to saturate Mythos-class capability.
- Roadmap: SVG support for node/diagram content (images cost tokens/time to update); multimodal specs are coming — text + images now, audio then video next.

## Related

- [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]] — same creator; the planning-vs-reviewing constraint framing this video builds on.
- [[building-great-agent-skills]] — skill authoring patterns this meta-skill exemplifies.
- [[prompting-claude-fable-5]] — Fable 5 prompting levers the template is tuned for.
- [[claude-skills-patterns-2026-06]] — broader Claude skill design patterns.
