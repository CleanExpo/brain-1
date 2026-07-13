---
type: wiki
updated: 2026-07-14
source: Sources/Completed/100 hours of Hermes Agent lessons in 19 minutes
---

# Hermes Agent — 9 Lessons from 100 Hours (Alex Finn, 2026-07-09)

## Why this matters

Field-tested operating patterns from ~4 months / hundreds of hours of running Hermes Agent as a full-time AI employee: model selection economics, multi-agent failover, platform routing, cron hygiene, Tailscale fleet control, and reverse prompting. Directly applicable to the estate's own Hermes deployment ([[hermes-agent]]) — several patterns (multi-profile watchdogs, cron pruning, morning interview) are adoptable as-is.

## Model choice

- **Opus** is his unequivocal pick for the driving model: the only model that reliably finishes every task ("crawls to the finish line"); every other model gives up mid-task. Cost: ~$1,400/month (~$40/day) in API credits — he considers it worth double for a revenue-generating business.
- **ChatGPT 5.5+** is the mid-tier: usable if a subscription already exists; still trips up, less capable and less pleasant than Opus. Everything pre-5.5 was "not usable."
- **GLM 5.2** is the budget tier: fraction of the price, gets the job done, slightly more robotic (he suspects it's distilled from the other two).
- Decision rule: serious revenue business → pay for Opus; existing subscription → plug it in; cost-minimizing → GLM 5.2. Compare the estate's own tiering in [[model-stack-glm-minimax-2026-06]].

## Multi-agent failover ("profiles")

- Run **at least two Hermes agents at all times** — his claim: 100% of users should. Agents monitor and repair each other.
- His setup: main agent on Opus + a second profile on ChatGPT. When the second agent's token/account broke, he screenshotted the error to the main agent, said "my other agent is down, fix it" — it repaired the other agent in one message.
- "Profile" is Hermes terminology for an additional agent. Create by prompting an existing agent ("set me up a new Hermes profile powered by X, name it Y") or via Hermes dashboard → Profiles → Create.
- Extension: use a different runtime (e.g. OpenClaw) as backup to also gain access to features the other platform ships first. He finds OpenClaw breaks more often than Hermes.

## Security stance (contested — treat with caution)

- His claim: don't buy a dedicated machine or create separate Gmail/Apple/iMessage accounts per agent — it adds "needless friction." The agent "only does exactly what you tell it"; he asserts real-world Hermes security incidents are essentially unheard of and concerns are "largely overblown"; personal accountability in prompting is the control.
- Caution: this is an anecdotal risk argument, not a security analysis — it ignores prompt injection and blast-radius reasoning. The estate's guards (scoped tokens, server-side protection, gated autonomy) remain the standard; see [[hermes-agent]].

## Platform routing (3 surfaces)

- **Hermes Desktop** at the computer: switch profiles fast, see all cron jobs, pin/pop-out multiple sessions, talk to several agents at once.
- **Telegram** for deep/multi-threaded work on the go.
- **iMessage** (new out-of-the-box in latest Hermes) for quick on-the-go prompts — add the agent as a pinned contact.

## Telegram formatting + cron digests

- Telegram messages now support rich formatting: tables, bold, structured paragraphs.
- Pattern: cron jobs that emit **tables** — e.g. his daily AI-stock research table with ratings, delivered each morning. Same pattern works for top-performing content or most-important-emails digests.

## Performance: prune cron jobs

- The #1 culprit for a "slow / stupid / always busy" agent is accumulated background cron jobs — easy to create, rarely removed.
- Weekly hygiene: Desktop app → cron button → pause everything not actively needed. Gives an instant performance boost and saves tokens/money (crons consume more than expected). Aligns with the estate's kanban/cron audit discipline in [[hermes-kanban-lifecycle-audit-operating-guide]].

## Tailscale fleet control

- Install **Tailscale** (free tier suffices) on every device; the private network lets one Hermes agent SSH across the whole fleet — run local models on a DGX Spark, fetch documents from another machine, operate headless computers with no monitors attached.
- Side benefit: localhost dev servers become reachable from a phone on the same tailnet for on-the-go app testing.

## Reverse prompting: the morning interview

- Daily ~5-minute ritual: prompt the agent to **interview you** — today's priorities, current tasks, stressors, what's on your plate. It then proposes what it can take over, automate, or needs permission for, and starts executing.
- His claim: this surfaces 2-3 new delegable jobs per day; reverse prompting is how you discover capabilities you can't enumerate yourself.

## Kanban board for agent tasks

- Run `hermes dashboard` from a terminal → Kanban board (bottom-left): add tasks, assign them to the agent, track columns.
- Pipeline: morning-interview output → tasks onto the kanban → agent works them. This is the organizing layer between reverse prompting and execution; the estate's deeper treatment is [[hermes-kanban-lifecycle-audit-operating-guide]].
