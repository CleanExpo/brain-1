---
type: wiki
source: "You're the Problem, Not Claude (6 Fixes to 10x Output) — Austin Marchese (YouTube rs2fFITXd6g, 2026-07-08)"
integrated: 2026-07-08
tags: [operator-discipline, prompting, verification, skills, workflow, plan-verify]
updated: 2026-07-08
---

# Operator Discipline — 6 Fixes to 10x Output

The bottleneck is the operator, not the model. Six behavioral fixes drawn from working with
hundreds of business owners. Complements the model-side guidance in [[prompting-claude-fable-5]]
and [[fable-unknowns-field-guide]] — this page is the **human-behavior layer** (attention, taste,
process discipline), a different angle from those prompt/unknowns pages.

## The six fixes

1. **Embrace your attention limits.** AI scales execution; you own judgment/taste/knowing-when-done.
   AM slot for complex work, PM slot for chill work. **Consolidate notifications** into one hub
   (Slack via webhooks, one channel per automation) to kill context-switching. Meet Claude where you
   are — remote file access from phone; **voice-first** (Wispr Flow / Hex) to avoid typing burnout.
2. **Quality over quantity.** Production is now free, so quality is the premium; every artifact
   helps or hurts your brand equity (no neutral). "AI time-travel" = get feedback *before* you ship.
   Three skills to build: **ask-the-board** (clone 4–5 public thought leaders as reviewers),
   **internal focus group** (clone the end-user/customer), **clone-your-manager** (from their blog/
   Slack/emails). Anthropic's growth lead reportedly does the last one.
3. **Stop prompting; start planning + verifying.** Be a **gardener, not a sculptor** — plan → let AI
   execute → let AI verify. Verification is the differentiator: *"Verification has had the most
   measurable impact on Claude's output quality internally — the highest single quality lever."*
   Three ways in: (a) one line in CLAUDE.md — *"Before returning work, verify it works and the task
   is complete; if you can't verify, fix and rerun"*; (b) wire up MCP servers so Claude checks
   against real-world data (`/mcp` to audit what's connected); (c) for non-technical work, the
   ask-the-board / focus-group skills.
4. **Stop treating everything like a nail** (Elon's 5-step framework): question every requirement →
   **delete** the step/process (if not adding back ~10%, you're not deleting enough) → simplify →
   **skill-driven augmentation** (do it manually with AI, then codify the repeat into a skill,
   improve it each run) → **skill-driven automation** (only automate what you've already systematized
   manually). Jumping straight to automate = building things you should have deleted.
5. **Bridge abstract to concrete.** Every new AI feature starts abstract; ground it immediately in
   your own work ("proof-based learning"). To learn loops, build a real loop; e.g. *"look at my past
   sessions, find tasks I've done multiple times that would benefit from a loop"* — insight: a loop
   *removes you as the trigger* (skill = what work happens; loop/schedule = when and who remembers).
6. **Ship good, not perfect.** "Perfect is the enemy of good." **Asymptotic improvement** — AI gets
   you ~80% fast but prompting rarely reaches the final 20% (and may regress). Apply 80/20: lean on
   AI for the good-enough 80% (20% of time); spend your 80% of effort taking the critical 20% from
   good→great. Not a contradiction with fix 2: the best builders *choose* what must be perfect. Cited:
   Pieter Levels — only 4 of 70+ launches ever made money (~95% fail), so ship and refine later.

## Why it matters to the estate

Independent external validation of doctrine we already run: plan→execute→verify is our closed-loop /
verification-environment stance; verification-as-top-lever matches [[research-anthropic-engineers-prompting-2026-07-05]];
the delete-before-automate ladder mirrors [[feedback-tight-code]] and our skill-authoring bar;
manual-then-systematize-then-automate is exactly our skill lifecycle. Portable adds: an
**ask-the-board / focus-group / clone-manager** review-skill trio (relates to our [[ceo-board]] and
[[pantheon]]); the one-line CLAUDE.md verify clause as a cheap universal guard; consolidate-agent-
output-to-one-hub (aligns with our edge-triggered Telegram alerting). Note it's partly a sponsor spot
for "Nexos AI" — ignore the ad, keep the fixes.

## Related

- [[prompting-claude-fable-5]]
- [[fable-unknowns-field-guide]]
- [[research-anthropic-engineers-prompting-2026-07-05]]
- [[building-great-agent-skills]]
- [[ceo-board]]
- [[prompt-loop-engineering-2026-06]]
