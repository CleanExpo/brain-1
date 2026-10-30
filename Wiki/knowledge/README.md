# Academy — Brain-1 evergreen knowledge layer

The **Academy** is Brain-1's evergreen, curriculum-grade knowledge base — distinct from
the perishable daily **Signals** layer (`../sources/`). It exists to let us *self-learn*
and to *ground/train our LLMs* (RestoreAssist, CARSI, Synthex, Nexus) on evidence-graded
knowledge distilled from the best available sources: university lectures (Stanford,
Harvard, Oxford, Adelaide, Monash…), papers, studies, standards, whitepapers, and talks.

> **Start here in Obsidian:** [[Academy MOC]] (cockpit) · [[Academy Dashboard]] (Dataview) · [[index]] (raw map).

## Two layers of one brain
| Layer | Path | Content | Cadence |
|---|---|---|---|
| Signals | `Wiki/sources/` | Daily news classified by brand | Perishable |
| **Academy** | `Wiki/knowledge/` | Canonical, evidence-graded teaching | **Evergreen** |

## Domains
- `ai-llm/` — foundation models, RAG, agents, evals, prompting, fine-tuning
- `business/` — strategy, ops, finance, org design
- `selling/` — sales methodology, negotiation, objection handling
- `marketing/` — demand gen, positioning, content, SEO/GEO/AEO
- `branding/` — brand strategy, identity, narrative
- `property-durability/` — building science, materials, failure modes
- `cleaning-chemistry/` — surfactants, pH, solvents, oxidation, TACT
- `indoor-environmental/` — IEQ, mould science, air quality, IICRC S520 science
- `remediation-restoration/` — `water-damage/` `fire-smoke/` `mould/` `biohazard/` `crime-scene-trauma/` `standards/`

Restoration World library (wave 1, 22/10/2026). Notes here also carry `apprentice_year` (1-4), `jurisdiction` and
`game` facets and an `## In the game` section; `scripts/check_library.py` checks them. See
[[08-rw-knowledge-pipeline]] and [[09-rw-apprenticeship-4-years]].
- `electrical-solar/` — solar PV, batteries, electrical safety after water and fire
- `plumbing-gas/` — plumbing and gas as causes and hazards, licensed-trade boundaries
- `whs-chemicals/` — WHS law, codes of practice, chemical handling, PPE (AU and NZ)
- `insurance-claims/` — domestic and commercial insurance, business interruption, the claim chain
- `property-management/` — residential tenancy, strata, commercial leasing and facilities
- `occupant-welfare/` — health conditions, vulnerable people, pets and plants
- `game-design/` — Football Manager depth, apprenticeship models, learning science
- `property-durability/insulation/` — insulated and uninsulated buildings in restoration
- `engineering-physics/` — video lectures and courses on building physics, engineering science and building engineering, each linked to the game model or decision it grounds
- `training-recognition/` — how the game's training could be recognised: training packages and units, RTOs and RPL, micro-credentials, NATA, JAS-ANZ and ISO/IEC 17024, industry bodies
- `game-development/` — building the game: strategy and sim design, progression, assessment, graphics, Godot engine, UX and accessibility, production and business, AI and procedural content
- `trade-events/` — the CleanExpo247 market: exhibition industry, virtual trade platforms, regulation and CPD, cleaning and restoration shows, business models
- `digital-collectibles/` — NFTs and in-game collectibles: how they work and what they cost, what happened in games and brands, and what app stores and Australian law say

## The unit: one page per source
Every ingested source becomes one markdown page following [`_TEMPLATE.md`](_TEMPLATE.md):
frontmatter (source meta + **evidence grade** + which LLMs it `grounds`) → **key claims**
(citation-anchored) → **durable principles** → short fair-use quotes → applicability.

## Rules
1. **Cite-or-cut.** Every claim resolves to the named source. No unsourced assertions.
2. **No wholesale copyright dumps.** Distil to claims + principles + short fair-use quotes + link.
3. **Evidence-graded.** Admiralty/NATO grade on every page (letter = source reliability,
   number = information credibility). Standards/peer-reviewed rank highest.
4. **AU-localised** where relevant (metric, AS/NZS, 230V/10A). **No COACH8** in any branding.
5. **CARSI content is Australian-produced** framing — never claims IICRC designation without
   founder-confirmed approval.

## Pipeline (reuses existing skills)
`deep-research`/`storm` (grounded briefings) → `analyst` (evidence grade) →
`wiki-ingest` (write page + update index + push chunks to the Gemini grounding corpus) →
`wiki-query` (retrieval-first before external calls).

## Index
See [`index.md`](index.md) for the live page map. Each domain folder has a `_domain.md`
overview that states scope, canonical-source shortlist, and open gaps.
