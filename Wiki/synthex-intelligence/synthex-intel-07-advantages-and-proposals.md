---
title: "Synthex: advantages of an autonomous agency, and proposals"
type: wiki
updated: 2026-10-22
tags: [synthex-intelligence, proposals, advantages, roadmap-input]
evidence: synthesis of the six research pages; each proposal names the page and finding it rests on
---

# Synthex: advantages of an autonomous agency, and proposals

> Part of [[synthex-intel-00-hub|Synthex intelligence]]. Synthex is Unite Group's internal AI marketing agency for Unite-Group Nexus businesses and managed-service clients. It is not a SaaS. Every proposal here is about making that agency work reliably, not about selling it.

These are proposals, not decisions. Each one goes through the vault's normal route (sketch, grill, pitch) or the Synthex backlog before any build. The rank order is the coordinator's recommendation.

## Where an autonomous agency wins, and where it does not

From [[synthex-intel-02-agency-groups]] (§11) and [[synthex-intel-03-ai-marketing-platforms]]:

**Advantages Synthex can actually use**
- **It starts where the big groups are trying to get to.** WPP, Omnicom and Dentsu are spending years taking out tens of thousands of roles and merging agency brands. Synthex has no headcount, legacy brands or platform spend to unwind.
- **It can stay model-agnostic.** The groups have sunk hundreds of millions into their own platforms. Synthex can switch models whenever a better or cheaper one appears, as Havas's AVA portal does across GPT, Claude and Gemini. The Sora shutdown on 24/09/2026 ([[synthex-intel-05-llm-vendor-docs-2026-10]]) shows why that matters.
- **Governance can be designed in, not bolted on.** WPP had to curate four "Super Agents" from thousands built ad hoc. Synthex already has approval gates, eval gates (JEV) and review lanes ([[synthex-intel-01-synthex-as-built]] §2).
- **Short feedback loops on known businesses.** Synthex serves a small set of businesses whose results it can measure directly. The big groups still cannot agree outcome-based contracts at scale.
- **No funded competitor has shown an audited, end-to-end autonomous agency.** [[synthex-intel-03-ai-marketing-platforms]] found single-function agents and agent builders, not a working agency layer across brief, plan, produce, publish, measure and learn.

**Honest limits**
- No identity graph or data moat. Epsilon, Acxiom and WPP's brand-equity data cannot be copied.
- No media buying power or early access to new models.
- Meta and Google are automating ad execution themselves. Synthex's value has to be the inputs (brand, strategy, creative) and an independent measurement view, not ad buying.
- Self-reported AI results are everywhere, including every agency number in [[synthex-intel-02-agency-groups]]. Synthex's proof bar is beating Unite Group's own human-run results, measured.

## Proposals, ranked

### Fix first: the agency is not yet doing its basic job (from [[synthex-intel-01-synthex-as-built]])

1. **Make approved posts actually publish.** On main, nothing schedules the publish-queue drain, so approved posts never go out. The fix exists on local branch `fix/schedule-publish-queue` (`49826ae69`). It touches the protected `vercel.json`, so it needs the `human-required` label after review. It is the single highest-value change.
2. **Remove retired models and prepare for the next API change.** The code still names `claude-3-opus` (21 places), `claude-3-haiku`/`claude-3-sonnet` and `dall-e-3` as a default; OpenAI shut down `dall-e-3` on 12/05/2026. Move every model ID into one registry (the image registry already has `deprecated` flags; extend it to text). Anthropic's `claude-3-*` models are retired, so any live call to them fails. Synthex's main Claude provider already omits `temperature` for Claude 5.x and Opus 4.6+; check the other call sites that set it (caption demo, OpenRouter client, content generator) before any move to Anthropic API version `2026-10-21`, which rejects it on every model.
3. **Read back results from every channel.** Main reads back Instagram, LinkedIn and Facebook. YouTube, TikTok and X are missing. `feat/social-results-readback` adds YouTube and treats unread counts as unknown, never zero.
4. **Connect the CRM to Synthex in both directions.** Today Synthex's push to the Unite-Group CRM is dormant (it returns 503 until a key is set, and no caller sends a mission ID), and no CRM code calls Synthex. Proposed shape, from pattern 1 in [[synthex-intel-04-automation-stacks]]: CRM mission events go into an outbox with duplicate protection, Synthex picks them up, and every Synthex event carries the mission ID back.
5. **Retire the leftover public-product surfaces.** Signup, pricing, Stripe routes, the churn and drip crons, and the job that pushes subscription revenue to the CRM are legacy. `fix/front-door` already makes signup invite-only and points calls to action at the CRM. The rest is a deliberate removal list for a normal reviewed PR, because these routes still run in production. All of it is wrong framing for an internal agency.

