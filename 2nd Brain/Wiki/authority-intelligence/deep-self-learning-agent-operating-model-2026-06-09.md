---
type: operating-model
updated: 2026-06-09
status: active
applies_to:
  - authority-intelligence
  - synthex-marketing-agency
  - senior-agents
  - disaster-recovery-category-creation
---

# Deep Self-Learning Agent Operating Model — Authority Intelligence OS

## Verdict

Phill is right: an agent that starts every investigation from zero is not an organisation. It is a search box with a nicer voice.

The required system is a **stateful learning organisation**. It remembers what it is trying to learn, what it already knows, what evidence supports each claim, which audiences need which explanation style, which public artefacts compound authority, and which outputs failed in the market.

The model below turns [[authority-alpha-operating-doctrine-2026-06-09]] into an operating architecture. It borrows the core `/teach` pattern from `Sources/Learn anything with the teach skill.md`: mission, resources, interactive lessons, glossary, learning records, notes, zone of proximal development and community wisdom. It applies that pattern to agents, not just human learners.

## 1. Agent Learning Architecture

### 1.1 The operating loop every senior agent must follow

```text
1. Ground
   -> read current mission, source register, evidence ledger, claim register, learning records, glossary and prior command packets
2. Diagnose
   -> identify the agent's current knowledge gap, the audience's learning need and the zone of proximal development
3. Gather
   -> pull primary sources, internal telemetry, customer evidence, search/social signals and community wisdom
4. Relate
   -> connect new evidence to existing concepts, audiences, claims, keywords, products, risks and authority assets
5. Transform
   -> convert the learning into text, audio, visual, tactile/workflow and business-owner formats
6. Challenge
   -> run research council, contrarian review and evidence/claim gates
7. Produce
   -> create authority artefacts: lesson, protocol, index, calculator, map, report, playbook, page, video, briefing or standard
8. Ship safely
   -> publish only after human approval where public claims, spend, outreach, customer data or official status are involved
9. Measure
   -> record ranking, citations, leads, course completions, product usage, community response and defects
10. Learn
   -> write a learning record: keep, discard, retry or monitor
```

This loop is mandatory. A senior agent may not jump from source reading to content output without evidence retention and learning update.

### 1.2 Architecture layers

| Layer | Job | Required operating behaviour |
|---|---|---|
| 0. Mission layer | Defines why the system is learning | Every engine keeps `mission.md`: category goal, audience, ARR lever, authority gap, current thesis and non-goals. |
| 1. Context layer | Stops stateless investigation | Every task starts with wiki/semantic/context lookup before external research. If prior evidence exists, use it before re-searching. |
| 2. Source layer | Gathers trustworthy inputs | Sources are classified by reliability, rights, staleness and use permission before claims are made. |
| 3. Evidence layer | Retains proof | Every load-bearing claim links to source ID, line/timestamp/screenshot, confidence, expiry and approval. |
| 4. Concept graph layer | Relates learning | Terms, claims, audience problems, keywords, product surfaces, standards, examples and objections are linked, not stored as isolated notes. |
| 5. Teaching layer | Adapts to learning styles | The same concept is transformed into concise text, audio brief, visual map, HTML lesson, workflow drill and business-owner decision memo. |
| 6. Authority layer | Turns learning into public memory | Outputs become indices, protocols, calculators, standards, reports, awards, badges, first-24-hours guides and citation assets. |
| 7. Production layer | Executes through Synthex and CRM | Synthex creates draft campaigns; Unite-Group CRM stores approvals, owners, contacts, metrics and command packets. |
| 8. QA layer | Blocks slop and unsafe autonomy | Brand Guardian, Evidence Librarian, Contrarian and Human Approval gates run before public or high-risk action. |
| 9. Feedback layer | Improves the system | Outcomes update learning records, source priorities, glossary, claim confidence, SEO workbook and ARR ledger. |

