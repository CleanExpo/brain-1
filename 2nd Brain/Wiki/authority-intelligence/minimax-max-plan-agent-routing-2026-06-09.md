---
type: operating-architecture
updated: 2026-06-09
status: draft-for-implementation
owner: Margot / Senior Project Manager
applies_to:
  - Pi-CEO
  - Hermes Agent
  - Authority Intelligence Engines
  - Synthex research and content operations
  - cross-industry research councils
arr_link:
  - autonomous_ops
  - platform_narrative
  - authority_engine_output
  - opex_efficiency
---

# MiniMax Max Plan Agent Routing Architecture — Reduce High-Model Token Waste

## Executive verdict

Phill has bought the right kind of capacity, but the value is not “use MiniMax everywhere”. The correct move is to make MiniMax the **cheap, long-context research and preparation layer** underneath the high-trust Main Agents.

High models stay in the judgement seats: Margot, Board synthesis, approval gates, production-risk review, investor-grade final narrative, legal/reputation-sensitive calls.

MiniMax should take over the work that currently burns expensive tokens before judgement is even needed:

- reading long docs and source bundles;
- extracting evidence;
- deduplicating research;
- preparing decision packets;
- producing first-draft white-paper, blog, social, Reddit/community, and authority recommendations;
- codebase/documentation reconnaissance;
- long-context “what changed since last run?” comparison;
- routine cron research pulses that stay silent when there is no material delta.

This directly supports the [[exit-thesis]] by reducing token waste while increasing the amount of evidence-led authority production the organisation can run across sectors.

## Wiki-first strategic fit

Relevant internal context checked before this plan:

- [[exit-thesis]] — the $2B acquisition path requires ARR, platform narrative, CCW proof case, and demonstrable autonomous operations.
- [[operational-priorities-q2-2026]] — CCW remains #1; everything else supports ARR, proof, retention, or platform narrative.
- [[authority-intelligence-engine-template]] — authority engines need source registers, evidence ledgers, claim registers, research councils, contrarian review, chair synthesis, brand/citation/image gates, and outcome learning.
- [[authority-intelligence/ecosystem-operating-plan-2026-06-09]] — Unite-Group CRM is source-of-truth, Synthex is the marketing agency layer, and NRPG/RestoreAssist/CARSI/Disaster Recovery are first Authority Intelligence Engines.
- [[agent-memory-patterns]] — acting agents need separate judgement at class-3/class-4 boundaries; cheap workers should not self-approve public, spend, merge, legal, or customer-facing actions.

## External MiniMax docs checked — 2026-06-09

