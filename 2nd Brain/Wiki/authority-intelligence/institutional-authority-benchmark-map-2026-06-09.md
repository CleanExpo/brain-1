---
type: benchmark-map
updated: 2026-06-09
status: active
---

# Institutional Authority Benchmark Map — Media, Wikipedia, Churches, Awards and Professional Bodies

## Verdict

Phill is right: the current Authority Engine scaffold is necessary, but not enough to become a top-5 recognised authority. A top institution is not just a content machine. It is a **public trust architecture**: governance, doctrine, editorial standards, corrections, independent citation, awards submissions, membership rituals, expert committees, archives, training, public records, and outside recognition.

The missing layer is an **Institutional Authority Layer** above the content/research engine.

## Strategic translation for Unite-Group

```text
Unite-Group CRM / Nexus
  -> source of truth, approvals, contacts, member/client records, metrics
Synthex Marketing Agency
  -> newsroom/campaign ops, drafts, scheduling, analytics, distribution
Authority Engines
  -> NRPG, RestoreAssist, CARSI, Disaster Recovery evidence/research/community systems
Institutional Authority Layer
  -> editorial board, standards committee, peer-review panel, awards programme, corrections policy,
     Wikipedia/notability dossier, public archive, style guide, expert directory, annual report
External recognition
  -> media mentions, independent citations, awards, conference talks, professional partnerships,
     academic/technical references, Wikipedia eligibility when earned
```

## Benchmark cues to copy

| Institution type | What sets them apart | What Unite-Group should build |
|---|---|---|
| Washington Post / serious newsroom | newsroom standards, named editors, bylines, corrections, categories, investigations, archives, editorial independence | Public editorial standards page, author/expert bios, corrections log, research desk, investigation series, archive, clear separation of opinion / guidance / sales |
| CNBC / business media | live market relevance, corrections, analyst/expert sourcing, fast updates, recognisable shows and formats | Daily/weekly industry brief, market signal desk, named recurring formats, corrections/update log, sector dashboards |
| Reuters / wire service | accuracy over speed, sourcing discipline, transparent corrections, impartiality, accountability for AI-assisted content | Accuracy policy, source hierarchy, AI-assistance disclosure rule, named source preference, correction workflow, internal accountability owner |
| The Trust Project / trust indicators | best practices, journalist expertise, labels, references, methods, diverse voices, actionable feedback | Trust indicators page: who funds this, who writes/reviews, method, labels, references, corrections, feedback path |
| Standards Australia | openness, transparency, consensus, balance of representation, proposal consultation, technical committees | Standards pathway: proposal intake, public consultation, balanced advisory committee, draft review, versioned guidance notes |
| Churches / long-lived institutions | doctrine, hierarchy, ritual cadence, local chapters, education, recognised offices, archives, calendar, symbols, moral authority | Canon/doctrine page, advisory offices, state/local chapters, annual calendar, membership rites, education pathway, public archive, visual identity system |
| Wikipedia | independent reliable secondary coverage, significant non-trivial attention, neutral article standards, COI/paid disclosure | Notability dossier, third-party citation plan, COI-safe draft/request process, no self-authored promotional page, independent coverage before article attempt |
| Awards bodies | published criteria, judges, eligibility, categories, evidence packs, annual cycle, winners archive | Industry awards programme: categories, judges, criteria, submission kit, evidence requirements, winners archive, conflict policy |
| Peer-reviewed / professional groups | peer review, methods, editorial boards, disclosures, citations, versioning, retractions/corrections | Technical review panel, reviewer matrix, method templates, conflict disclosures, versioned white papers, correction/retraction policy |

## Wikipedia Page Strategy — important correction

Do **not** “craft a Wikipedia page” as a marketing asset. That is the wrong framing and will get rejected or damage trust.

Correct strategy:

1. **Earn notability first.** Wikipedia organisation/company notability depends on significant coverage in multiple independent, reliable, secondary sources. Self-promotion, paid media, product placement and routine mentions do not count.
2. **Build a Notability Dossier.** Track independent articles, awards, government/professional references, conference mentions, third-party reports, academic/technical citations and substantial media coverage.
3. **Avoid conflict-of-interest editing.** If there is a COI or paid relationship, disclose it and use edit requests / Articles for Creation pathways rather than direct promotional editing.
4. **Create neutral source material.** Public about pages, annual reports, standards pages, editorial policies and awards archives help journalists and researchers, but they are primary sources; they support accuracy, not notability by themselves.
5. **Only attempt an article when independent sources exist.** The goal is not “Wikipedia page by Friday”; the goal is “Wikipedia eligibility through third-party recognition”.

### Notability Dossier fields

| Field | Required |
|---|---|
| Source title | Exact title of independent coverage |
| Publisher | Independent reliable source name |
| Date | Publication date |
| Coverage type | profile / investigation / award / citation / conference / government / academic / trade media |
| Depth | substantial / partial / routine mention |
| Independence | independent / partner / customer / paid / owned |
| Reliability | high / medium / low |
| Link / archive | URL and local archive path |
| Claim supported | which factual claim this source can verify |
| Wikipedia suitability | counts / maybe / does not count |

## Institutional assets we are missing

