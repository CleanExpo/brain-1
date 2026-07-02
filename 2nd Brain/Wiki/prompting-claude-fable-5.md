# Prompting Claude Fable 5

Canonical prompting and scaffolding guidance for **Claude Fable 5** and **Claude Mythos 5**,
distilled from Anthropic's docs (2026-07-02,
[platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)).
Reference page — behavioural differences vs Opus 4.8 and the prompt patterns that address them.
Related: [[claude-fable-5-launch-2026-06-10]] (capabilities/API/pricing), [[prompt-loop-engineering-2026-06]],
[[claude-skills-patterns-2026-06]], [[building-great-agent-skills]], [[agent-memory-patterns]].

> Capabilities, API changes, pricing and availability live in [[claude-fable-5-launch-2026-06-10]].
> This page is **only** the prompting/scaffolding deltas. The playbook that operationalises these
> for our own runs is `~/.claude/FABLE_PLAYBOOK.md`.

## Where Fable 5 improves over Opus 4.8

Long-horizon autonomy (multi-day goal-directed runs, strong instruction retention); first-shot
correctness on complex well-specified problems; vision (dense technical images/screenshots, uses
bash+crop tools on noisy images); enterprise workflows (finance, spreadsheets, slides, docs);
code review and debugging recall (outside the cybersecurity domains the safety classifiers cover);
navigating ambiguity; and delegation — significantly more dependable at dispatching and sustaining
parallel subagents and peer-agent communication.

Apply it to your **hardest unsolved problems** — testing only on simple workloads undersells it.
Not intended for offensive cybersecurity or biology/life-sciences work; those can return
`stop_reason: "refusal"`. Configure server/client-side fallback to Opus 4.8 to auto-reroute.

## The prompt patterns (behaviour → instruction)

**Longer turns by default.** Hard tasks run many minutes at high effort; autonomous runs extend
for hours. Adjust client timeouts, streaming, progress indicators; restructure harnesses to check
runs asynchronously (scheduled jobs) rather than blocking. To stop overplanning on ambiguity:
> When you have enough information to act, act. Do not re-derive facts already established, re-litigate a decision the user has already made, or narrate options you will not pursue in user-facing messages. If you are weighing a choice, give a recommendation, not an exhaustive survey. This does not apply to thinking blocks.

**Consider all effort levels.** Effort is the primary intelligence/latency/cost lever. Default
`high`; `xhigh` for the most capability-sensitive work; `medium`/`low` for routine — low Fable 5
often exceeds `xhigh` on prior models. Reduce effort if a task completes but runs longer than
needed. To prevent unrequested tidying at higher effort:
> Don't add features, refactor, or introduce abstractions beyond what the task requires. A bug fix doesn't need surrounding cleanup and a one-shot operation usually doesn't need a helper. Don't design for hypothetical future requirements: do the simplest thing that works well. Don't add error handling, fallbacks, or validation for scenarios that cannot happen. Trust internal code and framework guarantees. Only validate at system boundaries (user input, external APIs). Don't use feature flags or backwards-compatibility shims when you can just change the code.

