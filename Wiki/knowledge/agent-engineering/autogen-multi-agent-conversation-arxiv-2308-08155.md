---
title: "AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation"
slug: autogen-multi-agent-conversation-arxiv-2308-08155
domain: agent-engineering
subtopic: multi-agent
source_type: paper
institution: "Microsoft Research"
authors: ["Qingyun Wu", "Gagan Bansal", "Jieyu Zhang", "Yiran Wu", "Beibin Li", "Erkang Zhu", "Li Jiang", "Xiaoyun Zhang", "Shaokun Zhang", "Jiale Liu", "Ahmed Hassan Awadallah", "Ryen W. White", "Doug Burger", "Chi Wang"]
url: "https://arxiv.org/abs/2308.08155"
published: 2023
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [autogen, multi-agent, conversation, microsoft, framework]
status: verified
---

# AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation

> **Source:** Microsoft Research · paper · [link](https://arxiv.org/abs/2308.08155) · retrieved 2026-07-12
> **Evidence grade:** A2 — original Microsoft Research arXiv preprint (v1 Aug 2023, v2 Oct 2023) with open-source framework release and empirical validation across multiple task domains; primary source.

## Why this matters
AutoGen is one of the two canonical open frameworks (alongside LangGraph) for building conversable multi-agent systems, and its "customizable, conversable agent" abstraction is the direct ancestor of the handoff/subagent patterns Pi-CEO's own fleet (CEO/Dev-Ops/subagents) already implements informally. It gives a peer-reviewable reference for why conversation-as-control-flow is a viable orchestration primitive.

## Key claims
- **Conversable agent abstraction.** Agents are defined as entities that can send/receive messages and take actions, and can be backed by an LLM, a human, a tool, or a combination of these — *§3*.
- **Customizable and composable roles.** Multiple agents can be composed to jointly accomplish tasks via automated chat, with each agent's behavior customizable per role (e.g. assistant, user-proxy, code-executor) — *§3.1*.
- **Unification of agent design paradigms.** AutoGen unifies multiple prior multi-agent design patterns (static vs. dynamic conversation, group chat, hierarchical delegation) under one conversation-programming interface — *§3.2-3.3*.
- **Human-in-the-loop as a first-class mode.** Human input can be injected into the agent conversation at configurable points rather than only at the start/end — *§3.1*.
- **Empirical validation across domains.** The framework is validated on math problem-solving, coding, question answering, operations research, online decision-making, and entertainment applications, showing consistent gains over single-agent baselines — *§4*.
- **Code-execution loop as control flow.** A common pattern is a user-proxy agent that executes code produced by an assistant agent and returns errors/results as the next conversational turn, forming an implicit plan-execute-observe loop — *§4.2*.

## Durable principles (the teaching)
1. Treat "agent" as a uniform interface (send/receive/act) regardless of whether it's an LLM, a human, or a tool — this is what makes heterogeneous swarms composable.
2. Conversation (message-passing) is a sufficient and flexible control-flow substrate for multi-agent coordination — no need for a separate orchestration DSL in simple cases.
3. Human-in-the-loop should be a configurable conversation participant, not a bolted-on approval gate.
4. Code-execution-as-tool-call plus automatic error feedback is a robust, general plan-execute-observe loop.

## Applicability
- **Fleet engineering (Pi-CEO/Pi-Dev-Ops)** — Validates the existing pattern of treating human founder approval, subagents, and tool-executors as interchangeable "conversable" participants in a shared message loop (e.g. draft_review HITL gates already used across CFO/CMO/CTO/CS skills).
- **Synthex** — Supports building AutoGen-style conversable pipelines for content generation where a drafting agent, a critique agent, and a human reviewer all participate in the same message thread rather than separate disconnected steps.

## Links & further reading
- [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation (arXiv:2308.08155)](https://arxiv.org/abs/2308.08155)
