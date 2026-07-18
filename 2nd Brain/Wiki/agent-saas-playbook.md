# Agent-SaaS Playbook — "Building Agents is the New SaaS"

Distilled from Greg Isenberg, *Startup Ideas* podcast (2026-07-02,
[YouTube](https://www.youtube.com/watch?v=83fWzQSWB10)). Ongoing source channel:
[Greg Isenberg on YouTube](https://www.youtube.com/@GregIsenberg/videos) (clipped to vault
2026-07-18 — raw at [[Greg Isenberg]]). Evergreen playbook for building
agent-first businesses. Related: [[building-great-agent-skills]], [[agent-memory-patterns]],
[[agentic-engineering-harness-2026-05-21]], [[autonomous-sdlc]].

## Core thesis

**SaaS sells software; Agent-SaaS sells the work itself.** A SaaS product says "here is a tool
your team could use." An Agent-SaaS product says "here is a job your team no longer has to do by
hand" — and sells that outcome as a service, priced like labor. The mindset shift is small but
changes how both buyer and builder think. The TAM is bigger than SaaS because it's human capital
(a multi-trillion-dollar labor market), not seat licenses.

Mental model for idea selection: *"I handle this one annoying job better than a junior employee,
faster than an agency, and cheaper than adding headcount."*

## The 7-step build

1. **The product is the job.** Package a job the customer hands off entirely; sell the outcome, not the interface.
2. **Pick a workflow with a paycheck attached.** Money already flows to a receptionist / coordinator / dispatcher. Five traits of a good workflow:
   - **High frequency** (daily good, hourly better)
   - **Clear finish line** (booked / categorized / approved / scheduled / answered)
   - **Touches existing software** the agent can read + act in (Gmail, Slack, Shopify, HubSpot, Stripe…)
   - **Edge cases annoying but learnable** (not trivial → Zapier does it; not pure judgment → v1 breaks)
   - **Buyer feels the loss** (missed calls, slow replies, dropped leads, empty slots)
   - *First rep:* pick one niche, list 20 jobs people complain about, score each on frequency, pain, clarity-of-done, tools needed, budget owner.
3. **Shadow the human first.** Before any prompt or code, watch a real person do the job across **10–20 cases** (screen-record + narrate): what they check, where mistakes happen, what makes a case weird. *The detail is the product.* Then **spec the agent in 7 parts**: trigger, context, tools, allowed actions, approval points, escalation, success definition.
4. **Build the Minimum Useful Agent (MUA).** Keep v1 tiny — pick one of four shapes:
   - **Draft-and-approve** — reads context, drafts reply/quote/summary; human approves. (Best when there's risk/creativity.)
   - **Triage** — classifies inbound work and routes it.
   - **Coordinator** — moves between systems + people (checks availability, sends reminders, chases missing info).
   - **Bounded action** — does one thing under clear rules (book appointment, refund under $50).
   - *Anthropic guidance echoed:* many "agent" problems should start as **workflows** (predictable path); earn autonomy by adding judgment only where it creates value. One workflow + one promise is enough for day one.
5. **The wrapper makes it SaaS.** The agent does the work; the **wrapper creates the trust customers pay for** — logs, approvals, controls, handoff rules, a way to test before go-live, and "why did it do that" explainability. The agent lives in the phone system / inbox / Slack / CRM; the wrapper is the simple **control room** (call summaries, outcomes, human-handoff flags).
6. **Evals are the gym.** Build a test set from **50 real examples**, mark the right answers, run the system against them on every prompt/model/tool change. Doubles as a **sales asset**: *"We tested this on 50 of your old maintenance requests — routed 42 correctly, flagged 6 for review, made 2 mistakes; here's how we fixed them."* Transparency builds trust with owners of "boring" businesses.
7. **Sell the pilot like labor, then productize.** Start with **3 customers in one niche**, sell the outcome, charge a simple **setup fee + monthly fee**. Manually do the work with AI first, then productize the repeated pattern. Move toward **usage/outcome pricing** once value is understood (Isenberg's bet: outcome pricing is the future of agent-first software).

## Distribution

**Workflow teardowns** are what's working: show the painful old way (call missed → lost lead → owner's heart breaks), then the smooth agent way (agent answers → qualifies → books → updates CRM → flags edge cases). **Sell painkillers, not vitamins.** Commit to one platform; publish checklists, benchmarks, and ~50 example-workflow posts; put paid ads behind the winners. Make the internet associate you with one workflow.

## Pricing examples

- $1,500 setup + $1,000 / month for one workflow
- $2,000 setup + $30 per qualified appointment (outcome-leaning)
- $3,000 / month up to 500 handled tickets
- *The exact price matters less than the learning:* what the customer values, where the agent breaks, what needs approval, what they'd miss if you removed it.

## Market examples

- **Slang AI** — AI "super host" for restaurants: answers inbound calls, handles guest Qs, manages reservations, routes VIPs, alerts staff; integrates OpenTable/Yelp.
- **Same Day** — home services (plumbing/HVAC/roofing/pest): AI dispatchers/receptionists that answer calls + texts, book jobs, reschedule.
- **Uber Eats** — bounded-action refund agent (missing item → automatic refund).

## The 30-day, zero-to-100 plan

- **Day 1** pick a niche where missed work costs money (home services, property mgmt, insurance).
- **Day 2** interview 10 operators; have them screen-share the workflow (pay them if needed).
- **Day 3** pick one workflow with frequency + pain + software access + clear success metric.
- **Day 4** write the agent spec (trigger, context, tools, rules, handoffs, eval).
- **Day 5** run it manually with AI (Claude/ChatGPT copy-paste; human approves) — test that AI helps *before* building software.
- **Day 6** build the smallest useful version (draft-and-approve or triage).
- **Day 7** create the eval set from 50 real examples.
- **Week 2** sell two pilots in the same niche.
- **Week 3** add the product wrapper (logs, approvals, settings, analytics, handoffs) — build it with AI (e.g. Claude/Fable).
- **Week 4** publish workflow teardowns, turn pilots into proof, double down on content. Build audience throughout; by end of week 4 you know which formats work and where to spend on acquisition.

## So what for Unite-Group / Pi-CEO

The whole Pi-Dev-Ops / Nexus stack is already agent-first, so this playbook is a direct lens:
- **The wrapper = our moat.** Logs, approvals, evals, handoff rules, "why did it do that" — that's exactly the control-room surface Mission Control provides. Sell that trust, not the raw automation.
- **Evals as gym + sales asset** maps onto our gate-checks / tao-judge discipline — package eval results as customer-facing proof.
- **Outcome/usage pricing** is the model to steer client engagements toward (vs seat licenses).
- **Workflow teardowns** are a ready-made marketing format for RestoreAssist / CCW / DR client acquisition — show the old manual way vs the agent way.
- **MUA discipline** (start as a predictable workflow, earn autonomy) matches the RA-1109 surface-treatment + judge-gated-autonomy posture already hardwired into the harness.
