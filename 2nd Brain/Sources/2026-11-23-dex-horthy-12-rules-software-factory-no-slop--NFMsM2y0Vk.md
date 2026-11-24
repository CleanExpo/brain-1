---
type: source
title: "12 Rules for a Software Factory That Doesn't Ship Slop"
speaker: Dex Horthy (Factory, formerly HumanLayer)
channel: AI Engineer
url: https://www.youtube.com/watch?v=-NFMsM2y0Vk
published: 2026-11-23
length: "20:24"
captured: 2026-11-25
capture_method: YouTube page metadata and the YouTube transcript panel (auto captions), read in the built-in browser. Filler words removed; otherwise as captioned, including caption errors.
related: ["[[anti-slop-software-factory-2026-11-23]]"]
---

# 12 Rules for a Software Factory That Doesn't Ship Slop

**Description (from YouTube):** The best model scores about 16% on Slop Code Bench, a new benchmark for how well agents evolve a code base over time. Dex Horthy uses that data to argue that software factories aren't new: they are good engineering with agents doing the building. He lays out 12 practices, from forward and back pressure to planning, visual alignment, lint rules against slop and a unified forge. Then he launches the Anti-Slop Manifesto and makes the case that reviewing work still matters.

- Manifesto: https://slopmanifesto.com
- Speaker: https://x.com/dexhorthy, https://factory.ai

## Chapters

- 0:00 12 factor factories and the war on slop
- 0:57 Slop Code Bench: the best model scores 16%
- 1:42 Software factories are just good engineering
- 4:01 Forward pressure and back pressure
- 5:31 12 practices for software factories
- 6:16 Know your enemy: models don't maintain code
- 9:20 Plan before you build
- 10:50 Align visually and let agents test
- 11:35 Fight slop with lint rules
- 12:20 Feature flags, evals and a unified forge
- 13:05 What you can't buy
- 14:39 The Anti-Slop Manifesto
- 18:24 Why reviewing still matters

## Transcript (auto captions, condensed by chapter)

**0:12 Intro.** Dex, formerly CEO and co-founder of HumanLayer (multiplayer coding-agent workspace), now part of Factory. Last June he gave an intuition-based talk saying we should still read the code, because models trained against verifiers learn to just make the tests pass.

**1:03 Slop Code Bench.** A benchmark from a lab at the University of Wisconsin, with new data released the day of the talk. Very unsaturated: GPT 5.5 scored about 15%, Astra about 16.3% (speaker's figures). He also cites a study finding about 30% of PRs merging without review, with more incidents and more bugs per developer.

**1:43 Software factories are just good engineering.** He loves factories; the point is that certain practices make them fail. The pre-AI factory: people put work in a tracker; someone builds it; unit tests; local poking; pull request; someone reviews and tests it; CI runs checks and linters; canaries, rollouts and feature flags; users complain and ask for things; monitoring wakes someone at 3 a.m. Making it agentic means replacing "someone builds the thing" with "an agent builds the thing".

**4:05 Forward and back pressure.** Forward pressure is what starts work: route feature requests and incidents straight into the factory, so a 3 a.m. page arrives with a candidate PR, not just a stack trace. Back pressure is what raises quality without a human: agentic code review, agentic testing, heavy CI/CD investment, linters, even formal verification. It lets agents hill-climb to a better result before a human sees it. Most of this has existed for decades.

**5:31 Twelve practices.** He distils the timeless parts from the hype. "Loops" are better understood as the interplay of forward and back pressure: start work automatically, and make sure the low-hanging problems are fixed before a human touches the output.

**6:27 Know your enemy.** Unattended models do not maintain or improve codebase quality over time. Agents are good at one-off problems when the whole problem is known in advance (cloning Excel or Redis), but real software is built feature by feature, and humans notice bad abstractions along the way. Slop Code Bench measures how a model evolves a codebase across checkpoints: cyclomatic complexity, lines per symbol, share of high-complexity functions, plus about 200 rules (about 50 long-standing, the rest written from comparing model code with pre-AI repos). Findings he highlights: some poor patterns are more common in today's models than in models from six months ago, so slop appears to be amplifying; Claude and GLM now write Python 3 in Python 2 style (percent-format strings, no f-strings by default). Untested tip: telling Fable 5.2 it owns the codebase and should keep it clean; they are benchmarking it.

**9:23 Plan before you build.** Keep understanding of the system. Planning used to exist because building and review were slow. Do not overdo it: weigh expected pain = how likely something will have to change later x how hard it is to change. Do not argue about button colours; do get database schemas right.

**10:56 Align visually.** He published a skill called "show me" (about 40,000 installs) that gives HTML mockups, tables and charts instead of walls of text, because people are visual.

**11:26 Let agents test their work.** Screenshots, browsers, videos, curl: whatever lets the agent hill-climb against an outcome. For an iOS app, make sure the agent can build, run and test it.

**11:35 Fight slop with lint rules.** Dylan Moy's (principal engineer, Cloudflare) "Anti-Slop" repo: about 100 rules to stop agents producing slop in TypeScript. Factory also has an ESLint plugin. The Python code-quality rules from Slop Code Bench can be reused. Slop is a tool: prototypes, side projects and experiments behind a feature flag are fine.

**12:20 Feature flags, evals, unified forge.** Give models a feature-flag system (PostHog, Statsig, LaunchDarkly) so they can try things and measure. Compound over time: eval everything, learn from past sessions. Unify the forge: keep designs and decisions (Notion, Google Docs, Slack threads) as close as possible to the code, instead of people pasting agent answers back and forth in Slack.

**13:26 What you can't buy.** VMs and harnesses can be bought or built (frontier harness, or a minimal one such as OpenCode or Pi, customised). The control plane covers session collaboration, plans, automations, scheduling, events and governance. Nobody can sell you verification of your own code; only you know how to test it.

**14:37 The Anti-Slop Manifesto (slopmanifesto.com).** Values: outcomes over outputs; understanding over speed; our own thinking over the model's first draft; better work over easier work; improving the system over patching outputs. Beliefs: AI is the most useful tool most of us have used, but a swarm of agents can produce more in a day than a human can review in a career. Slop is when we put less effort into producing something than we ask its consumer to spend understanding it. Using AI does not make something slop; passing on AI output without taking responsibility for its quality does. AI cannot replace human judgement; it amplifies it, or its absence. Slop is asymmetric: a 1,000-line PR or a 10-page doc costs almost nothing to produce but the same to review. It grows when we work around problems instead of solving them, from tools biased to adding rather than subtracting, and from pressure. It compounds: the more slop in our knowledge base, chat and code, the more the next agent reads and copies. Resolutions: human time and attention are valuable; optimise systems for efficient elicitation of human intent and efficient human understanding; do our own thinking (explore sources, code, prior art) before work; own the intent, taste and consequences of what we ship; say when an agent wrote something, and check it is good before sending; push back kindly on slop we receive.

**18:20 Why reviewing still matters.** There will always be value in reviewing something: as models improve we may stop reading most code but still review a plan, a design or a result. Agent reviewers, linters and verifiers are useful but not sufficient. What subset to review depends on the stakes. What shipped, who uses it and how it helps them matters more than lines of code, PRs merged or the number of parallel agents. Unread output is not always bad (one-shot prompts, vibe coding in the right place); slop is bad when it undermines the outcome. Nobody has this figured out; calibrate yourself.
