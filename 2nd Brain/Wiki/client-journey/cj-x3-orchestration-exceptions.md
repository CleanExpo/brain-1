---
title: "CJ-X3 — Orchestration, state and exceptions"
type: framework
stage: "X3"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-X3 — Orchestration, state and exceptions

One-paragraph purpose: this is the engine underneath every stage. It moves one client job (for example a website redesign, a video, an SEO programme) from enquiry in Nexus, through production in Synthex, back to delivery and reporting, without a person pushing it along. Each job is a durable workflow with an explicit state machine, so a crash, a deploy or a three-day wait for the client never loses its place. Every step is retry-safe (idempotent), every wait has a timeout, and every agent hand-off is recorded. A human is pulled in only through one exception queue, and only for three reasons: the AI is stuck, the AI is not confident enough, or the next step needs authority (spend, publishing in the client's name, legal terms, identity). "Done" for the client means: they always know where their job is (by asking on the phone or in chat), nothing stalls silently, and the only times they or a Unite Group person are asked something, it is a real decision.

## What it looks like

1. Client says yes (Nexus, Stage A). Nexus emits `job.created` with the job type (website, video, SEO, social, YouTube), client ID and package. A durable workflow run starts, keyed on the job ID so a duplicate event cannot start a second run.
2. The run advances through a fixed state machine: `intake → profile → initial_review → vision → build → client_review → delivery → answer_engine_ready → reporting → closed`, plus side states `waiting_on_client`, `waiting_on_approval`, `exception`, `cancelled`. Service-specific jobs swap the middle states (video: `script → shoot_list → edit → client_review`; SEO: `audit → plan → publish_batch → measure`), but the side states are shared.
3. Each state runs one or more agent steps (research agent, copy agent, build agent, QA agent). Each step's result is checkpointed, so a retry replays from the last finished step and never repeats a paid model call or a send.
4. When the job needs the client (approve flashcards, upload real photos, pick a direction), the workflow pauses on a wait with a timeout. The client gets one message on their phone ("Your three homepage directions are ready. Reply 1, 2 or 3, or tap to see them"). A reply resumes the run; silence triggers a reminder at 48 hours and an operator exception at 5 days.
5. When an agent's confidence is below threshold, a QA check fails twice, a budget cap is hit, or a step needs authority, the run pauses and posts one card to the exception queue: what the job is, what the AI tried, the draft, the exact question, and two or three buttons. The operator (or founder for authority items) answers in one tap; the run resumes with that answer recorded.
6. The client can ask at any time "where's my website up to?" by voice or chat. The answer is read from the workflow state, not generated from memory.
7. Delivery and reporting states run on schedules (monthly report, quarterly review) inside the same durable run or a child run, so reporting never needs a person to remember it.

On the phone the client sees: a status line ("Build: 3 of 5 pages done, next update Thursday"), the one decision waiting on them (if any), and a history of what was approved and when.

## How to build it

**Components**
- Durable workflow runtime (one of: Vercel Workflow SDK, Inngest, Trigger.dev, Temporal, Hatchet). On a Next.js and Vercel stack the Vercel Workflow SDK or Trigger.dev are the lowest-friction fits; Temporal is the heavyweight option if a separate worker fleet is acceptable. Licence matters: Inngest server is SSPL and Restate is BSL 1.1 (see Open-source candidates).
- Job state table (Postgres, organisation-scoped): `job_id, org_id, client_id, service_type, state, state_entered_at, owner_agent, attempt, last_error, budget_spent_aud, budget_cap_aud, waiting_on (client|operator|founder|none), wait_deadline`. The workflow runtime is the source of truth for execution; the table is the readable projection for Nexus, voice and dashboards. Every transition writes an append-only `job_events` row (who/what, from-state, to-state, reason, evidence link).
- Exception queue table: `exception_id, job_id, kind (stuck|low_confidence|authority|budget|client_silent|policy), severity, question, options[], draft_ref, assigned_role (operator|founder|client), created_at, sla_at, resolved_by, resolution, resolved_at`. One queue for all services; filter by role.
- Agent layer: Claude Agent SDK or OpenAI Agents SDK or LangGraph for multi-step agent work inside a state; tool calls that spend money, publish, or send messages are marked as needing approval so the SDK pauses rather than acting. In the Claude Agent SDK, a `PreToolUse` hook denial applies even in `bypassPermissions` mode, which is the right place for hard blocks.
- Policy file: per action type, whether it is auto, auto-with-notice, or needs approval, and by whom. Read at runtime, versioned, changed only by the founder.

**Events in**: `job.created`, `client.replied`, `client.uploaded_assets`, `operator.resolved_exception`, `founder.approved`, `budget.threshold_crossed`, `provider.webhook` (e.g. render finished), `schedule.tick`.
**Events out**: `job.state_changed`, `client.action_requested`, `exception.opened`, `exception.resolved`, `deliverable.ready`, `deliverable.published`, `report.sent`.

**Idempotency**: every external side effect (send SMS/email, publish post, create invoice line in Nexus, call a paid model) carries an idempotency key `job_id:state:step:attempt-group`. Retries reuse the key. Temporal's own docs say activities are retried by default with unlimited attempts unless capped, so caps and non-retryable error types must be set deliberately.

**Retries and timeouts**: transient errors (rate limit, 5xx) retry with exponential back-off, capped at N attempts and a per-step wall-clock limit. Permanent errors (validation, missing real photos, policy block) are non-retryable and go straight to the exception queue. Every wait for a human has a timeout; a timeout must be handled explicitly (Inngest documents that a timed-out wait returns null).

**Confidence and escalation design**
- Each agent step returns a structured result with `confidence` (calibrated against past operator accept/reject decisions, not self-reported alone), `checks_passed[]`, and `open_questions[]`.
- Thresholds per action class: internal draft (low bar, auto), client-visible preview (medium, auto plus QA agent), anything published or sent in the client's name (always approval until a track record exists), spend (always approval above cap).
- Loop detection: same step failing with the same error 3 times, or an agent re-reading the same input repeatedly, opens a `stuck` exception and stops the step. Intercom's Fin uses a similar "repetitive loop" trigger for hand-off.
- Narrow escalation rules beat broad ones: "escalate if the client mentions a refund, legal action, or a competitor's trademark" rather than "escalate if unsure".

**Failure states** (each must be visible, never silent): `exception` (awaiting human), `budget_exhausted`, `client_silent`, `provider_down` (retrying, with ETA), `blocked_no_real_images` (Synthex real-images rule: no owned photos means blocked, and the fix is asking the client for photos), `cancelled`. The status read by voice must say "blocked, waiting on X" rather than "in progress".

**Which AI does what**: a router model classifies inbound client messages to the right job and intent; stage agents do the work; a separate QA agent (different prompt, ideally different model) scores outputs before any client-visible step; a summariser writes the exception card so the human reads 3 lines, not a transcript.

## Who already does it

- **Temporal** — durable workflows whose state is rebuilt from an event history after a crash; the idea to copy is "replay without re-running finished activities" — https://docs.temporal.io/workflows [VERIFIED]
- **Temporal (retry policies)** — default automatic activity retries plus explicit non-retryable errors; copy the split between transient and permanent failures — https://docs.temporal.io/encyclopedia/retry-policies [VERIFIED]
- **Inngest** — `step.waitForEvent` pauses a run until an event or timeout without holding a process; copy "always handle the timeout" for client approvals — https://www.inngest.com/docs/features/inngest-functions/steps-workflows/wait-for-event [VERIFIED]
- **Trigger.dev** — waitpoint tokens pause a run until completed, with an optional timeout; copy one token per human decision — https://trigger.dev/docs/wait-for-token [VERIFIED]
- **Vercel Workflow SDK** — hooks as suspension points that resume when external code sends data; the closest fit to a Next.js on Vercel stack — https://workflow-sdk.dev/docs/foundations/hooks [VERIFIED]
- **Hatchet** — durable tasks that wait for events or sleeps and do not replay finished human-approval steps — https://docs.hatchet.run/home/durable-execution [VERIFIED]
- **Restate** — journals every step and its result so retries skip completed steps — https://docs.restate.dev/concepts/durable_execution [VERIFIED]
- **LangGraph** — `interrupt()` pauses a graph and a checkpointer saves state until resumed with a value; copy for in-agent human questions — https://docs.langchain.com/oss/python/langgraph/interrupts [VERIFIED]
- **OpenAI Agents SDK** — per-tool `needs_approval`, serialisable RunState to pause and resume; note its warning that snapshots are not authenticated, so store them server-side only — https://openai.github.io/openai-agents-python/human_in_the_loop/ [VERIFIED]
- **Claude Agent SDK** — ordered permission evaluation (hooks, deny, ask, mode, allow, callback); copy "hard deny in a hook, approvals in a callback" — https://code.claude.com/docs/en/agent-sdk/permissions [VERIFIED]
- **Mastra** — workflow `suspend()` and `resume()` with snapshots persisted across restarts — https://mastra.ai/docs/workflows/suspend-and-resume [VERIFIED]
- **CrewAI** — tasks pause in a "Pending Human Input" state and resume via an endpoint with feedback — https://docs.crewai.com/en/learn/human-in-the-loop [VERIFIED]
- **Intercom Fin** — default escalation when the customer asks for a human, is frustrated, or is stuck in a loop, plus narrow rules that hand off without answering; copy the trigger list and the "narrow rules" advice — https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules [VERIFIED]
- **Designjoy** — productised one-person design agency run as a client request queue on Trello, one request at a time, about 48-hour turnaround; copy the single visible queue per client — https://www.designjoy.co/ [VERIFIED]

## Open-source candidates

- **temporalio/temporal** — durable execution server; strongest guarantees, heaviest to run — MIT, 23,890 stars, last push 2026-10-21 — https://github.com/temporalio/temporal [VERIFIED]
- **triggerdotdev/trigger.dev** — durable TypeScript tasks with waitpoints; self-hostable — Apache-2.0, 16,592 stars, last push 2026-10-21 — https://github.com/triggerdotdev/trigger.dev [VERIFIED]
- **vercel/workflow** — Workflow SDK for durable TypeScript workflows and agents — Apache-2.0, 2,467 stars, last push 2026-10-21 — https://github.com/vercel/workflow [VERIFIED]
- **hatchet-dev/hatchet** — Postgres-backed orchestration for tasks, agents and durable workflows — MIT, 8,163 stars, last push 2026-10-21 — https://github.com/hatchet-dev/hatchet [VERIFIED]
- **inngest/inngest** — event-driven step functions; RISK: server licence is SSPL 1.0 with an "Apache 2.0 Future License" clause, not OSI open source; fine as a hosted service, legal review before self-hosting — SSPL-1.0 (GitHub reports NOASSERTION), 5,970 stars, last push 2026-10-21 — https://github.com/inngest/inngest [VERIFIED]
- **restatedev/restate** — journaled durable execution; RISK: Business Source License 1.1 with a grant that bars offering a public Restate platform service; internal use looks allowed but needs review — BUSL-1.1 (GitHub reports NOASSERTION), 4,588 stars, last push 2026-10-21 — https://github.com/restatedev/restate [VERIFIED]
- **langchain-ai/langgraph** — agent graphs with interrupts and checkpointers — MIT, 43,668 stars, last push 2026-10-21 — https://github.com/langchain-ai/langgraph [VERIFIED]
- **openai/openai-agents-python** — multi-agent workflows with tool approvals — MIT, 30,202 stars, last push 2026-10-21 — https://github.com/openai/openai-agents-python [VERIFIED]
- **mastra-ai/mastra** — TypeScript agents and workflows with suspend/resume; Apache-2.0 except `ee/` directories under a separate enterprise licence — Apache-2.0 with ee carve-out (GitHub reports NOASSERTION), 28,984 stars, last push 2026-10-21 — https://github.com/mastra-ai/mastra [VERIFIED]
- **crewAIInc/crewAI** — role-based multi-agent orchestration — MIT, 59,963 stars, last push 2026-10-21 — https://github.com/crewAIInc/crewAI [VERIFIED]
- **humanlayer/humanlayer** — originally an approval SDK for agents; RISK: the company now positions itself as a multiplayer coding-agent IDE, so do not depend on it for approval flows — Apache-2.0 (GitHub reports NOASSERTION), 11,713 stars, last push 2026-10-15 — https://github.com/humanlayer/humanlayer [VERIFIED]
- **windmill-labs/windmill** — scripts to workflows and UIs; RISK: AGPLv3 for most files plus proprietary enterprise code — AGPL-3.0 mixed (GitHub reports NOASSERTION), 18,241 stars, last push 2026-10-21 — https://github.com/windmill-labs/windmill [VERIFIED]
- **n8n-io/n8n** — visual workflow automation; RISK: Sustainable Use Licence ("fair-code"), not open source, with `.ee.` files under an enterprise licence; check whether internal agency use for clients is permitted before adopting — Sustainable Use License (GitHub reports NOASSERTION), 208,242 stars, last push 2026-10-21 — https://github.com/n8n-io/n8n [VERIFIED]

## Community signals

- Comparison blogs position Temporal as the heavyweight needing a cluster and worker fleet, Inngest as easiest for TypeScript event-driven work, and Trigger.dev as the closest Apache-2.0 alternative; these are vendor-adjacent, no Hacker News threads surfaced in this run — https://hookdeck.com/webhooks/platforms/inngest-alternatives [UNCONFIRMED]
- Practitioners report agents stuck in loops making thousands of calls before anyone noticed, and argue the stop must be enforced outside the agent; supports hard loop detection in the orchestrator — https://community.openai.com/t/how-are-you-handling-runaway-agent-costs/1383593 [UNCONFIRMED]
- The Designjoy founder describes running a request-queue design service solo with about 48-hour delivery, which is the "tiny team, productised queue" model this engine automates further — https://www.indiehackers.com/post/i-run-an-unlimited-design-service-by-myself-927558f038 [UNCONFIRMED]

## What we have
- U `cc_tasks` jobs with deterministic events and a runner claim/release. [UNCONFIRMED]
- S Bull queue (14 enqueue sites) but `lib/queue/workers/*` is not booted; S task envelope and `task-lifecycle` cron; S `CommandPacket` intake. [UNCONFIRMED]
- No outbox and no fulfilment state machine in either repo, as the SFC v1 spec already says. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
The SFC v1 state machine, outbox and exception queue are designed but not built. Synthex's subscription worker is not booted (item 3.6). [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

The client never talks to the orchestrator directly; they talk to a voice or chat agent that has three read tools and two write tools against it: `get_job_status(job_id)`, `list_waiting_on_me(client_id)`, `get_job_history(job_id)`, `submit_client_decision(exception_or_wait_id, choice)`, `request_human(job_id, reason)`. Answers about progress are read from the job state table, never invented. Phone voice options: Vapi, Retell AI, ElevenLabs Agents, OpenAI Realtime API, or Twilio ConversationRelay, each calling those tools; chat over SMS/WhatsApp through Twilio. A client decision given by voice is read back ("You chose direction 2, the darker one. Confirm?") and stored with the call ID as evidence before the workflow resumes. "Talk to a person" by voice opens a `client_request` exception immediately, matching Intercom's "customer clearly asks for a human" trigger.

## Human checkpoint

- **Operator (Unite Group)**: resolves `stuck`, `low_confidence` and `client_silent` exceptions; reviews the first N client-visible deliverables per service type. Could be reduced later by raising thresholds once operator-accept rates are measured per step, with a sampling audit that stays on.
- **Founder**: any spend above the per-job cap, any new policy rule, cancelling or refunding a job, anything with legal terms. Not to be automated: these are authority and money decisions.
- **Client**: approving direction (taste), approving anything published in their name (website go-live, posts, YouTube uploads), supplying real photos. Publishing in the client's name stays a client approval; a later "auto-publish within approved templates" mode would need a written client opt-in, a per-channel allow-list, and a kill switch.
- **Never fully automated**: spend, publishing in the client's name, legal terms, identity or account-access changes. The orchestrator can prepare these and wait; it must not act on them.

## Sources

1. https://docs.temporal.io/workflows
2. https://docs.temporal.io/encyclopedia/retry-policies
3. https://www.inngest.com/docs/features/inngest-functions/steps-workflows/wait-for-event
4. https://trigger.dev/docs/wait-for-token
5. https://workflow-sdk.dev/docs/foundations/hooks
6. https://docs.hatchet.run/home/durable-execution
7. https://docs.restate.dev/concepts/durable_execution
8. https://docs.langchain.com/oss/python/langgraph/interrupts
9. https://openai.github.io/openai-agents-python/human_in_the_loop/
10. https://code.claude.com/docs/en/agent-sdk/permissions
11. https://mastra.ai/docs/workflows/suspend-and-resume
12. https://docs.crewai.com/en/learn/human-in-the-loop
13. https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules
14. https://www.designjoy.co/
15. https://www.humanlayer.dev/
16. https://github.com/temporalio/temporal
17. https://github.com/triggerdotdev/trigger.dev
18. https://github.com/vercel/workflow
19. https://github.com/hatchet-dev/hatchet
20. https://github.com/inngest/inngest
21. https://github.com/restatedev/restate
22. https://github.com/langchain-ai/langgraph
23. https://github.com/openai/openai-agents-python
24. https://github.com/mastra-ai/mastra
25. https://github.com/crewAIInc/crewAI
26. https://github.com/humanlayer/humanlayer
27. https://github.com/windmill-labs/windmill
28. https://github.com/n8n-io/n8n
29. https://hookdeck.com/webhooks/platforms/inngest-alternatives
30. https://community.openai.com/t/how-are-you-handling-runaway-agent-costs/1383593
31. https://www.indiehackers.com/post/i-run-an-unlimited-design-service-by-myself-927558f038
