---
title: "Claude Managed Agents: Session Budgets, Advisor Pattern, Data Residency & GitHub-Sourced Skills"
slug: anthropic-managed-agents-budgets-advisor-data-residency-aug-2026
domain: agent-engineering
subtopic: managed-agents
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/api"
published: 2026-08-07
retrieved: 2026-11-15
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [claude-managed-agents, anthropic, agent-orchestration, session-budgets, advisor-tool, data-residency, skills, inference-hooks, api-changes, infrastructure-as-code, ant-cli, self-hosted]
status: verified
---

# Claude Managed Agents: Session Budgets, Advisor Pattern, Data Residency & GitHub-Sourced Skills

> **Source:** Anthropic · Claude Platform release notes (API changelog) · [Aug 7, Aug 5, Aug 19, Sep 3 & Nov 12, 2026 entries](https://platform.claude.com/docs/en/release-notes/api) · retrieved 2026-11-15 (direct fetch)
> **Evidence grade:** A2 — official first-party API/platform documentation, dated changelog entries.

## Why this matters
Four API additions shipped in one week to Claude Managed Agents — Anthropic's hosted agent-runtime product — plus a new Enterprise inference-governance control; together they cover cost control, model-quality escalation, data-locality compliance, and repo-sourced skill loading, all directly relevant reference points for the fleet's own agent-orchestration, budget-guarding, and skills-distribution design.

## Key claims
- **Session budgets (Aug 7).** A Claude Managed Agents session can now be given a hard spend cap, priced at public list rates; a session that reaches its budget pauses with `stop_reason: "budget_reached"` instead of issuing further model requests, and changing/removing the budget resumes it. Deployments can set the same budget applied to every session they start — Anthropic, Claude Platform release notes, Aug 7 2026.
- **Advisor pattern (Aug 7).** A session's primary thread can now consult a separate, at-least-as-capable model mid-turn for strategic guidance, configured as a `{"type": "advisor"}` entry in the agent's multiagent roster naming the `model` to consult — a first-party implementation of the "smaller worker, escalate to bigger judge" pattern — Anthropic, Claude Platform release notes, Aug 7 2026.
- **Inference geo / data residency (Aug 7).** Model inference location for a Managed Agents agent can now be pinned via `inference_geo` inside the agent's `model` object at creation, or overridden per session — Anthropic, Claude Platform release notes, Aug 7 2026.
- **Skills loaded directly from a GitHub repository (Aug 7).** When a session mounts a repository, any skills in its root `.claude/skills` directory are auto-discovered at session start and made available to the agent for that session — no separate upload/registration step — Anthropic, Claude Platform release notes, Aug 7 2026.
- **Inference hooks (Aug 5, beta, Claude Enterprise).** Organisations can point Claude at their own AI-security server; every governed prompt across claude.ai, Cowork, and Claude Code is held for that server's allow/deny verdict before inference proceeds. Requests are cryptographically signed, failure handling is configurable, and every denial is recorded in the Compliance Activity Feed — Anthropic, Claude Platform release notes, Aug 5 2026.
- **Per-tool domain allow/block lists (Aug 19).** A Managed Agents agent's `web_search` and `web_fetch` tools (in the `agent_toolset_20260401` toolset) can now be restricted to `allowed_domains` or `blocked_domains` set on the tool's entry in the `configs` array; `web_fetch` also accepts `max_content_tokens` and `web_search` accepts `user_location`. Each `configs` entry is now identified by `name` and optionally typed, and old requests passing only `name`/`enabled`/`permission_policy` still work — Anthropic, Claude Platform release notes, Aug 19 2026.
- **Memory stores in self-hosted sandboxes (Aug 19).** Managed Agents sessions running in a self-hosted sandbox can now attach memory stores: the Python, TypeScript, and Go SDK workers download each attached store into the sandbox at its `mount_path` and sync the agent's changes back — previously memory stores were only usable in Anthropic-hosted sandboxes — Anthropic, Claude Platform release notes, Aug 19 2026.
- **`ant` CLI v1.30.0 — Infrastructure as Code (Sep 3).** A new `ant apply` command manages agents, environments, skills, memory stores, and deployments declaratively from files checked into a repository, generating a `claude-lock.json` lockfile to track resource state — enabling CI/CD-style workflows for consistent Managed Agents resource management across machines instead of one-off API/console changes — Anthropic, Claude Platform release notes, Sep 3 2026.
- **Self-hosted Claude Managed Agents (Nov 12).** The whole Managed Agents service — not just self-hosted sandboxes (Aug 19, above) — can now run on the customer's own infrastructure: agents, sessions, and session history are stored there instead of on Anthropic's infrastructure. The self-hosted server still sends model inference requests out to a chosen provider (Anthropic by default). Access requires contacting an Anthropic account team — Anthropic, Claude Platform release notes, Nov 12 2026.

## Durable principles (the teaching)
1. Hard per-session spend caps with a distinct stop reason (rather than a silent cutoff or post-hoc bill) is the correct shape for cost-guarding a long-running autonomous agent — the session state must make "stopped because of budget" distinguishable from "stopped because task complete" or "stopped because of an error."
2. The advisor pattern (cheap/fast primary thread, escalate to a stronger model only for strategic decisions mid-turn) is now a first-party primitive on at least one frontier vendor's agent platform — a signal that this is converging into standard multi-agent architecture, not a bespoke fleet pattern.
3. Data-residency controls at the inference layer (not just storage) are becoming a baseline enterprise requirement for agent platforms — pin location per-agent or override per-session, matching the shape most compliance regimes actually ask for.
4. Auto-discovering skills from a repository's conventional path (`.claude/skills`) at session mount time removes a manual registration step and is the same convention-over-configuration approach the fleet's own skills system already uses — worth tracking Anthropic's exact discovery semantics if cross-compatibility with Managed Agents sessions ever matters.
5. Gating inference on an external, signed allow/deny verdict (inference hooks) is a stronger control point than pre/post-tool-call hooks alone — it governs the model call itself, not just the tool actions the model requests — a pattern worth distinguishing from the Claude Agent SDK's `PreToolUse`/`PostToolUse` hooks (see related page), which do not gate inference itself.
6. Domain allow/block lists on an agent's own `web_search`/`web_fetch` tools are a narrower, cheaper safety control than inference hooks or full sandboxing — appropriate when the risk is "the agent fetches the wrong site," not "the agent's entire inference stream needs external governance."
7. Extending a hosted-runtime feature (memory stores) from the vendor's own sandbox to a self-hosted one, via a sync-on-mount/sync-back worker rather than requiring the store to live in the vendor's infrastructure, is the shape to expect when a platform wants feature parity without forcing full migration to its hosting.
8. A dedicated declarative-apply CLI with a lockfile (`ant apply` / `claude-lock.json`) for agent-platform resources is the same Terraform/Pulumi-style convergence agent infrastructure is following elsewhere — once a platform's resources (agents, environments, skills, memory stores, deployments) are numerous enough to need version-controlled, repeatable provisioning, expect a lockfile-based apply tool rather than direct API/console mutation as the durable pattern.
9. Self-hosting the *orchestration layer* (sessions, history, control plane) while still delegating model inference out to a chosen provider is a distinct tier from self-hosting the model weights themselves — it answers data-locality/compliance concerns about where agent state lives without requiring the customer to also run inference infrastructure. This is the same split seen in Google's "self-host the Gemini stack, not Gemini" framing (the model still runs on the vendor's cloud) — a durable pattern for any agent-runtime product that wants on-prem data-residency without giving up a hosted model.