| Area | Source | Operational meaning |
|---|---|---|
| Developer docs index | `https://platform.minimax.io/docs/llms.txt` | Canonical discoverability layer for MiniMax docs. Use this before assuming endpoint/model names. |
| Token Plan overview | `https://platform.minimax.io/docs/token-plan/intro.md` | Token Plan uses a Subscription Key, separate from pay-as-you-go keys. Quota is shown as a usage bar and controlled by 5-hour rolling plus weekly windows. |
| Token Plan pricing | `https://platform.minimax.io/docs/guides/pricing-token-plan.md` | Max is listed at $50/month, for daily coding with agents and multimodal work, typical 4–5 agents, all models on the API Platform. Credits are 1,000 credits = $1 and cover overflow after subscription quota. |
| Token Plan FAQ | `https://platform.minimax.io/docs/token-plan/faq.md` | Usage is shared across tools and resources; unused included quota does not carry over; subscription key and pay-as-you-go key are not interchangeable. |
| Pay-as-you-go pricing | `https://platform.minimax.io/docs/guides/pricing-paygo.md` | Useful for valuing quota and overflow. M3 ≤512k input is $0.30/M input, $1.20/M output, $0.06/M prompt-cache read. M3 >512k is $0.60/M input, $2.40/M output, $0.12/M cache-read. M2.7/M2.5/M2.1/M2 are $0.30/M input and $1.20/M output; highspeed output is more expensive. |
| Rate limits | `https://platform.minimax.io/docs/guides/rate-limits.md` | M3: 200 RPM and 10M TPM. M2.x: 500 RPM and 20M TPM. Good enough for parallel research workers, but quota remains shared. |
| Model overview | `https://platform.minimax.io/docs/guides/models-intro.md` | M3 is the flagship 1M-context multimodal/coding/agent model. M2.7 and M2.7-highspeed are 204,800-context alternatives. |
| Anthropic SDK | `https://platform.minimax.io/docs/api-reference/text-anthropic-api.md` | Recommended integration path for Anthropic-compatible agent stacks. Base URL: `https://api.minimax.io/anthropic`. Models include `MiniMax-M3`, `MiniMax-M2.7`, `MiniMax-M2.7-highspeed`, `MiniMax-M2.5`, `MiniMax-M2.5-highspeed`, `MiniMax-M2.1`, `MiniMax-M2.1-highspeed`, `MiniMax-M2`. |
| OpenAI SDK | `https://platform.minimax.io/docs/api-reference/text-openai-api.md` | Base URL: `https://api.minimax.io/v1`. M3 supports image/video input in OpenAI-compatible Chat Completions. M3 thinking can be disabled; M2.x thinking cannot. |
| Responses API | `https://platform.minimax.io/docs/api-reference/responses-create.md` | OpenAI Responses-compatible endpoint. For M3, `reasoning: {"effort":"none"}` disables reasoning output by default; use this for routine extraction to prevent token waste. |
| Prompt caching | `https://platform.minimax.io/docs/api-reference/anthropic-api-compatible-cache.md` | Anthropic-compatible explicit prompt caching supports `cache_control`; cache lifetime is 5 minutes and refreshes on hit. Up to 4 cache breakpoints are active. Good for burst-mode research, stable tool definitions, and repeated long wiki/source contexts. |
| M-series prompt tips | `https://platform.minimax.io/docs/token-plan/prompting-best-practices.md` | Use direct task/context/source/constraints/output contracts. For long context, place the task after the source and clearly index/delimit source material. |
| Hermes Agent integration | `https://platform.minimax.io/docs/token-plan/hermes-agent.md` and `https://platform.minimax.io/docs/guides/text-ai-coding-tools.md#use-minimax-m3-in-hermes-agent` | Hermes has built-in MiniMax provider support. Use `hermes model`, select “MiniMax (global endpoint)”, enter Subscription Key, select `MiniMax-M3`. |
| Token Plan MCP | `https://platform.minimax.io/docs/guides/token-plan-mcp-guide.md` and `https://platform.minimax.io/docs/token-plan/mcp-guide.md` | Token Plan MCP exposes `web_search` and `understand_image`. Useful for cheap coding/research assistants where MiniMax should perform search/image understanding before high-model review. |
| Model listing endpoints | `https://platform.minimax.io/docs/api-reference/models/openai/list-models.md` and `https://platform.minimax.io/docs/api-reference/models/anthropic/list-models.md` | Use `/v1/models` with Bearer auth or `/anthropic/v1/models` with `X-Api-Key` to verify key/resource access without a costly generation call. |

## Plan economics — what the $500/year Max plan means

The public docs list Max at $50/month. If the annual Max purchase was $500/year, the effective cost is $41.67/month, a 16.7% saving versus paying $50 monthly.

Pay-as-you-go equivalent planning values, using MiniMax public prices:

| Resource | Approx. $500/year equivalent | Approx. $41.67/month equivalent |
|---|---:|---:|
| M3 input ≤512k | 1,666.7M tokens/year | 138.9M tokens/month |
| M3 output ≤512k | 416.7M tokens/year | 34.7M tokens/month |
| M3 cache-read ≤512k | 8,333.3M tokens/year | 694.4M tokens/month |
| M3 input >512k | 833.3M tokens/year | 69.4M tokens/month |
| M3 output >512k | 208.3M tokens/year | 17.4M tokens/month |
| M2.7 input | 1,666.7M tokens/year | 138.9M tokens/month |
| M2.7 output | 416.7M tokens/year | 34.7M tokens/month |
| M2.5 cache-read | 16,666.7M tokens/year | 1,388.9M tokens/month |
| Image generation at $0.0035/image | 142,857 images/year | 11,905 images/month |
| Hailuo 2.3 Fast 768p 6s at $0.19/video | 2,632 videos/year | 219 videos/month |
| Speech turbo at $60/M chars | 8.33M chars/year | 0.69M chars/month |

Important caveat: Token Plan quota is not published as a fixed token bucket; MiniMax shows a usage bar with 5-hour rolling and weekly windows. Treat the table above as **value equivalence**, not guaranteed quota.

## Core architectural decision

MiniMax becomes the **Research, Compression, and First-Draft Layer**.

High models become the **Judgement, Risk, and Final Synthesis Layer**.

```text
Raw Sources / Docs / Logs / Web / Social / CRM / Repos
  -> MiniMax Research Workers
      - source extraction
      - evidence ledger rows
      - claim candidates
      - contradiction finding
      - first-pass briefs
      - codebase maps
      - prompt compression
  -> MiniMax Senior Researcher / Senior PM Draft
      - council packets
      - contrarian review draft
      - content opportunity scoring
      - white paper / blog / social / Reddit draft packs
  -> High-Model Judge / Margot / Board
      - final decision
      - risk review
      - approval gates
      - investor-grade synthesis
      - public claim approval
  -> Synthex / CRM / Obsidian / Linear / GitHub output queues
```