### 1.3 Agent roles in the learning organisation

| Role | Learns | Produces | Blocks when |
|---|---|---|---|
| Learning Architect | how humans and agents understand the topic | mission, ZPD map, transformation plan | output is one-format-only or too complex for current audience |
| Evidence Librarian | what is true, current and citable | source register, evidence ledger, claim register | claims lack primary/current evidence or rights are unclear |
| Concept Cartographer | how ideas relate | glossary, concept graph, audience-language map | terms drift, duplicate pages appear, or “restoration” language displaces Disaster Recovery |
| Source Scout | where signals appear first | source radar, scrape queue, weak-signal ledger | source is unauthorised, stale, spammy or ToS-risky |
| Research Council Chair | which interpretation should win | council packet, chair synthesis, command packet | council lacks contrarian review or decision question |
| Teaching Designer | how to make knowledge usable | HTML lessons, quizzes, diagrams, drills, cheat sheets | lesson is too broad, boring, intimidating or passive |
| Authority Product Designer | how learning becomes defensible assets | scores, standards, maps, calculators, protocols, reports | idea is just another blog post |
| SEO/AEO/GEO Strategist | how humans and retrieval systems find the asset | query fan-out map, keyword workbook, internal-link plan, reputation map | page is commodity content, duplicate, or created only to manipulate rankings |
| Brand Guardian | how the organisation sounds human | Hemingway/Nexus voice lint, sentence-shape report | AI-slop, unsupported superlatives, generic triplets or fake authority appear |
| Human-vs-LLM Text Analyst | what sounds machine-made | slop-pattern report, rewrite direction | output has no named person, no evidence, no sentence variety and no concrete nouns |
| Community Wisdom Lead | what practitioners know that documents miss | community question map, feedback ledger, expert-panel prompts | agent pretends wisdom without practitioner validation |
| Metrics Analyst | what actually worked | learning record, metrics dashboard, keep/discard decision | no metric was captured or result is inflated |

## 2. Artefact Templates And Files The System Must Keep

Create these at the system level, then mirror them inside each Authority Intelligence Engine: NRPG, RestoreAssist, CARSI and Disaster Recovery.

```text
Wiki/authority-intelligence/
├── deep-self-learning-agent-operating-model-2026-06-09.md
├── learning-os/
│   ├── mission.md
│   ├── agent-notes.md
│   ├── source-register.md
│   ├── evidence-ledger.md
│   ├── claim-register.md
│   ├── glossary.md
│   ├── concept-graph.md
│   ├── audience-zpd-map.md
│   ├── learning-style-transformations.md
│   ├── seo-aeo-geo-workbook.md
│   ├── human-vs-llm-text-ledger.md
│   ├── scrape-and-integration-register.md
│   ├── authority-product-ledger.md
│   ├── quality-gate-ledger.md
│   ├── community-wisdom-ledger.md
│   ├── lessons/
│   │   ├── 001-{topic}.html
│   │   └── 001-{topic}.md
│   ├── visual-demonstrations/
│   │   ├── {topic}-diagram.md
│   │   ├── {topic}-storyboard.md
│   │   └── {topic}-interactive-spec.md
│   ├── transformation-packs/
│   │   └── {topic}-{audience}.md
│   ├── council-packets/
│   │   └── YYYY-MM-DD-{decision}.md
│   ├── command-packets/
│   │   └── YYYY-MM-DD-{approved-action}.md
│   └── learning-records/
│       └── YYYY-MM-DD-{hypothesis-or-output}.md
```

### 2.1 `mission.md`

```markdown
# Mission — {engine/topic}

## Learning objective
- What the system must become able to explain, prove, teach or operate.

## Authority objective
- What public question, category, score, standard, map or protocol this learning must help own.

## Audience hierarchy
1. Primary buyer/user:
2. Practitioner/operator:
3. Institution/regulator/insurer:
4. Public/community:
5. Internal agent:

## Zone of proximal development
- What the audience already knows:
- What they can learn next without overwhelm:
- What is too advanced right now:
- What proof they need before trusting us:

## Non-goals
- What this agent must not chase.
```

