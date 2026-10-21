---
type: sketch
component: rw-knowledge-pipeline
status: draft
appetite: TBD
created: 2026-10-22
links:
  - "[[09-rw-apprenticeship-4-years]]"
  - "[[05-nexus-skills-os]]"
rabbit_holes:
  - standards licence limits on what may leave the vault
  - hooks that fire on every prompt and slow every session
  - notes that go stale when a law or standard is revised
no_gos:
  - no verbatim standard text anywhere (vault, repo, JEV, index)
  - no decision enters the game without a named source that was read
  - no hook that blocks work when it cannot run (fail open, and say so)
evidence_paths:
  - "scripts/check_library.py"
  - "scripts/check_rw_wave1.py"
  - "2nd Brain/_system/brain.js"
---

# Sketch 08 — Restoration World knowledge pipeline

Founder, 22/10/2026: design the hooks and skills that find, discover and pull research into and out of the 2nd
Brain, so the game can carry 4 years of apprenticeship knowledge for the Professional Restorer and the Property
Manager.

## The shape

```
 DISCOVER ──► STORE ──► RECALL ──► GAME EXPORT ──► GAME
 research     Academy    brain.js    card drafts     rw-service library
 waves,       notes,     find +      (decision,      (decisions, hazards,
 gap queue,   checker    facets      hazard, rule)   rules) + JEV tests
 watch        gate                   review gate
    ▲                                                   │
    └──────────── gaps found while building ◄───────────┘
```

One loop: every gap found while building the game goes back into the research queue.

## Discover

- **Research waves.** One agent per domain, all on one written brief (template, rules, folder, checker). Wave 1,
  22/10/2026: electrical and solar, plumbing and gas, WHS and chemicals, insurance claims, property management,
  occupant welfare, insulation, IICRC clause maps, game design.
- **Source lanes, in order.** Legislation and regulators (legislation.gov.au, state sites, legislation.govt.nz),
  then the founder's licensed standards in Google Drive (read inside each licence), then universities and
  peer-reviewed papers, then industry bodies. Web search (Exa) finds pages. The agent opens every page it cites.
- **Gap queue.** Every domain's `_domain.md` keeps `## Open gaps`. The next wave starts from the ranked gap list.
- **Watch.** Laws and standards change (for example S700:2025, the IICRC wildfire revision started 26/12/2025, and
  each NCC edition). A scheduled check re-opens every note's source URL and looks for a newer edition.

## Store

- **One note per source** in `Wiki/knowledge/<domain>/`, in own words, evidence-graded (A1-F6).
- **Game facets on every note:** `apprentice_year` (1-4), `jurisdiction` (AU states, NZ), `game` (hazard, decision,
  staff-skill, scenario, insurance-rule, client-trait, curriculum, equipment, regulation, business-rule,
  building-model), plus a `## In the game` section.
- **Gate:** `scripts/check_library.py` refuses a note without a source URL that loads, a grade, a year, game kinds,
  5 key claims and 2 game bullets, or with any quote from a standard. It plants 14 bad notes to prove it can fail.
- **Index:** each folder has `index.md`; `brain.js` scores those indexes without opening files.

## Recall

- **Question in, one section out.** `brain.js find "<question>"` returns the best note and runners-up (cheap and
  deterministic; tested 22/10/2026 on "category 3 water sewage").
- **Facet recall.** A new command filters by facets: "every year-1 hazard in NSW", "every insurance rule about
  business interruption", "every client trait that changes equipment choice".
- **Recall before research.** A designer, or an agent writing a scenario, asks the vault first and researches only
  what is missing; what it then learns goes back in as a note.

## Skills

| Skill | Job | Trigger |
|---|---|---|
| `rw-library-research` | Run a research wave on a topic: write the brief, fan out one agent per sub-domain, run the checker, commit on a branch, report gaps. | "research X for the game", a gap queue item |
| `rw-library-recall` | Answer a design question from the vault by facet and full text; cite note slugs; say "not in the vault" when it is not. | before writing any scenario, decision, hazard or rule |
| `rw-library-gaps` | Collect every `## Open gaps` into one ranked queue (by apprenticeship year and how many scenarios need it). | start of each research wave |
| `rw-library-export` | Turn notes into game content drafts: a decision card (prompt, right and wrong options, why, source clause), a hazard, an insurance or tenancy rule, a client trait. Drafts only; a person or Codex reviews. | "make cards from these notes" |
| `rw-library-watch` | Scheduled: re-open every source URL, flag dead or revised sources, mark notes stale. | weekly |

Each skill stays under 200 lines and loads only when called.

## Hooks

| Hook | Event | What it does | Fails |
|---|---|---|---|
| Library state line | SessionStart, Restoration World repos only | Prints notes per apprenticeship year, open gap count, stale notes. | Open: prints "library state unknown" |
| Recall nudge | UserPromptSubmit, Restoration World repos only | When the prompt names a library term (solar, asbestos, tenancy, business interruption ...), adds the top 3 note paths from `brain.js find`. | Open: adds nothing, says why |
| Source gate | PreToolUse on edits to the game's decision library | A new decision's source must name a clause, a law or a vault note; else warn (later: block). | Open, with a warning |
| Note check | PostToolUse after writes under `Wiki/knowledge/` | Runs `check_library.py --folder` on the folder written; reports FAIL lines back. | Open, says the check could not run |

Wiring rule: hooks are installed by `bootstrap.sh` on each machine and each one is proven with a positive control,
because a hook registered on one machine is absent on the other.

## Game export

1. A note's `## In the game` bullets become card drafts (`rw-library-export`).
2. Each draft keeps its source: note slug, plus clause or section.
3. Review: the founder or Codex accepts, edits or rejects the draft.
4. Accepted drafts enter `rw-service` `library.ts`. The existing test refuses any decision source that is unverified.
5. JEV tests the scenario at 1,000 or more requests.
6. Any gap found in steps 1 to 5 goes back to the gap queue.

## Rabbit holes

- Standards licences: the vault notes paraphrase with clause numbers; nothing from a standard goes to an outside
  service, an index or the game as text.
- Prompt-time hooks must stay under about 1 second, or they will be turned off; `brain.js find` takes about 1 s now.
- Facet search needs an index of frontmatter; `okf-index.py` or a small addition to `brain.js` may be enough.
- Stale knowledge: a revised law makes a decision wrong. The watch skill must mark the decision as well as the
  note.

## Open questions for the founder

- Q1: should the Recall nudge hook run in every session, or only in Restoration World repos? (Sketch: RW only.)
- Q2: should the Source gate warn, or block, when a decision has no named source? (Sketch: warn first.)