## Model-routing policy

| Work type | Default model | Why | High-model involvement |
|---|---|---|---|
| Raw source extraction from long docs | `MiniMax-M2.7` or `MiniMax-M3` | Cheap long context; enough for structured extraction | Only review sampled defects or final evidence packet |
| Fast source triage / duplicate removal | `MiniMax-M2.7-highspeed` | 204.8k context and faster inference | None unless disagreement or high-risk source |
| Codebase reconnaissance / documentation mapping | `MiniMax-M3` | 1M context and strong coding/doc understanding | High model only for architecture choices or PR risk |
| Long-context sector research council draft | `MiniMax-M3` | Best MiniMax option for agentic reasoning and tool-use | High model chairs final synthesis |
| Routine “what changed?” scheduled scans | `MiniMax-M2.7` / script first, MiniMax only on delta | Prevents recurring token burn | High model receives weekly exception pack only |
| White-paper / blog / social first drafts | `MiniMax-M3` | Good draft layer; cheap enough to iterate | High model finalises thesis, claims, risk, voice |
| Reddit/community response draft | `MiniMax-M3` | Can prepare response options and cite source ledger | Human/high-model approval required before posting |
| Final authority article/public position | High model | Reputation and citation risk | MiniMax supplies evidence pack only |
| Merge/deploy/production decisions | High model + human approval | Class-4 risk | MiniMax may inspect logs, never approve |
| Investor/acquirer narrative | High model | Strategic judgement, tone, trust | MiniMax prepares evidence appendix |
| Legal/compliance/customer named claim | High model + human approval | Reputation/legal/customer risk | MiniMax prepares claim register only |

## Token-waste reduction pattern

### The old wasteful pattern

```text
High model reads everything
-> high model searches/researches everything
-> high model drafts everything
-> high model revises everything
-> high model still has to judge everything
```

This burns the expensive model on commodity work.

### The new pattern

```text
Script checks what changed
-> MiniMax reads only changed sources
-> MiniMax produces a structured packet
-> High model receives a 1–3k token decision brief with citations
-> High model judges only the hard part
```

## Standard MiniMax Research Packet contract

Every MiniMax worker should output this, not a vague essay:

```markdown
# Research Packet — {topic} — {date}

## Decision question
- {one specific decision question}

## Source inventory
| Source ID | URL/path | Type | Date checked | Reliability | Rights / publish use |
|---|---|---|---|---|---|

## Evidence extracted
| Evidence ID | Exact fact | Source ID | Confidence | Limit / caveat | Claim candidate? |
|---|---|---|---|---|---|

## Missing evidence
| Gap | Why it matters | Best next source | Priority |
|---|---|---|---|

## Content opportunities
| Asset | Audience | Thesis | Evidence needed | ARR/platform link | Priority |
|---|---|---|---|---|---|

## Contrarian view
- Strongest reason this recommendation may be wrong.
- What would make us kill it.

## Compression for high-model review
- 5 bullets maximum.
- Include only decision-relevant facts.
- Name unresolved risks.
```

## Constant research operating model

Do not run “constant research” as endless chat. Run it as a professional organisation would: bureaus, ledgers, councils, and editorial gates.

### 1. Source Watchers — scripts first, no model by default

Cadence: hourly/daily depending on sector.

Input sources:

- official docs and standards pages;
- regulator or association updates;
- competitor websites;
- Reddit/forum/community threads where permitted;
- Google/SEO SERP snapshots;
- product telemetry and customer proof;
- Synthex social analytics;
- RestoreAssist/CARSI/DR/NRPG operational evidence.

Output rule:

- If no material change: `[SILENT]`.
- If change exists: write a source delta note and hand only the delta to MiniMax.

### 2. MiniMax Evidence Librarians

Job: convert source deltas into ledger rows.

Outputs:

- source-register rows;
- evidence-ledger rows;
- claim-register candidates;
- stale-source warnings;
- rights/usage warnings;
- missing-source list.

### 3. MiniMax Senior Researchers

Job: convert evidence into options.

Outputs:

- white-paper outlines;
- blog briefs;
- social proof posts;
- Reddit/community response drafts;
- industry recommendation drafts;
- authority gap maps;
- sector “what changed this week?” packs.

### 4. High-Model Chair / Margot / Board

Job: judge what matters.

Outputs:

