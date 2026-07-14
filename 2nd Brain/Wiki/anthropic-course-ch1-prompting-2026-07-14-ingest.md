---
type: wiki
updated: 2026-07-14
source_url: https://x.com/ajitcodes/status/2076501882319810994
---

# Anthropic Course Ch.1 — The Right Way to Prompt Claude

Why this matters: this is Anthropic's own playbook (Code with Claude session) for the two prompting situations that actually occur at work — debugging a legacy production prompt after a model migration, and building a new agentic use case from zero. The core stance: evals give rigor, hygiene gives the first uplift, tools give capability instructions can't, and old-model patches are the #1 silent regression source on newer models.

## Evals are the starting point, always

- Never judge a prompt change by vibes — run it against an eval suite so a change provably correlates with improvement.
- A migration regression has two causes: (1) the new model is capable but behaves differently → fix with prompting; (2) the model genuinely can't do it → no prompt will fix it. Evals distinguish the two.
- Minimum eval coverage — three case types:
  - **Control case**: unambiguous, should always pass (canary for breakage).
  - **Edge cases**: every previously seen failure becomes a test so it never slips back in.
  - **Capability boundaries**: model knows when to hand off to a human or flat refuse.
- Expect natural run-to-run variance; chase consistent failures, not single-run noise.
- Method: run eval v0 → list failure modes → target them **one at a time**, re-running evals after each change.

## General hygiene first (before targeting specific failures)

- Remove falsehoods: don't tell the bot it's a human.
- Remove copy-paste junk: website content pasted into prompts (hero-image references, cookie-banner text) is pure noise.
- Add structure with XML tags: separate role / general guidelines / policy / tone / data into distinct tagged sections instead of one big paragraph.
- Rule of thumb: **if a human reading the prompt can't tell guidelines from policy from data, the model can't either.**
- Structure cleanup alone measurably improved eval pass rate before any targeted fix.

## Output contract

- Define the output format explicitly at the end of the prompt (e.g. respond inside XML tags).
- The prompt isn't the only lever — enforce in the **harness** too: add a stop sequence on the closing XML tag in the API call.
- For complex/nested schemas (JSON), use structured outputs for programmatic guarantees.

## Failure mode 1 — withholding info (stale patch overfit)

- Bot refused to state a grandfathered customer's hotspot allowance (which was in its context) and deflected to a URL.
- Cause: a defensive patch written for an older model ("never give a customer the wrong plan details — point them to the URL"). Newer models follow instructions **better**, so old patches get overfitted into wrong behavior.
- Fix: replace the ban with a balanced instruction — grandfathered plans differ, but the customer data provided is the accurate source of truth.
- Lessons:
  - Hallucination's mirror problem: models can also **withhold** information they have. Test for both.
  - Version-control your prompt and record **why** each defensive patch was added, so it can be re-evaluated (and removed) on migration.

## Failure mode 2 — instructions don't add capability

- "Never give a vague answer; always calculate prorated amounts correctly" produced vague mental-math answers anyway.
- Telling a model a calculation is critical doesn't make it better at arithmetic. Give it a **tool** instead.
- Tool wiring = three parts: prompt instruction ("use calculate_proration for any calculation") + tool schema (what it does, when to use it) + implementation (the actual math).
- Pattern: let the model **reason** over the hard problem, and **tools execute** the parts that must be reliable.

## Failure mode 3 — one-sided incentives

- "Avoid escalating to a care specialist unless absolutely necessary — it costs ~$8 and counts against fast-resolution metrics" → bot tried to self-diagnose a billing error instead of escalating.
- The instruction gave only the cost of escalating, never the cost of NOT escalating (refund + lost customer trust) — and it directly conflicted with the eval's desired behavior.
- Fix: state **both sides of the trade-off**. Smarter models are increasingly good at making trade-offs themselves — but only if given both sides.
- Same instruction is followed very differently across model generations; audit incentive-style instructions on every migration.

## Building a new agent from scratch: prompt × model × harness

Case: retail staff-scheduling agent (8 employees, hard constraints, JSON schedule output). Because constraints are hard rules, grade with a **Python checker counting violations**, not an LLM judge. The ladder tried:

| Approach | Result |
|---|---|
| Sonnet 4.6, bare-bones clean prompt | All fail; burns tokens, doesn't check its work |
| Opus 4.7, same prompt | Still fails, but violations drop sharply — reasoning capability helps |
| Opus 4.7 + adaptive thinking (API change only) | Reliably compliant, but ~3x tokens and ~3x latency (~100s) |
| Sonnet 4.6 + better prompt (how to reason + "check your work before outputting") | 2/5 pass; fails by hitting max_tokens; raising the cap passes but costs even more tokens/latency |
| **Generate → Evaluate → Repair loop** | All pass, **lower** tokens and latency than the big-prompt routes |

- GER loop = three small independent prompts: generator drafts the schedule; LLM evaluator checks every rule and cites evidence per violation; repairer makes targeted fixes from that report.
- Splitting one monolith prompt into isolated, repeatable task prompts beat both bigger-model and bigger-prompt approaches on cost/latency.
- Bonus: soft constraints ("Harry doesn't like working with Sally", "add a third Wednesday shift") drop into the evaluator prompt at **runtime** — no backend checker changes per case.
- Also: always specify output structure (JSON schema) or you get downstream parsing errors.

## Wrap-up rules

- Hygiene (structure, honest role, no redundancy) gives an immediate uplift — revisit at any stage as prompts grow.
- Remove instructions that were patches for previous models' behavior; they cause regressions on better instruction-followers.
- Avoid long ban lists and one-sided "never do X" rules; give balanced trade-offs.
- Give tools for tasks that must be reliable; prompts for judgment, tools for execution.
- For agents: tune prompt, model choice, and harness (thinking mode, stop sequences, loops) together — the cheapest reliable answer was an agentic loop of simple prompts, not a bigger model or a longer prompt.

## Related

- [[prompting-claude-fable-5]]
- [[anthropic-prompting-course-notes-2026-07-14-ingest]]
- [[prompt-loop-engineering-2026-06]]
- [[research-anthropic-engineers-prompting-2026-07-05]]
