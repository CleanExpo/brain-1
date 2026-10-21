---
title: "Automation and agent stacks"
type: wiki
updated: 2026-10-22
tags: [synthex-intelligence, n8n, replit, higgsfield, atlas, agents, patterns]
evidence: web research 22/10/2026 by a research agent; links are the evidence, agent prose is a lead until a link is opened
---

# Automation and agent stacks

> Part of [[synthex-intel-00-hub|Synthex intelligence]]. Synthex is Unite Group's internal AI marketing agency, not a SaaS; nothing here is launch, pricing or customer framing for Synthex.

Prepared 22/10/2026 for Synthex, Unite Group's internal AI marketing agency. This is about patterns to borrow, not products to buy.

**How to read the sources.** Every claim links to its source with a date. There are three levels of evidence:
- **Opened**: I fetched and read the page myself.
- **Snippet**: the claim comes from search-result text and I did not open the page. These are marked "(snippet)".
- **UNVERIFIED**: the source is weak, third-party or conflicting.

"Undated" means the page shows no date; I accessed it on 22/10/2026. Material from before 2025 is flagged **[pre-2025]**.

---

## 1. The ambiguous names: "Hexfield" and "Atlas"

### "Hexfield"
- **Something literally called Hexfield.** I ran one WebSearch for "Hexfield AI" (standard mode) and found no AI product or company with that name. The nearest results were Hexus, Hex (data notebooks) and Hexact ([CB Insights, undated, snippet](https://www.cbinsights.com/compare/hexus-vs-tome-1)). None of them is an automation-platform match. This was one search, so it does not prove nothing exists.
- **Higgsfield (relevant).** This is an AI video and image company.
  - Its agent product, **Supercomputer**, runs on a "harness". The harness breaks a goal into steps and sends each step to the right model or tool, rather than following a fixed sequence ([Higgsfield, "How we built Supercomputer", 16/09/2026, opened](https://higgsfield.ai/blog/how-we-built-supercomputer)).
  - It uses **Skills**, which package creative know-how such as how to use a given model or run the Marketing Studio workflow.
  - Its visual-reference memory keeps saved characters and assets available across a project "without reloading the full visual history into the LLM".
  - The harness is designed to keep working when one model or component fails. The article does not describe a human-approval step.
  - **Marketing Studio** turns a product URL into ad video ([Higgsfield marketing automation, undated, snippet](https://higgsfield.ai/marketing-automation)).
  - Higgsfield runs an MCP server and CLI so outside agents can use its generation tools ([Higgsfield enterprise, undated, snippet](https://higgsfield.ai/enterprise)).
  - Funding of US$400M at a US$5.4B valuation is reported only by an aggregator. **UNVERIFIED** ([ecosistemastartup, 2026, snippet](https://ecosistemastartup.com/higgsfield-lanza-agentes-marketing-con-nvidia-78-fortune-500/)).

### "Atlas": four real readings
| Reading | What it is (Oct 2026) | Relevance to Synthex |
|---|---|---|
| **OpenAI ChatGPT Atlas** | An agentic browser that launched in October 2025. OpenAI's help centre says Atlas is being deprecated: it stops working on 09/08/2026, and its agentic browsing moves into ChatGPT and Codex ([OpenAI Help, 2026, snippet; page returned 403 to my fetch](https://help.openai.com/en/articles/20001371)). Its agent mode could click and type in pages, but could not download files or reach saved passwords ([OpenAI Help, undated, snippet](https://help.openai.com/en/articles/12628199-using-ask-chatgpt-sidebar-and-chatgpt-agent-on-atlas)). | Low as a tool, because it is retired. Useful as a warning about **platform retirement risk** and about browser agents facing **prompt injection** ([OpenAI, undated, snippet](https://openai.com/index/hardening-atlas-against-prompt-injection/)). |
| **Atlassian Rovo (Rovo Studio)** | One studio for building agents, automations and apps (beta) from plain-language descriptions. It draws on the Teamwork Graph and reaches tools through MCP. Roles, approvals, versioning, permissions and audit trails are built in. Automations can only take actions the user is already allowed to take ([Atlassian, 06/05/2026, opened](https://www.atlassian.com/blog/company-news/rovo-studio-team-26)). | High for the **governance** pattern: agents act with the requester's permissions, and each agent is versioned and auditable. |
| **MongoDB Atlas** | A database used as an agent memory and vector store. It supports short-term and long-term memory ([MongoDB docs, undated, snippet](https://www.mongodb.com/docs/atlas/atlas-vector-search/ai-agents/)). The Atlas Agent Engine adds semantic, episodic and procedural memory ([MongoDB, undated, snippet](https://www.mongodb.com/products/platform/atlas-agent-engine)). Embeddings are generated automatically on write (public preview, May 2026) ([MongoDB IR, 2026, snippet](https://investors.mongodb.com/news-releases/news-release-details/mongodb-makes-enterprise-ai-production-ready)). | Medium, as a reference design for **retrieval memory**. |
| **Search Atlas "Atlas Agent"** | A marketing-automation agent: you set a goal, and it "turns strategy into work that ships across every channel, from AI answers to ads" ([searchatlas.com, undated, opened](https://searchatlas.com/)). A press release says it launched in May 2026 and is built on OTTO, the company's SEO agent ([StreetInsider, May 2026, snippet; page returned 403](https://www.streetinsider.com/Press+Releases/Atlas+Agent+Launches+as+Unified+AI+Marketing+Platform/26467209.html)). OTTO launched in October 2024 **[pre-2025]** ([Search Atlas press, snippet](https://searchatlas.com/press/search-atlas-unveils-otto-seo-the-first-autonomous-ai-seo-agent/)). | The most on-topic reading for a marketing agency. All of the material comes from the vendor, and its own help centre says OTTO "does not directly edit… your live website pages" ([Search Atlas help, undated, snippet](https://help.searchatlas.com/hc/searchatlas-help/articles/1786754440-otto-page-optimization-capabilities-and-limitations-explained)). That conflicts with its marketing. **UNVERIFIED**. |

I have not chosen between these readings; all four are presented above.

---

## 2. Platform by platform

### n8n
- **Architecture.** n8n is a node-based canvas. Workflows start from triggers (webhook, schedule, app events), and the AI Agent node takes model, memory and tool sub-nodes.
- **2026 changes** ([n8n changelog, entries dated 2026, opened](https://docs.n8n.io/changelog)):
  - **Human approval for agent tool calls** (2.6, 26/01/2026). You can gate each tool separately. The reviewer sees the tool name and its parameters, and approves or denies on Slack, Teams, Telegram, Gmail, WhatsApp and similar channels. The review channel can differ from the chat channel ([n8n docs, undated, opened](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/)).
  - Simpler connection to MCP servers (2.22, 19/05/2026).
  - MCP server updates (2.29, 30/06/2026).
  - **Agents (Preview)** (2.40, 21/09/2026): agents built from models, instructions, tools and workflows used as tools.
  - **Node type policies** (2.44, 13/10/2026): rules controlling which nodes users and agent tools may add or run.
  - A **durable scheduler** (2.45, entry dated 20/10/2026).
- **MCP.** The MCP Server Trigger exposes one workflow's tools. **Instance-level MCP** is a single connection with central authentication, and you opt workflows in. Every connected client sees every enabled workflow, because there is **no per-client scoping** ([n8n docs, undated, snippet](https://docs.n8n.io/advanced-ai/mcp/accessing-n8n-mcp-server/)).
- **Evaluations.** Light evaluations are available on registered Community (self-hosted). Metric-based evaluations need Pro or Enterprise ([n8n docs, undated, snippet](https://docs.n8n.io/advanced-ai/evaluations/metric-based-evaluations/)).
- **Open source.** n8n is self-hostable under the Sustainable Use License, which allows internal business use. People outside your organisation building workflows need a commercial licence ([n8n docs, undated, snippet](https://docs.n8n.io/privacy-and-security/sustainable-use-license)). Synthex is internal, so it fits the free use case on that wording.
- **CRM and marketing.** n8n has native HubSpot, Salesforce, Pipedrive, Gmail, LinkedIn and Slack nodes. Its template library includes approval-gated marketing flows, for example "LinkedIn posts with human approval via Telegram" ([n8n template, undated, snippet](https://n8n.io/workflows/9472-generate-ai-linkedin-posts-with-human-approval-via-telegram-and-gpt/)).

### Zapier
- **Architecture.** Zaps are trigger → action chains. **Zapier Agents** are AI teammates that act across more than 8,000 apps and pause for review at decision points (snippet, [zapier.com/govern, undated](https://zapier.com/govern)).
- **December updates** ([Zapier blog, "December" updates, year not stated, opened](https://zapier.com/blog/december-2025-product-updates/)):
  - Agent **draft and published versions**.
  - **Copilot checkpoints** with rollback.
  - MCP **Tool Bundle Sharing**, where each person connects their own accounts.
  - **Guest reviewers** for human-in-the-loop steps.
  - An **Admin Center** for approvals and connections.
- **Safety controls.** Each MCP tool has a "Require approval before running" toggle. An AI step that hits 75 tasks in one run **pauses automatically** for review ([Zapier blog, undated, snippet](https://zapier.com/blog/safe-trustworthy-ai-agents/)). MCP calls are logged in the History tab ([Zapier help, undated, snippet](https://help.zapier.com/hc/en-us/articles/36265551472781-Manage-tools-for-your-Zapier-MCP-server)).
- **Canvas** is a free AI diagramming tool for designing processes before you build them (snippet, [gend.co, 2026](https://www.gend.co/fr/blog/zapier-ai-playbook)). **UNVERIFIED** from a primary source.
- **Open source.** Not self-hostable.

### Make
- **Architecture.** Agents now sit inside the scenario canvas, where they are built, run and debugged. Any Make module can be an agent tool, and you choose which inputs the AI fills in. Agents handle PDFs, images and CSVs. A **Reasoning Panel** shows each step, each tool call and why it was made. There is also a Library of Agents ([Make, 11/02/2026, opened](https://www.make.com/en/blog/announcing-next-generation-make-ai-agents)).
- **Integrations.** More than 3,000 apps.
- **Gaps.** The announcement does not cover human approval or MCP. Make lists an MCP server in its navigation, but I did not read its details.
- **Open source.** Not self-hostable.

### Replit
- **Agent 3** (September 2025) focused on autonomy, with levels from Low to Max (snippet, [Replit blog, 2026](https://replit.com/blog/live-from-hq-agent4-launch-pt1)).
- **Agent 4** (launched 13/03/2026; [changelog, snippet](https://docs.replit.com/updates/2026/03/13/changelog)) is built on these ideas ([Replit, 19/03/2026, opened](https://replit.com/blog/whats-changed-agent3-to-agent4)):
  - **parallel tasks, each in an isolated copy of the project**;
  - "nothing touches your main project until you explicitly approve it";
  - conflicts between tasks are flagged and resolved;
  - connectors to Linear, Slack, Notion and Google Sheets.
- **Infrastructure.** The enterprise page says tasks run across isolated micro-VMs (snippet, [replit.com/enterprise, undated](https://replit.com/enterprise)).
- **Self-testing.** With **App Testing** on, the agent decides when to test itself as if it were a user, then fixes what it finds ([Replit docs, undated, snippet](https://docs.replit.com/features/agent/app-testing)).
- **Evaluation stack.** A third-party summary says Replit runs ViBench offline evaluations, A/B tests and Telescope trace analysis, with humans approving launches ([plushcap summary, 06/2026, snippet](https://www.plushcap.com/companies/replit/blog/summaries/2026/06)). **UNVERIFIED**.
- **Open source.** Not open source.

### Lindy
- Agents start from time-based or event-based triggers ([Lindy blog, undated, snippet](https://www.lindy.ai/blog/ai-agents)).
- CRM triggers include "New or updated contact/deal" and "New deal in stage" for HubSpot and Salesforce ([Lindy, undated, snippet](https://www.lindy.ai/pairs/hubspot-salesforce)).
- All of this is vendor marketing. I found no 2026-dated architecture material.

### Gumloop
- **MCP nodes** are generated from a plain-language description. They become a single-purpose node backed by a generated Python script, and multi-step work is meant to go to agents ([Gumloop, May 2025, snippet](https://www.gumloop.com/blog/introducing-mcp-workflows); [Gumloop University, undated, snippet](https://university.gumloop.com/ai-fundamentals/mcp-in-gumloop)).
- One MCP connection serves both workflows and agents.
- I found no 2026-dated material.

### Relevance AI
- Every edge between an agent and a tool or sub-agent has one of three modes: **Auto run**, **Approval required** or **Let agent decide**. Reviewers approve, reject or edit in a Task View. Pending tasks can time out or escalate by Slack or email ([Relevance docs, undated, snippet](https://relevanceai.com/docs/build/workforces/workforce-features/approvals-and-escalations)).
- One related page appears to be about 917 days old, so possibly **[pre-2025]**. I found no 2026-dated material.

### OpenAI: AgentKit, Agent Builder and Apps SDK
- **AgentKit** (October 2025) bundled four pieces: Agent Builder (a visual node canvas), a Connector Registry, ChatKit and Evals ([OpenAI, 2025, page returned 403, snippet](https://openai.com/index/introducing-agentkit/)).
- **Agent Builder is being retired.** OpenAI's docs say: "OpenAI is deprecating Agent Builder… scheduled to shut down on November 30, 2026" ([OpenAI docs, undated, opened](https://developers.openai.com/api/docs/guides/agent-builder-safety)). The same page treats guardrail nodes (PII masking, jailbreak detection) as a "first layer", not a full defence.
- **Evals** shutting down on the same date appears only in a snippet. **UNVERIFIED**.
- The **Agents SDK** (open source) is OpenAI's recommended path. **Temporal's integration** with it reached general availability for Python on 23/03/2026, according to Temporal ([Temporal, 2026, snippet](https://temporal.io/blog/replay-2026-product-announcements)).
- **Apps SDK** (October 2025) is built on MCP. ChatGPT became fully compatible with the MCP Apps spec in February 2026 ([OpenAI developers, undated, snippet](https://developers.openai.com/apps-sdk/quickstart)).

### Anthropic: Claude Agent SDK, Skills and MCP
- **Agent SDK.** It includes subagents, hooks (for example PreToolUse, SubagentStart and SubagentStop), MCP servers and plugins that bundle commands, agents, skills, hooks and MCP. Subagents do not inherit their parent's permissions ([Claude Code docs, undated, snippet](https://code.claude.com/docs/en/agent-sdk/hooks); [subagents, snippet](https://code.claude.com/docs/en/sub-agents)).
- **Skills** use progressive disclosure. The agent sees about 100 tokens of metadata, loads SKILL.md (guidance is under 500 lines) only when it needs it, and pulls extra files on demand ([Anthropic engineering, 16/10/2025, snippet](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills); [Claude docs, snippet](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).
- **Tool search** keeps tool definitions out of context until they are needed. In auto mode it loads definitions up front only until they reach 10% of the window ([Claude docs, undated, snippet](https://code.claude.com/docs/en/agent-sdk/tool-search)).
- **Code execution with MCP.** Anthropic reports one case where token use fell from 150,000 to 2,000 ([Anthropic engineering, undated, snippet](https://www.anthropic.com/engineering/code-execution-with-mcp)).
- **MCP itself.** The current spec is **2026-07-28**. It has a stateless core with no initialise handshake. Tasks moved to an official extension. Dynamic Client Registration is deprecated in favour of Client ID Metadata Documents ([MCP changelog, 28/07/2026, snippet](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).

### Google: ADK, Gemini Enterprise (formerly Agentspace) and A2A
- **ADK (open source, five languages).**
  - **Workflow agents** such as SequentialAgent run sub-agents in a fixed order and pass results through session state.
  - State keys are scoped by prefix: `app:`, `user:`, `temp:`.
  - Callbacks run before and after the agent, and a separate MemoryService handles long-term recall ([ADK docs, undated, snippet](https://google.github.io/adk-docs/agents/workflow-agents/sequential-agents/); [state](https://adk.dev/sessions/state/)).
- **Agentspace** is now part of **Gemini Enterprise** ([Google Cloud, undated, snippet](https://cloud.google.com/blog/products/ai-machine-learning/the-new-gemini-enterprise-one-platform-for-agent-development?hl=en)).
- **A2A** registration in Gemini Enterprise became generally available on 17/08/2026. An Agent Registry for A2A agents and MCP servers arrived in June 2026, with an Agent Gateway for egress policy ([Gemini Enterprise release notes, 2026, snippet](https://docs.cloud.google.com/gemini/enterprise/docs/release-notes)).
- A2A was donated to the Linux Foundation in June 2025.

### Microsoft Copilot Studio
- **Triggers (Frontier program).** In the GitHub Copilot harness, an email or a schedule starts an agent cycle without anyone prompting it ([Microsoft, 15/10/2026, opened](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/delegate-shared-business-processes-to-agents-that-are-more-persistent-and-proactive-with-microsoft-copilot-studio/)).
- **Same 15/10/2026 article:**
  - "business process memory";
  - agents have their own credentials, so actions are attributed to the agent or to a person;
  - planned "agent refinements" that suggest turning repeated steps into workflows.
- **Entra Agent ID.** Since July 2026, every new agent gets one automatically ([MS Learn what's new, snippet](https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new)).
- **Long-running flows.** Asynchronous agent flows can run past the two-minute limit (May 2026, snippet).

### LangGraph and LangSmith
- **Architecture.** A graph of nodes over shared state. A **checkpointer** saves state, and `interrupt()` pauses the graph for a human, who resumes it with `Command(resume=…)` ([LangChain docs, undated, snippet](https://docs.langchain.com/oss/python/langgraph/interrupts)).
- **Re-run gotcha.** A node that resumes after an interrupt **runs again from its start**, so side effects belong in tasks.
- **Naming change.** LangGraph Platform is now "LangSmith Deployment".
- **Tracing.** LangSmith provides tracing, OpenTelemetry support, offline evaluations on datasets and online evaluations of live traffic. From 14/09/2026, extended trace retention on SaaS is capped at 180 days ([LangSmith changelog, snippet](https://docs.langchain.com/langsmith/changelog)).
- **Open source.** LangGraph is MIT-licensed.

### CrewAI
- **Structure.** "Crews" are role-based agents, and "Flows" are event-driven orchestration.
- **Human feedback.** The `@human_feedback` decorator (v1.8+) pauses a flow and routes approve, reject or revise outcomes ([CrewAI docs, snippet](https://docs.crewai.com/v1.15.2/en/learn/human-feedback-in-flows)).
- **Guardrails** check a task's output, with up to 3 retries by default. They do **not** gate tool calls; a request for tool-level authorisation was still open in 2026 ([GitHub issue #4877, snippet](https://github.com/crewAIInc/crewAI/issues/4877)).
- **Community complaint.** Native `human_input` only works in a terminal ([CrewAI forum, snippet](https://community.crewai.com/t/human-in-the-loop-workaround/7330)).

### Durable workflow engines: Temporal, Inngest and Vercel Workflow
- **Temporal.**
  - Each model call runs as an **Activity**, which gives retries and crash recovery.
  - Tools can be Activities.
  - A sandbox integration was added in April 2026 ([Temporal, snippet](https://temporal.io/blog/announcing-openai-agents-sdk-integration); [Replay 2026, snippet](https://temporal.io/blog/replay-2026-product-announcements)).
  - Open source and self-hostable.
- **Inngest.**
  - `step.run`, `step.invoke` and `step.waitForEvent`.
  - An approval pauses the run with **no compute cost**. It is matched by `approvalId`, and a timeout returns null.
  - Gotcha: the wait must be registered *before* the reviewer can reply ([Inngest docs, undated, snippet](https://www.inngest.com/docs/durable-execution/durable-agents/human-in-the-loop)).
- **Vercel Workflow.**
  - The open-source Workflow DevKit adds `"use workflow"` and `"use step"` directives, so workflows survive crashes and deploys.
  - AI SDK 6 introduced DurableAgent, now being replaced by **WorkflowAgent**, where each tool call is a retryable step.
  - Vercel warns that durability **does not prevent duplicate side effects**, so use idempotency keys ([Vercel KB, 2026, snippet](https://vercel.com/kb/guide/durable-ai-agents); [AI SDK 6, snippet](https://vercel.com/blog/ai-sdk-6)).

---

## 3. Patterns Synthex should adopt

**1. Event triggers from the CRM, not polling.**
- **Best shown by:** Lindy (deal stage changes), Copilot Studio (email and schedule triggers), n8n and Make app triggers.
- **For Synthex:** each meaningful Unite Group CRM change becomes one typed event, for example `contact.created`, `deal.stage_changed` or `campaign.approved`. Write the event to an outbox table and fan it out to agents from there, rather than having agents query the CRM on a timer. Give each event an idempotency key, so a replayed or duplicated webhook cannot send two emails.

**2. Durable workflows for anything that waits.**
- **Best shown by:** Temporal (each model call is an Activity), Inngest `waitForEvent`, Vercel WorkflowAgent, LangGraph checkpointers, and n8n's new durable scheduler.
- **For Synthex:** run every campaign as a durable workflow. Make each model call and each publish a separate step. A campaign that waits three days for a reply or an approval then consumes no compute and survives a deploy.
- **Two cautions from the vendors' own docs:** a resumed step can run again (LangGraph, Vercel), so every outbound action must be idempotent. Register the approval wait *before* sending the approval request (Inngest).

**3. Approval queues scoped to each tool.**
- **Best shown by:** n8n 2.6 per-tool review, Relevance AI's three per-edge modes, Zapier's "Require approval before running", Replit's approve-before-merge and CrewAI's `@human_feedback`.
- **For Synthex:** don't approve whole agents. Classify each tool. Read-only tools such as "search CRM" or "draft copy" run on their own. Anything that publishes, emails a contact list, spends ad money or changes a CRM record goes into **one approval queue**. Each queue item shows the tool name, its exact parameters and a preview, and records who approved and when (as n8n's `respondedAt` does). Unanswered items expire to "not sent", never to "sent".

**4. One tool registry, exposed over MCP.**
- **Best shown by:** n8n instance-level MCP, Zapier MCP tool bundles, Google's Agent Registry and Gateway, and Rovo MCP skills.
- **For Synthex:** keep a single registry of approved tools: CRM read/write, the email sender, the social scheduler, the asset store. Serve it from one MCP server built to the 2026-07-28 spec. Unlike n8n, scope it **per agent**, so the copywriter cannot see the ad-spend tool. Each tool's entry records its risk class, so pattern 3 can be enforced automatically.

**5. Sub-agents with narrow jobs and their own permissions.**
- **Best shown by:** Claude subagents (permissions not inherited), ADK's SequentialAgent with scoped state, and Replit's isolated parallel tasks.
- **For Synthex:** an orchestrator hands work to specialists: researcher, strategist, copywriter, designer, brand-QA and analyst. Each gets the minimum tool set and a fresh context. They pass results through structured state, not chat transcripts. Like Replit, a specialist's output lands in a draft area, and nothing reaches live channels until the queue approves it.

**6. Eval gates before anything ships.**
- **Best shown by:** LangSmith offline and online evaluations, n8n evaluations, Replit's eval loop (UNVERIFIED) and CrewAI task guardrails with retry limits.
- **For Synthex:** keep a fixed set of past briefs with known-good outputs. Before a changed prompt, model or skill goes live, re-run that set and score brand voice, factual claims, Australian English and compliance. Block the change if scores fall. On live traffic, sample outputs and turn failures into new test cases.

**7. Cost caps that stop, not just report.**
- **Best shown by:** Zapier's automatic pause at 75 tasks, n8n's node type policies, and Claude tool search's 10%-of-context budget.
- **For Synthex:** give each workflow run a hard ceiling on model tokens, tool calls and dollars. When it is hit, the run pauses into the approval queue as "budget exceeded". Keep per-agent monthly ceilings as well. A cap that has not been triggered on purpose in a test has not been proven to work.

**8. Tracing and attribution for every action.**
- **Best shown by:** Make's Reasoning Panel, LangSmith with OpenTelemetry, Microsoft's agent-versus-human attribution and Entra Agent ID, and Zapier's MCP History.
- **For Synthex:** give each agent its own identity in the CRM's activity log. Trace each run end to end — trigger, model calls, tool calls, approvals, outcome — under one run ID. Being able to answer "which agent sent this email, and who approved it" in one lookup is the bar.

**9. Knowledge retrieval that does not bloat context.**
- **Best shown by:** Anthropic Skills (progressive disclosure), tool search and code execution with MCP, Higgsfield's visual-reference memory, and MongoDB/Mem0 fact extraction.
- **For Synthex:** store brand guides, past campaigns and audience notes as small, separately loadable skills or documents. Give agents only a short index, and let them fetch the one relevant piece. Extract durable facts, such as "client X prefers no emojis", into a memory store, rather than replaying whole histories.

**10. Versioned agents with rollback.**
- **Best shown by:** Zapier draft and published versions plus Copilot checkpoints, and Rovo agent versions you can revert.
- **For Synthex:** version every agent definition (prompt, tools, model, skills). Run drafts in shadow mode against the evaluation set, and keep a one-step rollback to the last good version.

---

## 4. Anti-patterns seen in these platforms

- **Building on a product the vendor can retire.** OpenAI is shutting down Agent Builder on 30/11/2026, and Atlas stopped on 09/08/2026 (snippet). Keep Synthex's orchestration in code and on open standards (MCP, durable workflows) so a vendor change means swapping a model, not rebuilding.
- **Approval that only works at a keyboard.** CrewAI's native `human_input` is terminal-only, according to its community. Approvals must reach people where they already work and must survive restarts.
- **Every client sees every tool.** n8n's instance-level MCP has no per-client scoping. That is fine for one user, but risky for a fleet of agents.
- **Agent sprawl.** Admin centres, Entra Agent IDs and Rovo audit trails exist because organisations lost track of their agents. Forrester expects fewer than 15% of firms to turn on agentic automation features in 2026 ([Forrester, snippet](https://www.forrester.com/blogs/predictions-2026-automation-at-the-crossroads)). Keep a register, give each agent an owner, and retire unused agents.
- **Prompt and tool bloat.** Anthropic's own figures (150k → 2k tokens) show what loading every tool and document up front costs. Very long system prompts and "all tools for all agents" lower both accuracy and cost-efficiency.
- **Stale templates.** Template libraries (n8n, Make, Lindy) go out of date quickly as models and APIs change; Make's own model list changed within months. Treat imported templates as starting points that must pass Synthex's evaluation gate.
- **Treating "durable" as "exactly once".** Vercel says plainly that durability does not prevent duplicate side effects.
- **Guardrails that only check text.** CrewAI guardrails check outputs, not tool calls. OpenAI calls its guardrail nodes a "first layer". Gate the action itself (pattern 3) as well as the words.

---

## What I could not verify / did not look at

- **Pages I tried to open but could not:**
  - OpenAI's AgentKit announcement and Atlas help pages returned HTTP 403, so the Atlas shutdown date (09/08/2026) and the Evals wind-down rest on search snippets only.
  - The StreetInsider press release on Search Atlas's Atlas Agent also returned 403. Its May 2026 launch date is from a snippet.
- **Snippet-only claims.** Most claims about Zapier MCP, Lindy, Gumloop, Relevance AI, Anthropic, Google, LangGraph, CrewAI, Temporal, Inngest, Vercel and MongoDB come from search snippets of official pages that I did not open.
- **Thin 2026 evidence.** I found no 2026-dated material for Lindy, Gumloop or Relevance AI in my searches. Their sections may be out of date.
- **Not checked at all:**
  - Google ADK's evaluation tooling.
  - The detail of Make's MCP server and Maia assistant.
  - Zapier Canvas from a primary source.
  - Higgsfield's funding.
  - Replit's ViBench/Telescope evaluation loop from a primary source.
- **Not covered:** pricing, quotas and plan limits, deliberately, because Synthex is internal.
- **Not run:** I tested none of these platforms. Everything here describes what vendors say, not observed behaviour.
- **"Hexfield":** one search found no product by that name. Something obscure may exist outside that search.
- **Zapier December updates:** the article does not state its year; the URL suggests 2025.

## Related

[[synthex-intel-00-hub]] · [[synthex-intel-01-synthex-as-built]] · [[synthex-intel-02-agency-groups]] · [[synthex-intel-03-ai-marketing-platforms]] · [[synthex-intel-05-llm-vendor-docs-2026-10]] · [[synthex-intel-06-trends-and-signals]] · [[synthex]]
