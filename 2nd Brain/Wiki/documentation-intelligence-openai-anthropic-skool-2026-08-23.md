---
title: Documentation Intelligence — OpenAI, Anthropic and Community Learning
status: active
owner: Mission Control
created: 2026-08-23
last_reviewed: 2026-08-23
review_cycle: weekly
branch: docs/documentation-intelligence-2026-08-23
---

# Documentation Intelligence

## Why this exists

- Stop one-prompt-in, one-answer-out work.
- Find problems before they cost time or money.
- Keep official product knowledge in one place.
- Compare new vendor features with what we already built.
- Protect the North Star: ship the product with the highest likely 30-day income.
- Keep personal information fully separate from company information.

## The three-question intake rule

For every new idea, Mission Control asks three short questions:

1. **Outcome:** What are you trying to make happen?
2. **Reason:** Why did this idea appear, and why does it matter now?
3. **Guardrail:** What must be protected, avoided or approved?

Then work starts.

- Do not stop at a single reply.
- Do not ask more questions when safe research can begin.
- Ask another approval only when an action is protected.
- Keep a "reason behind the idea" link so future ideas can connect to it.

## Protected actions

Always wait for Phill's approval before:

- Sending external emails or messages.
- Changing meetings involving another person.
- Spending money or accepting a commitment.
- Publishing, deploying or merging work.
- Deleting files, messages or records.

## Source rules

- Use first-party vendor documents first.
- Store links, findings and decisions—not full copies of every page.
- Record the date each source was checked.
- Mark beta, preview, deprecated and retired features.
- Treat "not checked" as unknown, never healthy.
- Keep evidence separate from recommendations.
- Recheck high-risk facts before implementation.

# Official source index

## OpenAI

Checked: 2026-08-23

