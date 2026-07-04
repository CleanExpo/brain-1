# Fable 5 — Three High-Leverage Use Cases Before It Goes Usage-Based

Study note distilled from Sean Kochel, *"Fable 5 Disappears In 5 Days — Do These 3 Things First"*
([YouTube](https://www.youtube.com/watch?v=1Ynhg4673P4), pub 2026-07-03). **Tier 3** — creator
opinion/context, not a citable source. Source clipping archived at
`Sources/Completed/Fable 5 Disappears In 5 Days — Do These 3 Things First.md`.
Related: [[prompting-claude-fable-5]], `~/.claude/FABLE_PLAYBOOK.md`.

> Framing: Fable 5 is only in the Max plan for a few more days (creator recorded July 2, expects
> cutoff ~July 7–9, then usage-based/expensive). His thesis: don't burn it on throwaway one-shot
> designs — spend the window on three durable, compounding uses.

## The core claim about Fable 5 vs Opus

Fable 5 is markedly better than Opus at **understanding context and intent** — seeing the *goal*
through the details and carrying it to completion. Opus tends to optimise the big-picture process
but miss the small, load-bearing edge cases; it repeatedly produces "duct-tape band-aid" fixes that
re-introduce a bug in a slightly different form (hence commit sprawl). Fable is the one that finds
the "needle in the haystack" detail the whole system hinges on.

## Use case 1 — Improve your daily-driver skills (skill audit)

Point Fable at the skills/plugins you use every day (not just throwaway projects) and have it audit
them. In his example, a "skill audit skill" (meta) reviewed his go-to-market skill library.
Findings that Opus had missed across repeated audits:
- **Seams between phases** — inputs you invest in (brand voice, customer language, design specifics)
  are not being translated downstream to later phases.
- **Missing handoff/adapter steps** — pasting raw context into a design tool (Claude design, Stitch,
  Figma, Pencil.dev) fails; each needs its own adapter to reformat a plan into the shape that tool
  wants. Build little adapters as a convention.
- Copy comes out competent but nothing pushes it to a "wow factor" landing page.

Takeaway: `/model fable` (Fable doesn't show in the dropdown by default), give an open-ended
"find general areas of improvement" prompt, answer its grounding questions, let it run. You can then
implement the fixes with Opus subagents and Fable as orchestrator.

## Use case 2 — Audit existing projects (root-cause, not patch)

Use a "zoom out and think" command when you keep hitting the same class of bug. Instead of patching
a specific symptom, Fable reads the whole project, web-searches modern best practices for the domain,
and diagnoses at the **system level**.

His worked example: a mobile app's home-grown agent loop kept breaking. Root cause Opus entirely
missed across many debugging sessions — **the server-side loop was stateless while the conversation
was not**; state lived only client-side. The real fix: a **checkpointer that persists state on the
server**, so an interrupt + user reply just continues execution with full prior context. The client
should only render; it was doing too much orchestration.

Workflow he uses: let Fable diagnose and write the specs (`openspec propose` to create specs to fix
1/2/3), then hand implementation to a lesser model (Opus) — *"make sure the plan carries forward
motivational intent and all critical details of what needs to be implemented and why."*

## Use case 3 — Research + build net-new features (and knowledge work)

Fable is strong at absorbing lots of context from different places (background knowledge, goals,
old notes, feature ideas), understanding the intent, then going out and researching and marrying the
two. He rejects the "Fable is bad at knowledge work" claim.

Head-to-head test he ran: same context, same command to plan a server-side streaming feature
(stream tokens + stream server events to the frontend). The only difference — one run was forbidden
from reading past chats. He then had Fable critique the other run. Categorised failures of the
weaker run as **"dangerously wrong"**:
- About to **re-introduce a class of bugs already fixed** (wrong event-emission approach).
- Interrupt/pause handling planned **backwards**.
- **Factually incorrect** about what Supabase can/can't do (fixable by pointing at Context7 / docs,
  but Fable resolved it unprompted because it "knows it needs to").
- Structural issues — misidentified the most authoritative piece of the system.
- Didn't explore other relevant parts of the codebase.

## Operating pattern to steal

Fable as the **auditor/orchestrator/spec-writer**; Opus (or lesser models) as the **implementer**.
Slow down on spec processes for complex/agentic work — cover all the bases before building. The
compounding wins are: (1) locking in your reusable skills, (2) root-causing existing systems,
(3) planning ambitious features you'd otherwise avoid.