| Missing asset | Why it matters | First version |
|---|---|---|
| Public Editorial Standards | Makes Synthex/DR/NRPG/CARSI look like a professional publisher, not a content farm | `editorial-standards.md` with accuracy, corrections, sourcing, AI-use, labels |
| Corrections and Updates Log | Serious institutions correct themselves publicly | per-engine `corrections-log.md` |
| Expert / Author Directory | E-E-A-T needs visible people and credentials | profiles for Phill, reviewers, contributors, advisors |
| Advisory / Standards Committee Charter | Industry-body credibility requires governance | committee purpose, scope, decision rights, conflict policy |
| Peer Review Workflow | White papers need review before public claims | reviewer matrix + sign-off fields |
| Notability Dossier | Wikipedia eligibility and third-party credibility | per-engine `notability-dossier.md` |
| Awards and Recognition Tracker | Accolades require planning, evidence packs and deadlines | per-engine `awards-recognition-tracker.md` |
| Annual / State of Industry Report | Large institutions publish recurring flagship reports | `State of ANZ Restoration 2026` style flagship |
| Public Archive / Library | Institutions accumulate memory and authority | archive by topic, standard, date and sector |
| Methodology Pages | Researchers trust methods, not claims | “How we research / how we review / how we score” |
| Labels and Taxonomy | Media separates news, opinion, guidance, sponsored, review, standard | asset labels and visual tags |
| Chapter / Member Structure | Churches/pro bodies scale through local identity and rituals | member tiers, regional chapters, working groups, calendars |

## Institutional Authority Layer file scaffold

Add this to each engine when moving from content authority to institutional authority:

```text
Wiki/authority-intelligence/{sector}/institutional-authority/
├── editorial-standards.md
├── corrections-log.md
├── expert-author-directory.md
├── advisory-standards-committee-charter.md
├── peer-review-workflow.md
├── notability-dossier.md
├── awards-recognition-tracker.md
├── public-archive-index.md
├── methodology-pages.md
├── labels-taxonomy.md
├── annual-report-plan.md
└── chapter-member-structure.md
```

## New Senior Agent Council requirements

Add three agents to the Authority Council roster:

| Agent | Role | Must answer |
|---|---|---|
| Institutional Authority Architect | Designs newsroom/professional-body/church-like trust infrastructure | What institution-level assets are missing beyond content? |
| Wikipedia / Notability Strategist | Builds third-party notability path without COI violations | What independent sources are needed before a Wikipedia attempt is legitimate? |
| Awards & Recognition Producer | Converts work into award submissions and public recognition | Which awards/accolades matter, what criteria apply, and what evidence packs are missing? |

## First 30-day institutional build

| Week | Output | Why |
|---|---|---|
| Week 1 | Editorial Standards + Corrections Log + Labels Taxonomy | Makes publishing credible immediately |
| Week 1 | Notability Dossier schema for all four engines | Starts Wikipedia eligibility path correctly |
| Week 2 | Expert/Author Directory + Advisory Committee Charter | Turns content into human-backed authority |
| Week 2 | Peer Review Workflow + White Paper Methodology | Makes thesis/white papers defensible |
| Week 3 | Awards/Recognition Tracker + submission calendar | Turns work into external validation |
| Week 3 | Public Archive Index + flagship report outline | Creates institutional memory |
| Week 4 | First flagship “State of…” report packet | Gives media, members, and Wikipedia-quality sources something to cite |

## Immediate application to the four engines

| Engine | Institutional wedge |
|---|---|
| NRPG | Standards committee, Certified Firm governance, member chapters, awards programme |
| RestoreAssist | Research-backed report quality institute, field evidence methodology, case-study archive |
| CARSI | Education board, course review panel, CPD/CEC evidence, training outcome reports |
| Disaster Recovery | Public emergency literacy desk, corrections/update log, service-area archive, annual disaster-readiness report |

## Source anchors — 2026-06-09

- Wikipedia organisation notability: `https://en.wikipedia.org/wiki/Wikipedia:Notability_(organizations_and_companies)` — significant coverage in independent reliable secondary sources; self-promotion and paid media do not count.
- Wikipedia conflict of interest: `https://en.wikipedia.org/wiki/Wikipedia:Conflict_of_interest` — readers expect neutral articles written independently of their subject, not advertising/self-promotion.
- Wikipedia paid disclosure: `https://en.wikipedia.org/wiki/Wikipedia:Paid-contribution_disclosure` — paid editors must disclose employer/client/affiliation.
- Reuters standards: `https://www.reutersagency.com/en/about/standards-values/` — accuracy and balance before speed; transparent corrections; AI-assisted content remains journalist/accountability responsibility.
- Trust Project indicators: `https://thetrustproject.org/trust-indicators/` — best practices, journalist expertise, labels, references, methods, local/diverse voices, actionable feedback.
- Standards Australia process: `https://www.standards.org.au/standards-development/developing-standards` — openness, transparency, consensus and balance of representation.
- ACNC Governance Standards: `https://www.acnc.gov.au/for-charities/manage-your-charity/governance-hub/governance-standards` — accountable, lawful and responsible governance helps maintain public trust.
- Vatican Roman Curia index: `https://www.vatican.va/content/romancuria/en.html` — long-lived institutions organise by recognised offices/dicasteries, doctrine, service areas and official archives.

## Cross-refs

[[authority-intelligence/senior-agent-council-operating-protocol]] · [[authority-intelligence/ecosystem-operating-plan-2026-06-09]] · [[authority-intelligence-engine-template]] · [[industry-association-vision-2026]] · [[association-launch-plan-2026]] · [[synthex]] · [[unite-crm]]
