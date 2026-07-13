---
type: wiki
updated: 2026-07-14
creator: IndyDevDan
source_url: https://www.youtube.com/watch?v=D1BHGv4gB6c
---

# Fable 5: The First Model Agentic Engineers Don't Need (IndyDevDan)

**Why this matters:** IndyDevDan benchmarks Fable 5 against Opus and Sonnet by having Fable orchestrate 15 full-stack apps in sandboxes, and concludes the right buying metric is price per intelligent agent hour, not price per token. Fable is an orchestrator-class model that ~80% of engineers don't need — unless the spec is big enough, Opus does the job at half the price. Directly validates this estate's Max-first model ladder and ZTE north star.

## Context: the rug pull

- Fable 5 removed from Pro/Max/Team/Seed subscription plans effective June 23; on June 12 a federal export control order forced Anthropic to suspend both Fable 5 and Mythos 5 after a jailbreak finding.
- Controversial detail: Anthropic says the same jailbreak techniques work on GPT 5.5, yet only Fable/Mythos were pulled. Dan treats the suspension as temporary; the video ignores the drama and extracts durable technique.

## The benchmark: 15 sandboxes, 3 models, 5 specs

- One Fable 5 session orchestrated 15 agent sandboxes (exe.dev): 5x Fable, 5x Opus, 5x Sonnet, each running the same 5 specs, each planning, building, and hosting a live full-stack app at a public URL.
- Specs: Simon Willison LLM-price-index clone, Hacker News clone, scikit-learn model generator ("will SPY close up or down"), a docs-chat agent (agent built inside a full-stack app), and a multi-agent chat room with a micro-IDE (hardest task).
- Orchestrator session finished at 62% context (~600k tokens) with >1M input / ~2M total tokens across agents — "impossible without multi-agent orchestration."

## Observation 1 — Buy intelligent agent hours, not tokens

- Token spend: Sonnet $55, Opus $91, Fable $200. Token counts: Fable ~1M vs ~700k each for Opus/Sonnet. Fable does NOT do more with fewer tokens — per-token it loses outright.
- Where Fable wins: it completes end-to-end work ~20% faster. The metric that matters is **price per intelligent agent hour** — time is the scarce resource.
- The premium scales with the mission: "If you can cure cancer with a million Fable tokens, $10/M tokens is nothing. If you're centering a div, you're making a donation to Anthropic."
- On ~80% of the benchmark tasks, Opus and Sonnet did the job at a fraction of the price; Fable only separated on the hardest task (multi-agent chat room).

## Observation 2 — Fable is an orchestrator, not an intern

- Treat it as a principal engineer: it can do the work, but its highest value is delegation. Small ad-hoc prompts waste it entirely.
- Engineer progression ladder: base agent → better (prompt/context engineering) → more agents → specialized agents → orchestrate all previous levels.
- Anthropic's system card has a whole multi-agent section: scaling the same model to 3/5/10/async/unlimited sub-agents raises accuracy and usually lowers latency — "scale your compute, scale your impact." (Caveat: cross-agent token usage sometimes makes it slower and pricier; you still get the accuracy.)
- Tradeoff triangle: performance / speed / cost — Dan's north star sacrifices speed and cost for performance, but product-agent economics flip that fast.
- Dan's maxim: every model can be improved by adding another model (often the same model) that substitutes what the first was missing — more verifiers, more reviewers in the harness.

## Observation 3 — The first model most engineers don't need

- Sonnet delivers ~85-90% of the Fable result on most specs; Opus is nearly indistinguishable on 3 of 5 apps. Benchmark saturation (e.g. Toolathon first-pass rates) means routine full-stack work is saturated too.
- Qualifying test before paying for Fable: are you writing long, detailed plans (100/200/500+ lines, HTML specs with images, explicit validation/testing/review steps)? Can you envision the solution end-to-end and know what questions to ask? If not, Opus is enough — "don't waste money on compute you don't need."
- Run a model stack instead: state-of-the-art / workhorse / lightweight (the Cloudflare tokenomics pattern). Reserve the SOTA tier for the hardest, highest-value missions.

## How this changes his practice

- More planning, less reviewing — not laziness, but because the model adheres more closely to everything in the plan. The two constraints of agentic engineering remain planning and reviewing.
- Spec discipline is the lever: his templated spec format is rich HTML + images + structured document; the agent wrote all 15 specs from one detailed plan, then executed.
- "The more ambitious the instruction, the better the result" — push the model to its limit, find where it falls apart, then patch the gap in the harness with more compute (verifiers, reviewers).
- North star: ZTE (zero-touch engineering) — full trust in the agentic system so one prompt runs plan → build → test → review → document → production.

## Related

- [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]] — same creator; the planning/reviewing discipline this video builds on.
- [[prompting-claude-fable-5]] — spec-writing and prompting levers for Fable-class models.
- [[claude-fable-5-launch-2026-06-10]] — launch facts and pricing tier context.
- [[cmux-multi-agent-orchestration-2026-07-06]] — concrete multi-agent orchestration tooling for the pattern shown here.
