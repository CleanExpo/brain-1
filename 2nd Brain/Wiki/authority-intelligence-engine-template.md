---
type: wiki
updated: 2026-06-09
status: template
applies_to:
  - cross-industry-authority
  - [[synthex]]-marketing-agency
  - community-growth
  - arr-prioritisation
---

# Authority Intelligence Engine Template

Reusable Obsidian operating template for building an evidence-led, stateful, cross-industry authority engine. Copy this page and the folder structure below for any sector where [[synthex]] or the portfolio needs to become the trusted source, generate demand, grow community, and compound learning into ARR.

Non-negotiable strategic filter: every engine must move at least one of four outcomes — ARR, platform narrative, [[ccw]] proof case, or autonomous operations — toward the AUD $2B exit target by 30 June 2028 in [[exit-thesis]]. Q2 sequencing stays: [[ccw]] first, RestoreAssist App Store, [[dr-nrpg]] authority, [[synthex]] growth, [[carsi]] compliance, [[unite-crm]] dogfood.

## 1. Clone Protocol

When starting a new sector, create a sector page from this template and fill these variables before research starts.

| Variable | Fill-in |
|---|---|
| Sector / niche | `{sector_name}` |
| Portfolio owner | `{business_or_client}` |
| Primary ARR lever | `{new_arr / expansion / retention / conversion / platform-proof}` |
| Q2 priority link | `{CCW / RestoreAssist / DR-NRPG / Synthex / CARSI / Unite CRM / other}` |
| Authority thesis | `{why this sector should trust us}` |
| Core audience | `{named buyer/operator/community}` |
| Proof case | `{case study, pilot, data asset, community, compliance proof}` |
| Human approval owner | `{Phill / client owner / board chair}` |
| Spend default | `BLOCKED unless human-approved` |
| Publish default | `BLOCKED until evidence + brand + approval gates pass` |

## 2. 2nd Brain Folder Structure

Create this structure for each copied engine. Use Obsidian links for wiki pages. Keep raw `Sources/` immutable; only ingest from them into `Wiki/`.

```text
2nd Brain/2nd Brain/
├── Sources/
│   └── authority-intelligence/{sector}/
│       ├── raw-platform-docs/
│       ├── raw-market-research/
│       ├── raw-social-listening/
│       ├── raw-customer-proof/
│       └── raw-competitor-evidence/
└── Wiki/
    ├── authority-intelligence-engine-template.md
    └── authority-intelligence/{sector}/
        ├── _index.md
        ├── operating-charter.md
        ├── evidence-ledger.md
        ├── source-register.md
        ├── claim-register.md
        ├── council-packets/
        │   └── YYYY-MM-DD-question.md
        ├── contrarian-reviews/
        │   └── YYYY-MM-DD-question.md
        ├── chair-syntheses/
        │   └── YYYY-MM-DD-question.md
        ├── command-packets/
        │   └── YYYY-MM-DD-approved-action.md
        ├── learning-records/
        │   └── YYYY-MM-DD-outcome.md
        ├── seo-workbooks/
        │   └── YYYY-MM-keyword-plan.md
        ├── content-briefs/
        │   ├── pillar-pages/
        │   ├── articles/
        │   ├── video/
        │   ├── social/
        │   ├── email/
        │   └── sales-enablement/
        ├── community/
        │   ├── audience-map.md
        │   ├── narrative-tracker.md
        │   ├── platform-docs-refresh.md
        │   ├── community-calendar.md
        │   └── panel-validation.md
        ├── brand-layout-citation-image-guide.md
        ├── arr-priority-ledger.md
        ├── metrics-dashboard.md
        └── monthly-board-review.md
```

If the vault owner wants a flat wiki, create the same artefacts as slugged files: `authority-{sector}-evidence-ledger.md`, `authority-{sector}-claim-register.md`, etc., and list them in `Wiki/index.md`.

## 3. Operating Charter

Create `operating-charter.md` first. It defines the engine's reason to exist and stops content drift.

### Required sections

