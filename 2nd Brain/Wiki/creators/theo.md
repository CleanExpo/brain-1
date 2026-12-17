---
type: creator-intel
handle: theo
name: Theo - t3.gg
channel_id: UCbRP3c757lWg9M-U7TyEkXA
youtube: https://www.youtube.com/@theo
x: not found on channel page
read: 2026-12-15
videos_read: 5
---

# Theo - t3.gg (@theo)

**Who:** Runs a YouTube channel and says he builds T3 Code (his statements, UNVERIFIED).
**Focus:** AI model comparisons, coding harnesses, account and subscription risk.
**Useful for Synthex:** Low-Medium. Mostly developer-tool commentary; the account-ban risk finding matters to how we route subscriptions.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| n/a (not in crawl) | So about Antigravity... | https://www.youtube.com/watch?v=jI25v3pp5aY | Exa crawl at 60,000 chars: full transcript returned |
| n/a | Which One Should You Use: Fable 5.2 or Opus 5.5 | https://www.youtube.com/watch?v=7XC1A1TXMok | Exa crawl at 60,000 chars: page holds only a short clip-style text (about 500 chars); no longer transcript exists in the crawl |
| n/a | Fable 5.2 Is More Capable But Not "Better" | https://www.youtube.com/watch?v=l1PlTcVGqok | same: short clip-style text only |
| 2026-12-09 | I think I'm addicted to Neon | https://www.youtube.com/watch?v=fpjDwg-1ATA | Exa crawl at 60000-char limit, full transcript (about 13k chars) |
| 2026-12-11 | holy sh*t, they're back | https://www.youtube.com/watch?v=yvVo3eq0UKE | Exa crawl 2026-12-15, full transcript (22:56 video, about 24k chars) |

