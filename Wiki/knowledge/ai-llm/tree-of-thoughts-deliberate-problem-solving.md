---
title: "Tree of Thoughts: Deliberate Problem Solving with Large Language Models"
slug: tree-of-thoughts-deliberate-problem-solving
domain: ai-llm
subtopic: agents
source_type: paper
institution: "Princeton University / Google DeepMind"
authors: ["Shunyu Yao", "Dian Yu", "Jeffrey Zhao", "Izhak Shafran", "Thomas L. Griffiths", "Yuan Cao", "Karthik Narasimhan"]
url: "https://arxiv.org/abs/2305.10601"
published: 2023
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [agents, tree-search, planning, deliberate-reasoning, backtracking, self-evaluation]
status: verified
---

# Tree of Thoughts: Deliberate Problem Solving with Large Language Models

> **Source:** Princeton NLP / Google DeepMind · paper · [link](https://arxiv.org/abs/2305.10601) · retrieved 2026-07-12
> **Evidence grade:** A1 — seminal arXiv preprint, peer-reviewed and published at NeurIPS 2023; standard reference for search-based LLM reasoning and planning.

## Why this matters
Tree of Thoughts (ToT) generalizes Chain-of-Thought from a single linear reasoning path to an explicit search over multiple candidate "thoughts," with self-evaluation and backtracking. It is the seminal reference for giving an agent lookahead and the ability to abandon a bad reasoning branch — directly relevant to planning steps inside multi-step fleet agents.

## Key claims
- **Thoughts as searchable units.** ToT frames problem solving as search over a tree whose nodes are coherent intermediate "thoughts" (text units), rather than single tokens — *§1 (Introduction), §3*.
- **Exploration plus backtracking.** The framework lets the model generate multiple next-step candidates, self-evaluate their promise, and backtrack when a branch stalls, instead of committing irrevocably to the first left-to-right decoding path — *§3*.
- **Large gains on tasks needing lookahead.** On the "Game of 24" arithmetic-planning task, ToT reaches 74% success versus 4% for standard chain-of-thought prompting with GPT-4 — *§4.1*.
- **Generalizes Chain-of-Thought.** ToT is explicitly presented as a superset/generalization of CoT prompting, unifying single-path and multi-path deliberate reasoning under one framework — *§1, §3*.
- **Task-general framework.** Demonstrated across Game of 24, Creative Writing, and Mini Crosswords — tasks chosen specifically because they require exploration or strategic lookahead that pure left-to-right decoding struggles with — *§4*.

## Durable principles (the teaching)
1. Not all reasoning problems are well served by a single linear chain — some need explicit branching, comparison, and pruning.
2. Self-evaluation of intermediate states (not just final answers) is what makes search over "thoughts" tractable.
3. Backtracking is a first-class capability an agent should have, not a failure mode to avoid.
4. Search-based reasoning trades additional inference cost (more LLM calls) for solution quality on tasks with combinatorial structure.

## Key quotes (fair use — short)
> "ToT allows LMs to perform deliberate decision making by considering multiple different reasoning paths and self-evaluating choices to decide the next course of action." — Abstract/§1

## Applicability
- **Fleet engineering** — Informs any planner/orchestrator skill (e.g. multi-agent planning, forward-planner) where the agent should generate and score several candidate next-steps before committing, and should be able to discard a branch rather than pushing forward on a bad plan.
- **RestoreAssist / Synthex** — Useful for scope-generation or equipment-sizing logic where multiple candidate configurations exist and the system should evaluate/compare branches (e.g. drying plans, equipment mixes) rather than accept the first generated candidate.

## Links & further reading
- [arXiv abstract page](https://arxiv.org/abs/2305.10601)
- [Reference implementation (GitHub)](https://github.com/princeton-nlp/tree-of-thought-llm)