- approve/reject/defer/run-test;
- final strategic synthesis;
- kill low-ARR motion;
- preserve approval gates;
- convert to command packet.

### 5. Synthex and CRM execution queues

Job: operationalise approved packets.

Outputs:

- Synthex campaign drafts;
- content calendar items;
- CRM tasks;
- Linear tickets;
- community calendar;
- publish approval queue.

## Prompt-caching strategy

MiniMax prompt caching is only 5 minutes, so it should be used in **bursts**, not as a long-lived memory layer.

Best use cases:

- same sector packet split across 5–10 questions;
- same codebase context used by several research prompts;
- same authority-engine template used across multiple sector workers;
- same tool definitions + system prompt reused by parallel worker calls;
- same long source bundle queried with multiple decision questions.

Pattern:

1. Put stable instructions, tool definitions, wiki template, and source bundle first.
2. Add `cache_control: {"type":"ephemeral"}` at the end of stable content.
3. Ask several focused questions within 5 minutes.
4. Track response usage: `cache_creation_input_tokens`, `cache_read_input_tokens`, `input_tokens`, `output_tokens`.
5. Do not rely on cache for durable memory; write durable outputs into Obsidian/Supabase ledgers.

## Reasoning/thinking control

For `MiniMax-M3`:

- Use reasoning/thinking **off** for routine extraction, dedupe, formatting, source tables, and “what changed?” scans.
- Use adaptive/reasoning **on** for ambiguous research, architecture, contrarian review, agentic coding, and difficult synthesis.

Docs detail:

- OpenAI Chat Completions: `thinking: {"type":"disabled"}` can skip thinking for M3.
- OpenAI Responses: `reasoning: {"effort":"none"}` disables reasoning output for M3 by default.
- M2.x models cannot disable thinking, so use them when their total cost/speed still wins and avoid asking them for verbose reasoning.

## Hermes implementation pattern

### Interactive configuration

MiniMax docs say Hermes has built-in provider support:

```bash
hermes model
# Select: MiniMax (global endpoint)
# Enter: MiniMax Subscription Key from Billing > Token Plan
# Select model: MiniMax-M3
```

The Subscription Key must go into the Hermes profile environment or provider config. Do not store it in Obsidian, source files, wiki pages, GitHub, or chat.

### Cron / subagent model overrides

For recurring research jobs, pin cheap workers to MiniMax where possible:

```json
{
  "provider": "minimax",
  "model": "MiniMax-M3"
}
```

Use restricted toolsets per job:

- research-only: `web`, `file`, maybe `terminal`;
- wiki update: `file`, `terminal`;
- cron/watchdog: `terminal`, `file`, `cronjob`;
- no browser unless interaction is genuinely required.

### Key verification without spending generation tokens

Once the Subscription Key is configured, verify access using model-list endpoints before running expensive jobs:

```bash
# OpenAI-compatible model list
curl https://api.minimax.io/v1/models \
  -H "Authorization: Bearer <YOUR_MINIMAX_TOKEN_PLAN_KEY>"

# Anthropic-compatible model list
curl https://api.minimax.io/anthropic/v1/models \
  -H "X-Api-Key: <YOUR_MINIMAX_TOKEN_PLAN_KEY>"
```

If using Token Plan naming, keep the local variable name consistent in the local environment, then map it into the tool-specific variable expected by the integration. Do not paste the key into Obsidian, Git, or chat.

### Usage monitoring

MiniMax FAQ gives this usage endpoint:

```bash
curl --location 'https://www.minimax.io/v1/token_plan/remains' \
  --header 'Authorization: Bearer <YOUR_MINIMAX_TOKEN_PLAN_KEY>'
```

Create a silent watchdog after the key is configured:

- Every 5 hours: check remaining usage bar/state if endpoint works.
- Daily: summarise usage by source if local logging exists.
- Weekly: compare MiniMax packet count versus high-model calls avoided.
- Alert only if quota is exhausted, approaching weekly limit, or jobs are producing low-value noise.

## Main Agent routing contract

Before a high model is called, require a MiniMax packet unless one of these is true:

- urgent founder conversation where speed matters more than cost;
- production/merge/deploy approval gate;
- legal/compliance/customer reputation risk;
- final investor/acquirer narrative;
- high-context emotional/strategic judgement from Phill;
- MiniMax failed or produced a low-confidence packet.

Otherwise:

```text
High model must receive:
1. Decision question.
2. MiniMax evidence packet path.
3. Top 5 facts.
4. Top 3 risks/missing evidence.
5. Recommended action and ARR/platform/autonomy link.
```

## Quality gates for MiniMax workers

MiniMax workers may create:

