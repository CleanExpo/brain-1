---
title: "How We Build Effective Agents — Barry Zhang, Anthropic (AI Engineer Summit 2025)"
slug: barry-zhang-how-we-build-effective-agents-ai-engineer-2025
domain: agent-engineering
subtopic: harness
source_type: talk
institution: "Anthropic / AI Engineer Summit"
authors: ["Barry Zhang"]
url: "https://www.youtube.com/watch?v=D7_ipDqhtwk"
published: 2025
retrieved: 2026-07-12
evidence_grade: C3
grounds: [fleet-eng, synthex]
tags: [agent-loop, harness-design, orchestrator-worker, anthropic, conference-talk]
status: verified
---

# How We Build Effective Agents — Barry Zhang, Anthropic (AI Engineer Summit 2025)

> **Source:** AI Engineer Summit (YouTube: AI Engineer channel) · talk · [link](https://www.youtube.com/watch?v=D7_ipDqhtwk) · retrieved 2026-07-12
> **Evidence grade:** C3 — single-source conference talk from a credible practitioner (Anthropic Applied AI team, co-author of the underlying "Building Effective Agents" writeup) covering established internal engineering practice; not independently peer-reviewed, verified for existence/title/speaker/venue only, not for factual completeness against a second source.

## Why this matters
This is a live-delivered, verifiable engineering talk (AI Engineer Summit 2025, New York, Agent Engineering track) by one of the two authors of Anthropic's "Building Effective Agents" writeup, walking through the practical harness-design lessons (workflows vs. agents, when to use each, environment/tools/system-prompt as the three levers) that underpin Pi-CEO's own orchestrator-worker and plan-execute skill design.

## Key claims
- **Workflows vs. agents is the first fork in the design tree.** Workflows are systems where multiple LLM calls are orchestrated through predefined code paths; agents are systems where the LLM dynamically directs its own process and tool use — choose the simpler one (workflow) whenever the task is predictable.
- **Three core levers to tune an agent's harness.** The talk frames "environment, tools, and system prompt" as the three components engineers actually control when building an effective agent loop, rather than the model itself.
- **"Think from the agent's perspective."** A recurring practical checklist item: before shipping an agent, simulate what the agent actually sees at each turn (tool descriptions, error messages, context window contents) rather than assuming it "just knows" what a human would infer.
- **Don't use agents for everything.** Reiterates the written guidance that agentic loops add cost, latency, and unpredictability, and should only be reached for once simpler workflow patterns (chaining, routing, parallelization) are demonstrably insufficient.
- **Keep it simple as a standing constraint, not a one-time decision.** Simplicity is framed as something to actively defend against scope creep across the agent's lifetime, not just an initial design choice.

## Durable principles (the teaching)
1. Default to the simplest composable pattern (workflow) and only escalate to a full autonomous agent loop when the task genuinely requires dynamic, unpredictable planning.
2. An agent's effective behavior is a function of environment + tools + system prompt — debug and improve those three surfaces before assuming a "smarter model" is the fix.
3. Evaluate agent harness quality by simulating the agent's actual turn-by-turn observation, not the designer's mental model of the task.

## Applicability
- **Fleet engineering (Pi-CEO/Pi-Dev-Ops)** — Directly informs where Pi-CEO should keep a fixed-code workflow (e.g. daily-6-pager assembly, cfo/cmo/cto snippet generation) versus where a genuinely autonomous agent loop (e.g. open-ended research forks) is warranted, and reinforces auditing subagent tool/prompt surfaces before adding model capability.
- **Synthex** — Applicable to deciding whether a given content-pipeline stage should be a deterministic workflow (SEO keyword → outline → draft chain) or a dynamic agent (open-ended competitive research), using the same workflow-vs-agent fork.

## Links & further reading
- [How We Build Effective Agents: Barry Zhang, Anthropic (YouTube)](https://www.youtube.com/watch?v=D7_ipDqhtwk)
- [Building Effective Agents (Anthropic engineering writeup)](https://www.anthropic.com/research/building-effective-agents)