### 2.2 `source-register.md`

| Field | Required |
|---|---|
| Source ID | `SRC-{engine}-{YYYYMMDD}-{nn}` |
| Source type | official, regulation, customer, field, product telemetry, search, social, forum, research, competitor, media |
| Location | path, URL, system table, screenshot, transcript timestamp |
| Reliability | primary, secondary, anecdotal, internal-only |
| Rights | public, licensed, customer-confidential, internal, unknown |
| Use allowed | cite publicly, cite internally, no quote, no image, no redistribution |
| Refresh date | date tied to staleness threshold |
| Extracted into | evidence IDs, glossary terms, claims, lessons, content briefs |

### 2.3 `evidence-ledger.md`

```markdown
| Evidence ID | Source ID | Exact evidence | What it proves | Limits | Linked claims | Expiry |
|---|---|---|---|---|---|---|
| EVD-DR-001 | SRC-DR-20260609-001 | line/timestamp/screenshot | ... | ... | CLM-DR-001 | 2026-09-09 |
```

### 2.4 `claim-register.md`

```markdown
| Claim ID | Exact public/internal claim | Evidence refs | Confidence | Risk | Approval | Expiry |
|---|---|---|---|---|---|---|
| CLM-DR-001 | Disaster Recovery is broader than restoration because it includes readiness, evidence, insurance and continuity. | EVD-... | high | medium | pending | 2026-09-09 |
```

### 2.5 `audience-zpd-map.md`

```markdown
| Audience | Already understands | Confused by | Next learnable step | Best format | Proof needed | Words to use | Words to avoid |
|---|---|---|---|---|---|---|---|
| Facility manager | compliance, reopening, contractor risk | IICRC jargon | first 24 hours protocol | checklist + diagram | standards / incident examples | recovery readiness | restoration jargon |
```

### 2.6 `learning-style-transformations.md`

```markdown
# Transformation Pack — {topic}

## Core concept in one sentence
- ...

## Text version
- Short explanation, citations, worked example.

## Audio version
- 90-second spoken script, plain language, one proof point, one action.

## Visual version
- Diagram description, chart/table, image requirements, alt text.

## Interactive HTML lesson
- Objective, three sections, micro-quiz, practice task, feedback loop.

## Tactile/workflow version
- Real-world drill, checklist, field worksheet, “do this now” action.

## Business-owner version
- risk, cost, revenue, time, staff impact, decision required.

## Authority version
- what public artefact this becomes: protocol, calculator, index, report, standard, page, video or briefing.
```

### 2.7 `seo-aeo-geo-workbook.md`

```markdown
| Query / keyword | Search intent | Query fan-outs | Existing ranking page | Dedicated page needed? | Unique proof / information gain | Internal links | External/reputation targets | Asset type | Status |
|---|---|---|---|---|---|---|---|---|---|
```

Rules:
- Use Google Search Console 7-day and 28-day impressions to find what Google already sees the site as relevant for.
- Do not create one page for every wording variant. If SERPs overlap, consolidate.
- AEO/GEO are treated as retrieval visibility built on SEO fundamentals: relevance, authority, click-through, low pogo-sticking, unique point of view, good page experience and off-site reputation.
- Schema helps rich results only when it accurately reflects visible page content. It is not a magic AI-citation lever.
- No scaled content abuse. Every page needs unique evidence, case study, data, practitioner insight or tool value.

### 2.8 `human-vs-llm-text-ledger.md`

```markdown
| Asset | Human proof present? | Named person? | Evidence density | Sentence variety | AI-slop flags | Rewrite action | Pass/fail |
|---|---|---|---|---|---|---|---|
```

