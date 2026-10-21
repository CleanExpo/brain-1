---
type: sketch
component: rw-apprenticeship-4-years
status: draft
appetite: TBD
created: 2026-10-22
links:
  - "[[08-rw-knowledge-pipeline]]"
rabbit_holes:
  - content volume for 4 years outruns what can be sourced and reviewed
  - a quiz game instead of a judgement game
  - two trades that never meet
no_gos:
  - no knowledge in the game without a sourced vault note behind it
  - no claim that the game grants a qualification or IICRC designation
  - crime-scene and death content stays recognition and safe response, with support services
evidence_paths:
  - "Wiki/knowledge/game-design/"
  - "rw-service apps/web/src/lib/restoration-world/library.ts (98 decisions, 49 scenarios, 10 house types)"
---

# Sketch 09 — The 4-year apprenticeship

Founder, 22/10/2026: "We need to be able to generate a game that will take 4 years to complete. Think of it as an
apprenticeship game for the Professional Restorer and Property manager." And: Football Manager, because it is a
strategic game with layers of knowledge.

Assumption (to confirm, Q1 below): the player lives 4 in-game years, one per apprenticeship year, and a full
career save is played over months alongside real work or study. The game does not grant a qualification.

## The shape

```
            YEAR 1          YEAR 2            YEAR 3              YEAR 4
 Restorer:  safety, see     core methods:     specialist and      run the job and the
            the hazard,     water, mould,     commercial jobs,    business: insurance,
            never-do list   fire, contents    multi-party claims  people, money, law
 Property   tenancy basics, repairs and       strata and          portfolio, commercial
 Manager:   entry, urgent   damage claims,    body corporate,     leases, facilities,
            repairs, safety tribunals         insurance of        business continuity
                                              buildings
                 └───── shared jobs: the PM authorises, the restorer performs ─────┘
```

Knowledge unlocks by year: each vault note carries `apprentice_year`, so the content of each year is a query, not
a hand-made list.

## Two trades

- **Professional Restorer.** Starts as an apprentice technician on someone else's crew; ends running a business.
  Path in the world: technician, lead technician, project manager, owner.
- **Property Manager.** Starts as an assistant property manager (residential); then a portfolio; then strata or
  commercial; ends as a principal or facilities lead.
- **Where they meet.** Every damage job has an owner side and a trade side. A restorer player meets AI property
  managers (absent landlord, strata committee, commercial facilities manager); a PM player commissions AI
  restorers and judges their scopes. Later: two players, one on each side.

## Year 1

- Restorer: site safety and the never-do list (electricity and water, solar DC, asbestos, gas, sewage, roof
  access), PPE and chemical labels, the client and the pets and people at intake, simple Category 1 and 2 jobs on
  one-storey houses (T1-T4), reading a moisture meter, documentation basics.
- PM: tenancy law basics in the player's state, entry notices, urgent vs routine repairs, who to call, record
  keeping, first damage reports.
- Assessment: observed on jobs, not quizzes. A supervisor (FM's assistant manager) grades each job; the grade
  explains itself with the sources.

## Year 2

- Restorer: the full water method (psychrometry, drying plans, equipment counts by class), mould assessment and
  containment, smoke residues and cleaning, contents, the licensed trades to call (electrician, plumber, gas
  fitter, asbestos removalist), raised and two-storey houses (T5-T9).
- PM: damage claims with landlord and building insurers, uninhabitable premises, rent reduction, tribunal cases,
  tenant welfare and vulnerable occupants.

## Year 3

- Restorer: Category 3 and sewage, bushfire and smoke-tainted homes, trauma recognition, commercial and
  multi-storey jobs (T10, shops, offices, warehouses with solar), business interruption clocks, loss adjusters
  and scopes.
- PM: strata and body corporate (common property, owners corporation duties, by-laws, building insurance),
  commercial leases (damage and destruction, rent abatement, make good), essential safety measures.

## Year 4

- Restorer: running the business: staff, licences and tickets, insurance panels and payment terms, WHS duties as
  the employer, cash flow, reputation, catastrophe events (a storm season with 40 jobs at once).
- PM: a portfolio and a team, commercial facilities, business continuity, disputes and the law.
- Capstone: a catastrophe event that runs weeks of game time, where every layer matters at once.

## Football Manager layers

| FM layer | Restoration World layer |
|---|---|
| Player attributes (1-20, some hidden) | Staff attributes: technical (moisture mapping, psychrometry, chemical handling, documentation), mental (judgement, composure, empathy, professionalism - hidden), physical (stamina, heat tolerance) |
| Scouting reveals attributes over time | Site inspection reveals the building over time: meters, thermal camera, opening a wall |
| Training and development curves | Apprenticeship years, courses, mentoring, tickets (asbestos, confined space, heights) |
| Tactics | The drying plan, the scope, the order of work, who to call first |
| Match engine (simulation) | The drying and damage simulation (S500 psychrometry, material behaviour) |
| Finances and the board's confidence | Cash flow, insurer and client reputation, the PM's landlords and committees |
| Fixtures and seasons | Weather seasons: storm, bushfire, northern wet season, cold-weather burst pipes |
| Long career save | 4 apprenticeship years, then open play as an owner or principal |

## Content volume (targets to decide)

Today: 49 scenarios, 10 house types, 98 decisions. A 4-year game needs, as a first target, every scenario in
several house types and states, each with year-appropriate decisions, plus the PM side. The vault decides how
fast this can grow: content follows sourced notes (Sketch 08 Game export).

## Rabbit holes

- Volume: 4 years of content cannot be hand-written; it must be generated from notes and reviewed in batches.
- Judgement over recall: decisions must have plausible wrong options taken from real mistakes, or the game
  becomes a quiz.
- Jurisdictions: tenancy, strata and WHS law differ by state and in NZ; the player picks a home state.
- The PM trade needs its own job types, not a restorer job seen from the other side.

## Open questions for the founder

- Q1: does "4 years to complete" mean 4 in-game apprenticeship years (sketch assumption), or real playing time of
  about 4 years?
- Q2: should the Property Manager be a second playable trade from the start, or come after the Restorer path?
- Q3: should the player pick a home state (law and climate follow it), or play across all states?