## Key quotes (fair use — short)
> "A session that reaches its budget pauses with the `budget_reached` stop reason instead of starting new model requests." — Anthropic, Claude Platform release notes, Aug 7 2026.
> "Point Claude at your organization's AI security server, and each governed prompt … is held for the server's allow or deny verdict before inference proceeds." — Anthropic, Claude Platform release notes, Aug 5 2026.

## Applicability
- **fleet-eng** — session budgets and the advisor pattern are direct reference designs for cost-guarding and quality-escalation logic in the Workflow tool's `agent()`/`parallel()` primitives; inference hooks are a stronger-than-hooks governance model worth comparing against the fleet's existing `PreToolUse`/`PostToolUse` gating for any future inference-level policy needs; the `web_search`/`web_fetch` domain allow/block list is a directly reusable pattern for constraining any fleet agent's own web-fetch tool scope.
- **synthex** — GitHub-sourced skill auto-discovery is a template for how content-pipeline skills could be distributed/versioned via repo convention rather than manual upload.

## Links & further reading
- [Claude Platform release notes (API)](https://platform.claude.com/docs/en/release-notes/api)
- [Managed Agents — session budgets](https://platform.claude.com/docs/en/managed-agents/budgets)
- [Managed Agents — multiagent orchestration / advisor](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration#give-the-session-an-advisor)
- [Managed Agents — data residency](https://platform.claude.com/docs/en/manage-claude/data-residency)
- [Managed Agents — skills from a GitHub repository](https://platform.claude.com/docs/en/managed-agents/skills#load-skills-from-a-github-repository)
- [Managed Agents — restrict web search and web fetch domains](https://platform.claude.com/docs/en/managed-agents/tools#restrict-web-search-and-web-fetch-domains)
- [Managed Agents — self-hosted sandboxes / memory stores](https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes#use-memory-stores)
- [Inference hooks](https://platform.claude.com/docs/en/manage-claude/inference-hooks)
- Related: [[knowledge/agent-engineering/claude-agent-sdk-hooks-lifecycle-docs]]
- Related: [[knowledge/agent-engineering/mcp-2026-07-28-stateless-specification]]
