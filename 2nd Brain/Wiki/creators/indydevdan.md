---
type: creator-intel
handle: indydevdan
name: IndyDevDan
channel_id: UC_x36zCEGilGpB1m-V4gmjg
youtube: https://www.youtube.com/@indydevdan
x: "not matched: the only candidate on the channel page (karpathy) is not this creator's name, so none recorded; UNVERIFIED"
read: 2026-12-15
videos_read: 5
---

# IndyDevDan (@indydevdan)

**Who:** Says he has 17 years in software engineering, posts weekly, and sells paid products to engineers using agents (his words).
**Focus:** Agentic engineering: small agent teams, "tiny software factories", yearly bets.
**Useful for Synthex:** High. One-responsibility specialist agents under a lead agent, with the human "near the loop", match how Synthex routines should be organised.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-11 (exact date not in extract) | My 2027 PLAN to Become KING of AGENTIC Engineering | https://www.youtube.com/watch?v=qZ2tkItN5Us | Exa crawl at 60000-char limit, about 50k chars; read as sampled sections across the whole transcript, not every line |
| 2026-11-30 (channel latest) | The Meta Software Factory: Advanced Agentic Engineering | https://www.youtube.com/watch?v=PuHDu3Kn8sQ | Exa crawl at 60000-char limit, about 29k chars; sampled sections across the whole transcript |
| 2026-11 (exact date not in extract) | Fable 5.2 is CRACKED but THIS goes BEYOND THE MODEL | https://www.youtube.com/watch?v=hYIymEMB9x4 | Exa crawl at 60000-char limit, about 30k chars; sampled sections across the whole transcript |
| 2026-12-07 | My M5 Ultra 512GB Mac Studio STATS: Perf, Cost, OWNERSHIP | https://www.youtube.com/watch?v=NiFJ-ooQJIo | Exa crawl at 60000-char limit, partial (about 40k chars returned, the tool's 40,000-byte cap; first ~28k read) |
| 2026-12-14 | Engineers... Don't Get EXPLOITED: My Post Quantum Cryptography Guide | https://www.youtube.com/watch?v=rOdwPZjrRAQ | Exa crawl 2026-12-15, full transcript (27:16 video) |

## Practices worth copying
| # | Practice | Video (URL + rough section) | Fits |
|---|---|---|---|
| 1 | Small agent teams: a few specialists each owning one kind of work, led by an orchestrator, instead of one generic agent or a large swarm (swarm coordination cost too high) | hYIymEMB9x4, first third | Synthex |
| 2 | Focused agent = focused tools + focused context + focused system prompt holding team rules; beats a generic agent on the same model | hYIymEMB9x4, opening | Synthex |
| 3 | Each team member has its own page, task list, settings (context, model, prompt, tools); the human talks only to the lead, which aggregates results and brings back decisions | hYIymEMB9x4, running-factory demo (middle) | Synthex |
| 4 | "Near the loop, not in it": agents raise decision points for human approval; approvals can be tuned up or down; lead has a recurring job to catch up on team work | PuHDu3Kn8sQ, running factory section (late) | Synthex, Unite-Group |
| 5 | Meta-factory: one place that creates, tracks and updates your agent factories from templates; features built in one factory are backported into the empty template so each new factory starts stronger | PuHDu3Kn8sQ, opening and middle | Synthex |
| 6 | Repeatable job = a saved plan-prompt workflow so results are consistent, rather than the out-of-the-box agent's default behaviour | PuHDu3Kn8sQ, middle | Synthex |
| 7 | Match compute to task: single in-loop agent, small team, or out-of-loop self-improving system, chosen by task size | qZ2tkItN5Us, prediction 3 (middle) | Synthex |
| 8 | Pick the cheaper effort level: he rates Fable 5.2 medium effort as the sweet spot over max mode and says Opus 5.5-class models are good enough for most work | hYIymEMB9x4, cost section | Synthex |
| 9 | Review last year's public bets against results before making new ones (his 2026 record: 11 bets, some wrong) | qZ2tkItN5Us, opening | Unite-Group |
| 10 | Send routine classification (his example: which team owns a support ticket) to a tiny local "decision model" and call it many times; he reports about 74 ms a call and 100 calls in about 4 seconds on the new machine. Fits lead triage and tagging in Synthex if cost or privacy ever favours local models. | NiFJ-ooQJIo, decision-model demo (about 55 percent) | Synthex (local-models) |
| 11 | Before buying compute, do a payback sum: alternative API token cost versus hardware plus electricity, and how many parallel agents must run all year to reach break-even; he concludes it is poor on tokens alone and argues the case on ownership. | NiFJ-ooQJIo, cost and payback section (about 70 percent) | Unite-Group (cost-and-limits) |
| 12 | One control agent that runs the same benchmark prompt on every machine in parallel and compares speed and results on one board. | NiFJ-ooQJIo, fleet demo (about 40-55 percent) | Synthex (agent-harness) |
| 13 | Plan memory like a budget: only about 480 GB of 512 GB is usable, so models plus per-agent context decide how many agents fit; large swarms (25 or more) do not fit. | NiFJ-ooQJIo, limits section (about 65 percent) | Synthex (local-models) |
| 14 | Run a read-only security sweep skill (free, in the loop) on each machine and repo; it returns a scorecard of what to change now, what is already safe and what only the provider can fix, with the exact command per item. Vet any third-party skill with your own agent before using it | rOdwPZjrRAQ, "Post Quantum Migration Skill" (about 35-65 percent) | Unite-Group (machine and repo security hygiene) |
| 15 | Run the same read-only sweep with two different agents or models and compare, since each finds different items | rOdwPZjrRAQ, about 40-55 percent | Unite-Group, Synthex |
| 16 | Gate every agent tool call with a small read-only classifier before it runs (read-only calls pass; writes are blocked or asked) | rOdwPZjrRAQ, about 40 percent and 65 percent | Synthex (agent-harness) |
| 17 | Add a "secure" step to the loop: plan, build, test, secure, ship | rOdwPZjrRAQ, about 60 percent | Synthex, Unite-Group |
| 18 | Keep a Kanban board of findings (needs attention, waiting on provider, done) with agent fix cards that show a backup, the diff, a proof command and full history; start with read-only, then approve mode, then agentic mode | rOdwPZjrRAQ, "Tiny Software Factory" (about 70-90 percent) | Synthex, Unite-Group |
| 19 | Run recurring agent jobs on a cron schedule (audit tools, research providers, fix classes) rather than one-off terminal fixes | rOdwPZjrRAQ, end (about 90 percent) | Synthex (scheduled agents) |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Claude Fable 5.2 | Orchestrating agent teams | VERIFIED this task: https://platform.claude.com/docs/en/about-claude/pricing lists Fable 5.2 at $8 per MTok input and $40 per MTok output (matches his figure) |
| Opus 5.5 | "Good enough" model | VERIFIED listed on the same page ($4 input / $20 output per MTok) |
| Artificial Analysis intelligence index | Cost vs score comparison | UNVERIFIED (his reading: Fable medium scores 56, $3.80 per task) |
| Qwen 3.8 27B, Qwen 3.8 Flash Next, Qwen 3.5 4B, DeepSeek V4.1 Flash, Inkling 2 Mini, GLM 5.3 Flash, Gemma (names as transcribed) | Local models he runs on the Mac Studio | UNVERIFIED (creator statement) |
| Apple M5 Ultra Mac Studio 512 GB, M5 Max and M4 Max MacBook Pro, Mac minis | Local compute fleet | UNVERIFIED (creator statement; he says he is not sponsored) |
| Artificial Analysis Intelligence Index | Used to place local models against frontier ones | UNVERIFIED (creator statement) |
| Post-Quantum Cryptography Migrator skill (github.com/disler/post-quantum-cryptography-migrator), /pq-migrate | Free sweep skill | UNVERIFIED (creator statement; repo not opened) |
| ML-KEM, ML-DSA, SLH-DSA, hybrid ML-KEM plus X25519, OpenSSH | Post-quantum algorithms and hybrid key exchange | UNVERIFIED (creator statement) |
| Pi coding agent, Pi durable, DeepSeek V4 flash, 4-bit local classifier, M5 Ultra Mac Studio | Local agent and decision-model setup | UNVERIFIED (creator statement) |
| Claude Code with Opus 5.5 | Interactive sweep | UNVERIFIED (creator statement) |
| Tiny Software Factory, Infinite Agentic Engineering (agenticengineer.com) | His paid products, promoted at the end | UNVERIFIED, sponsor claim |

