---
type: wiki
updated: 2026-07-14
source: Sources/Completed/Fable 5 Just Built Me a Business With One Prompt
---

# Fable 5 One-Prompt Company Build (Herk, 2026-07-09)

## Why this matters

Nate Herk gave Claude Fable a single `/goal` prompt and got back a complete launch package — product ("Counter Brief", Shopify chargeback-evidence SaaS), landing page, two launch videos, a HeyGen founder video, business plan, market research, and brand guidelines — in 3-4 hours via hundreds of Opus/Sonnet subagents. The run pattern (file-based goal prompt, orchestration-as-floor, adversarial verification, subjective definition of done) is directly reusable for estate ventures, and the cost data validates the manager-model economics already used here.

## The prompt pattern

- Actual `/goal` prompt is a one-liner: "Read this file and execute everything below the divider as your goal... follow it exactly, including the never-ask rule. Do not report back until the definition of done is met. Start now." Sidesteps `/goal`'s ~4,000-character limit — full instruction set lives in a file.
- File structure: mission → guardrails → orchestration mandate → arc (phases) → deliverables → definition of done.
- Mission: "Build me a complete company from scratch, starting with nothing but the open internet. Find a real painful underserved problem people are complaining about right now... hand me a finished package I could take to market this month. Then prove to me why it would work." Plus explicit autonomy: "I will not answer questions mid-run. Make every call yourself, write down why, keep moving. Total creative freedom within the guardrails. I want your best work, not your safest work."
- Guardrails: no new spending (anything already in `.env` is fair game), publish nothing (build locally only), invent nothing (research and verify every fact/stat), work inside this project, never ask.
- Orchestration paragraph (Herk credits this with the most leverage): use multi-agent workflows aggressively — fan out parallel researchers across sources/angles; run tournaments where independent agents pitch competing business ideas and judge panels score them; adversarially verify every important claim with skeptic agents whose only job is to refute it; run a completeness critic before calling any phase done. "The patterns above are a floor, not a ceiling — design whatever orchestration shapes the work calls for."
- Definition of done is deliberately subjective: "A stranger should be able to open the recap HTML and understand the business, watch the videos, run the site, demo it."

## The nine-phase run

1. **Pain hunt** — 10 research agents swept Reddit/HN/G2 etc.; 35 raw problems → 18 candidates; 18 independent verifiers re-fetched every key quote (all 18 survived).
2. **Tournament** — 5 judge personas scored candidates on pain, urgency, reachability, willingness to pay, buildability, incumbent weakness; top 4 each got an advocate + a skeptic; 3 fresh judges voted; chargeback evidence won 3-0.
3. **Design research** — competitor pricing pages, platform docs, Visa's own rule PDFs, API references.
4. **Brand** — counterbrief.com verified available (checked, not bought, collision-clean); logo: six AI generations + critique loop, winner hand-vectorized; type system with rationale (serif = argument, mono = evidence).
5. **Build** — working dashboard product + landing page with offer, pricing ($19 flat per approved response, no success fees), founder note.
6. **Videos** — fast-paced "viral" demo cut (Fable drove the real product UI, captured screen, edited to music with motion graphics + SFX) and a slower voice-over launch video.
7. **Founder video** — Fable discovered his HeyGen avatar + ElevenLabs voice clone from existing project keys and produced an unscripted-by-him founder message.
8. **Red team** — 6 skeptic agents attacked market size etc.: 38 attacks ruled on, 0 kills, verdict "viable with fixes"; every fix applied to plan and site; honesty artifacts kept.
9. **Package** — recap HTML linking site, videos, research, business plan, brand, and the decision record.

## Cost and orchestration economics

- Fable itself only planned, delegated, and reviewed — every subagent was Opus or Sonnet; zero Fable workers spawned.
- ~500K Fable tokens total; ~15% of weekly Fable budget; roughly 30-40% of one 5-hour limit on a $200/month Max plan.
- Herk's claim: same output with Fable-as-worker everywhere would be ~100x more expensive; 3-4 hours replaced "weeks and weeks" of solo work.
- Same manager-pattern as his earlier "make Opus think like Fable" approach — see [[opus-fable-mode-skill-model-routing-herk-2026-07-08b-ingest]].

## Takeaways / limits

- Weakest link was design polish (landing page "nothing extraordinary"); functionality worked.
- His retrospective fix: put far more weight on upfront idea validation — stress-test viability hard before letting the build phases run.
- Iterate via run 2: feed all run-1 feedback into a second goal prompt ("make all this better") — output was judged ~50% of the way there.
- Core lesson: with an ambiguous goal + subjective definition of done, the win comes from letting the model design its own path — get out of its way.

## Related

- [[fable-5-one-prompt-builds-puru-2026-07-08-ingest]] — same one-prompt-build genre, different operator.
- [[fable-free-orchestration-2026-07-08]] — Fable-as-manager delegating to cheaper models.
- [[fable-5-usage-cost-cheat-codes-chase-2026-07-08-ingest]] — budget/limit mechanics behind the token numbers.
