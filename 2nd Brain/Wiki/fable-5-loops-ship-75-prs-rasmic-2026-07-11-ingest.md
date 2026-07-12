---
type: wiki
source: "I shipped sooo much with Fable 5, here's my workflow — Ras Mic (YouTube: https://www.youtube.com/watch?v=Ju81iK_5OD8, pub 2026-07-10)"
integrated: 2026-07-11
tags: [fable-5, loops, computer-use, cloud-agent, code-review, greptile, linear, verification-loop, autonomous-shipping]
updated: 2026-07-11
---

# Fable 5 — The Two-Loop "Master Loop" That Shipped 75 PRs (Ras Mic)

**Tier 3** — creator workflow demo, not a citable benchmark. The 75-PRs-in-a-couple-of-days
figure is Ras Mic's own claim (building his product "Pluto"). Distilled because the *loop
architecture* is directly transferable and mirrors the estate's own compound-development doctrine.

## Thesis

One "master loop" that is really **two nested loops** lets him "go to bed with a defined loop and
wake up with a finished PR ready to ship." Fable 5 is what makes it reliable — on the code-review
score it lands 4/5 or 5/5 almost every time, where GPT-5.5 / Opus 4.8 often land 3–4/5. The loop
only works because **every exit condition is easy to check, easy to identify, easy to state.**

## The stack

- **Linear** = single source of truth for feature requests + bug reports. A good ticket carries
  summary, steps to reproduce, **expected behavior, actual behavior**, impact analysis, suggested
  next steps. The expected-vs-actual pair is what gives the loop its verifiable success state.
- **MCP** assigns the ticket to a **cloud agent** — Cursor Cloud or Devin. Cloud (not local) is
  mandatory because the agent needs **full desktop/computer access** to reproduce, fix, test, and
  screen-record — and to not fry the local machine. (He built a home mini-PC "cloud" for this.)
- **Framer Agent** for anything design-heavy — coding agents (Claude Code, Cursor, Codex) are weak
  at design; Framer clones a site + generates a reusable design system from a single screenshot
  prompt. (Sponsor plug, but a real slot in his pipeline.)
- **GitHub** = PRs. **Greptile** ("GPile") = code-review agent that posts a **confidence score /5**
  and exposes a `/gp loop` skill.

## Loop 1 — Build & verify via computer use (ground-truth = a video)

1. Cloud agent picks up the Linear ticket, plans, writes code.
2. It then uses **computer use** on its cloud desktop to actually run the app and exercise the fix.
3. It **records a video** of the test.
4. Evaluation = the desired state written in the ticket (expected vs actual). The agent *sees*
   success or failure via computer use — e.g. it can watch that streaming text appears token-by-token
   instead of all at once, or that a permission was auto-allowed.
5. Fail → hand back to the agent → rewrite → re-test → repeat **until a video exists proving the
   desired state was achieved.** Prompt shape: *"Do not stop until you have a successful run and a
   recording to show me."*

The video is both the loop's exit signal and the artifact embedded in the PR for human review.

## Loop 2 — Code-review score loop (`/gp loop`, exit = 5/5)

1. Agent pushes to GitHub, opens a PR with the Loop-1 success video embedded.
2. **Greptile** reviews and returns a confidence score /5.
3. **`/gp loop` skill**: wait for the review; if score < 5/5, read the review comments, address them,
   push to the PR again, wait for a fresh review. Refine → push → re-review until **5/5**.
4. 5/5 → ready for human review.

## Where the human stays in the loop

Two touch points only: **writing the ticket** (describing the feature/bug well) and the **final PR
review** — watch the video, skim function signatures, *not* every line of code. Two natural stop
gates protect against slop: a hallucinated/bad Loop-1 recording halts there; anything under 5/5
never merges.

## The transferable meta-lesson (the real payload)

**Build the loop by hand first, then codify it into a skill.** Before turning this into his skill
("testing Pluto PRs") he manually walked every step: write description → wire the MCP tool → agent
picks it up → *"test via computer use, send me a recording of a successful run, keep building until
it's successful"* → then the PR / Greptile / `/gp loop` half. Only after proving each step manually
did he freeze it into a skill.

A loop is only safe (won't burn tokens/subscriptions in an infinite spin) when its **evaluation is
clear-cut**. Here that is engineered two ways at once: (a) the desired state is written into the
Linear ticket, and (b) **computer-use video is the ground-truth check** — the agent can literally
observe whether it succeeded, not merely assert it.

## Why it matters to the estate

Independent external confirmation of the estate's own harness doctrine — see
[[agentic-engineering-harness-2026-05-21]] and the compound-development-loop skill. Two upgrades
worth stealing:

- **Computer-use video as the eval signal.** Our loops verify via tests/`/code-review`; Ras Mic adds
  a recorded computer-use run as ground truth for UI/behavioural fixes that unit tests miss. Pairs
  with our existing computer-use direction in [[deepmind-computer]].
- **Score-gated review loop until 5/5** maps directly onto our Greptile/[[merge-gate]] and
  multi-round `/code-review` practice already validated in
  [[research-anthropic-engineers-prompting-2026-07-05]] ("loopify everything", multi-round review
  over upfront specs). The "build the loop manually before codifying to a skill" rule is the same
  said-it-twice discipline behind our own skill-forging.

Fable 5's role is specifically **reliability of the review score** — the thing that lets Loop 2
terminate quickly. Consistent with the "specialist for the hard part, not the daily driver" verdict
in [[fable-5-one-prompt-builds-puru-2026-07-08-ingest]] and [[fable-5-three-use-cases-kochel-2026-07-03]].

## Related

- [[agentic-engineering-harness-2026-05-21]]
- [[research-anthropic-engineers-prompting-2026-07-05]]
- [[ai-system-design-overview-rasmic-2026-07-08-ingest]] — Ras Mic's companion system-design walkthrough (same product, Pluto)
- [[deepmind-computer]]
- [[merge-gate]]
- [[prompting-claude-fable-5]]