The two short items are clips; the page text is all that Exa holds.

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Account-risk hygiene for subscriptions: before routing a Google subscription through a third-party tool, check whether the tool calls the vendor's own official binary (acceptable in his view) or a workaround that fakes auth (risky). He also notes that a Google ban could hit a primary account used for sign-in everywhere, unlike a Claude ban. Keep experimental tools off primary accounts. | https://www.youtube.com/watch?v=jI25v3pp5aY (first half, Sept to Nov timeline) | Unite-Group (account and subscription risk) |
| 1b | Read the evidence before spreading a scare: the viral ban report turned out to be an automated account-security lock on an old alternate account that had been reactivated and started a trial, not an Antigravity ban. Google's CEO said SMS verification would be expanded so people can self-recover. Lesson: find the actual cause first. | same, second half (Nov 28-29 events) | Unite-Group (matches root-cause rule) |
| 2 | Match model to job: a steady "does what it is told" model for execution work, a more capable model only for hard problems; more capability does not mean better judgment or taste. | https://www.youtube.com/watch?v=7XC1A1TXMok and https://www.youtube.com/watch?v=l1PlTcVGqok (excerpts) | Unite-Group model routing; Synthex (keep a human on creative decisions) |
| 3 | Security-scan code with a data-flow map of the codebase plus periodic whole-repo deep scans, not only PR review (sponsor pitch, treat as advert). | https://www.youtube.com/watch?v=jI25v3pp5aY (sponsor section) | none (sponsored) |
| 4 | Performance loop: have the agent first build a way to measure, set a hard numeric target (for example 50% fewer bytes), then open many small PRs | fpjDwg-1ATA, about a third in | Synthex (site speed), RestoreAssist, CARSI |
| 5 | Tag agent PRs with a unique title token so they can all be found and closed together if the run is bad | fpjDwg-1ATA, same section | Synthex, Unite-Group |
| 6 | Keep the long run's context clean and send review feedback from a separate thread; interjections make models stop early | fpjDwg-1ATA, middle | Synthex |
| 7 | Use one model's result as proof a task is possible and ask another model to redo it cleaner | fpjDwg-1ATA, late section | Synthex |
| 8 | Compare models on your own real backlog items, not public benchmarks: score each result twice (first attempt, then after it has read other models' feedback), and record cost and elapsed time, since token price alone misleads (he says the model with the dearer tokens finished cheaper and about twice as fast) | yvVo3eq0UKE, middle (evals and cost sections) | Unite-Group model routing, Synthex |
| 9 | Choose the default model by trust: whether its "ready to merge" claim holds up. Even then have a second model glance at large or risky changes, and keep a different model for the jobs it is weak at (he names chasing a numeric benchmark such as deleting 50% of code) | yvVo3eq0UKE, late section | Unite-Group, RestoreAssist |
| 10 | Start a build from one vague prompt of tastes, then steer with short follow-ups (more variety, scarier, better lighting) rather than a long spec | yvVo3eq0UKE, opening | Synthex (page and design drafts) |

Repeats #4: set a strict numeric target for an optimisation run (here code deleted).
Repeats #5 in spirit: small bounded runs; this video adds an hourly scheduled "nudge" thread, a joke use, not adopted.

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Antigravity | Google's coding harness/subscription | UNVERIFIED |
| T3 Code, Pi | Third-party harnesses | UNVERIFIED |
| Gemini 4 Neon, Fable 5.2, Opus 5.5 | Models discussed | UNVERIFIED |
| CodeRabbit Secure | Sponsor product | UNVERIFIED (sponsor) |
| Gemini 4 Neon | Long performance and optimisation runs | (creator statement) UNVERIFIED |
| T3 Code, Antigravity | Agent workspaces | (creator statement) UNVERIFIED |
| CodeRabbit | Deep scans and data-flow security map | sponsor claim |
| GPT 6.3 Astra | Default coding model after early access | UNVERIFIED (creator statement) |
| WorkOS | Single sign-on for enterprise customers | UNVERIFIED, sponsor claim |
| Wicked Engine, Godot, Unity, Unreal | Game engines he asked the model to port a game to | UNVERIFIED (creator statement) |

## Claims to check
- A viral post (about 5.5M views) said Antigravity use via third-party tools got a Google account banned; Theo's later account is that it was an automated security lock unrelated to Antigravity, resolved after Google's CEO replied - UNVERIFIED (his retelling).
- Google plans at $200 give far more than $200 of usage but only inside Antigravity; he says Codex is the only subscription officially usable in other harnesses - UNVERIFIED.
- A Pi-based Antigravity shim was a workaround of auth limits and drew a crackdown in November; T3 Code calls the official binary - UNVERIFIED.
- 16 PRs cut wire bytes 69.1% in about 3 hours; another run claimed an 86% speed-up over 12 hours - UNVERIFIED.
- Neon wrote 87,000 merged lines versus Fable 30K and Opus 13K in his repo - UNVERIFIED.
- Gemini Ultra at $200 a month; Fable usage burned through seven accounts in a day - UNVERIFIED.
- CodeRabbit 14-day free trial - UNVERIFIED.
- GPT 6.3 Astra won every bench in his review evals and is his new default; tokens cost more but real task cost is about the same as Neon (about $12.85 vs $12.49 first pass) and far below Fable and Opus: UNVERIFIED, self-measured, filmed under early access before release.
- All tasks finished in 1h27m versus 2h59m for the next fastest (Opus 5.5): UNVERIFIED.
- Ported a game to another engine in under an hour (Godot about 40 minutes): UNVERIFIED, demo of his own game.
- Neon deleted 35% of code versus Astra 9.5% against a 50% goal: UNVERIFIED.
- Price expected unchanged and rate limits expected to rise: UNVERIFIED, pre-release guess.
- Astra tends to report plausible but unnecessary issues when reviewing others' work: UNVERIFIED.

## Not adopted
- Sponsor segment (CodeRabbit): advert.
- Model-versus-model verdicts: opinion, and these change within weeks.
- Gemini Ultra or extra subscriptions: no new spend.
- CodeRabbit trial and sponsor claims: advert.
- Burning several accounts' limits on one run: conflicts with allowance rules.
- WorkOS sponsor segment (enterprise single sign-on): advert, not our business.
- Game porting, fish and bell game demos and AI-generated graphics or UI references for brand surfaces: AI-invented visuals conflict with the real-images-only rule.
- Using the model's output as a design reference for other models: same real-images-only concern for brand pages.
- Early-access verdict and "OpenAI is back" claims: pre-release opinion, changes within weeks.