- drafts;
- local Obsidian notes;
- source/evidence/claim ledger rows;
- proposed Linear tickets;
- proposed Synthex content briefs;
- internal research council packets.

MiniMax workers must not autonomously:

- publish posts;
- interact on Reddit/community accounts;
- email clients/partners;
- spend money;
- merge PRs;
- deploy;
- change permissions;
- store secrets;
- approve claims as public-ready.

## Suggested first 7-day rollout

| Day | Action | Output |
|---|---|---|
| Day 1 | Configure MiniMax Subscription Key in Hermes and verify `/v1/models` | Access confirmed without generation spend |
| Day 1 | Create `MiniMax Research Packet` template in Authority Engine workflow | Reusable packet contract |
| Day 2 | Pilot on one sector: Disaster Recovery | 20-source evidence refresh + missing evidence map |
| Day 3 | Run MiniMax first-pass white-paper and blog brief generation | Draft pack, not public-ready |
| Day 4 | High-model chair review of MiniMax packet quality | Keep/adjust model routing |
| Day 5 | Add silent usage watchdog | Quota visibility, no noise |
| Day 6 | Add Synthex handoff queue for approved drafts | Campaign drafts enter approval queue |
| Day 7 | Run cross-sector batch across NRPG, RestoreAssist, CARSI, Disaster Recovery | Compare cost, quality, and high-model calls avoided |

## Success metrics

| Metric | Target |
|---|---:|
| High-model tokens avoided on research prep | 50–70% reduction after first month |
| MiniMax packets accepted by high-model chair without full rework | 70%+ |
| Evidence-led content briefs per week across first four authority engines | 8–12 |
| Unsupported public claims caught before publish | 100% |
| Research cron silent-on-clean compliance | 90%+ |
| Time from source delta to command packet | <24 hours for P0/P1 sectors |
| Weekly usage review completed | 100% |

## Risks and mitigations

| Risk | Why it matters | Mitigation |
|---|---|---|
| Token Plan quota is hidden behind usage bar | Hard to budget exact token count | Track local usage per job and compare against usage bar; add Credits only if the work produces ARR/platform leverage |
| Shared quota across all tools | Cursor/Claude/Hermes/OpenCode can drain same pool | Assign MiniMax usage lanes and review weekly |
| Prompt caching only lasts 5 minutes | Not a durable memory solution | Batch work in bursts; durable memory remains Obsidian/Supabase |
| Cheap workers create more noise | More output is not more progress | Silent-on-clean, packet contracts, ARR scoring, high-model chair review |
| M3 long context tempts dumping everything | Long context can hide weak decisions | Require indexed sources, task at end, and 1–3k token high-model compression |
| Multimodal docs have some surface differences | Token Plan/resource coverage and model-specific modalities need verification | Test actual endpoints after key setup before building production workflows |
| Same-model actor/judge failure | MiniMax worker may miss its own errors | Use high-model or different-provider judge for public/high-risk decisions |

## Recommended decision

Proceed, but do it as a governed routing layer, not a wholesale model switch.

The highest-leverage use of the Max plan is:

1. MiniMax for all low-risk long-context research, extraction, first drafts and source-delta analysis.
2. High models for final judgement, approval gates, founder strategy and public-risk synthesis.
3. Script-first source watchers so no model runs unless something changed.
4. Prompt-cached burst sessions for repeated analysis of the same sector/code/source bundle.
5. A usage watchdog so the annual plan becomes a managed operating asset, not another invisible subscription.

## Immediate implementation checklist

- [ ] Phill or operator retrieves MiniMax Subscription Key from `Billing > Token Plan`.
- [ ] Store key in Hermes Empire profile env/config only; never Obsidian/Git/chat.
- [ ] Run `hermes model` and select MiniMax global endpoint + `MiniMax-M3` for a test profile/session.
- [ ] Verify `/v1/models` and/or `/anthropic/v1/models`.
- [ ] Run one Disaster Recovery research packet using MiniMax.
- [ ] Have high-model Margot/Board grade the packet.
- [ ] If quality passes, create MiniMax-powered recurring source-delta jobs with `[SILENT]` on no material change.
- [ ] Add weekly usage/value review: packets produced, high-model calls avoided, ARR/platform outputs created, quota state.

## Cross-refs

[[exit-thesis]] · [[operational-priorities-q2-2026]] · [[authority-intelligence-engine-template]] · [[authority-intelligence/ecosystem-operating-plan-2026-06-09]] · [[agent-memory-patterns]] · [[synthex]] · [[restore-assist]] · [[carsi]] · [[authority-intelligence/disaster-recovery/_index]]
