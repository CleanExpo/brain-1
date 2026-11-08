---
title: "Know The Line — AI for Australian Small Business (CARSI / CCW)"
created: 2026-09-02
revised: 2026-09-02
status: ready-to-build
owner: Phill
supersedes: the 02/09 01:05 draft, which taught building and would have competed with our own products
---

# Know The Line

**The promise:** you will learn exactly what AI can do for your business today, get the words to
do it, and — the part nobody else will tell you — exactly where the line is, why it is there,
and what actually sits on the other side of it.

**Why it is positioned this way.** The first draft of this course taught small business owners
to build things. That was wrong on two counts. It would have pushed our own customers toward
"I'll just build my own RestoreAssist", and it would have been *dishonest*, because they cannot,
and the ones who try lose months finding out.

**The market is saturated with "build your SaaS with AI in a weekend."** Almost nobody is selling
the truth. The truth is more useful, it is defensible, and only someone who actually ships
production software can teach it credibly. That is the moat.

---

## 0. The licence guardrail — unchanged, not optional

General business training. **Not** restoration training. `iicrcDiscipline: null`, `cecHours: 0`,
**no** `meta.designation`, category `business-skills`, ships `draft` / `isPublished: false`.
Never described as accredited or CEC-bearing. AU English, AUD, metric, 230 V / 10 A.
`node scripts/check-au-english.mjs` must pass on the course JSON.

That framing is also why it can ship without IICRC approval.

---

## 1. The spine: the two-sided line

Everything in the course hangs off one diagram the student can hold in their head.

### On this side — you can do it today, and you should

The test: **if it is wrong, does anyone but you get hurt?** If no, go.

- Documents, quotes, reports, letters, ads, listings
- Summarising, rewriting, translating, tidying
- Personal automations where a bad answer costs you five minutes
- Prototypes and mockups to *show* someone what you mean
- Anything with no login, no payment, no second user

### On the far side — not you, not today, not with any model on the market

The test: **does it hold someone else's data, take money, or have to be up?** If yes, stop.

- Anything storing a customer's name, address, photos, or claim
- Anything that takes a payment
- Anything with more than one user account
- Anything that has to work at 2am when you are asleep
- Anything a regulator, an insurer or a court might read

**And here is the part that surprises people: the model is not the bottleneck.**

---

## 2. The argument that makes the sale — "why can't it just build it?"

Today's best models *can write the code*. That is genuinely true and the demos are not fake.
What they cannot yet do is **know when they are wrong** — and production software is defined by
the second thing, not the first.

**Teach it with this, because it is real and it happened while building CARSI's own systems:**

> An independent AI reviewer read a change and found a genuine security hole — a file write that
> could be redirected to overwrite any file on the system.
>
> The hole was fixed. The reviewer read the fix.
>
> **The fix had recreated the same hole, one line below the guard that was supposed to prevent it.**
> The patch used a predictable temporary filename, and the attack simply moved to that file.
>
> It was fixed again. A third review round found four more defects, two of them critical — including
> a security gate that could be walked straight past by anyone who knew the trick.
>
> Three rounds. Every round found real defects. Every round was on code that already "worked".

**The lesson, in one line:** the code ran perfectly the whole time. Working and correct are not
the same thing, and nothing on your screen tells you which one you have.

**What a senior engineering team actually is.** Not typists. They are the machinery that catches
what the writer cannot see:

| The job | What it prevents | Can a solo owner with AI do it? |
|---|---|---|
| Independent review | shipping the defect you can't see in your own work | No — you cannot review yourself |
| Security review | one bug showing Customer A's data to Customer B | No |
| Test design | a test that passes whether or not the code works | No — this is a specialist skill |
| Data design | the mistake that is unfixable once real customers are in | No |
| On-call | the 2am outage | No — you were asleep |
| Rollback | getting yesterday back when today breaks | No |
| Compliance | privacy law, payment rules, insurer requirements | No |

**AI made writing the code cheap. It did not make any of the other seven rows cheap.** That is the
whole answer, and it is why the "weekend SaaS" videos end at the demo — the demo is the cheap part.

---

## 3. "When will one-shot really arrive?" — the honest answer

Give a framework, never a date. Anyone giving a date is selling something.

**It has already arrived for the disposable class.** A calculator, a checklist, a one-page tool
only you use — one prompt, done, today. That boundary keeps moving outward and will keep moving.

**It has not arrived, and is not close, for anything that carries risk** — because the blocker was
never code generation. Three things must become true first, and none of them is a model problem:

1. **Verification.** Something has to prove the software is correct without a human who already
   knows the answer. Today the only reliable method is another expert reviewing it — and as the
   story above shows, sometimes three.
2. **Liability.** When AI-built software leaks a customer's data, someone must be answerable.
   Until the law settles who, the person who clicked "generate" is the answer, and that person is
   you.
3. **Operations.** Someone must be responsible when it breaks. Software is not a thing you make;
   it is a thing you keep alive.

**How to watch for it honestly:** when a serious insurer will underwrite software that no engineer
reviewed, the line has moved. Until then it has not, whatever the demo showed.

---

## 4. The modules

