---
type: wiki
updated: 2026-07-05
---

# Research: How Anthropic Engineers ACTUALLY Prompt Claude Code (2026-07-05)

Source: [[Sources/Completed/How Anthropic Engineers ACTUALLY Prompt Claude Code]] — Ray Amjad (YouTube, 2026-07-05), firsthand conversations with 20+ Anthropic employees at the Code with Claude event, Tokyo, the day after Fable 5 released.

## Core findings

1. **Four futures — no canonical internal workflow.** Anthropic employees all run different experiments (multi-agent stacks, Cowork, vanilla terminal). Nobody claims the perfect workflow. One shared best practice: the **reviewer agent must be different from the builder agent** to avoid bias.
2. **Central transcript vault.** All internal sessions flow into a central system for pattern analysis. Personal equivalent: set `cleanupPeriodDays` very high in `settings.json` (default 30 days silently deletes local transcripts).
3. **No spec frameworks.** None of the engineers interviewed use OpenSpec / SpecKit / BMAD. Actual flow: describe the feature + a few constraints → model interviews you → optional design mockup → plan mode → implement → code review at the end.
4. **Map vs territory.** An overly strict spec forces the agent down a wrong map when the real codebase deviates. Better: goal + hard constraints (e.g. rate limiting), let the model figure out the rest. Spec-first "often breaks in interaction with the real codebase."
5. **Raw Fable 5.** Author deleted CLAUDE.md, memory files, and skills on some projects; plain descriptions got ~95%-there implementations. Standing question: *do you still need the scaffolding you built 3–6 months ago?* Re-test periodically with the raw model.
6. **Verification environments are the highest-leverage investment.** Anthropic auto-verifies desktop-app changes via computer-use on cloud containers. Rule: for every change, ask *where does a user actually meet this change* (browser / API / terminal) and verify there — with recordings delivered to Slack. "They will pay dividends over the long term."
7. **Code-review loop beats upfront spec.** Fuzzy idea → build PR → `/code-review` (max effort for big features, medium for small) → fix → repeat 2–3 rounds. Catches more edge cases than any initial spec. Author's audit of past PRs: Codex reviews were useful; GrubTile/CodeRabbit "not really." Sometimes the review reveals the change is architecturally wrong → discard PR, re-prompt with an architectural fix.
8. **Loopify everything.** Standing loops: one finds issues (interacting with the app + rolling code reviews) and files them; another works the backlog into PRs (20–30 open at once), auto-merging in order of smallest blast radius (<500-line scope caps). Slack becomes the decision surface; the human's job shifts to building environments the loops run in.
9. **Junior vs senior gap = lived experience, not prompting.** Seniors aren't prompting differently; they're better at reading model output and spotting wrong conclusions / hidden assumptions. Juniors read the same output and think "checks out."
10. **Seed thinking.** Paste one high-signal insight as the *first* message of a *fresh* chat (a "Minecraft seed" for model state), then ask for 30–50 variations/implications. Saturates around 50–60k tokens — start a new chat rather than polluting an existing one. A curated **library of seeds/insights is exceptionally valuable**; ruthlessly unfollow low-signal sources.

## Delta vs our stack

- Already ours: verification environments (= `verify` skill + nexus headless-render checks), loops (= `/loop`, Night-Shift, Pi-Dev-Ops autogit), transcript analysis (= Fable-Prompt-Engineer distill over JSONL), builder≠reviewer (= [[opus-adversary]] doctrine), seed library (= [[source-ingest]] Sources/ substrate). The video independently validates the architecture.
- **Adopt**: check `cleanupPeriodDays` in settings.json — the distill pipeline depends on long transcript retention. Multi-round `/code-review` at high/max effort as the default pre-merge loop (2–3 rounds) rather than one pass.
- **Tension to hold**: finding 5 (raw Fable 5 beats heavy scaffolding) pressure-tests our ~118-skill substrate — same conclusion as the 2026-06-10 skills prune-pass in [[claude-fable-5-launch-2026-06-10]]. Periodically A/B a task with skills/CLAUDE.md removed.
- Cross-refs: [[prompting-claude-fable-5]], [[claude-code-guide]], [[research-agentic-os-critique-2026-05-14]].
