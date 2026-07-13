---
type: wiki
updated: 2026-07-14
creator: Matt Pocock
source_url: https://www.youtube.com/watch?v=UzMNBN6xLLA
---

# Pocock: 9 Things People Get Wrong With /grill-* Skills

## Why this matters

Pocock's /grill-me and /grill-with-docs are plan-mode replacements that rely on the *operator's* planning skill — they aid the engineer, they don't replace one. The estate's `grill-me` skill (adapted from Pocock's /grill-me, routed via skills/index.md) inherits these failure modes, so the corrections below should flow into it. Core lens: grilling is question-answering, and questions split by fidelity (Shape Up language) — low-fidelity questions are grillable via Q&A; high-fidelity questions (feel, UI, "one form or many pages?") need a prototype or the built thing.

## The 9 mistakes and corrections

1. **Grilling ungrillable questions.** Trying to answer high-fidelity questions ("how will this UI feel?") in a Q&A session. Correction: recognise the question class; only low-fidelity questions (route URLs, naming, data shape) resolve by answering.
2. **No prototyping handoff loop.** When an ungrillable question surfaces, people stall in the grill. Correction: handoff (his handoff skill) to a dedicated prototyping session, answer the question at high fidelity, then handoff *back* into the original grill session to continue. Grill → prototype → grill is his standard session shape.
3. **Scope too large.** Big scopes hide high-fidelity questions and force planning far into the future off no solid foundation — the "days of scheduled tasks" failure that produces crap. Correction: build off something that works; keep grill scope small.
4. **Blowing into the dumb zone.** Long grills push past ~120k tokens, where he estimates state-of-the-art models' attention degrades and decisions get stupider, forcing awkward compact/handoff mid-grill. Correction: ask the agent to decompose a large scope into smaller scopes *up front*, then grill each individually inside the smart zone.
5. **Too passive.** Sitting back lets the agent "ask 200/540 questions", explode scope, and drop to too-low fidelity. Correction: it's a conversation, not an interview — you own direction, scope, and keeping it on track.
6. **Too active (pigheaded).** The opposite pole: endlessly grilling low-fidelity minutiae when you need to get to code and see the thing. Correction: locate yourself on the passive↔active axis each session.
7. **Throwing away the grilling context.** The craziest one: people finish a grill, `/clear`, then run /two-prd in a fresh window — discarding ~100k tokens of design decisions. Correction: every decision must become code or a handoff artifact. If budget remains, implement immediately in the same session; if not, generate the PRD *from within* the grill session.
8. **Too dumb a model for grilling.** Grilling leans on *parametric* knowledge (innate system understanding that prompts off-the-wall suggestions you hadn't considered), which needs a big frontier model. Implementation is mostly *contextual* (plan + files to copy), so a dumber/cheaper model is fine there — most people invert this.
9. **Not grilling in parallel.** Run two grill sessions at once, bouncing between them like two Slack threads; it doubles planning throughput. Three if one is long-running (e.g. research); parallelism grows with practice.

## Corrections to flow into the estate grill-me skill

- Add a **fidelity gate**: when a question is ungrillable, the skill should route to a prototype handoff (session-handoff exists in the estate) rather than force an answer — the current skill has Shape Up fidelity language but no prototype-loop exit.
- Add a **scope pre-decomposition step**: agent proposes smaller grillable scopes before questioning starts on anything large.
- Add a **context-budget rule**: stay under ~120k; if approaching it, emit the handoff/PRD artifact *inside* the session — never instruct a fresh-context PRD.
- Add a **model floor**: grilling runs on Opus/frontier tier (parametric-heavy); implementation may downshift (contextual-heavy) — aligns with the estate model ladder in [[opus-fable-mode-skill-model-routing-herk-2026-07-08b-ingest]].
- Operator guidance: name the passive↔active axis in the skill preamble; recommend 2 parallel grills.

## Related

- [[research-mattpocock-code-patterns-2026-05-15]] — prior estate research on Pocock's patterns.
- [[plan-skill-rebuild-mythos-indydevdan-2026-07-14-ingest]] — parallel planning-skill doctrine.
- [[building-great-agent-skills]] — skill-authoring principles the corrections land through.
- [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]] — same operator-skill-over-automation thesis.
