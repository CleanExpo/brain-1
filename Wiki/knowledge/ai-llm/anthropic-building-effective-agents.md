---
title: "Building Effective AI Agents"
slug: anthropic-building-effective-agents
domain: ai-llm
subtopic: agents
source_type: documentation
institution: "Anthropic"
authors: ["Erik Schluntz", "Barry Zhang"]
url: "https://www.anthropic.com/research/building-effective-agents"
published: 2024
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex, restoreassist]
tags: [agents, agentic-workflows, orchestrator-workers, evaluator-optimizer, engineering-guidance, anthropic]
status: verified
---

# Building Effective AI Agents

> **Source:** Anthropic · documentation/engineering guide · [link](https://www.anthropic.com/research/building-effective-agents) · retrieved 2026-07-12
> **Evidence grade:** B2 — authoritative first-party lab engineering document distilling Anthropic's own customer and internal agent-building experience; not peer-reviewed research but a primary practitioner source from the model vendor.

## Why this matters
This is Anthropic's canonical engineering guidance on when to use a workflow versus an agent, and it names the small set of composable patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer) that show up across nearly every fleet skill. It is the closest thing the industry has to an official "how to build agents with Claude" reference.

## Key claims
- **Workflows vs. agents is the central architectural fork.** Workflows orchestrate LLMs and tools through predefined code paths; agents let the LLM dynamically direct its own process and tool usage — *"Agents" section*.
- **Start simple; add agency only when needed.** Anthropic explicitly recommends finding the simplest solution first, and notes that the best answer is sometimes not to build an agentic system at all — *"Summary"*.
- **The augmented LLM is the base building block.** Retrieval, tools, and memory augment a single LLM call and underpin every more complex pattern described — *"Building blocks" section*.
- **Five named composable workflow patterns.** Prompt chaining, routing, parallelization (sectioning/voting), orchestrator-workers, and evaluator-optimizer are presented as the reusable units from which more complex systems are built — *"Workflows" section*.
- **Autonomous agents trade cost/latency for flexibility.** Full agents are recommended when flexibility and model-driven decision-making are needed at scale, but this comes with a latency/cost tradeoff that should be deliberately chosen — *"Agents" section*.
- **Best agent use cases share three traits.** High-value agent applications require both conversation and action, have clear success criteria, and enable feedback loops with meaningful human oversight — *"When to use agents"*.

## Durable principles (the teaching)
1. Agentic complexity is a dial, not a binary — reach for the least complex pattern (chaining, routing) before reaching for a fully autonomous agent loop.
2. A composable set of 5-6 workflow patterns covers the overwhelming majority of production LLM systems; most "agent frameworks" are just named combinations of these.
3. Human oversight and clear success criteria are load-bearing requirements for any agent given real autonomy, not optional nice-to-haves.
4. Cost/latency tradeoffs from added agency should be justified by measured task-performance gains, not assumed.

## Applicability
- **Fleet engineering** — Directly grounds the skill-design taxonomy already in use across the fleet (e.g. orchestrator/worker pairs like tier-orchestrator/tier-worker, evaluator-optimizer pairs like judge + execute-goal); a reference point for deciding whether a new capability needs a full agent loop or a simpler workflow skill.
- **RestoreAssist / Synthex** — Applicable to deciding whether report-generation, scope-building, or content-drafting features should be a fixed pipeline (workflow) versus a model-directed agent loop, based on whether success criteria are clear and feedback loops exist.

## Links & further reading
- [Building Effective AI Agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