### Build next: capabilities the research says Synthex must own

6. **A brand rules layer for each business.** One source of brand voice, claims, compliance rules and assets per business (RestoreAssist, CARSI, CCW, Disaster Recovery and the others). Every big platform has one (Typeface Arc Graph, Jasper IQ). It is the core of the agency.
7. **A model-agnostic media layer.** Image and video generation goes through one interface with swappable providers (Gemini image and Omni video, Higgsfield, Runway, Kling, HeyGen for avatars, OpusClip for clips). No single-vendor dependency.
8. **Answer-engine visibility for local service businesses.** Track a few hundred real local questions ("water damage restoration Brisbane") directly through the model APIs, rent breadth from Ahrefs or Semrush, and have Synthex do the fixing (content, schema, citations). Profound's US$180M raise shows where the market is going; the fixing is the valuable part.
9. **Drive the platforms' own ad engines rather than compete with them.** Call the Meta and Google ad APIs with better briefs and creative, and keep one neutral cross-channel measurement view, because each platform marks its own homework.
10. **Approval queues per tool and cost caps that stop.** From patterns 3 and 7 in [[synthex-intel-04-automation-stacks]]: each publishing or spending tool gets its own approval rule, and a cap that halts work, not one that only reports.

### Compliance built into the approval gate (from [[synthex-intel-06-trends-and-signals]])
- Every email or SMS checks for a working unsubscribe. The Spam Act fines in 2026 (Lululemon A$702,900; Latitude A$3.96M) were mostly about unsubscribe failures.
- AI-made ad content is disclosed where a platform requires it (Google's ad panel, Meta's labels). 72% of Australians surveyed for Ad Standards in May 2026 were concerned about AI ads.
- Direct-marketing consent rules are tracked as the Privacy Act tranche 2 draft (31/08/2026) progresses.
- Skip AI-actor testimonial ads for restoration and insurance-adjacent brands until there is a legal review.

### Keep the knowledge current
11. **Run the refresh loops** in [[Sketches/synthex-intel-refresh-2026-10-22|synthex-intel refresh sketch]] (a draft sketch). The first slice is a weekly vendor-docs watcher that lists any retired model ID still in Synthex's code. Today's research found three such problems by hand.

## Decisions only Phill can make
- Whether to spend on X API or Discord access for trend tracking, or stay with public search results ([[synthex-intel-06-trends-and-signals]] could not reach Reddit, X profiles or Discord).
- Which "Atlas" was meant: OpenAI's ChatGPT Atlas browser, Atlassian Rovo, MongoDB Atlas or Search Atlas's marketing agent ([[synthex-intel-04-automation-stacks]] covers all four).
- The `human-required` label on protected changes (PR #1046 now; proposals 1 and 2 later).

## Related

[[synthex-intel-00-hub]] · [[synthex-intel-01-synthex-as-built]] · [[synthex-intel-02-agency-groups]] · [[synthex-intel-03-ai-marketing-platforms]] · [[synthex-intel-04-automation-stacks]] · [[synthex-intel-05-llm-vendor-docs-2026-10]] · [[synthex-intel-06-trends-and-signals]] · [[synthex]] · [[marketing-agency-blueprint-2026]]