- [ChatGPT documentation](https://learn.chatgpt.com/docs)
- [ChatGPT release notes](https://learn.chatgpt.com/docs/whats-new)
- [OpenAI developer documentation](https://developers.openai.com/api/docs)
- [Codex documentation](https://developers.openai.com/codex)
- [Codex harness platform article](https://developers.openai.com/blog/codex-as-a-platform)
- [Responses API](https://developers.openai.com/api/docs/guides/responses-vs-chat-completions)
- [Agents SDK](https://openai.github.io/openai-agents-python/)
- [Model Context Protocol](https://developers.openai.com/api/docs/mcp)
- [Background mode](https://developers.openai.com/api/docs/guides/background)
- [Computer use](https://developers.openai.com/api/docs/guides/tools-computer-use)
- [File search](https://developers.openai.com/api/docs/guides/tools-file-search)
- [Web search](https://developers.openai.com/api/docs/guides/tools-web-search)

### OpenAI product areas to track

- ChatGPT plans, apps, voice, scheduled work and computer history.
- OpenAI API models, tools, files, batch and background work.
- Responses API, Conversations and structured outputs.
- Agents SDK, tracing, handoffs, guardrails and approvals.
- Codex app, CLI, SDK, app-server, skills, subagents and automation.
- Authentication, rate limits, data controls, security and pricing.
- Model releases, deprecations and retirement dates.

## Anthropic

Checked: 2026-08-23

- [Anthropic platform documentation](https://platform.claude.com/docs/en/home)
- [Claude API release notes](https://platform.claude.com/docs/en/release-notes/overview)
- [Claude Code documentation](https://code.claude.com/docs/en/overview)
- [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview)
- [Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview)
- [Programmatic tool calling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling)
- [Long-running agent harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [Message batches](https://platform.claude.com/docs/en/build-with-claude/message-batches)
- [Computer use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)
- [Files API](https://platform.claude.com/docs/en/build-with-claude/files)

### Anthropic product areas to track

- Claude apps, plans, Projects and integrations.
- Claude API models, tools, caching, batches and files.
- Claude Code CLI, hooks, permissions, memory, skills and plugins.
- Agent SDK, sessions, checkpoints, subagents, MCP and telemetry.
- Managed Agents, sandboxes, schedules, persistence and hosting.
- Authentication, commercial rules, rate limits, security and pricing.
- Model releases, deprecations and retirement dates.

## Skool

Checked: 2026-08-23

- [Skool Help Centre](https://help.skool.com/)
- [Member basics](https://help.skool.com/article/206-skool-basics-for-members)
- [Points and levels](https://help.skool.com/article/31-how-do-points-and-levels-work)
- [Level-locked courses](https://help.skool.com/article/145-how-does-level-locked-courses-work)
- [Group pricing options](https://help.skool.com/article/215-how-to-setup-pricing-for-the-group)
- [Skool plugins](https://help.skool.com/article/176-how-to-use-plugins)

# Estate mapping

| Our product or need | OpenAI option | Anthropic option | Current decision |
|---|---|---|---|
| Pi-Dev-Ops orchestration | Codex CLI, SDK and app-server | Agent SDK and Managed Agents | Compare before adding more custom code |
| Margot Telegram intake | Agents tools and voice pathways | Agent SDK with MCP/tools | Keep Telegram as mobile front door |
| Bubble Queue, 24/7 work | Background work and scheduled tasks | Managed Agents deployments and schedules | Build a reliable job ledger first |
| Memory and Wiki | Conversations, file search | Sessions, memory and files | Wiki/SQL remains system of record |
| Skills library | Codex skills and plugins | Claude skills and plugins | Remove duplicates; keep one canonical skill |
| Three-computer mesh | Local Codex workers | Agent SDK/self-hosted environments | Use only after workload and security test |
| Approval system | App-server approval events | Permissions and hooks | One shared approval policy |
| Model routing | Model choice and task classes | Model choice and task classes | Route by value, risk and measured quality |
| Browser/computer work | Computer-use tool | Computer-use tool | Human approval for sensitive actions |
| Cost control | Batch, caching and smaller models | Batches, caching and programmatic tools | Measure total task cost, not model price alone |

# First hidden issues found

## 1. Model retirement risk — urgent

- OpenAI says GPT-5.4 and GPT-5.4 mini will retire from ChatGPT-authenticated Codex on **31 August 2026**.
- Search defaults, custom agents and scheduled tasks for those model names.
- Recommended replacement path: test GPT-5.6 Terra and Luna before changing production defaults.
- API-key workflows may have different timing; verify each route separately.

## 2. We may be rebuilding vendor harness features

- Codex exposes its harness through CLI, SDK and app-server.
- Claude exposes an Agent SDK and a hosted Managed Agents service.
- These overlap with Pi-Dev-Ops orchestration, sessions, tools, approvals, schedules and sandboxes.
- Recommendation: run a build/adopt/replace comparison before writing another orchestration layer.

## 3. Claude subscription use needs a rules check

- Anthropic's Agent SDK documentation places limits on third-party products using claude.ai login or subscription rate limits unless approved.
- Three Claude Max accounts should not be treated as a general API pool without confirming the supported use.
- Recommendation: separate personal interactive subscriptions from API and production agent workloads.

## 4. Tool calls may be wasting tokens

- Anthropic's programmatic tool calling can run multi-step tool work inside a code environment.
- This can reduce model round trips and repeated data in context.
- OpenAI Codex app-server can keep a thread and stream only useful events.
- Recommendation: measure tokens per completed task before and after these patterns.

## 5. Memory is fragmented

- The estate contains several memory ideas and repositories.
- Vendor sessions are useful working memory, but they should not become the company record.
- Recommendation:
  - SQL holds structured facts and events.
  - The Wiki holds readable knowledge.
  - Vector search finds related material.
  - A provenance ledger records where each fact came from.
  - A retention policy stops every message becoming permanent memory.

## 6. "Free model" does not mean free operation

- A model may have no token fee but still use electricity, compute, storage, monitoring and founder time.
- Free endpoints may change limits or availability.
- Recommendation: score every route using total cost, quality, speed, privacy and reliability.

## 7. One shared full-access session is too broad

- Daily sign-in can reduce interruption, but one all-powerful token creates a large failure area.
- Recommendation:
  - Use short-lived, scoped tokens.
  - Keep company identities separate.
  - Require step-up approval for protected actions.
  - Log every action and credential scope.
  - Never bypass authentication controls.

# Community Learning & Authority lane

## Goal

- Learn from Phill's Skool communities.
- Complete useful lessons and projects.
- Turn learning into product improvements.
- Create helpful free and paid community offers.
- Build trust, recognition and authority.
- Connect community needs to the right products and sales opportunities.

## Safe workflow

1. List each community, owner, topic, access type and rules.
2. Capture lesson titles, Phill's notes, permitted transcripts and project tasks.
3. Keep each private community in its own data area.
4. Complete exercises as private drafts first.
5. Link each lesson to:
   - A problem people have.
   - A product or service we can improve.
   - A free helpful resource.
   - A possible paid offer.
   - Evidence that demand exists.
6. Prepare posts, replies and resources for Phill's approval.
7. Publish or message only after approval.
8. Track response, trust, leads and revenue without spam.

## Important limits

- Do not copy, resell or publicly reproduce paid course material.
- Do not pretend to be Phill in community discussions.
- Do not automate likes, comments or engagement to game points.
- Do not bypass access, level locks, CAPTCHAs or authentication.
- Do not move private member data between communities or companies.
- Record what the community rules and creator licence allow.
- Ask the community owner when reuse rights are unclear.

## Income ladder

| Stage | Offer | Purpose |
|---|---|---|
| Free | Checklists, short guides, templates, audits | Prove usefulness |
| Entry | Small workshop, implementation pack, micro-tool | Test willingness to pay |
| Core | Product subscription or done-with-you service | Create steady income |
| Premium | Custom implementation and support | Fund deeper delivery |
| Partner | Creator/community revenue share | Reach trusted audiences |

## Skool business findings

- Skool supports free groups, subscriptions, freemium, tiers and one-time payments.
- Level-locked courses connect learning access to community participation.
- Plugins include membership questions, AutoDM, Zapier and webhooks.
- Use official integrations where available.
- Mission Control should not use unsupported scraping as the foundation of this lane.

# Product inventory work queue

## Priority 1 — revenue and survival

- Products that are 95% ready.
- Active paying client products.
- CRM leads and customer requests.
- Stripe and payment routes.
- Xero, bills, hardship actions and avoidable subscriptions.
- Current build blockers and missing ShipIt evidence.

## Priority 2 — control plane

- Pi-Dev-Ops.
- Margot Telegram.
- Bubble Queue.
- NEXUS governance.
- Memory, SQL, Wiki and evidence ledger.
- Approval and identity boundaries.
- Model router and cost records.

## Priority 3 — learning and growth

- Skool communities.
- YouTube, podcasts and audiobooks.
- Free and paid community offers.
- Marketing assets and authority building.
- Future ideas and thought bubbles.

# Weekly refresh job

Every week:

- Check official release notes and documentation changes.
- Record added, changed, deprecated and retired items.
- Map each change to affected repositories and products.
- Raise critical security, retirement, billing or compliance risks at once.
- Bundle other findings into the Mission Control briefing.
- Recommend adopt, test, ignore, replace or remove.
- Give a plain-language reason and next action.
- Do not make protected changes without approval.

# Next evidence required

- Full repository inventory with active, forked, archived and revenue-linked labels.
- Current model names and auth routes in every active configuration.
- Current monthly AI, hosting and integration costs.
- List of Skool communities, their rules and learning priorities.
- Memory schema, retention rules and duplicate stores.
- Current product readiness and unresolved build failures.
- Current official licences and account terms for every harness.
