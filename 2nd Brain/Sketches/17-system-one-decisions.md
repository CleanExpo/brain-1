---
type: sketch
component: system-one-decisions
status: fat-marker
created: 2026-09-17
---

# Sketch 17 — "Smart if-statements" for Pi-Dev-Ops (Jev / jevlike)

## What the idea is (plain words)

A normal AI writes text. A **System One** model does not write anything. You give it some text
and a **fixed list of answers**, and it returns a percentage for each answer in one fast step,
about 0.1 seconds.

- **Jev** is TypeSafe AI's hosted version (launched 15/09/2026, early access, waitlist).
  - Three question types: pick one option (up to 255), score on a scale, or yes/no.
  - Cost: $0.042 per million input tokens; output is free.
  - Evidence so far: every speed and accuracy number comes from TypeSafe itself. Only one
    outside party has tested it, and there is no model card. Servers are on the US West Coast.
  - An open-source "adapter" makes Claude or GPT answer in the same format.
- **jevlike** (github.com/vinnylarouge/jevlike, MIT) is a small open-source copy of the shape.
  - You train it yourself on JSONL lines like `{context, options, label}`.
  - Its author reports 98% on synthetic menus and 26–29% on real Wikispeedia click data.
  - It is a research starter, not Jev.

## Where it fits in Pi-Dev-Ops (mapped 17/09 on origin/main)

```
  message / event ──► [ fixed list of answers ] ──► % per answer ──► code decides
                         (Jev or jevlike)                     (threshold lives in our repo)
```

Good fits: wrong answers are cheap, and there is labelled history to test against.
1. Telegram message intent. `swarm/intent_router.py` falls back to a local Ollama model, and a slow call once made the bot look dead for 2 minutes. There is a golden set in `evals/golden/intent_*.yaml`, but it lists 6 intents while the code now has 8. That drift needs fixing first.
2. Telegram specialist lane (`swarm/telegram_router.py`, 10 lanes, hand-set confidences today).
3. The Stop-hook L6 reviewer panel: 3 Haiku calls per turn, PASS/NO. Grill 16 Q4 already made it advisory and measured, so this is the natural thing to compare.
4. Feedback-loop outcome label: positive / negative / neutral, monthly, with a 36-case dataset.
5. Build-failure type (6 fixed types, `session_phases._classify_failure`, Haiku today).
6. Supervisor auto-nudge. Only continue/skip/abort may be picked, never "yes/proceed".
7. `tao_affordance.select_action` expects a probability per action, and **nothing supplies it today**.

Never use it for:
- push/merge/deploy gates;
- approval tiers and the phone gate;
- the kill switch;
- billing and money lanes;
- PII tagging;
- anything that has to produce free text.

## Bigger workflows it could unlock (founder ask, 17/09)

The new thing is not speed alone. It is a **trustworthy percentage on every decision, cheap
enough to use everywhere.** That turns a decision into a dial we can set, track and tune.

```
  decide ──► act if % is high ──► log (state, %, action) ──► outcome later
     ▲         ask a human if low                                 │
     └──────── re-tune thresholds / retrain from outcomes ◄───────┘
```

1. **Confidence-gated autonomy.** Act alone above 90%, ask Phill below it. This plugs straight
   into the autonomy ladder: the percentage decides L0 advise versus L1 act, and only on the
   low-risk rungs.
2. **Self-discovery at scale (map-reduce).** Score *everything* cheaply, then send only the top
   few to an expensive model or to Phill:
   - every Linear issue ("blocking revenue?");
   - every vault note ("still true?", "relevant to this goal?");
   - every inbound email, Telegram message and CARSI enquiry ("which business? which specialist?
     urgent?");
   - every CARSI lead ("likely to buy a yearly plan?").
3. **Research triage.** Before `nexus-research` or `deep-loop` spends tokens reading, score each
   found source for relevance and credibility, and read only the winners.
4. **Learning loop (our side of the "reinforcement").** TypeSafe's RLCD training is theirs and
   we cannot run it. What we *can* build:
   - log every decision with its percentage and the real outcome;
   - check the calibration: "when it said 80%, was it right 80% of the time?";
   - move thresholds from that evidence;
   - later, train jevlike on our own logged outcomes.
   `tao_reward.py` and `tao_affordance.py` already exist for this and have no probability source today.
5. **Guardrail second opinion.** A yes/no check ("claims IICRC accreditation?", "promises a CEC
   hour?") run on outbound copy **alongside** the regex guards, never instead of them. A regex
   catches the wording it knows; this catches paraphrases.
6. **Self-checking memory.** Score each MEMORY.md entry: "stale?", "duplicate of X?". That feeds
   the compaction Phill has to approve.

## The first move (smallest real test)

Build one `decide()` seam that uses Jev's request shape. Point it at Pi-Dev-Ops's current
classifier first, and score it on the Telegram intent golden set (after fixing the 6-vs-8 drift).
That gives a baseline for free. Then swap the backend: Jev if Phill gets early access, or jevlike
trained on logged intents. The baseline number decides whether either backend earns its place.

## RABBIT HOLES

- Does Jev's calibration hold on our data? No independent evidence exists yet.
- Customer and founder message text would go to a US-hosted vendor. What are the privacy and
  retention terms? The terms page has not been read.
- jevlike needs labelled data we mostly don't have yet. The golden sets are 30–36 cases, far
  too few to train on; they are only enough to evaluate.
- Railway cannot use the Max plan (see the Pi-Dev-Ops planner failure). Jev's pricing could be
  the cheap metered option there, but that is a cost decision.

## NO-GOS

- Adding a new vendor (TypeSafe) is Phill's decision. No signup, key or spend without it.
- No gate that protects money, deploys, merges or secrets moves to a probabilistic chooser.
- Ollama/Gemma stay out of work lanes. The founder banned them on 03/09.
- No claim that Jev is "better" until our own golden set says so.