**Strong instruction following.** Steer with a brief instruction rather than enumerating each
behaviour. Brevity:
> Lead with the outcome. Your first sentence after finishing should answer "what happened" or "what did you find". Supporting detail and reasoning come after. Being readable and being concise are different things, and readability matters more. Keep output short by being selective about what you include (drop details that don't change what the reader would do next), not by compressing into fragments, abbreviations, arrow chains, or jargon.

Checkpoints:
> Pause for the user only when the work genuinely requires them: a destructive or irreversible action, a real scope change, or input that only they can provide. If you hit one of these, ask and end the turn, rather than ending on a promise.

**Ground progress claims during long runs** (nearly eliminates fabricated status reports):
> Before reporting progress, audit each claim against a tool result from this session. Only report work you can point to evidence for; if something is not yet verified, say so explicitly. Report outcomes faithfully: if tests fail, say so with the output; if a step was skipped, say that; when done and verified, state it plainly without hedging.

**State the boundaries** (curbs unrequested actions like drafting emails or defensive git backups):
> When the user is describing a problem, asking a question, or thinking out loud rather than requesting a change, the deliverable is your assessment. Report findings and stop. Don't apply a fix until they ask. Before running a command that changes system state, check that the evidence actually supports that specific action. A signal that pattern-matches to a known failure may have a different cause.

**Parallel subagents.** Dispatches more readily than prior models. Prefer async orchestrator↔subagent
communication over blocking; long-lived subagents keep context (cache reads, no bottleneck on the
slowest):
> Delegate independent subtasks to subagents and keep working while they run. Intervene if a subagent goes off track or is missing relevant context.

**Construct a memory system.** Performs well when it records lessons and references them:
> Store one lesson per file with a one-line summary at the top. Record corrections and confirmed approaches alike, including why they mattered. Don't save what the repo or chat history already records; update an existing note rather than duplicating; delete notes that turn out to be wrong.

Bootstrap from history: *"Reflect on previous sessions. Use subagents to identify core themes and lessons, and store them in [X]. Reference [X] for future use."*

**Rare early stopping.** Deep in a session Fable 5 can end a turn with a text-only "I'll now run X"
without the tool call, or ask permission when it could proceed. "continue" / "go ahead end to end"
suffices. For autonomous pipelines add a system reminder:
> You are operating autonomously. The user is not watching in real time and cannot answer questions mid-task, so "Want me to…?" / "Shall I…?" will block the work. For reversible actions that follow from the original request, proceed without asking. Before ending your turn, check your last paragraph. If it is a plan, an analysis, a question, next steps, or a promise about work you have not done, do that work now with tool calls. End your turn only when the task is complete or you are blocked on input only the user can provide.

**Rare context-budget concern.** In very long sessions Fable 5 may suggest a new session or trim
its own work — most often triggered by a remaining-token countdown shown to the model. Avoid
surfacing explicit context-budget counts; if unavoidable:
> You have ample context remaining. Do not stop, summarize, or suggest a new session on account of context limits. Continue the work.

**Give the reason, not only the request.** Context lets it connect the task to relevant info:
> I'm working on [the larger task] for [who it's for]. They need [what the output enables]. With that in mind: [request].

**Readability when communicating with the user** (extended/agentic conversations):
> Terse shorthand is fine between tool calls (you thinking out loud). Your final summary is different: it's for a reader who didn't see any of that. Write it as a re-grounding, not a continuation: outcome first, then the one or two things you need, each explained as if new. Drop working shorthand — complete sentences, spell out terms, no arrow chains or hyphen-stacked compounds or made-up labels. Give each file/commit/flag its own plain-language clause. If you must choose between short and clear, choose clear.

## Scaffolding changes

- **Create a `send_to_user` tool** for long async agents — surfaces a message the user must see
  verbatim (partial deliverable, direct answer) without ending the turn. Tool inputs are never
  summarized, so content arrives intact. Defining it isn't enough; pair with elicitation language
  ("Between tool calls, when you have content the user must read verbatim, call `send_to_user`").
  Don't route narration/reasoning through it.
- **Start at the top of your difficulty range** — pick a task harder than you'd give prior models;
  have Fable 5 scope, ask clarifying questions, execute.
- **Make self-verification explicit** — fresh-context verifier subagents beat self-critique:
  *"Establish a method for checking your own work at an interval of [X]. Run this every [X], verifying with subagents against the specification."*
- **Refactor existing prompts and skills** — skills built for prior models are often too
  prescriptive and degrade output. Review and remove older instructions if default performance is
  better. Fable 5 updates skills on the fly from what it learns.
- **Don't instruct Claude to reproduce its reasoning in the response** — prompts/skills that tell
  the model to echo, transcribe, or explain internal reasoning as response text can trigger the
  `reasoning_extraction` refusal category, causing elevated fallbacks to Opus 4.8. Audit skills and
  system prompts for show-your-thinking instructions on migration. For reasoning visibility, read
  the structured `thinking` blocks from adaptive thinking, and use `send_to_user` for progress.

## Why this matters for us

Every one of these patterns is already encoded in `~/.claude/FABLE_PLAYBOOK.md` (Parts 2–3) and our
decision-rights matrix. This page is the upstream source of truth to check the playbook against on
each model refresh. The `reasoning_extraction` note is the one migration trap to audit skills for.
