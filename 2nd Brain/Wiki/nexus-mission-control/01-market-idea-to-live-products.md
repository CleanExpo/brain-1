---
type: wiki
name: Market — idea-to-live autonomous coding products (D1)
description: Products that already sell idea-to-live autonomous coding (Devin, Factory, Codex cloud, Jules, Copilot coding agent, Claude Code cloud, Cursor cloud agents, Replit, Lovable, Bolt, v0, Amp, Augment, OpenHands), compared with our pipeline, and the gap Nexus can own (founder-controlled, multi-machine, multi-vendor, subscription-only, live-proof before done).
updated: 2026-10-22
council: D1
---

## Bottom line

- Everyone sells "intake → plan → build → test → PR". Almost nobody sells "merge → deploy → **proof it is live**". App builders (Replit, Lovable, Bolt, v0) own deploy but not independent review or multi-repo estate work; agent products (Devin, Codex, Jules, Copilot, Claude cloud) stop at the PR. Evidence: Copilot agent "opens one pull request per task" on one repo/branch (https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent); Claude cloud sessions end at a PR with optional auto-fix (https://code.claude.com/docs/en/claude-code-on-the-web).
- Each is single-vendor by design: Codex = OpenAI models, Jules = Gemini, Claude cloud = Anthropic account only (unavailable via Bedrock/Vertex; API key cannot `--cloud`), Copilot = GitHub-hosted repos only. Multi-vendor exists in Factory, Amp, Augment, OpenHands, Cursor (third-party at API list price).
- BYO compute is arriving: Claude Code self-hosted runners (public beta, Team/Enterprise only) (https://code.claude.com/docs/en/self-hosted-environments), Amp self-hosted "orbs" (https://ampcode.com/pricing), OpenHands self-hosted (https://github.com/All-Hands-AI/OpenHands), Factory local background agents (https://factory.com/pricing). None schedules across a founder's mixed MacBook/Mini/PC by live capacity and model quota together.
- Pricing has converged on subscription plus metered overage: Cursor third-party models "at API list price", Augment API list +40% fee, Codex credits after plan limits, Devin ACUs. A hard "fail loud, never fall back to paid" rule is not marketed by anyone, though Codex Plus, Claude Pro/Max cloud, Jules and Amp BYO can be run that way.
- Independent evidence is thin and vendor-flavoured. The only credible independent failure record found is Answer.AI's hands-on Devin test (3 of 20 succeeded, Jan 2025, old). Nexus's defensible wedge is not "better coder"; it is **governance + live proof + cost truth** over whichever coders are cheapest.

## Product-by-product

Pricing is from the vendor's own page on 2026-10-22 unless marked. "Live proof" = product itself verifies the deployed change in production.

| Product | End-to-end reach | BYO compute | Model choice | Price model (current) | Live proof? |
|---|---|---|---|---|---|
| Devin (Cognition) | Slack/issue → plan → build/test → PR | [UNVERIFIED] | [UNVERIFIED] | Free/Pro/Max/Teams, quota + on-demand credits; Enterprise billed in ACUs per order form (https://docs.devin.ai/admin/billing). Per-plan $ not on page; third-party blogs say ~$2-2.25/ACU [UNVERIFIED] | No evidence |
| Factory (Droids) | Issue → plan → code → PR; CLI/desktop/SDK | Local background agents; Factory-managed "Droid Computers" from $100 tier; on-prem Enterprise | "All leading frontier and open-weight" (Claude, GPT, Gemini); own-keys answer not captured [UNVERIFIED] | Pro $20, Plus $100, Max $200, Teams $60/team + $40/seat; rolling limits, not tokens (https://factory.com/pricing) | No evidence |
| OpenAI Codex cloud | Task → cloud VM → PR; code review, Slack | Cloud only; API-key mode lacks cloud features | OpenAI GPT-6.x only | ChatGPT Plus $20 includes Codex web/CLI/IDE; Pro from $100; Business $20/user; credits after limits; cloud tasks "often use more" allowance (https://learn.chatgpt.com/docs/pricing) | No |
| Google Jules | Task → approved plan → VM edits → PR | No (Google VM) | Gemini only | Base 15 tasks/day, 3 concurrent; Pro 100/15; Ultra 300/60, rolling 24h (https://jules.google/docs/usage-limits) | No |
| GitHub Copilot coding agent | Issue/chat → ephemeral env → tests → PR | Env set via `copilot-setup-steps.yml`; GitHub repos only | [UNVERIFIED] | Plan-dependent; page gives no numbers; 59-min session cap | No |
| Claude Code cloud / routines / ultrareview | Browser/phone/CLI → cloud VM → branch/PR → auto-fix CI + review comments; scheduled routines; multi-agent review | Self-hosted runners, beta, Team/Enterprise only | Anthropic only | Counts against plan limits; "no separate charge for the cloud VM" | No; PR is the end |
| Cursor cloud agents | Background agents from Premium | Not stated | Grok in plan; third-party at API list price | Plus $8, Premium $30 (cloud agents start), Super $100, Ultra $200 (https://cursor.com/pricing) | No |
| Replit Agent | Idea → app → hosted deploy | Replit-hosted | Plan $ toward "most powerful models" | Core $20, Pro $100 (10 parallel agents), Enterprise custom (https://replit.com/pricing) | Deploy yes, independent proof no |
| Lovable | Prompt → app + Cloud hosting | Hosted | Not stated | Credit pool; plan mode 1 credit/msg; monthly credits expire; plan $ not captured [UNVERIFIED] (https://lovable.dev/pricing) | Hosted deploy only |
| Bolt.new | Prompt → app + hosting | Hosted | Newest models on Pro | Free 1M tokens; Pro $18/mo annual, 10M tokens; usage grows with project size (https://bolt.new/pricing) | Hosted only |
| v0 (Vercel) | Prompt → UI → deploy to Vercel | Vercel | v0 Mini/Pro/Max | Free 7 msgs/day; Plus $30/user incl. $30 credits; $0.20-$50 per M tokens (https://v0.app/pricing) | Deploy yes |
| Amp | Agent with "orbs" | Free self-hosted orbs | BYOK or subscriptions; no Amp token fee on Hobby | Hobby free/PAYG; Individual $20 | No evidence |
| Augment | Agents, Context Engine, CLI | Enterprise multi-region compute | Provider models | $20 / $100 flat incl. same $ of usage; LLM at list +40% (https://www.augmentcode.com/pricing) | No evidence |
| OpenHands / All Hands | Self-hosted "Agent Canvas"; runs own agent or Claude Code, Codex, Gemini CLI | Yes, local/Docker, MIT | Any LLM | OSS free; Cloud commercial, price not captured | No |

Notes
- OpenHands is the closest architectural cousin: a self-hosted control centre that can wrap other vendors' agents. Its README shows no capacity-aware multi-machine scheduling, quota tracking or live proof.
- Claude self-hosted runners show the pattern Nexus needs (outbound-only polling, one-owner-per-runner isolation, leases/requeue) but for one vendor and paid org tiers only.
- 2026 movement seen on pages: Codex bundled into ChatGPT plans and sharing usage with ChatGPT Work; Cursor repriced around Grok pools; Factory "Droid Computers". Other 2026 entrants (Sweep, Kiro, Warp etc.) not surveyed: [UNVERIFIED] relevance.

## Where they all fail

1. **Done = PR.** None documents verifying the change on the live site by commit SHA. Merge, deploy and smoke are left to CI or the human.
2. **Reliability unproven at the autonomous end.** Answer.AI: 20 tasks, 3 success, 14 fail, 3 inconclusive; failures: over-complicated code, stuck for days, hallucinated features, ignored conventions (https://www.answer.ai/posts/2025-01-08-devin). Dated; Devin has since changed [UNVERIFIED how much]. Benchmarks do not close this: aggregator lists put top models near 96% on SWE-bench Verified but state harnesses differ and scores are not comparable (https://benchlm.ai/benchmarks/swe-verified, lead only). METR's time-horizon work (https://metr.org/june-2026-progress-report.pdf, from search result, not opened) measures task length, not production-delivery success.
3. **Vendor lock and quota opacity.** One account, one model family; limits are rolling and fuzzy (Codex Plus "15-160 messages" per 5 h), so a scheduler cannot plan against them.
4. **Hard platform limits.** Copilot: GitHub only, one repo/branch, 59-minute cap. Claude cloud: GitHub for push; IP-allowlist orgs fail; self-hosted excludes ZDR/HIPAA. Jules paid plans: gmail accounts only.
5. **Cost surprise.** Metered overage everywhere (credits, ACUs, +40% fee, API list price).
6. **Single-repo thinking.** None treats a multi-business estate (many repos, brands, machines) as one cockpit.

## What this means for Nexus Mission Control

- **Break (a) idea box → executing build.** Intake-to-PR is commodity (Codex, Jules, Claude cloud all do it, from a phone). Do not build a new coder: wire one intake to existing lanes. Collapse the four intakes into one.
- **Break (b) machine + model from live capacity.** Open ground. Vendor runners are per-vendor; our mesh plus a quota table choosing machine and vendor together is differentiated. Vendors expose dashboards and rolling limits, not clean quota APIs, so quota awareness will be partly probe-based [UNVERIFIED feasibility; hand to D8].
- **Break (c) live proof before done.** Nobody sells it. Highest-value wedge: "merged is not live; Done fires when the SHA is observed serving in production." Cheap: SHA-stamped deploy plus smoke.
- **Break (d) one honest cost view.** Competitors show only their own usage. A cross-vendor ledger (Codex plan, Claude Max, Jules, OpenRouter :free) is unmatched.
- **Duplicates.** The market validates one control plane with pluggable executors (OpenHands/Amp model). Keep one of PDO `/control` vs UG command-centre and one decomposer, router and reviewer, not two or three each.

## Musk lens — delete / simplify

- Delete: any bespoke coding agent; use Claude Code (Max), Codex (Plus/Pro), Jules as executors. Delete duplicate Mission Controls, intakes, decomposers, routers (per brief).
- Delete from scope: prompt-to-UI features; Lovable/Bolt/v0 do it better than we will.
- Simplify: one record per run {idea, machine, model, branch, SHA, PR, live URL, proof, cost}. Everything else optional.
- Accelerate/automate last: multi-machine parallelism only after one slice is proven live.

## Trump lens — leverage / the win

- Leverage: we hold what vendors cannot: the founder's whole estate, subscriptions already paid, three machines, one-tap merge authority.
- Headline: "Type one idea; one tap; see it live, with proof and the day's cost on one screen, zero paid fallback." Competitors stop at the PR.
- Posture: neutral buyer. Let Anthropic, OpenAI and Google compete per task on capacity and quota; no lock-in, no seat bills. Nexus is the independent referee (cross-vendor review) that no single vendor can credibly be.

## Open questions

1. Devin current per-plan prices and any BYO compute (official fetch gave no prices).
2. Factory own-keys answer; Lovable plan dollars; Copilot agent premium-request numbers.
3. Do Codex, Jules, Copilot expose programmatic dispatch and quota APIs? Needed for a scheduler (D2/D8).
4. Terms: may our scheduler drive Claude Max / ChatGPT subscription cloud sessions? Check vendor ToS (D3/D7).
5. Independent 2026 success rates for end-to-end autonomous delivery: none found in this scope.
6. Trial: one small UG-site change through Codex cloud and Claude cloud; compare cost per merged-and-live change.

## Sources
All accessed 2026-10-22.
- https://docs.devin.ai/admin/billing
- https://factory.com/pricing
- https://learn.chatgpt.com/docs/pricing (Codex pricing)
- https://jules.google/docs and https://jules.google/docs/usage-limits
- https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent
- https://code.claude.com/docs/en/claude-code-on-the-web
- https://code.claude.com/docs/en/self-hosted-environments
- https://cursor.com/pricing
- https://replit.com/pricing
- https://lovable.dev/pricing
- https://bolt.new/pricing
- https://v0.app/pricing
- https://ampcode.com/pricing
- https://www.augmentcode.com/pricing
- https://github.com/All-Hands-AI/OpenHands
- https://www.answer.ai/posts/2025-01-08-devin
- https://benchlm.ai/benchmarks/swe-verified
- https://metr.org/june-2026-progress-report.pdf