Auto-fail patterns:
- “In today’s fast-paced world”.
- “Not just X, but Y, and ultimately Z”.
- unsupported “industry-leading”, “transformative”, “game-changing”.
- vague triplets without evidence.
- no named person, no source, no concrete noun in the opening.
- five or more consecutive paragraphs with the same sentence rhythm.
- a conclusion that introduces a new concept instead of returning to a person, document or decision.

### 2.9 `scrape-and-integration-register.md`

```markdown
| Source | Method | Tool | Data extracted | Frequency | Rights/ToS status | Storage | Human approval needed? | Last run | Defects |
|---|---|---|---|---|---|---|---|---|---|
```

### 2.10 `learning-records/YYYY-MM-DD-{hypothesis}.md`

```markdown
# Learning — {hypothesis/output}

## Hypothesis
- We believed:
- Evidence used:
- Audience:
- Success metric:
- Time box:

## Action
- What was researched, taught, built, drafted or published.

## Result
| Metric | Baseline | Target | Actual | Verdict |
|---|---:|---:|---:|---|

## System updates
- Source register updated:
- Evidence ledger updated:
- Claim register updated:
- Glossary updated:
- SEO/AEO/GEO workbook updated:
- ZPD map updated:
- Transformation pack updated:

## Decision
- Keep / discard / retry / monitor.
- Next action.
```

## 3. Learning Style Transformations

The system must not assume one “good” output. It must translate the same learning for different brains, roles and stress states.

| Learning style / user mode | What the agent must produce | Example for Disaster Recovery |
|---|---|---|
| Text learner | short explanation, source table, glossary, examples, FAQ | “Disaster Recovery vs restoration” explainer with cited definitions and buyer-language table |
| Audio learner | 60-180 second script, calm pacing, one proof point, one action | daily voice brief: “If water is still moving, evidence comes before repair quotes.” |
| Visual learner | diagram, flowchart, comparison table, annotated screenshot, map | first-24-hours incident flow: stop source -> record evidence -> triage safety -> assign certified provider |
| Video learner | storyboard, B-roll list, lower-third citations, visual proof moments | 90-second “Who do you call? Disaster Recovery” explainer |
| Interactive learner | HTML lesson, click-through example, quiz, immediate feedback | “Build an insurance-ready evidence record” mini lesson |
| Tactile / field learner | checklist, worksheet, drill, role-play, inspection routine | technician drill: photograph sequence, moisture reading log, customer sign-off |
| Business owner | decision memo: cost, time, risk, revenue, staff impact, next decision | “Cost of delay calculator: when a wet property becomes a cash-flow risk” |
| Practitioner | method card, traps, common mistakes, tool list, “what good looks like” | “Recovery evidence record: six photos you must not miss” |
| Institution / insurer / council | standard, protocol, governance, audit trail, definitions | DRS-100 outline, procurement clause and evidence minimums |
| Public under stress | plain-language protocol, no jargon, immediate next step | “First 24 Hours Protocol” fridge-magnet style guide |
| Internal agent | glossary, claim constraints, approval gates, source map | “Do not call this a certification until governance exists.” |

### Transformation rule

For every high-value concept, produce at least **three** forms before public release:

1. **Authority form** — report, standard, index, protocol, calculator, map or benchmark.
2. **Human-learning form** — text/audio/visual/interactive lesson suited to the audience’s ZPD.
3. **Search/retrieval form** — page, FAQ, concise answer block, internal links, source citations and entity consistency.

If a concept cannot survive these transformations, it is probably too vague.

## 4. Data, Source Integrations And Scraping Map

### 4.1 Source map

