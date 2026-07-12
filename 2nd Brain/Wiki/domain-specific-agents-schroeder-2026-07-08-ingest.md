---
type: wiki
source: "The Future Is Domain-Specific Agents — Justin Schroeder (StandardAgents), AI Engineer talk https://www.youtube.com/watch?v=spNAUEgq_A8"
integrated: 2026-07-08
tags: [domain-specific-agents, composition-over-inheritance, multi-agent-orchestration, token-efficiency, small-models, architecture]
updated: 2026-07-08
---

# The Future Is Domain-Specific Agents

## Thesis
"Composition over inheritance" is the unlock for useful AI. A **Gmail agent** is fundamentally more powerful than a Gmail *skill*. Today everyone inflates one big general-purpose agent by stacking context (system prompt + tools + skills + MCP + message history — almost all of it is context) = **inheritance**. The alternative is **composition**: many small, isolated **domain-specific agents**, each a full agent (own system prompt, own tools, own loop, own message history), coordinated by a top-level agent that talks to them in plain English.

## Key facts & arguments
- **Agent definition (Schroeder's)**: deterministic software that harnesses the non-deterministic results of models toward an objective. The agent-vs-harness distinction is pedantic — treat them as the same.
- **Why everyone builds custom agents**: integration. Businesses want their data properly wired into AI. But robust agents are hard (agentic-loop orchestration, provider abstractions, durable execution, validations/stop conditions) — most DIY agents work as a demo and no further.
- **Why the fallbacks fall short**: MCP became a de-facto *tool-distribution* mechanism (on the MCP site, only the "tools" column is filled out across clients) — "tools are not enough" (you don't reach the moon by handing one person a lot of tools). Skills are just markdown documentation; using very many actually makes an agent *worse*.
- **Composition = biomimicry of Apollo**: teams of experts, each with narrow tools they're excellent at, coordinating in English. A coordinator asks the Gmail agent "get the last email from Debbie" — that message + system prompt + tools is the *entire* context that sub-agent needs.
- **Four advantages of domain-specific agents**:
  1. **Token efficiency** — StandardAgents regularly sees >80% efficiency per task (no full-conversation context needed for a targeted action).
  2. **Small models become practical** — DeepSeek V4 Flash vs Fable 5 is ~137× cheaper per task; a narrow agent with minimal context can run tiny/cheap or even non-language models (image/diffusion/SVG).
  3. **Strict capability limits** — a small agent *can't* do everything, so it only does what's explicitly approved. A controlled ecosystem vs everyone bypassing permissions on a big coding agent ("flying close to the sun"). Eases IT/security.
  4. **Scaling** — each agent is its own small execution environment → parallelize, run thousands of cloud instances, no geo-colocation or giant VPC.
- **Portability & composability** are what today's agents lack ("works on my machine"); domain agents can be squeezed up and shared, enabling an ecosystem.
- **Cost trend reversal (2026)**: intelligence is NOT getting cheaper. Tokens up ~29% adjusted-for-IQ, ~76% un-adjusted, just half-way through the year. Makes efficiency mandatory — and you can't put Fable in front of a customer unless LTV is huge, so domain agents are the path to customer-facing AI.
- **Ideal agent primitives**: model + system prompt; tool layer = functions / **prompts** (sub-LLM calls, e.g. call Nano Banana as a tool) / **whole sub-agents as tools**; **hooks** (mutate/side-effect — e.g. inject an artificial message telling the LLM the current time); **agent rules** (max turns/steps, validation requirements). Plus every agent needs its own **sandboxed file system** and **sandboxed code execution**.
- **Recursion**: sub-agents call sub-agents (Coordinator → Salesforce agent → Google Workspace agent + asset-gen agent; a legal-team agent → GDPR agent → OSHA agent) — each keeps a minimal context window.
- **Prediction**: H2 2026 = rapid uptick in domain-specific-agent talk/frameworks; **2027 = the year of multi-agent orchestration**. Cited Vercel's **Eve** framework as the first mainstream signal ("build a company brain, personal assistant, or domain-specific agent"). Caveat: these don't broadly exist publicly yet.

## Why it matters to the estate
Direct architectural challenge to our skill/MCP-heavy stack — argues that beyond a point, adding skills/context yields diminishing (even negative) returns, and that the durable move is *composition* into small domain agents. Strong support for a Nexus fleet of narrow, cheap, permission-scoped agents behind a coordinator (aligns with [[nexus-operating-model]] and quota-value model routing). The **>80% token efficiency** + **small-model routing** economics reinforce our cost-cap doctrine and the customer-facing-AI path. The "prompts-as-tools" and "sub-agents-as-tools" primitives, sandboxed FS + code exec per agent, and hooks-for-time-injection are concrete design inputs. Watch Vercel Eve as the framework candidate.

## Related
- [[nexus-operating-model]]
- [[building-great-agent-skills]]
- [[model-stack-glm-minimax-2026-06]]
- [[agent-saas-playbook]]
- [[budget-constraints]]
- [[docker-agentic-substrate-2026-06-30]]
