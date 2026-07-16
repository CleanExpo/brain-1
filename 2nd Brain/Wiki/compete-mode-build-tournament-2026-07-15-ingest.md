---
type: wiki
updated: 2026-07-15
source: Sources/Completed/Anthropic Engineers Are Using A New Claude Code Prompting Trick...
---

# Compete-Mode Build Tournament (Angela Jiang via Dream Labs, 2026-07-15)

## Why this matters

Angela Jiang (head of product, Anthropic) described a "compete mode" prompting pattern in Anthropic's engineer round table: instead of one-shotting an artifact, spin up multiple isolated sub-agents that each build the FULL artifact, blind-judge the results, and ship a revised champion. Dream Labs tested it live against a one-shot control on an identical landing-page brief; the tournament output was visibly better. The estate already has `output-tournament` for creative *variants* (copy, taglines, directions) — this source is the missing sibling: tournaments for *built artifacts* (pages, components, small apps).

## The pattern (as tested)

- **Controller prompt**: "You are a tournament controller… Spawn the isolated contestants and blind judge and complete the page without asking me for creative direction. Do not design the initial page yourself. Preserve contestant isolation and blind judging throughout."
- **Contestants**: three sub-agents on the SAME model, identical business brief + constraints + output requirements, but distinct personas — **Operator**, **Strategist**, **Skeptic**. Isolation rules: none can see the others' work.
- **Blind judge**: a non-biased judge agent scores each build against pre-declared criteria, without knowing which persona produced which.
- **Champion revision** (the real alpha): the winner is NOT shipped as-is. The judge's feedback plus the strongest elements of the losing builds are grafted into the champion — "get that score from 93 to 98".

## Test results

- Scores: Operator 91, Strategist 93 (winner), Skeptic 92 — the spread was small; the quality delta comes from the revision round, not raw ranking.
- Winner vs control: correct text/contrast choices, favicon, interactive header demo, tighter copy ("a lot less waffle"), more graphical sections. Control was decent but had contrast bugs, clunky interactions, texty paragraphs.
- Costs: materially more wall-clock and tokens than one-shot. Verdict: reserve for meaningful/high-stakes artifacts.
- Dream Labs strategy ranking from prior tests: loops (Boris Cherny) > context supercharging > omnipresent setup > **tournament (4th, ~90/100)**. Expect diminishing returns as base models improve.

## Estate mapping

- `output-tournament` covers creative variants and explicitly excludes builds; the Workflow tool's judge-panel and worktree-isolation primitives make a build-grade tournament directly executable (contestants in isolated git worktrees, blind judge, champion revision).
- [[fable5-one-prompt-business-2026-07-14-ingest]] used the same shape at phase level (idea tournament with advocate/skeptic + fresh judges).
- [[research-anthropic-engineers-prompting-2026-07-05]] — builder≠reviewer doctrine is the same principle (generation never self-grades).
- Persona diversity (operator/strategist/skeptic) beats N identical contestants — perspective-diverse generation, matching the estate's perspective-diverse verify doctrine.

## Related

- [[persistent-subagents]] — contestants are disposable forks; the judge can be a warm named specialist.