## Claims to check
- The Fable 5.2 system card shows a five-agent team beating a single agent and async blasts: UNVERIFIED (card not opened).
- Anthropic run rate of 81 billion and "biggest IPO of all time": UNVERIFIED.
- Predicts the first "rogue agent" in 2027: speculation.
- Mac Studio cost about $26,000 with 512 GB memory (about 480 GB usable), 80 GPU cores, 36 CPU cores, 8 TB SSD: UNVERIFIED.
- Electricity about $17 a month running one model 24/7, about $45 at full load, about $4 idle: UNVERIFIED.
- Payback needs about 143 billion API-equivalent tokens; about 4.3 years with 10 agents running non-stop, 28 years with one: UNVERIFIED, his own sums.
- Local 4-bit model runs near 180 tokens a second; the best local model is about half the frontier labs' level: UNVERIFIED.
- $26,000 would buy about 1.6 billion tokens of the top model versus about 293 billion of a cheap open model: UNVERIFIED.
- The remaining part of the transcript (cost and ownership sections, after about the 28,000-character mark) was not read.
- Anthropic and OpenAI found mathematical flaws in RSA and elliptic curve cryptography; a joint warning from major tech companies told engineers to migrate now: UNVERIFIED, he says details were not disclosed.
- Google patched Chromium with hybrid post-quantum signatures 11 days before the statement; Cloudflare goes fully post-quantum by end of 2027: UNVERIFIED.
- Earliest quantum break moved from 2029 to as soon as 2027 for model-based attacks; such attacks cost tens of millions of dollars: UNVERIFIED, his inference.
- github.com on port 443 refuses the hybrid post-quantum key exchange: UNVERIFIED.
- Lattice proofs from Anthropic relate to quantum algorithms: UNVERIFIED.

## Not adopted
- Buying a $26,000 machine: no fit for an internal marketing agency; also he says an agent made the purchase within minutes of release, which our rules forbid for spending.
- Ownership-of-intelligence argument as a reason to run local models: Synthex runs on subscription accounts; the payback maths he shows does not favour it.
- "King of agentic engineering" goals, a paid research community launching 15 January, and product promotion: not relevant to an internal marketing agency.
- Software-engineering factory examples (code, UI lists): the pattern transfers, the examples do not.
- Paid Tiny Software Factory and Infinite Agentic Engineering products: sponsor pitch.
- Buying local compute (M5 Ultra Mac Studio) for local models: Synthex runs on subscription accounts and rules forbid unapproved spending.
- Fully agentic mode that fixes system configuration without a person: needs approval gates under our release rules.
- Fear-driven timeline (harvest now, decrypt later): real concern but check NIST and vendor pages before acting; not Synthex scope.
