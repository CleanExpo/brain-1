---
title: "Varick Agents & Vasuman Moza — enterprise agent deployment practice"
slug: varick-agents-vasuman-moza
domain: agent-engineering
subtopic: harness
source_type: whitepaper
institution: "Varick Agents (private company, San Francisco / New York)"
authors: ["Vasuman (Vas) Moza", "Eyad Khrais", "Grey Luo", "JD Pruett", "Daniel Kornum", "Ibrahim Ahmed"]
url: "https://www.varickagents.com/"
published: 2026
retrieved: 2026-07-29
evidence_grade: C3
grounds: [fleet-eng, nexus]
tags: [agent-harness, orchestration, evals, audit-log, approval-gates, forward-deployed-engineering, deterministic-first, orchestrator-v1, vendor-source]
status: verified
---

# Varick Agents & Vasuman Moza — enterprise agent deployment practice

> **Source:** Varick Agents company site, blog, FDE curriculum, and founder's X account · vendor primary material · [varickagents.com](https://www.varickagents.com/) · retrieved 2026-07-29
> **Evidence grade:** C3 — the technical content is genuinely first-hand and specific (Tier 1: their own blog, their own curriculum, the founder's own posts), but every source is *vendor marketing published by an interested party*. There is no peer review, no open-source repo, no independent benchmark, and no third-party audit of any number on this page. Treat the **architecture** as credible practitioner testimony and treat every **metric** as an unverified vendor claim.

## Why this matters

Varick is one of the few operators publishing concrete, non-hand-wavy detail on what an enterprise agent system needs *around* the model — durable state, checkpointing, idempotent tool calls, audit logs, confidence-gated escalation, golden-dataset evals, and a single shared orchestration layer. That maps almost one-for-one onto an Orchestrator-V1 build (one queue, one dispatcher, worker fleet, evidence log, approval gates, dashboard). Their strongest and most useful position is contrarian to the "hand the model a giant CLAUDE.md and let it rip" school: they claim their production systems are roughly **85% plain deterministic code and 15% model calls**.

## Who: Vasuman "Vas" Moza

- **Role.** Founder & CEO, Varick Agents. *(Tier 1 — X bio: "CEO @varickagents, Implementing AI at Enterprise. Prev AI @meta", [x.com/vasuman](https://x.com/vasuman))*
- **Prior.** Three years as a Software Engineer at Meta, left September 2025 to found Varick. *(Tier 1 — his own announcement post, dated 2025-09-03: [x.com/vasuman/status/1963358362675863934](https://x.com/vasuman/status/1963358362675863934))*
- **Education.** University of California, Berkeley. *(Tier 3 — Crunchbase person profile and LinkedIn public shell; degree and dates not visible without login.)*
- **Location.** "SF | NYC". *(Tier 1 — X profile field.)*
- **Reach.** ~88,000 X followers, ~6,800 posts, account created 2020-06-05. *(Tier 1 — X API `public_metrics`, retrieved 2026-07-29.)*
- **Handles and links.**
  - X: **@vasuman** — [x.com/vasuman](https://x.com/vasuman). *Note: `@vasumanmoza` does not resolve on the X API; older search results citing that handle appear to be a stale alias for the same account.*
  - LinkedIn: [linkedin.com/in/vasumanmoza](https://www.linkedin.com/in/vasumanmoza) (gated; ~9K followers).
  - Company X: @varickagents.
  - **GitHub: none found.** `github.com/vasumanmoza` returns 404; `github.com/vasuman` is a *different person* (Vasuman Ravichandran, blog varav.in — verified via GitHub API). `github.com/varickagents` returns 404.
  - **No personal site, no Substack, no personal blog found.** His long-form writing is published on the Varick company blog and as X Articles.

**Why people pay attention:** mostly reach and posture, not published research. He posts high-engagement enterprise-AI takes (several posts at 100K–700K+ impressions), was profiled for a viral "$600/day of Claude API spend vs a $20 employee meal limit" post, and publishes long-form pieces that get thousands of bookmarks (the "Forward Deployed Engineering 101" X Article: ~734K impressions, ~5,350 bookmarks — Tier 1, X API metrics).

## What Varick Agents is

An **AI agency / forward-deployed services firm**, not a product company. They audit an enterprise department, redesign the process, then build custom agents that sit **on top of** the client's existing systems of record (NetSuite, SAP, Salesforce, BlackLine, Ramp) via APIs — explicitly refusing data migrations. Target market is Fortune-5000-scale: they cite companies doing $500M–$25B revenue. Typical engagement is 6–12 weeks discovery-to-production; their stated operating model is 4 weeks auditing a department, 4 weeks building, then continuous improvement, with "the entire department transformed by month 6." *(Tier 1 — [varickagents.com](https://www.varickagents.com/), [what-does-varickagents-do-differently](https://www.varickagents.com/what-does-varickagents-do-differently), [x.com/vasuman/status/2046828094158491705](https://x.com/vasuman/status/2046828094158491705))*

**Stage and size — the numbers conflict and none are audited:**

| Figure | Value | Date | Source & tier |
|---|---|---|---|
| Founded | 2025 | — | Tier 3 (Getlatka/Crunchbase); consistent with his Sept 2025 announcement (Tier 1) |
| Revenue | $220K, 2-person team, unfunded | May 2026 | Tier 3 (explainx blog summarising his post) |
| ARR | "$3M ARR" self-reported | ~Jul 2026 | **Tier 1** (his own blog post, *100x Business AI*) |
| ARR | "$8M est." | Jul 2026 | Tier 3 — Getlatka, which explicitly states "we have not recorded a podcast or interview with the company's management, therefore this data is an estimation" |
| Headcount | 25 | Jul 2026 | Tier 3 (Getlatka estimate) |
| Funding | $0 raised; "$660K valuation, M&A Offer round" | 2025 | Tier 3 (Getlatka estimate — the valuation figure looks like scraper noise; Crunchbase returned 403 and could not be verified) |

He has also described the company as "venture backed, early stage" in a reply to @sama (Tier 1, [2054649364774285744](https://x.com/vasuman/status/2054649364774285744)), which contradicts the $0-raised estimate. **Treat funding and revenue as unresolved.**

**No open-source repos. No published benchmark of their own. No product docs.** Everything technical is prose on a marketing site.

## Source table

| Type | Title | Date | URL | Tier |
|---|---|---|---|---|
| Curriculum | Varick — Forward Deployed Engineering in 30 Days | undated (live 2026-07) | [learn.varickagents.com/fde-in-30-days](https://learn.varickagents.com/fde-in-30-days) | **1** |
| Blog | AI Agents 102 (Grey Luo) | listed 2026-07-28 (see note) | [varickagents.com/blog/ai-agents-102](https://www.varickagents.com/blog/ai-agents-102) | **1** |
| Blog | AI Agents 101 (JD Pruett) | listed 2026-07-28 | [varickagents.com/blog/ai-agents-101](https://www.varickagents.com/blog/ai-agents-101) | **1** |
| Blog | AI for Enterprise Finance: How to Do It Right (Moza) | posted to X 2026-07-14 | [varickagents.com/blog/ai-for-enterprise-finance-how-to-do-it-right](https://www.varickagents.com/blog/ai-for-enterprise-finance-how-to-do-it-right) | **1** |
| Blog | Forward-Deployed Engineering 101 (Eyad Khrais) | posted to X 2026-05-20 | [varickagents.com/blog/forward-deployed-engineering-101](https://www.varickagents.com/blog/forward-deployed-engineering-101) | **1** |
| Blog | How to Become an Applied AI Engineer (Khrais) | listed 2026-07-28 | [varickagents.com/blog/how-to-become-an-applied-ai-engineer](https://www.varickagents.com/blog/how-to-become-an-applied-ai-engineer) | **1** |
| Blog | 100x Business AI (Moza) | listed 2026-07-28 | [varickagents.com/blog/100x-business-ai](https://www.varickagents.com/blog/100x-business-ai) | **1** |
| Blog | AI Transformations (Moza) | listed 2026-07-28 | [varickagents.com/blog/ai-transformations](https://www.varickagents.com/blog/ai-transformations) | **1** |
| Blog | Solving the AI Adoption Problem (Moza) | listed 2026-07-28 | [varickagents.com/blog/solving-the-ai-adoption-problem](https://www.varickagents.com/blog/solving-the-ai-adoption-problem) | **1** |
| Blog | If AI Is So Great, Why Isn't It Working (Kornum) | posted to X 2026-04-30 | [varickagents.com/blog/if-ai-is-so-great-why-isn-t-it-working](https://www.varickagents.com/blog/if-ai-is-so-great-why-isn-t-it-working) | **1** |
| Case study | Finance (PE-backed $4B manufacturer) | undated | [varickagents.com/case-studies-finance](https://www.varickagents.com/case-studies-finance) | **1** |
| X post | "The 5 principles for AI that ships to production" | 2026-05-01 | [x.com/vasuman/status/2050239816806387774](https://x.com/vasuman/status/2050239816806387774) | **1** |
| X post | "most enterprise workflows should be boiled down to their most deterministic states" (reply to @levie) | 2026-05-22 | [x.com/vasuman/status/2057669093667570016](https://x.com/vasuman/status/2057669093667570016) | **1** |
| X post | Customer findings — spend diligence, model-to-work matching, 56 inbounds Apr→May | 2026-05-18 | [x.com/vasuman/status/2056180508380545509](https://x.com/vasuman/status/2056180508380545509) | **1** |
| X post | Audit-first operating model, "we NEVER skip the audit" | 2026-04-22 | [x.com/vasuman/status/2046828094158491705](https://x.com/vasuman/status/2046828094158491705) | **1** |
| X post | Left Meta / founding announcement | 2025-09-03 | [x.com/vasuman/status/1963358362675863934](https://x.com/vasuman/status/1963358362675863934) | **1** |
| X post | Newsletter relaunch — "how to build a harness that fits your needs", ~50K subscribers | 2026-07-17 | [x.com/vasuman/status/2078162462361407902](https://x.com/vasuman/status/2078162462361407902) | **1** |
| X post | Enterprise AI fails on broken processes, not weak models | 2026-06-24 | [x.com/vasuman/status/2069841387630252362](https://x.com/vasuman/status/2069841387630252362) | **1** |
| Podcast | The Startup Ideas Podcast (Greg Isenberg) — FDE playbook | ~2026-07-20 | announced at [x.com/vasuman/status/2079285075964023295](https://x.com/vasuman/status/2079285075964023295) | **1** (announcement) / episode URL not retrieved |
| Secondary | AI Native Economics: The $600/Day Agent vs. The $20 Meal | 2026-05-13 | [explainx.ai/blog/ai-native-economics-varick-agents-startup-hustle](https://explainx.ai/blog/ai-native-economics-varick-agents-startup-hustle) | 3 |
| Secondary | Varick AI Agents Revenue 2026 (self-declared estimate) | 2026 | [getlatka.com/companies/varickagents.com](https://getlatka.com/companies/varickagents.com) | 3 |
| Secondary | Crunchbase person profile | — | [crunchbase.com/person/vasuman-moza](https://www.crunchbase.com/person/vasuman-moza) | 3 |

> **Date caveat (verified):** every post on the Varick blog index renders the same timestamp, "Jul 28, 2026, 7:47 PM UTC" — that is a site-rebuild artefact, not a publication date. Where a post was also published as an X Article I have used the X post date, which is reliable. The rest are undated in practice.

## Their technical approach, by theme

All Tier 1 unless marked. Quotes are short and verbatim from the retrieved pages.

### 1. Deterministic-first composition — the headline claim

- Production systems are **"~85% plain code and ~15% model calls."** The LLM is reserved for judgment (interpreting an invoice, categorising an exception); comparison, filtering, routing and API posting run as ordinary code. *(AI for Enterprise Finance: How to Do It Right)*
- Principle 2 of five: **"Deterministic by default: LLM only where judgment lives. Code everywhere else. Most production architecture is testable with unit tests."** *(X, 2026-05-01)*
- Three-tier work split: deterministic work is automated in code; judgment work goes to AI where appropriate; high-risk high-judgment decisions stay human. *(AI Transformations)*
- The FDE decision framework: **agents for variable inputs requiring tool calls; code for predictable rules; humans for pattern recognition and domain expertise** — and don't automate low-volume work at all. *(Forward-Deployed Engineering 101)*

### 2. Orchestration — one layer, agents as configuration

- Principle 3 of five: **"One orchestration layer: shared ingestion, approvals, audit logging, knowledge. Each new agent lands as configuration on the platform."** *(X, 2026-05-01)* — this is the single most transferable sentence on the page.
- Principle 4: **"Model-agnostic: build the abstraction at the task level. Route each step to the best-fit model. The routing layer absorbs vendor changes."**
- Multi-agent is a last resort: only decompose **"if the problem naturally splits into planning, parallel execution, and synthesis. Otherwise, keep it simple: one agent, clear objective, explicit tools."** *(FDE in 30 Days, Week 3)*
- Named patterns: **solo**, **parallel** (needs conflict resolution), **collaborative/sequential handoff** (fragile at the transition points). *(100x Business AI)*; pipeline vs parallel *(AI Agents 102)*.
- Multi-agent framed as a distributed-systems problem with a **single-writer principle** and explicit hand-offs. *(How to Become an Applied AI Engineer)*
- The model never executes a tool: **"the model doesn't execute tools directly. It returns a structured request."** An orchestration layer validates permissions, executes, and returns the result. Role-based access control lives in the orchestration layer, so an agent cannot bypass it even if it tries. *(AI Agents 101)*

### 3. Durable state, checkpointing and resumability

- **State checkpointing at workflow boundaries** so a crashed or timed-out agent resumes rather than restarting. *(AI Agents 102)*
- Concretely: save state every few steps — **task, actions taken, tool results, pending work, errors** — build explicit resume logic, then **deliberately stop and restart the agent to test it**. *(FDE in 30 Days, Days 10–11)*
- **Max-step limits from day one** to prevent infinite loops. *(FDE in 30 Days, Days 1–2)*

### 4. Idempotency and retries

- **"Attach a unique key to every mutating tool call"** — idempotency keys prevent duplicate execution on retry. **Mutating tools should require a precondition before making the change.** *(How to Become an Applied AI Engineer)*
- Exponential backoff with a stated ladder: **1s → 2s → 4s → 8s, capped at 16s.** Distinguish retryable errors (timeout, transient API failure) from terminal ones (bad schema, permission denied). *(FDE in 30 Days)*
- Failure-mode catalogue to be written down explicitly: missing data, malformed responses, dead APIs, timeouts, duplicates, partial completion — each with a defined behaviour. **Graceful degradation, never silent failure.** *(FDE in 30 Days Days 12–13; AI Agents 102)*

### 5. Evidence / audit logging

- Log from Day 1: **every prompt, model response, tool call, result, error and timestamp.** "This becomes the evidence that justifies system behavior." *(FDE in 30 Days)*
- Audit logging should capture **decisions with context** — input state, retrieved data, reasoning, chosen action, parameters, outcome, errors — **in a form that can be analysed programmatically**, not just read. *(AI Agents 102)*
- The commercial justification: agents must answer an auditor's **"why did the agent do this"**; they contrast this with "horizontal agents" that lack explainability for SOX. *(AI for Enterprise Finance)*
- Case study: an audit-prep agent maintains continuous audit-ready state **"logging every agent action, every human override, and every data transformation with full traceability."** *(case-studies-finance)*

### 6. Verification and evals

- Three-layer error mitigation: **(1) deterministic code, (2) evals — a "manually created but automatically updated test suite" that checks both the answer and the agent's decision path, (3) human feedback** from approvals and corrections. *(AI for Enterprise Finance)*
- **Outcome grading vs trajectory grading** — outcome: correctness, format adherence, safe-to-act-on. Trajectory: was the right tool selected, were required steps executed, did escalation trigger correctly. Trajectory grading works over **"an ordered list of every tool the agent called."** *(FDE in 30 Days; How to Become an Applied AI Engineer)*
- **Golden dataset**: ~100 hand-labelled examples in AI Agents 102, 20 in the 30-day curriculum, deliberately spanning normal, edge, ambiguous and high-risk cases. Map every failure to a root cause (missing context, wrong tool, invalid output, unsafe action, timeout).
- **Pass criteria differ by case type**: normal cases must pass all four dimensions; ambiguous, incomplete-information and high-risk cases must **escalate to a human by rule — even when the agent's answer is technically correct.**
- **Evals run in CI/CD and block merges** when scores fall below threshold. *(AI Agents 102)*
- Warning against collapsing evaluation into one number: metrics should "reflect what actually matters rather than collapsing everything into a single accuracy number."
- FDE method: **trace the human's problem-solving steps and grade the AI against those steps**, then against golden examples. *(Forward-Deployed Engineering 101)*

### 7. Approval gates and human-in-the-loop

- **"Escalate only when real judgment is required, with a confidence gate in front of it that gets better over time."** *(AI for Enterprise Finance)*
- Escalation by rule, with a concrete threshold: **"if confidence < 0.80, escalate. If action is high-risk, always escalate. If required data is missing, escalate. Never let the agent force an outcome the business cannot accept."** *(FDE in 30 Days)*
- Guardrails are **"hard limits the agent can't bypass"**, enforced at the orchestration layer via RBAC, not by asking the model nicely. *(AI Agents 101)*
- **Human review of the plan before execution.** Planning is called the "most important step"; human plan review catches schema misunderstandings, missed edge cases and bad timing before any action is taken. *(AI Agents 101)*
- **Every human response — approve, edit, reject — is training signal**, driving accuracy "into the high 90s inside a couple of months." *(AI for Enterprise Finance)*
- Escalations must carry **full context** to whoever can act.

### 8. Deployment, sandboxing and graduated autonomy

- Phased rollout: **sandbox → shadow mode → supervised production.** *(AI Transformations)*
- Sandbox lives **inside the company's own infrastructure**; then **"plan gradual autonomy increase (start with the smallest safe action)"**, with rollback procedures configured before go-live, and a **pilot mode where a human reviews every action initially.** *(FDE in 30 Days, Week 4)*
- **No data migrations, ever.** Build APIs over existing systems (SharePoint, databases, ERPs) with the model as orchestrator; use computer-use agents where no API exists.

### 9. Context and memory

- **"Context is often the biggest difference between an agent worth $1M and an agent worth $0"** — historical task information and decision trails, structured information flow between stages, domain knowledge in accessible formats, memory persisting across steps. *(100x Business AI)*
- **Deliberate default:** context window for stateless runs; **external memory only when state must persist across invocations.** "Design this choice deliberately." *(FDE in 30 Days)*
- External memory doubles as the audit trail while keeping the context window focused on active work, enabling multi-hour workflows. *(AI Agents 101)*
- Knowledge lives **outside the prompt**: vector DBs for semantic search, relational/document stores for structured data, config files for policy. **"Versioning all knowledge changes gives you the ability to understand what changed when, diagnose behavioral shifts, and also roll back."** *(AI Agents 102)*
- Separate data layers by kind: system of record, business rules, intake data, agent feedback — so non-technical process owners can update rules without code, via a **"control plane."** *(AI Transformations; Solving the AI Adoption Problem)*

### 10. Tool and schema design

- **Structured outputs only** — "Define JSON schema for all responses (no free-form text)", validate against the schema, and retry or escalate on malformed output. *(FDE in 30 Days, Days 8–9)*
- Tool design is treated as interface design: API contracts, error modes, latency expectations; schema design with required fields, validation rules and enum constraints; and an explicit **state machine defining which transitions are legal and which require human approval.**
- Input validation and normalisation as a preprocessing layer before core logic (typos, abbreviations). *(AI Agents 102)*

### 11. Cost control

- Rate limiting and consumption monitoring cap **API calls, database writes, tokens and execution time per task** to prevent runaway cost. *(AI Agents 102)*
- Measure **cost per query *and* cost per correct run**; run the same evals across model tiers per subtask and route accordingly; evaluate caching and token limits. *(FDE in 30 Days, Days 19–20)*
- The structural cost lever is composition, not caching: keeping the system 85% code means most steps never invoke a model.
- Customer-side signal: enterprises have moved from unlimited token budgets to **asking Varick to diligence their AI spend and match the right model to the right work**, and want the math showing AI beats headcount. *(X, 2026-05-18)*

## Claimed numbers (all vendor-reported, none independently verified)

- GL coding accuracy **~85% → 97%**; general accuracy target **above 97%**. *(AI for Enterprise Finance)*
- Third-party benchmarks they cite as the baseline they beat: **Vals AI — best frontier model 52%** on 900+ finance tasks; **DualEntry — best of 19 models 66%** on chart-of-accounts. *(cited by Varick; I did not retrieve either underlying benchmark — treat as second-hand.)*
- Month-end close **12 → 5 days**; exception handling **130 → 20 hours/month**; invoice processing **20 min → <1 min**; **72% error-rate reduction**; **$45M/yr** claimed value capture. *(AI for Enterprise Finance)*
- Finance case study ($4B PE-backed manufacturer, 280-person finance org, 14 entities, 6 countries): close **18–22 days → 7–9 days**; AP exceptions **600–800 → under 50**; intercompany error rate **4% → 0.3%**; DSO improved **11 days**; **$11.4–14.7M** year-one value; **16 positions** redeployed. *(case-studies-finance)*
- Sales transformation: **$25M value in year one**. Post-deployment accuracy improvement of **~10% within a few weeks**. *(AI Transformations)*
- Adoption context: typical enterprise AI deployments see **25–30% adoption**; Varick claims **100% of clients deploy to production** and **30–50% efficiency gains by month 3**. *(Solving the AI Adoption Problem; careers page; explainx Tier 3)*
- **56 companies at $500M–$25B revenue inbounded between 1 Apr and 1 May 2026.** *(X, 2026-05-18)*
- Newsletter: **~50,000 subscribers** before a months-long pause, relaunched 2026-07-17. *(X, Tier 1 self-reported)*

**None of these are auditable.** No client is named, no methodology is published, no measurement window is defined, and the same underlying engagement appears with different headline figures on different pages ($45M vs $11.4–14.7M). Read them as directional marketing.

## Where they're contrarian

1. **Against big-context / big-prompt maximalism.** Replying to Aaron Levie's thread on giant context windows: **"most enterprise workflows should be boiled down to their most deterministic states, thus eliminating the need for large context windows and expensive model calls. But most enterprises don't know how to do this, and the labs don't want them to find out."** *(Tier 1, 2026-05-22)* This is the direct counter to the "just write a bigger CLAUDE.md" instinct — his answer is to shrink the problem until most of it is code.
2. **Against dashboards.** "Rather than creating dashboards for visibility, agents should catch problems when they happen and route them to whoever can fix them" with full context attached. *(100x Business AI)* — a dashboard is a symptom of an unrouted exception.
3. **Against generic horizontal agents.** "OpenAI and Anthropic are effectively telling the market they can't solve every problem with a generic AI coworker"; giving every employee a Claude subscription "doesn't move the needle." *(X, 2026-05-27; 2026-05-18)*
4. **Against blaming the model.** "Enterprise AI isn't failing because the models aren't good enough. It's failing because companies are aiming good models at broken processes. The hard part was never building the agent." *(X, 2026-06-24)*
5. **Against interfaces.** "In an age of abundant intelligence, companies don't want tools to help get work done – they just want it done." *(Solving the AI Adoption Problem)*
6. **Pro-services, anti-product.** He argues the audit *is* the moat and startups avoid it because it "sounds too much like consulting."
7. **Loudly sceptical of the labs.** Repeated public claims that Claude/Opus is being silently degraded to save inference cost, and that "benchmarks are faked, terminology is astro-turfed, and virality is engineered." *(X, 2026-06-17, 2026-03-06, 2026-07-17)* — worth noting as an epistemics stance, not as a verified fact.

## What maps directly onto an Orchestrator-V1 build

The single most useful sentence for this purpose is Principle 3: *"One orchestration layer: shared ingestion, approvals, audit logging, knowledge. Each new agent lands as configuration on the platform."* Concretely:

| Orchestrator-V1 component | What Varick's material says to do |
|---|---|
| **One queue / durable work** | Checkpoint state at workflow boundaries; persist task, actions taken, tool results, pending work, errors; write explicit resume-from-last-checkpoint logic. **Prove it by deliberately killing and resuming a job** — that is their stated Day-14 acceptance test, and it is the right acceptance test for the queue. |
| **One dispatcher** | Shared ingestion + routing in a single layer. Route each *step* to the best-fit model at the task level so the routing layer absorbs vendor change. Cap max steps per task to kill runaway loops. Enforce single-writer per resource when workers run in parallel. |
| **Mini worker over Tailscale** | Sandbox inside your own infrastructure; graduated autonomy starting at "the smallest safe action"; rollback configured before the first real run; pilot mode where every action is human-reviewed before autonomy widens. Idempotency key on every mutating call so a retried job across a flaky link cannot double-execute. |
| **Evidence logging** | Log prompt, response, every tool call, result, error, timestamp — **in a machine-analysable form**, from day one, not as a nice-to-have. Log human overrides as first-class events. Version the knowledge/rules so a behaviour change can be diffed and rolled back. This is a direct answer to the estate's "wired but never exercised" and "shipped is not observed" failure modes: the log *is* the evidence. |
| **Approval gates** | Gate by rule, not vibes: confidence below threshold → escalate; high-risk action → always escalate even if the answer is right; missing required data → escalate. Enforce at the orchestration layer with RBAC so the agent cannot route around it. Human review of the *plan* before execution. Every approve/edit/reject captured as training signal. Their explicit rule — "never let the agent force an outcome the business cannot accept" — is the same principle as "no deploys without approval". |
| **Dashboard** | Their contrarian note is the useful one: don't build a dashboard as the primary surface. Route exceptions to the person who can fix them, with full context attached. A dashboard should show queue depth, pass rate against the golden set, cost per correct run, and open escalations — not be the mechanism by which problems are noticed. |
| **Verification of agent output** | Golden dataset of 20–100 real cases spanning normal / edge / ambiguous / high-risk. Grade **outcome and trajectory separately**. Run evals in CI and block on regression. Don't collapse to one accuracy number. |
| **What to keep vs delete in the harness** | Their 85/15 rule is the sharpest audit question available for a 300-skill harness: for each skill, *is this judgment, or is this a rule that should be plain code?* Their multi-agent test is equally sharp: only decompose if the work genuinely splits into plan / parallel-execute / synthesise — "otherwise, keep it simple: one agent, clear objective, explicit tools." |
| **Cost control** | Per-task caps on tokens, API calls, writes and wall-clock. Track **cost per correct run**, not cost per call. Re-run the golden set on cheaper tiers per subtask before routing. |

## What is unverified

- **No open-source code, no repos, no published harness.** Everything above is prose description of an internal system nobody outside Varick has seen or run. There is no artefact to inspect, fork, or benchmark.
- **Every performance number is self-reported by an interested vendor**, with no named client, no methodology, no measurement window, and at least one internal inconsistency ($45M vs $11.4–14.7M for what appears to be the same finance engagement).
- **Company size, revenue and funding are unresolved** — $220K (May 2026, Tier 3) vs $3M self-reported ARR (Jul 2026, Tier 1) vs $8M estimated (Tier 3, self-declared as an estimate); "unfunded" (Tier 3) vs "venture backed" in his own reply (Tier 1). Crunchbase returned HTTP 403 and could not be checked.
- **The AI Engineer World's Fair talk is unconfirmed.** He states publicly that he spoke at AIE World's Fair 2026 (Tier 1 self-claim, [x.com/vasuman/status/2072095183454511343](https://x.com/vasuman/status/2072095183454511343)). I searched the official printable schedule PDF at ai.engineer for "Moza", "Vasuman" and "Varick" — **all three are absent**. He may have appeared on a sponsor, side or expo stage not in that document. **No recording of any Varick talk was located.**
- **The Greg Isenberg podcast episode was not retrieved.** Its existence is Tier 1 (his own announcement post links it) but I could not open the episode page, so nothing is quoted from it here.
- **No benchmark of their own.** The 52% (Vals AI) and 66% (DualEntry) figures are third-party benchmarks *they cite*; I did not retrieve either primary source, so those numbers are second-hand as recorded here.
- **The newsletter archive is not publicly reachable.** `/newsletter` renders a signup landing page; the individual issue URL surfaced in search (`/newsletter/claude-makes-videos-now`) returns 404 on both apex and www, and no issues appear in the sitemap. The ~50K subscriber count is self-reported.
- **Blog post dates are unreliable** — the index stamps every post with the same rebuild timestamp. Only posts that were also X Articles have a trustworthy date.
- **Not a research organisation.** This is a services firm writing good, specific, practitioner-grade marketing. The engineering advice is worth mining; the evidence standard behind it is C-tier and should never be cited as though it were measured.

## Bottom line

Small, young, thinly documented as an *engineering* source — no code, no benchmarks, no peer review, roughly 11 blog posts and one curriculum page, all published within about a year of founding. But the technical prose is unusually concrete for vendor material, and three ideas are worth importing wholesale into Orchestrator V1: **one orchestration layer with shared ingestion/approvals/audit-logging where each new agent lands as configuration**, **deterministic-by-default composition (85% code, 15% model)**, and **rule-based escalation with a confidence gate plus separate outcome-and-trajectory grading against a golden set**. Take the architecture; discard the metrics.

## Links & further reading

- [Varick Agents](https://www.varickagents.com/) · [blog index](https://www.varickagents.com/blog) · [FDE in 30 Days curriculum](https://learn.varickagents.com/fde-in-30-days)
- [@vasuman on X](https://x.com/vasuman) · [LinkedIn](https://www.linkedin.com/in/vasumanmoza)
- Related: [[barry-zhang-how-we-build-effective-agents-ai-engineer-2025]] — same workflow-vs-agent fork, from a non-commercial source
- Related: [[claude-agent-sdk-hooks-lifecycle-docs]] — where approval gates and audit hooks attach in this estate's own harness
