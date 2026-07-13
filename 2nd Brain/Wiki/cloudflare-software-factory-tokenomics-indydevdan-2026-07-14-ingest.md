---
type: wiki
updated: 2026-07-14
creator: IndyDevDan
source_url: https://www.youtube.com/watch?v=YG4t7aMY81c
---

# Cloudflare's AI Code Review Software Factory — S-Tier Tokenomics (IndyDevDan tier list)

## Why this matters

Cloudflare ran 130,000 AI code reviews across ~50k merge requests and 5,000 codebases in one month at ~$1 per review (mean AND median), completing in ~3 minutes — versus hours-to-days of human reviewer wait. IndyDevDan's first agentic-engineering tier list grades every element of the system (source: Ryan Skidmore's Cloudflare blog), giving a reusable rubric for building and judging any software factory. Final grade: A overall, S for tokenomics and system resilience.

## Tokenomics — the headline skill

- Tokenomics = use tokens → generate value → arbitrage that value for more than the tokens cost. Cloudflare: $1/review vs minutes-to-hours of engineer time = massive token arbitrage.
- 120B tokens total in the month; very high cache-read ratios are a key cost lever. Top-tier models consume ~51% of tokens but only ~46% of usage spend.
- Anti-pattern: "token maxing" — throwing Opus/SOTA at everything destroys the economics. Out-loop/AFK agentic work cannot run on top-tier models at scale (and subscription plans won't cover SDK usage — API economics matter).
- Corollary tradeoffs Dan flags: aggressive cost optimization is at odds with "spend to learn" and "always on" — both scored C. Optimizing tokenomics can slow paying down the learning debt of agentic engineering.

## Architecture: CI-native orchestration on opencode

- Journey: off-the-shelf review tools → too inflexible for their scale; naive "diff into a prompt" vibe coding → noisy, hallucinated, "consider adding error handling" junk. Real problems demand specialized, custom systems.
- Built a CI-native orchestration system around opencode — chosen because they already used it internally (use tools you know), it's open source (contribute upstream), and it has an SDK for programmatic sessions. Dan's rule: any agentic coding tool without programmatic access isn't legitimate.
- Up to 7 specialized reviewer sub-agents (security, performance, code quality, documentation, release management, internal engineering-codex compliance) under one coordinator/orchestrator agent. Many specialists always beat one generalist.
- Coordinator has a single custom tool, `spawn_reviewers`; sub-agents return structured XML with severity classification; coordinator fuses results (fusion/concatenation prompt), dedupes, filters speculative issues/nitpicks/false positives, and — when unsure — reads source directly to verify before posting one structured review comment. Some tokens are worth spending on verification.
- Composable plugin architecture: entry point delegates all config to plugins; each plugin implements three lifecycle hooks (bootstrap → configure → post-configure), assembling a JSON config into the harness. "Agents + code" beats agents alone or code alone — code manages the non-determinism of agents; plugins keep 5,000 repos customizable.

## Risk-tiered compute — spend by blast radius

- Don't send the dream team to review a typo. Trivial (<10 lines, <20 files): coordinator + 1 generalist reviewer. Light (<100 lines): coordinator + code quality + docs + 1 more. Full pipeline (>100 lines or >50 files): all specialists.
- Context engineering: diffs saved to patch files; each sub-reviewer reads only the patch relevant to its domain plus a shared context file — duplicating full MR context to all 7 agents would 7x token cost. Lockfiles/minified files excluded so agents never read them and blow the cost curve.
- Model stack (three tiers): SOTA / standard workhorse / lightweight (e.g. Kimi K2.5 on the light tier). Assign model by task complexity, not by default.

## Resilience (S tier) and observability

- Sub-agents stream output as JSONL, not JSON: file is always valid mid-stream, immediately readable/actionable. They act on `step-finish` events to track cost, catch errors, and retry when finish-reason "length" signals a max-token cutoff. One-shot systems that assume 100% success are vibe coding, not engineering.
- Per-task timeouts, overall retry budget, error classification (is this failure model-caused → fall back down the model stack, or not → don't bother swapping models), coordinator-level fallbacks, and a CI job that refreshes model-provider config so they can flip providers (Anthropic/Google/OpenRouter) during outages or rate limits.
- Incremental re-review: on new commits the coordinator receives the previous review's full context — never restarts from scratch.
- Observability via Braintrust distributed tracing; per-agent value attribution: 8,000 critical issues found overall — code quality agent found ~6K, security ~400 (highest critical proportion). Know which agent is paying the bills; if you don't measure agents, you can't improve them.

## Human interaction design

- Bias toward approval: a warning in an otherwise-clean MR gets approved-with-comments, not hard-blocked. Escape hatch: a human commenting "break glass" forces approval regardless of AI findings — the AI never becomes the bottleneck.
- Feedback loop: dev replies "won't fix"/"acknowledge" → finding resolved; "disagree" → coordinator reads the argument and either resolves or argues back. Treat the intelligence as intelligent; model diversity gives different opinions on the same code.
- DX: one CI component include (GitLab), customize via agents.md, run locally with /full-review in the opencode TUI. Dan's critique: agents.md conflates this pipeline's config with instructions for every agent in the repo; they mitigate agents.md rot with a dedicated agent that flags MRs whose architectural changes didn't update the AI instructions — but that's manual policing, so self-improving scored F.

## The tier-list rubric (reusable for any software factory)

- S: tokenomics, system resilience. A: agents+code pipeline, extensible factory (plugins), context engineering, prompt engineering, agent specialization, model flexibility, agent observability. B: multi-agent orchestration (simple fan-out/delegation, nothing novel — the tiering of teams is the novelty), harness engineering, DX. C: custom tools (one mega-tool kicking off a whole program — should be code or split into real tools), human-out-the-loop, always-on, spend-to-learn. F: self-improving.
- Prompt engineering A for two techniques: (1) tightly scoped role prompts that state what to IGNORE as well as what to find (no syntax nitpicks — care about runtime, security, function), (2) structured XML output with severity classification.
- Everything reduces to the core four: context, model, prompt, tools. Reduce & delegate (specialization + orchestration) is the context-window management play.
- ZTE (zero-touch engineering) = the North Star above S: systems trusted enough that one prompt ships to production. Nobody — including Cloudflare — is there yet; this is "phase 3" beyond current trust-building phase 2. The remaining constraint in the age of agents is planning and review, i.e. us — push yourself out of the loop.

## Lessons for our own factory

- Grade review agents on critical-issues-found per dollar; approval-with-comments as default, hard-block only on genuine production risk, always with a break-glass override.
- Adopt: risk-tiered agent deployment, domain-scoped patch context, JSONL streaming with step-finish triggers, model-tier stack with fallback chains, per-agent value attribution.
- Avoid: one monolithic custom tool, agents.md as a dumping ground, assuming one-shot success, defaulting everything to the top model.

Related: [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]] (same creator's framework), [[agentic-engineering-harness-2026-05-21]] (own-your-harness principle), [[cmux-multi-agent-orchestration-2026-07-06]] (orchestration patterns), [[model-stack-glm-minimax-2026-06]] (tiered model stacks).