1. **Sector thesis** — what changed in the market and why authority can be won [[now]].
2. **ARR thesis** — how authority converts to new ARR, expansion ARR, retention, premium pricing, or platform proof.
3. **Audience hierarchy** — primary buyer, operator, regulator, partner, community, media and internal users.
4. **Proof assets** — live client case, benchmark dataset, [[founder]] experience, compliance artefact, product telemetry, customer quote, field evidence.
5. **Non-goals** — topics, offers and platforms this engine will not chase.
6. **Q2 priority connection** — explicit mapping to [[ccw]] first, RestoreAssist App Store, DR-NRPG authority, [[synthex]] growth, [[carsi]] compliance, or Unite CRM dogfood.
7. **Human approval scope** — publish, spend, outreach, legal/compliance, customer claim, partner mention, deployment and pricing-change approvals.

## 4. Stateful Learning Record

Each engine must retain memory across cycles. Create a `learning-records/` note after every significant action, even if the result is negative.

### Learning note template

```markdown
---
type: learning-record
sector: {sector}
date: YYYY-MM-DD
status: keep | discard | retry | monitor
owner: {role}
linked_command_packet: [[...]]
linked_metrics: [[metrics-dashboard]]
---

# Learning — {hypothesis/action}

## Hypothesis
- We believed: `{specific claim}`
- Because evidence showed: `[[evidence-ledger#...]]`
- Success metric: `{single measurable metric}`
- Budget / time box: `{limit}`

## Action taken
- `{what shipped / what was tested / what was published}`

## Result
| Metric | Baseline | Target | Actual | Verdict |
|---|---:|---:|---:|---|
| {metric} | {x} | {y} | {z} | keep/discard |

## What changed in the engine
- Update `evidence-ledger.md`: `{yes/no}`
- Update `claim-register.md`: `{yes/no}`
- Update `arr-priority-ledger.md`: `{yes/no}`
- Update content briefs: `{yes/no}`
- Update community/narrative tracker: `{yes/no}`

## Next decision
- Keep / discard / retry / monitor.
- Next owner.
- Next review date.
```

## 5. Evidence and Citation Discipline

Authority is only credible if every load-bearing claim can be traced. This engine adopts the research-council evidence pattern from [[synthex-karpathy-research-council-2026-05-19]] and the citation discipline in [[nexus-human-voice-2026-05-11]].

### Source intake rules

- Raw sources go to `Sources/authority-intelligence/{sector}/...` and are never edited.
- Every source gets a row in `source-register.md` before findings are written.
- Every load-bearing public claim gets a row in `claim-register.md`.
- Platform-dependent recommendations require same-session platform docs refresh, per [[social-media-researcher-platform-stack-2026-05-19]].
- Staleness thresholds: competitor positioning >30 days needs refresh; market data >90 days needs refresh; regulatory/compliance evidence >12 months needs review.

### Source register schema

| Field | Required value |
|---|---|
| Source ID | `SRC-{sector}-{YYYYMMDD}-{nn}` |
| Source type | official docs / regulation / customer evidence / competitor / social / panel / interview / internal telemetry |
| Location | file path or URL |
| Captured date | YYYY-MM-DD |
| Owner | evidence librarian |
| Reliability | primary / secondary / anecdotal / internal-only |
| Rights | public / licensed / customer-confidential / internal-only / unknown |
| Use allowed | cite publicly / cite internally / no quote / no image / no redistribution |
| Refresh date | YYYY-MM-DD |

### Claim register schema

| Field | Required value |
|---|---|
| Claim ID | `CLM-{sector}-{nn}` |
| Exact claim | sentence as it will appear |
| Evidence refs | `SRC...`, line, timestamp, screenshot or file path |
| Citation layer | verbal / on-screen artefact / named attributor / footnote / inline link |
| Confidence | high / medium / low |
| Public risk | low / medium / high |
| Approval | pending / approved / rejected |
| Owner | brand guardian or chair |
| Expiry | date after which claim must be refreshed |

### Three-layer citation rule

Every public, sales or investor-facing claim must carry at least two of these layers; high-risk claims require all three.

1. **Verbal or inline attribution** — name the source body, report, customer or dataset.
2. **Visible artefact** — screenshot, table, quote box, file excerpt, chart, lower-third, linked appendix.
3. **Named attributor** — report title, issuing body, customer, regulator, platform doc, internal ledger.

### External research anchors — 2026-06-09 evidence pass

Use these as baseline operating standards until a sector has stronger primary sources.

| Source | What it means for the engine |
|---|---|
| Google Search Central — Creating helpful, reliable, people-first content (`https://developers.google.com/search/docs/fundamentals/creating-helpful-content`) | Trust is the strongest E-E-A-T component. Public assets must show clear sourcing, expertise, author/site background, and evidence that a knowledgeable person reviewed the work. |
| Google Search Central — Structured data guidelines (`https://developers.google.com/search/docs/appearance/structured-data/sd-policies`) | Schema and markup must accurately represent visible page content. Hidden, misleading, incomplete, or irrelevant markup fails the trust standard and must be blocked by QA. |
| Standards Australia — Developing Standards (`https://www.standards.org.au/standards-development/developing-standards`) | Standards credibility comes from openness, transparency, consensus, balanced representation, proposal consultation, and technical committees. Each sector engine should model its standards pathway on this, even before formal accreditation. |
| ACNC Governance Standards (`https://www.acnc.gov.au/for-charities/manage-your-charity/governance-hub/governance-standards`) | Association-like bodies need accountable, lawful, responsible governance and must be able to demonstrate compliance appropriate to their size, purpose and activities. Use this as the governance floor for councils, member claims and standards work. |
| Matt Pocock `/teach` source in `Sources/Learn anything with the teach skill.md` | The learning layer must be stateful: mission, resources, lessons, learning records, glossary/reference material, notes, feedback and community delegation. A stateless content generator is not enough. |

## 6. Research Council Workflow

Use this sequence for every high-value campaign, product, media, platform, compliance, community or ARR decision.

```text
Source Input
-> Obsidian/Wiki evidence bundle
-> Research Council findings
-> Contrarian review
-> Chair synthesis
-> Human-reviewed command packet
-> Outcome learning
```

### Council packet template

```markdown
---
type: research-council-packet
sector: {sector}
date: YYYY-MM-DD
question: {decision question}
status: draft | council-review | contrarian-review | chair-synthesis | human-review | approved | rejected | shipped | learned
arr_link: new_arr | expansion | retention | platform_narrative | ccw_proof | autonomous_ops
---

# Research Council — {question}

## Decision question
- `{one question, not a vague topic}`

## Evidence bundle
| Evidence | Source | What it proves | Limits / caveats |
|---|---|---|---|
| [[evidence-ledger#...]] | SRC... | ... | ... |

## Council findings
| Role | Finding | Confidence | Required action |
|---|---|---|---|
| Domain researcher | ... | high/med/low | ... |
| Social Media Researcher | ... | high/med/low | ... |
| SEO/DataForSEO analyst | ... | high/med/low | ... |
| Product strategist | ... | high/med/low | ... |
| Revenue analyst | ... | high/med/low | ... |
| Brand guardian | ... | high/med/low | ... |
| Technical architect | ... | high/med/low | ... |

## Contrarian review
- Strongest reason this is wrong.
- Missing evidence.
- Bad incentive or second-order risk.
- What would make us kill it.

## Chair synthesis
- Decision: approve / reject / defer / run test.
- Why now.
- Why this beats the next-best use of time.
- ARR/platform narrative/CCW/autonomy linkage.
- Gates required before action.

## Human-reviewed command packet
- Owner.
- Action.
- Timeline.
- Budget.
- Publish/spend/deploy/outreach approvals.
- Metrics.
- Learning record due date.
```

## 7. Roles and Decision Rights

| Role | Accountable for | Blocks action when |
|---|---|---|
| Chair / Senior PM | final synthesis, trade-offs, command packet quality | decision lacks ARR/platform/[[ccw]]/autonomy link |
| Human approver | publish, spend, outreach, legal/compliance, customer claims | action changes public position, money, legal exposure or customer trust |
| Evidence librarian | source register, evidence bundle, claim traceability | sources are stale, missing, secondary-only or rights-unclear |
| Domain researcher | sector context and buyer/operator pain | thesis does not match field reality |
| Social Media Researcher | platform docs refresh, listening, narratives, panel validation | platform access, data rights or listening method is unverified |
| SEO/DataForSEO analyst | keyword workbook, PAA, cannibalisation, 30/60/90 SEO plan | keywords lack intent, volume, competitor or URL mapping |
| Product strategist | offer, workflow, product proof and packaging | content promises product capability not shipped or not supportable |
| Revenue analyst | ARR score, funnel metric, conversion link | work has no measurable revenue path |
| Brand guardian | voice, layout, image, citation and anti-AI-slop compliance | citation density, tone, image rights or layout conventions fail |
| Technical architect | data flows, integrations, automations, privacy, deployment risk | automation can publish/spend/scrape/deploy without gate |
| Contrarian | kill-case, missing evidence, incentive and reputation risk | consensus is shallow or untested |
| Community manager | community calendar, member loops, moderation and response posture | community action risks trust, spam, policy breach or unsupported promises |

## 8. Gates

### Gate 0 — Strategic fit

Pass only if the work moves at least one of:

- ARR [[now]] or ARR later with a clear funnel.
- Platform narrative toward a defensible category position.
- [[ccw]] proof case or first-client reference value.
- Autonomous operations via reusable workflows, evidence ledgers or command packets.

### Gate 1 — Evidence sufficiency

- Source register complete.
- Evidence ledger linked.
- Claim register complete for public claims.
- Source rights clear.
- Staleness thresholds checked.

### Gate 2 — Research council quality

- Decision question is specific.
- At least three distinct role findings.
- Contrarian review completed.
- Chair synthesis names why this beats the next-best action.

### Gate 3 — Brand, layout, citation and image QA

- Voice follows the sector guide and [[nexus-human-voice-2026-05-11]] where applicable.
- No AI-slop openings, vague triplets or unsupported superlatives.
- Citation density passes.
- Image ledger has source, rights, alt text, licence, generation prompt if generated, and expiry/reuse constraints.
- Layout follows format-specific conventions below.

### Gate 4 — Publish / spend / outreach / deploy

- Publish: human-approved final asset, claims checked, links working.
- Spend: default blocked; requires explicit human budget, goal, stop-loss and review date.
- Outreach: customer/partner names approved; no cold claims that imply endorsement.
- Deploy/automation: no autonomous publish, spend, scrape, commit or deploy without explicit gate.

### Gate 5 — Outcome learning

- Metric captured.
- Keep/discard/retry decision logged.
- Evidence, claim and priority ledgers updated.
- Next cadence date set.

## 9. Brand, Layout, Citation and Image Conventions

Create `brand-layout-citation-image-guide.md` for the sector.

### Brand conventions

- One named human or operator opens major pieces where possible.
- Claims are document-led, not vibe-led.
- Use Australian English for ANZ portfolio outputs unless a client/sector guide overrides it.
- Avoid generic AI language: transformative, holistic, synergy, unlock, unleash, fast-paced world, game-changing, stakeholders as the main audience noun.
- Verdicts appear after the evidence, not in the lede.

### Layout conventions

| Asset | Required layout |
|---|---|
| Authority pillar page | named-person or proof-led opener, summary verdict, evidence table, buyer problem, solution proof, FAQ, CTA in page chrome not closing paragraph |
| Research report | executive decision, method, evidence bundle, findings, contrarian section, implications, appendix |
| Blog/article | one argument, cited claims, scannable headers, proof block, internal links, next action |
| Video brief | hook, named proof, scene list, lower-thirds/citations, B-roll/image ledger, CTA, risk notes |
| Social thread/post | single claim, proof screenshot or source link, audience-specific language, no unsupported trend claims |
| Sales one-pager | buyer pain, proof case, ARR/outcome claim, implementation path, risk reversal, cited customer or internal proof |
| Community update | member value, action requested, moderation note, feedback loop, next date |

### Image conventions

| Field | Required |
|---|---|
| Image ID | `IMG-{sector}-{nn}` |
| Asset path | file or URL |
| Source | photographer, platform, customer, generated model, screenshot source |
| Rights | owned / licensed / fair dealing review / customer-approved / generated / unknown |
| Public use | yes / no / internal-only |
| Alt text | concise description + context |
| Claim supported | linked `CLM...` if image is evidence |
| Manipulation | crop, highlight, blur, composite or generated |
| Expiry/review | date |

Generated imagery can support layout and illustration; it cannot be used as evidence. Screenshots that prove claims must include capture date and source context.

## 10. Content Production Outputs

Each sector engine should compound from research into assets, not stop at analysis.

### Minimum monthly output pack

| Output | Cadence | Owner | Gate |
|---|---|---|---|
| Evidence bundle refresh | weekly | evidence librarian | Gate 1 |
| Research council packet | weekly or per major decision | chair | Gate 2 |
| SEO/content workbook update | fortnightly | SEO/DataForSEO analyst | Gate 1 + 3 |
| 30/60/90 plan refresh | monthly | Senior PM | Gate 0 + 2 |
| Authority pillar/page brief | monthly | product + brand | Gate 3 + 4 |
| 2-4 articles or reports | monthly | content lead | Gate 3 + 4 |
| 4-8 social proof posts | monthly | social/community | Gate 3 + 4 |
| 1 video or audio brief | monthly | video lead | Gate 3 + 4 |
| Sales/CS enablement asset | monthly | revenue analyst | Gate 0 + 4 |
| Outcome learning notes | after each shipped asset/test | owner | Gate 5 |

### Command packet output

Every approved output becomes a command packet with:

- action owner,
- due date,
- source links,
- claim links,
- brand/layout/image requirements,
- publish/spend/deploy gate,
- metric target,
- learning note due date.

## 11. Community Growth System

Create `community/` pages before scaling publishing. The engine grows authority by listening and validating, not blasting.

### Community artefacts

| Page | Purpose |
|---|---|
| `audience-map.md` | segments by buyer/operator/community/regulator/media; pain, language, objections, proof needed |
| `narrative-tracker.md` | origin, amplifier, mutation, counter-narrative, decay and current stance |
| `platform-docs-refresh.md` | current platform docs, API/terms/access limits, publish/listening constraints |
| `community-calendar.md` | webinars, member calls, reports, roundtables, AMAs, case-study drops |
| `panel-validation.md` | GWI/panel/survey/interview validation or explicit note that validation is unavailable |
| `moderation-and-response.md` | escalation paths, crisis language, what not to answer publicly |

### Community cadence

- Daily: monitor priority narratives and customer/community mentions where approved.
- Weekly: update narrative tracker and pick one community insight for content or product feedback.
- Fortnightly: validate top claim or audience assumption with panel/interview/customer evidence where possible.
- Monthly: run community growth review — member growth, qualified conversations, referrals, objections, top content, unresolved trust gaps.
- Quarterly: refresh platform terms, community positioning and sector authority thesis.

## 12. ARR-Linked Prioritisation

Create `arr-priority-ledger.md`. No engine should become a content treadmill. Rank every idea before production.

### Scoring model

Score each item 0-5, then sort by total weighted score.

| Factor | Weight | Question |
|---|---:|---|
| ARR impact | 4 | Can this create, expand, retain or de-risk revenue? |
| Q2 priority fit | 4 | Does it help [[ccw]], RestoreAssist, DR-NRPG, [[synthex]], [[carsi]] or Unite CRM [[now]]? |
| Platform narrative | 3 | Does it prove the portfolio is a platform, not a collection of services? |
| Evidence strength | 3 | Do we have primary, current and citable proof? |
| Distribution leverage | 2 | Can this be reused across SEO, social, sales, community and product? |
| Community pull | 2 | Is the audience already asking for it or reacting to the problem? |
| Autonomy leverage | 2 | Does it create a reusable workflow, ledger, dataset, template or agent packet? |
| Risk reduction | 2 | Does it reduce churn, compliance, security, reputation or delivery risk? |
| Effort | -2 | How expensive is it in [[founder]] time, engineering, money or coordination? |
| Staleness risk | -1 | Will evidence decay quickly or require heavy refresh? |

### Priority classes

| Class | Action |
|---|---|
| P0 | Do [[now]]; linked to ARR/Q2/customer risk. Chair packet required. |
| P1 | Schedule this month; high leverage and evidence-ready. |
| P2 | Keep in backlog; needs stronger evidence, audience pull or distribution path. |
| P3 | Archive unless new evidence changes the score. |

## 13. Metrics Dashboard

Create `metrics-dashboard.md`. Track leading and lagging measures.

| Metric group | Metrics |
|---|---|
| ARR | influenced ARR, sourced qualified pipeline, conversion rate, expansion opportunities, churn-risk reduction, NRR signal |
| Authority | ranking movement, qualified organic sessions, backlinks/referrals, branded search, citations/mentions, report downloads |
| Evidence quality | % claims with primary evidence, stale claims, source refresh pass rate, claim rejection rate |
| Content production | shipped assets, cycle time, approval rework, citation defects, image-rights defects |
| Community | members/subscribers, qualified conversations, event attendance, replies/comments, referral leads, unanswered objections |
| Platform narrative | reusable templates created, cross-sector reuse, command packets shipped, autonomous workflow reuse |
| [[ccw]]/proof case | case-study readiness, customer-visible wins, support/NPS signals, reference-approval status |
| Risk | publish incidents, policy violations, compliance flags, unsupported claims caught pre-publish |

Use one single success metric per experiment, but keep the dashboard broad enough to show whether authority is converting into business value.

## 14. Cadence

| Cadence | Meeting / action | Required outputs |
|---|---|---|
| Daily | Source and signal triage | source-register updates, urgent risk flags, no-publish/no-spend checks |
| Twice weekly | Evidence + content standup | claim-register updates, next assets, blockers |
| Weekly | Research Council | council packet, contrarian review, chair synthesis, command packet |
| Weekly | Community narrative review | narrative tracker, audience objections, platform changes |
| Fortnightly | SEO/DataForSEO workbook review | keyword map, PAA, cannibalisation, content priorities |
| Monthly | ARR priority council | arr-priority-ledger, metrics dashboard, 30/60/90 plan refresh |
| Quarterly | Authority thesis reset | sector charter update, platform docs refresh, stale evidence sweep, role/gate review |

## 15. What To Create In The 2nd Brain For A New Sector

Minimum viable engine:

1. `Wiki/authority-intelligence/{sector}/_index.md`
2. `operating-charter.md`
3. `source-register.md`
4. `evidence-ledger.md`
5. `claim-register.md`
6. `brand-layout-citation-image-guide.md`
7. `arr-priority-ledger.md`
8. `metrics-dashboard.md`
9. `community/audience-map.md`
10. `community/narrative-tracker.md`
11. `community/platform-docs-refresh.md`
12. `council-packets/YYYY-MM-DD-question.md`
13. `command-packets/YYYY-MM-DD-approved-action.md`
14. `learning-records/YYYY-MM-DD-outcome.md`
15. Update `Wiki/index.md` with the sector engine entry.
16. Append `Wiki/log.md` after creation or material updates.

Expansion engine:

- `seo-workbooks/YYYY-MM-keyword-plan.md`
- `content-briefs/pillar-pages/...`
- `content-briefs/video/...`
- `content-briefs/social/...`
- `community/community-calendar.md`
- `community/panel-validation.md`
- `monthly-board-review.md`

## 16. Starter Sector Page Skeleton

Copy this block into `Wiki/authority-intelligence/{sector}/_index.md`.

```markdown
---
type: authority-intelligence-engine
updated: YYYY-MM-DD
sector: {sector}
status: active
owner: {owner}
arr_link: {new_arr / expansion / retention / platform_narrative / ccw_proof / autonomous_ops}
q2_priority: {priority}
---

# {Sector} Authority Intelligence Engine

## Current decision
- Decision question:
- Why now:
- ARR/platform/CCW/autonomy linkage:
- Human approval needed:

## Active artefacts
- [[operating-charter]]
- [[source-register]]
- [[evidence-ledger]]
- [[claim-register]]
- [[brand-layout-citation-image-guide]]
- [[arr-priority-ledger]]
- [[metrics-dashboard]]
- [[community/audience-map]]
- [[community/narrative-tracker]]

## Current council packet
- [[council-packets/YYYY-MM-DD-question]]

## Current command packet
- [[command-packets/YYYY-MM-DD-approved-action]]

## Current learning record
- [[learning-records/YYYY-MM-DD-outcome]]

## This week
| Priority | Action | Owner | Gate | Metric |
|---|---|---|---|---|
| P0 | ... | ... | Gate ... | ... |

## Open risks
| Risk | Owner | Gate | Resolution date |
|---|---|---|---|
| ... | ... | ... | ... |
```

## 17. Cross-refs

[[synthex-karpathy-research-council-2026-05-19]] · [[marketing-brain-system]] · [[social-media-researcher-platform-stack-2026-05-19]] · [[marketing-agency-blueprint-2026]] · [[nexus-human-voice-2026-05-11]] · [[brand-guardian]] · [[qa-lead]] · [[operational-priorities-q2-2026]] · [[exit-thesis]] · [[ccw]] · [[restore-assist]] · [[dr-nrpg]] · [[carsi]] · [[unite-crm]]