| Source class | Integrations / sources | What to extract | Method | Gate |
|---|---|---|---|---|
| 2nd Brain | Obsidian `Sources/`, `Wiki/`, `Wiki/log.md` | prior context, decisions, claims, learning records | file read + semantic search where available | must run before external research |
| Supabase semantic layer | `wiki_pages`, embeddings, similarity scores | top relevant chunks, staleness, similarity | semantic search / SQL service | cite similarity and page where possible |
| Plaud / Telegram / meetings | transcripts, voice notes, founder comments | founder language, client pain, decisions, objections | ingestion pipeline -> source register | no private quote public without approval |
| Unite-Group CRM | contacts, approvals, command packets, client status, opportunities | decision owners, approval state, ARR link, follow-up | CRM API / internal tables | no outreach without approval |
| Synthex | campaign data, social accounts, credentials handles, analytics | draft campaigns, post metrics, account inventory | Synthex services, no secrets in wiki | no publish/spend gate bypass |
| Google Search Console | queries, impressions, CTR, pages, countries | authority opportunities, keyword gaps, cannibalisation | API export / dashboard read | use 7-day and 28-day views |
| GA4 / analytics | engagement, conversions, landing pages | pogo-sticking proxies, conversion quality | API/export | privacy review |
| Search SERPs | People Also Ask, autocomplete, competitor pages | query fan-outs, intent, answer formats | DataForSEO / SERP API / manual capture | no scraping if ToS-risky method unavailable |
| Weather and incident risk | Bureau of Meteorology, SES, council alerts, disaster declarations | event timing, region, public questions, recovery need | official feeds/RSS/pages | alerts need human review before public claims |
| Insurance and claims | Insurance Council, AFCA, insurer reports, ombudsman notes, legal updates | dispute themes, evidence gaps, claim delays | official reports and releases | legal/compliance review |
| Facility management | IFMA, FMA Australia, strata bodies, procurement portals | buyer language, compliance pressure, clauses | RSS/manual/API/browser scrape | no misrepresentation |
| Standards and methods | Standards Australia, ISO public pages, IICRC public material, WHS, building codes | governance model, public definitions, standards gaps | official pages only | never reproduce copyrighted standards |
| Research | Google Scholar, PubMed, arXiv, building science journals, patents | evidence, counterclaims, expert names | scholarly search, article extraction | staleness and expertise review |
| Government/procurement | councils, tenders, grants, emergency plans, parliamentary inquiries | budget signals, official language, public-sector needs | portals/RSS/browser | respect portal terms |
| Media/community | ABC, local news, trade media, LinkedIn, Facebook groups, Reddit, YouTube comments | confusion, fears, myths, stories, mentions | approved listening only | no posting/engagement without posture |
| Product telemetry | RestoreAssist reports, CARSI course analytics, NRPG contractor data, CRM tickets | proprietary proof, quality gaps, training gaps | internal tables/exports | anonymise before public use |
| Competitors | websites, pricing, pages, content, awards, memberships | gaps, positioning, claims, proof formats | crawlers/manual capture | cite public pages only |

### 4.2 Scraping and data tooling

| Tool / technique | Use | Notes |
|---|---|---|
| Playwright / browser-harness | authenticated or JS-heavy internal verification, screenshot capture, visual QA | use human-approved sessions; never bypass paywalls or terms |
| Crawlee / Scrapy | structured recurring crawls of public pages | store raw HTML snapshot + metadata + extraction version |
| BeautifulSoup / selectolax | lightweight HTML parsing | use for stable public pages |
| trafilatura / readability-lxml | article extraction | preserve source URL and capture date |
| yt-dlp + transcript tools | YouTube/video source capture | transcript enters Sources; do not invent missing transcript text |
| RSS readers | low-risk recurring monitoring | best for official releases and media feeds |
| DataForSEO / SERP APIs | SERP, PAA, autocomplete and competitor visibility | preferred over brittle scraping where budget allows |
| Google Search Console API | owned-site query discovery | primary source for “what Google already sees us as relevant for” |
| Open-source RAG stack | pgvector/Qdrant + sentence-transformers/BGE/E5 embeddings | retrieval must store provenance, not just vectors |
| Open-source model stack | Ollama, llama.cpp, vLLM where appropriate | use for cheap drafts/classification; do not use weak models for final factual claims without evidence |
| Whisper / faster-whisper | audio transcription | mark transcription confidence; keep original audio reference |
| Docling / Marker / Tesseract | PDF/OCR/document extraction | keep page numbers and screenshot anchors for evidence |
| Label Studio / Doccano | human labelling of claims, tone, relevance | useful for training slop detectors and audience maps |
| Mermaid / Excalidraw / Remotion | visual demonstrations, diagrams and videos | generated visuals are explanation, not evidence |
| NotebookLM / audio briefs | founder-accessible learning packs | video-first/audio-first for Phill where useful |

