---
type: wiki
updated: 2026-07-01
tier: tier-2
tags: [skills, skill-authoring, agent-design, ingested-2026-07-01]
source: "https://www.youtube.com/watch?v=UNzCG3lw6O0"
author: Matt Pocock (AI Engineer World's Fair 2026)
---

# Building Great Agent Skills — The Missing Manual

Matt Pocock's framework for escaping "skill hell" — a shared **rubric** for telling a
good skill from a bad one and making any skill better. Source: AI Engineer World's Fair
2026 talk (`Sources/` ingested 2026-07-01). The framework is itself encoded as a skill in
his repo: `mattpocock/skills → skills/productivity/writing-great-skills/SKILL.md`.

This is the foundation document for our own global skill-authoring standard — see
[[skills-architecture-audit-2026-05-15]] and the `/spm` spec that builds on it.

> **Leading words to adopt empire-wide:** *context load*, *cognitive load*, *context
> pointer*, *leg work*, *sediment*, *no-op*, *deletion test*, *single source of truth*,
> *vertical slice*. These are the dense tokens the rubric runs on.

## The problem — "skill hell"

After tutorial hell and framework hell comes **skill hell**: hundreds of freely available
skills, no way to tell good from bad, people stacking "just one more skill, bro" and not
getting the promised results. The missing piece is **no shared rubric** for what makes a
skill great. The fix is a four-part checklist.

## The Skill Checklist — four gates

### 1. Trigger — how the skill is invoked

Decide **user-invoked vs model-invoked**. Every skill *can* be user-invoked. A skill
becomes model-invoked when its `description` is exposed to the agent's context as a
**context pointer** the model may choose to follow.

| | Model-invoked | User-invoked (`disable-model-invocation: true`) |
|---|---|---|
| Who fires it | Agent or user | User only |
| Cost | **Context load** — every description sits in context, costing tokens *per request* and adding a thing for the agent to weigh | **Cognitive load** — the pilot must remember the skill exists and when to call it |
| Risk | **Unpredictability** — the model may decline to follow the pointer even when perfect; forces you to *eval* that skills fire at the right time | Predictable — removes a whole class of problem |

Neither is free. Pocock's own repo prefers **user-invoked** (full control, minimal agent
context load, accepts higher pilot cognitive load). `superpowers` prefers **model-invoked**
(gives the agent superpowers, accepts context load + unpredictability). Choose per skill;
tamp down the count of model-invoked skills so you don't carry 100 descriptions in context.

### 2. Structure — how the skill is laid out

Two units compose most skills:
- **Steps** — the step-by-step procedure the skill walks through.
- **Reference** — supporting material the steps need (templates, definitions).

A skill can be all-steps, all-reference, or both. Write from scratch by: work out the
steps → write them → work out what reference each step needs → put reference in its own
zone.

**Tip 3 — make `SKILL.md` as small as possible.** Smaller skills are easier to maintain,
audit, and reason about; every word shaved is a token shaved *per invocation*.

**The branch test → context pointers.** If a piece of reference is only used on *one
branch* of the skill's use, it should not live in `SKILL.md`. Move it to a sibling `.md`
file and leave a **context pointer**: a one-line "if you need the X template, go to this
file." The agent pulls it in only on the branch that needs it. (Example: his
`domain-modeling` skill has 2–3 branches — update `context.md` glossary, write an ADR, or
neither — so both templates live behind pointers, not in `SKILL.md`. His `2prd` skill has
one branch and always needs its template, so it stays inline.)

> **This is the core of Phill's amendment**: architect `.md` files so design/reference
> elements are *pulled efficiently on the branch that needs them* and leave no cache/bloat
> behind on branches that don't.

### 3. Steering — getting the agent to actually do what you want

**Leading words.** Certain words pack dense meaning into a small space. Put the leading
word in the skill text; the agent repeats it back in its thinking tokens and output, which
re-emphasises the behaviour and changes what it does. Example: instead of a paragraph
saying "don't code layer by layer, build a small slice first," use the leading word
**vertical slice** — it triggers the agent's prior and you can *verify it worked* by
watching the reasoning trace say "we'll do this as a thin vertical slice." If the agent
isn't complying, make your leading words more consistent and more powerful, and hunt for
better ones (agents help you find them).

**Increasing leg work per step.** Agents under-invest in a step when they can see the
final goal (classic: plan mode's "ask clarifying questions" rushes because it sees "create
a plan" ahead). Fix by **splitting one skill into separate skills so the agent sees one
step at a time** — hiding the future step forces full leg work on the current one. Pocock
split clarifying-questions into `grill-with-docs`, which hands off to `2prd` only after it
completes. Not always needed, but unmatched when you want an extra chunk of effort on a
phase.

### 4. Pruning — making it as small as possible

Massive skills are a *symptom* of these failure modes:
- **Duplication / no single source of truth** — never repeat a reference (PRD template,
  "what is a test seam") across steps or files. Each part has **one** home.
- **Sediment** — shared docs accumulate everyone's additions because no one feels brave
  enough to delete. Fix by structure first: is the added material relevant to *all*
  branches? If not, move it to the right branch; if stale or irrelevant, **kill it dead**.
- **No-ops** — instructions that look like they do something but don't change agent
  behaviour. Detect with the **deletion test**: delete the paragraph and ask "would the
  agent still do this?" (e.g. "write a long detailed commit message" — it would anyway →
  delete it). No-ops are especially common when an agent writes the skill.

## The full sweep (review any skill against this)

1. **Trigger** — firing at the right times? imposing context load or cognitive load?
2. **Structure** — split into steps + reference? branch-only material moved out of
   `SKILL.md` behind context pointers?
3. **Steering** — text condensed into leading words? watch them appear in reasoning
   traces. Should this split further to increase leg work by hiding the future phase?
4. **Pruning** — single source of truth, no sediment, no crud, **no no-ops** (deletion
   test).

## How this maps to our system

- We already practise much of this: the Library check-out/check-in model (on-demand bodies
  = context-pointer pattern), `disable-model-invocation: true` on `judge`/`spm`/`session-handoff`
  (deliberate user-invoked control), the 200-line soft cap (the "small `SKILL.md`" rule),
  and the 3-place catalog rule (single source of truth). See `~/.claude/skills/CLAUDE.md`.
- **Gap Phill is closing:** no single *global* skill enforces this rubric on every new or
  edited skill, and our `.md` reference architecture doesn't yet have a disciplined
  context-pointer + design-element convention that guarantees efficient pull with no cache
  bloat. That global standard is the `/spm` deliverable seeded from this page.

## Related
- [[claude-skills-patterns-2026-06]] — Anthropic-employee + creator skill patterns (Tier-3)
- [[skills-architecture-audit-2026-05-15]] — prior audit of our skill catalog
- [[research-mattpocock-code-patterns-2026-05-15]] — earlier Pocock research
- [[board-deliberation-skills-architecture-2026-05-15]] — board call on skills architecture