Seven modules, 12–20 minutes each. **Every one ends with a Copy-Paste Pack** — the literal text,
in Australian English and dollars.

| # | Module | What it gives them |
|---|---|---|
| 1 | **Get your evenings back** | The five jobs to hand over first. Set up in 20 minutes. *Pack: five starter prompts* |
| 2 | **Know the line** | The two-sided diagram. The one question that sorts any task. *Pack: the wall card* |
| 3 | **What you must never paste in** | Customer data, photos of homes, claim numbers, health info. The Privacy Act in plain words. *Pack: safe/never card* |
| 4 | **The quote that writes itself** | Job notes + photos → a quote in your voice, your prices, your terms. *Pack: quote, variation, price-objection* |
| 5 | **Never chase an invoice again** | The three-step escalation that gets paid and keeps the customer. *Pack: the sequence* |
| 6 | **Turn a job into a report** | Photos + a voice note → a customer or insurer-ready report. **CARSI's home ground.** *Pack: skeleton + prompt* |
| 7 | **Why you can't just build the app** | The argument in §2, told as the three-review story. What a real team does. When one-shot actually arrives. *Pack: the "should I build or buy" checklist* |

**Module 7 is the one they will talk about**, and it is the one that protects every product we
sell. It ends on a checklist that reaches the honest conclusion on its own: *buy the thing that
already exists, and spend your time on the work only you can do.*

**Deliberately removed from the earlier draft:** "build your first agent that works while you
sleep." It taught the exact thing this course now argues against. The personal-assistant material
survives inside Module 1, bounded — never customer-facing, never holding customer data.

---

## 5. The weekly member benefit — "Recipe of the Week"

Every Friday, one page: **the job**, **the words** (a copy box), **what good looks like**.

Thirty minutes a week to produce. Bank a quarter ahead so a busy week never breaks the streak.
A member who used Friday's recipe does not cancel on Monday.

Every fourth recipe is a **"Line Check"** — a real thing someone tried to build with AI, and what
it cost them. Keeps the spine of the course alive in the membership.

**First twelve:** 7-day quote follow-up · bad review reply · job ad that filters · running-late
message · photos to scope of works · price-rise letter · subcontractor brief · one job into three
posts · the insurer email that gets a decision · Monday plan from Friday's mess · chasing a
supplier · the January return letter.

---

## 6. Pricing and the path to $10,000/month

| Product | AUD |
|---|---|
| Course, lifetime | **$349** |
| Membership | **$59/month** |
| Course + 12 months | **$690** |
| Team licence, 5 seats | **$1,290** |

**100 members ($5,900) + 12 course sales ($4,188) = $10,088/month.** Delivery cost per extra
student is effectively zero — the LMS is built and paid for. The constraint is attention, not cost.

**Launch:** founding price **$249** for the first 100, membership included three months.

---

## 7. Sales page

> ## Everyone's selling you "build your own app in a weekend."
> ## Here's the part they leave out.
>
> You can absolutely use AI to write your quotes, chase your invoices, and turn a voice note into
> an insurer-ready report. Tonight. We'll give you the exact words.
>
> What you cannot do — with any tool on the market, no matter what the video showed — is build the
> software your business actually runs on. Not because the AI can't write code. It can.
>
> Because **working and correct are not the same thing, and nothing on your screen tells you which
> one you've got.**
>
> We'll show you a real security hole that was found, fixed, and then **recreated by its own fix,
> one line below the guard meant to stop it.** It took three rounds of expert review to catch. The
> code ran perfectly the entire time.
>
> - The five jobs to hand to AI today, with the words to do it
> - The one question that tells you if a task is safe to hand over
> - What you must never paste in — the privacy module nobody else teaches
> - Quotes, invoice chasing, and insurer-ready reports from a voice note
> - Why real software still needs a real team, and honestly when that changes
>
> Built by CARSI, who train Australian restoration professionals every day — and who ship
> production software, which is why we know where the line is.
>
> **$349. Yours for good. Start tonight, use it tomorrow.**

*Practical business training. Not an accredited qualification, and it does not carry CECs.* —
say it on the page. Saying it first is a trust signal and removes every licence risk.

---

## 8. Build order

1. **Modules 2, 3 and 7 first.** They are the differentiator, the trust anchor and the argument.
   Three modules is a sellable early-access course.
2. **Course JSON** appended to `data/seed/courses-catalog.json` — Node builder in scratchpad,
   `crypto.randomUUID()`, idempotent splice, against a fresh `origin/main` worktree. **Lesson ids
   globally unique across the whole catalogue** or the E2E seed fails.
3. **Quiz** `data/seed/know-the-line-quiz.json`, registered in `QUIZ_FILES[]`.
4. **Before pushing:** `check-au-english.mjs`, `check:iicrc-terminology`, `check:designations`,
   type-check, lint, unit tests, build.
5. Ship **draft**. Founder publishes from the admin panel.
6. **Recipe #1 goes out Friday** whether or not the course is finished. The list starts first.

**Standing rule:** advertise only what is shipped. Three modules live means the page says
"early access — three modules live, four landing weekly", never "seven modules".