### 4.3 Integration principle

A source is not “learned” when it is scraped. It is learned only when it has:

1. a source-register row,
2. extracted evidence,
3. linked claims or glossary terms,
4. audience/ZPD implications,
5. at least one transformation pack or authority artefact,
6. a learning record after use.

## 5. Quality And Anti-Slop Gates

### Gate 0 — Context and mission

Pass criteria:
- Agent has read the relevant mission, prior learning records, evidence ledger and glossary.
- Decision question is specific.
- Work links to ARR, authority, product, public trust or category language.

Fail if:
- “Research this” becomes a generic web summary.
- Output ignores existing wiki context.

### Gate 1 — Evidence retention

Pass criteria:
- Every source has ID, reliability, rights and refresh date.
- Every load-bearing claim has evidence ID and expiry.
- Internal/customer data is marked internal-only unless anonymised and approved.

Fail if:
- Claim cannot be traced to a source line, timestamp, screenshot or dataset.
- Generated image is used as proof.

### Gate 2 — Learning design

Pass criteria:
- Audience ZPD is defined.
- Output is concise enough for the learner’s current level.
- At least three transformation formats exist for high-value concepts.
- Glossary updated for jargon.

Fail if:
- Lesson is too broad, too advanced, or passive.
- Agent produces only a wall of text.

### Gate 3 — Authority product test

Pass criteria:
- Output can become a public memory hook, protocol, calculator, score, report, map, standard, badge, playbook or index.
- It makes “Disaster Recovery” more natural for the target audience where relevant.
- It is harder to copy because it uses evidence, field data, governance or proprietary interpretation.

Fail if:
- It is just “a blog post about X”.

### Gate 4 — SEO/AEO/GEO fundamentals

Pass criteria:
- Search intent and query fan-outs are mapped.
- Page title, URL, H1 and first sentence reflect the target query without stuffing.
- Content has information gain: case study, data, firsthand proof, original framework or tool.
- Internal links and relevant external references are planned.
- Page experience and crawlability are considered.
- Off-site reputation and review/mention strategy is legitimate and documented.

Fail if:
- Page exists only to target a minor wording variant.
- Claim says schema, LLMs.txt or chunking alone will produce AI citations.
- Asset is scaled commodity content.

### Gate 5 — Hemingway / Nexus voice and human-vs-LLM text

Pass criteria:
- Short sentences dominate.
- One concrete person, document, incident or source appears early.
- Evidence appears before verdict.
- Australian English used.
- Sentence rhythm varies.
- Closing returns to a person, document, decision or institutional question.

Fail if:
- AI-slop phrases appear.
- The piece opens with abstractions.
- The copy sounds like a generic agency page.

### Gate 6 — Human approval and safety

Requires explicit human approval before:
- public publishing,
- paid spend,
- outreach to media, insurers, councils, customers, partners or awards bodies,
- claims of certification, accreditation, standards status or official endorsement,
- use of private client/job data in public assets,
- scraping where terms, privacy or authentication risk is unclear.

### Gate 7 — Outcome learning

Pass criteria:
- Metrics captured.
- Learning record written.
- Registers updated.
- Keep/discard/retry/monitor decision made.

