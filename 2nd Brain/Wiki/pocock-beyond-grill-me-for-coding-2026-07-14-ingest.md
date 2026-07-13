---
type: wiki
updated: 2026-07-14
creator: Matt Pocock
source_url: https://www.youtube.com/watch?v=6BB6exR8Zd8
---

# Pocock: Grill with Docs replaces Grill Me for coding

**Why this matters:** Pocock has retired /grill-me for any work that touches a codebase, replacing it with **Grill with Docs** — the same relentless interview plus a DDD ubiquitous-language layer (`context.md`) and ADRs. The estate's `grill-me` skill was adapted from his original, so this supersession is directly relevant: for coding, the interview should read, challenge, and update a persistent domain glossary, not start from zero every session. The payoff he observes is fewer tokens, more aligned thinking traces, and code whose names match how you talk about it.

## Where Grill Me falls short on codebases

- Grill Me interviews one question at a time until shared understanding, walking every branch of the design tree — and it works; he gets daily praise for it.
- But every session he had to re-explain non-obvious domain jargon (e.g. "standalone video" = a video not attached to a lesson or course) because the agent had no persistent concept of it.
- Three recurring failures: the agent got verbose where a term of art already existed; his own fuzzy language went unchallenged; and good shared language landed on mid-session was never documented anywhere.

## The replacement: Grill with Docs

- Question: "what is the thinnest layer of documentation that gives the AI a leg up?" Answer: **ubiquitous language** from Eric Evans' Domain-Driven Design — one vocabulary shared by domain experts, developers, and the code itself.
- He first ran a separate ubiquitous-language skill alongside Grill Me (building `ubiquitous-language.md` mid-grill), then merged the two into **Grill with Docs**: identical grill-me text at the top, plus doc behaviors.
- Mechanics:
  - Reads a `context.md` at repo root — a bounded context's glossary of entities and terms. Huge monorepos get a context map with multiple `context.md` files; one big single-language repo needs just one.
  - A pointer to `context.md` lives in the repo-local CLAUDE.md ("domain docs, single-context layout, context.md at repo root").
  - During the grill it challenges language against the existing glossary, sharpens fuzzy language, discusses concrete scenarios, cross-references the code, and updates `context.md` as you go.
- **ADRs** cover what glossary sharpening can't: non-obvious decisions. Create one only when the decision is hard to reverse, would be surprising without context, and is the result of a real trade-off. The skill embeds an ADR format the LLM uses.

## The workflow in practice (pitches demo)

- Feature: add a "pitch" entity (Mr Beast axiom — design the packaging/title before the video). Grill with Docs opened by reading `context.md`, spotting that "standalone video" was already defined, and surfacing glossary tension *before* implementation talk.
- Questions it drove: pitch↔video cardinality (one-to-many), whether "standalone video" must be redefined (kept pitching as metadata on the video, no separate UI section), status semantics (free-form transitions, automate later), pitches with zero videos (yes — packaging-first), deletion behavior (on-delete restrict; archive over delete).
- Language decisions here cascade into everything: UI sections, all variable and file names derive from `context.md`. It looks like bikeshedding but is alignment work.
- Anti-bikeshed valve: at some point declare "good enough, ship" — you can refactor to new language later. He also mid-session asks it to save agreed terms into `context.md` and grill on anything unresolved first.

## Observed benefits and the routing rule

- Concise replies: shared language means fewer tokens to communicate; concision shows up in the model's thinking traces too, since it thinks in that language.
- Easier-to-navigate code: planning language == code language, so searching for a concept finds it. Same benefits DDD promises for humans transfer to AI.
- User feedback: 4-5 sessions in, Claude "magically aligned" with intent before the words were fully out.
- **Rule: codebase → Grill with Docs; no codebase → Grill Me** (moved to his productivity bucket — e.g. someone used it to surface stories for a eulogy). Even very early projects should use Grill with Docs, because early is exactly when shared language gets established.

## Related

- [[research-mattpocock-code-patterns-2026-05-15]] — earlier mining of Pocock's patterns, including the original grill-me.
- [[claude-skills-patterns-2026-06]] — skill design patterns this evolution exemplifies (merge co-used skills, persist artifacts).
- [[building-great-agent-skills]] — skill authoring principles; Grill with Docs is a thin-doc-layer case study.
- [[second-brain-standard]] — the estate's own persistent-shared-language layer; `context.md` is the per-repo analogue.