Fail if:
- The system ships and forgets.

## 6. SEO/AEO/GEO Operating Doctrine

Use the Google/GEO source context correctly:

1. GEO and AEO are not magic disciplines separate from SEO. They are largely retrieval visibility built on search visibility, authority, relevance, structure, reputation and user satisfaction.
2. Query fan-out matters. A user prompt becomes multiple searches. Pages must answer the real fan-out questions without creating thin duplicates.
3. Unique, non-commodity content is the moat. Internal evidence, product data, practitioner experience, field photos, lessons learned, methods, calculators and original indexes beat generic summaries.
4. Off-site reputation matters. Real reviews, legitimate mentions, community citations, videos, forum discussion and industry references should be captured and distributed ethically. Fake reviews or planted claims are blocked.
5. Structured data is useful when it matches visible page content and qualifies for rich results. It is not a standalone AI-answer hack.
6. Page experience matters because poor experience causes bounce-backs and weakens trust signals.
7. Internal linking matters because it teaches humans and crawlers how concepts relate.
8. The authority engine should publish fewer, stronger pages with evidence and tools, not thousands of low-quality variations.

## 7. Visual Demonstrations And Interactive Learning

The teach-skill insight is critical: HTML lessons are richer than markdown when the learner needs interaction.

### Required visual formats

| Format | Use | Minimum standard |
|---|---|---|
| Concept map | explain relationships | nodes: audience, problem, evidence, product, authority asset, keyword |
| Flowchart | decision process | clear start/end, failure paths, approval gates |
| Annotated screenshot | show evidence or workflow | capture date, source, rights, highlights, alt text |
| Interactive HTML lesson | teach skills | objective, sections, diagram, quiz, practice task, feedback form |
| Calculator spec | turn risk into numbers | assumptions, inputs, outputs, caveats, evidence source |
| Checklist / field card | tactile use | printable, one page, action verbs, no jargon |
| Video storyboard | audio/visual learners | hook, scene list, citations/lower thirds, B-roll, CTA, risk notes |

### HTML lesson skeleton

```html
<section class="lesson">
  <header>
    <h1>{one skill only}</h1>
    <p>{why this matters now}</p>
  </header>
  <article>
    <h2>1. What you need to know</h2>
    <p>{short explanation with evidence}</p>
    <h2>2. What good looks like</h2>
    <div>{diagram / annotated example}</div>
    <h2>3. Try it</h2>
    <button>{interactive step}</button>
    <h2>4. Check yourself</h2>
    <quiz>{3-5 questions}</quiz>
  </article>
  <footer>
    <p>Practice now: {one task}</p>
    <p>Community wisdom: {where to validate with practitioners}</p>
  </footer>
</section>
```

## 8. Authority Product Conversion

Learning must compound into public artefacts that others cite.

| Learning captured | Authority product | Business value |
|---|---|---|
| repeated public confusion | glossary / public explainer / FAQ | search visibility and trust |
| repeated evidence gap | evidence standard / checklist | RestoreAssist and NRPG pull-through |
| repeated incident pattern | readiness score / response benchmark | leads, media, insurer relevance |
| repeated cost/risk issue | calculator | high-intent conversion |
| repeated training gap | CARSI module / quiz / CPD pathway | course revenue and certification demand |
| repeated procurement language | clause library | institutional adoption |
| repeated geographic risk | public map / alerts desk | public usefulness and backlinks |
| repeated practitioner insight | field note / protocol | community credibility |
| repeated category-language opportunity | campaign hook / language guide | category ownership |

## 9. Cadence

| Cadence | Action | Output |
|---|---|---|
| Every task | context grounding, mission check, evidence check | no stateless starts |
| Daily | source radar triage | new source rows, urgent signals, scrape defects |
| Twice weekly | evidence/claim review | stale claims, new claims, rejected claims |
| Weekly | research council | council packet, contrarian review, command packet |
| Weekly | transformation sprint | one concept converted into 3+ learning styles |
| Fortnightly | SEO/AEO/GEO workbook | GSC opportunities, fan-out map, internal-link queue |
| Monthly | authority product council | scores, reports, calculators, standards, maps, protocols prioritised |
| Monthly | slop audit | human-vs-LLM ledger, voice defects, sentence-pattern fixes |
| Quarterly | thesis reset | mission, glossary, source priorities, audience ZPD and gates refreshed |

## 10. First 10 Build Mandates

1. **Create the Learning OS folder set.** Add `learning-os/` under `Wiki/authority-intelligence/` with mission, source register, evidence ledger, claim register, glossary, concept graph, ZPD map, transformation packs, scrape register, quality ledger and learning records.
2. **Write the master mission.** Define the learning objective: make agents able to teach, prove and operationalise Disaster Recovery as the buyer-side category above restoration.
3. **Build the audience ZPD map.** Start with facility managers, owners, renters/lease holders, organisations, governments/councils, insurers, contractors, CARSI learners and internal agents.
4. **Create the source radar.** Wire or document sources for 2nd Brain, Supabase semantic layer, Plaud/Telegram, GSC, Synthex, Unite CRM, RestoreAssist, CARSI, NRPG, BOM, SES, Insurance Council, AFCA, standards, procurement, media and community sources.
5. **Start the claim register before producing more public copy.** Convert existing Authority Alpha claims into claim IDs with evidence, confidence, risk and expiry.
6. **Build the first interactive lesson.** Topic: “First 24 Hours Protocol”. Formats: HTML lesson, printable field card, audio brief, flowchart and business-owner memo.
7. **Create the SEO/AEO/GEO workbook.** Use GSC impressions and query fan-outs. Prioritise pages that add evidence, calculators, protocols or original data, not commodity articles.
8. **Install the anti-slop text gate.** Maintain `human-vs-llm-text-ledger.md`; block generic openings, parallel triplets, unsupported superlatives and evidence-free authority claims.
9. **Run weekly Research Council.** Each council must include Evidence Librarian, Concept Cartographer, SEO/AEO/GEO Strategist, Brand Guardian, Authority Product Designer and Contrarian.
10. **Close every shipped output with a learning record.** No report, lesson, page, post, video, calculator or standard draft is complete until metrics and keep/discard/retry/monitor are logged.

## 11. Immediate First Authority Concepts To Transform

| Priority | Concept | First transformations |
|---|---|---|
| 1 | First 24 Hours Protocol | HTML lesson, printable checklist, audio brief, public page, video storyboard |
| 2 | Disaster Recovery Readiness Score | calculator spec, business-owner memo, facility-manager diagram, SEO page |
| 3 | Cost of Delay Calculator | financial model, interactive calculator, insurer/facility manager explainer |
| 4 | Disaster Recovery vs restoration | language guide, public explainer, internal glossary, LinkedIn carousel |
| 5 | Recovery evidence record | RestoreAssist field card, CARSI lesson, NRPG standard draft, claim checklist |
| 6 | DRS-100 Standard v0.1 | governance outline, procurement clause, council packet, public caveat statement |
| 7 | State of Disaster Recovery 2026 | evidence requirements, source map, report outline, media desk template |

## 12. Cross-refs

[[authority-alpha-operating-doctrine-2026-06-09]] · [[authority-intelligence-engine-template]] · [[authority-intelligence/ecosystem-operating-plan-2026-06-09]] · [[authority-intelligence/senior-agent-council-operating-protocol]] · [[authority-intelligence/disaster-recovery/category-design-and-language-war-room]] · [[client-user-journey]] · [[nexus-human-voice-2026-05-11]] · [[marketing-agency-blueprint-2026]] · [[synthex]] · [[unite-crm]] · [[dr-nrpg]] · [[restore-assist]] · [[carsi]]
