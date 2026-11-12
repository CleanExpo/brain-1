---
type: grill
component: one-shot-idea-method
sketch: ../Sketches/one-shot-idea-method-2026-11-12.md
status: resolved
created: 2026-11-12
---

# Grill transcript: Method to one-shot an idea (Mission Control)

Started by Phill, 12/11/2026: "start the grill me session on the one shot method". Design under grill: `~/session-handoffs/one-shot-idea-method-20261112.md`. Ten open branches, asked one at a time, parent first.

Not asked because already decided: autonomy for internal tooling (decision 5, 12/11/2026), human merge, subscription accounts only, the RED TIER definition, two red-team rounds at most.

## Q1: Which ideas enter the method
**My recommendation:** only ideas Phill marks PROMOTE (the one-word verdict the panel already has). Scouting plus a red-team round spends Fable and Codex allowance, and most ideas get parked; every other branch (cost cap, queueing, where the grill sits) depends on this.
**Phill's answer:** "Default"
**Resolution:** DECIDED (recommendation accepted)

## Q2: Which kind of idea the first version handles
**My recommendation:** ideas about your own internal tooling in Pi-Dev-Ops only, for the first version. GO already files its ticket to that one project by default (`IDEA_GO_PROJECT`), decision 5 already lets internal tooling start on its own, and a mistake there touches no client. Product and client-facing ideas come in the second version, once one internal idea has gone from prompt to live.
**Phill's answer:** "Include products"
**Resolution:** DECIDED (override): the first version handles product ideas as well as internal tooling.

Consequences read from the code, not asked (Pi-Dev-Ops `origin/main` `1b2bcd96`): the registry lists 16 projects (`config/harness/projects.json`), an idea card has no product field, and GO files every idea to the one project named by `IDEA_GO_PROJECT` (default `pi-dev-ops`). So the build must add a product to each idea card and file GO to that product's project. Lead's design default: the scout step proposes the product and Phill confirms it as the first grill question on that idea. Decision 5 still holds: a product idea waits for GO.

## Q3: Which products are in for the first version
**My recommendation:** your own products in (RestoreAssist, CARSI, Synthex, Disaster Recovery and NRPG, Unite-Group); CCW out until the second version. CCW-CRM is a paying client's live system, and your own rule needs Toby's written approval before CCW code or data goes to a second-vendor reviewer, which the red-team step does on every idea.
**Phill's answer:** "Include CCW"
**Resolution:** DECIDED (override): CCW is in the first version alongside Phill's own products.

Correction by the lead: the recommendation worded the Toby rule wider than it is written. The standing rule (`~/.claude/CLAUDE.md`, Jev exception) is that CCW code or data goes to Jev only with Toby's written approval. It names Jev, not every second-vendor reviewer. So for CCW ideas the red team runs on the Codex and Cursor subscription lanes, and Jev stays off CCW until Toby's written approval is on file. This answer does not change that rule.

## Q4: Where the grill happens
**My recommendation:** in a Claude desktop chat for the first version, with every question and answer written back to the idea card. A grill needs lookups between questions (Q2 here changed Q3 after a read of the code), which a chat already does; a question screen inside the Mission Control panel is the largest piece of new front end and can follow in version two.
**Phill's answer:** "In the panel"
**Resolution:** DECIDED (override): the grill happens inside the Mission Control Idea panel in the first version.

Consequences for the build (lead's design, not asked): the idea card gains a question block showing one question at a time, the recommended answer as a one-press button, and a free-text box for an override. Each answer is stored on the card verbatim and starts a read-only runner job that does any lookups and writes the next question, so the lookups a chat would do still happen between questions.

## Q5: What happens when a grill question goes unanswered
**My recommendation:** the idea waits, for every kind of idea, and the card shows "waiting on you" on the panel. Nothing proceeds on the recommended answers by itself. A grill that answers its own questions is the scout agreeing with itself, which is the skin-deep fault this method exists to remove.
**Phill's answer:** "Proceed on defaults"
**Resolution:** DECIDED (override): an unanswered grill question is answered with the recommended answer and the idea moves on.

Consequences for the build (lead's design, not asked): every answer taken this way is stored on the card as "defaulted, not answered by Phill" and listed at the top of the one-shot prompt, so the red team, the GO screen and the merge review all see which answers were never his. Read with decision 5: an internal-tooling idea can now run from PROMOTE to a pull request with no further touch from Phill until merge; a product or CCW idea still stops at GO. This answer opens one child branch: how long a question waits before the default is taken (Q6).

## Q6: How long a question waits before the default is taken
**My recommendation:** 24 hours, with the time left shown on the card. That covers a working day and a night, so a question asked late is still there in the morning, and no idea stalls for longer than a day.
**Phill's answer:** "One hour"
**Resolution:** DECIDED (override): a grill question waits one hour, then the recommended answer is taken.

Consequences for the build (lead's design, not asked): the answer is read plainly, so the hour runs round the clock; a question asked while Phill is away from the panel will usually default. Two design defaults follow: the card shows the minutes left, and each new question is also sent to the phone channel Mission Control already uses for `/idea`, so the hour is a real chance to answer. Whether the clock should pause outside working hours is a RABBIT HOLE, to revisit after the first ideas have run.

## Q7: Which engines the first red team uses
**My recommendation:** Codex is the challenger and Cursor steps in when Codex is at its limit; Jev and every other engine wait for version two. Both are live subscription lanes today (`lane_registry.py --list`, read 12/11/2026), so the red team costs nothing extra and works for CCW ideas as well.
**Phill's answer:** "Add Jev"
**Resolution:** DECIDED (override): the first red team is Codex (challenger), Cursor (stand-in when Codex is at its limit) and Jev as an added voice.

Consequences, from the standing Jev rule (`~/.claude/CLAUDE.md`), not asked: Jev is advisory and never clears or blocks; every Jev run carries a hard `--max-usd` inside the $20 a day cap; only files listed in a committed `.jev-approved.json` are sent; Jev stays off CCW ideas until Toby's written approval is on file, so a CCW red team is Codex and Cursor only. Jev is the one metered engine in the method, so the allowance-cap branch now has a dollar part.

Read from the repositories (local `origin/main` refs on the Mini, 12/11/2026, not fetched in this step): `.jev-approved.json` is PRESENT in Pi-Dev-Ops and absent in Synthex, RestoreAssist, Unite-Group, CARSI, Disaster-Recovery, DR-NRPG, CCW-CRM and skills-library. So on day one Jev can only join the red team for Pi-Dev-Ops ideas. For any other product the red team runs on Codex and Cursor until that product's repository commits its own approval file, which is a reviewed change in that repository and not something the method creates.

## Q8: Who decides when builder and challenger still disagree after two rounds
**My recommendation:** you do, at GO. Any point still disputed after two rounds stops the idea at GO, even an internal-tooling idea, and the screen shows both positions in one line each with my recommendation. A model that settles its own dispute is marking its own work, which the 24/03/2026 Anthropic finding says skews positive.
**Phill's answer:** "Lead decides"
**Resolution:** DECIDED (override): when builder and challenger still disagree after two rounds, the lead model settles it and the idea keeps moving.

Consequences (lead's design, not asked): this matches the standing rule for plans (`~/.claude/CLAUDE.md`, review rounds: after round 2, park the findings, tell Phill in one line, keep building). So each settled dispute is written down with both positions and the lead's reason, parked on the card, listed at the top of the one-shot prompt as "disputed, settled by lead", and sent to Phill as one line. He sees it at GO for a product or CCW idea and at merge for an internal one.

Limit that this answer does not change, from the same standing rule: it covers disputes about the plan and the prompt (step 4). For built code (step 8) the review tiers still bind: a blocking finding on a Tier 1 area (sign-in, permissions, payments, database changes, customer data, secrets) is fixed and re-reviewed until it passes, and the lead cannot settle it away. Known weakness, recorded and not re-argued: at step 4 the plan is the lead's own work, so the lead is settling a dispute it is party to; the written record shown at GO and merge is the check on that.

## Branch answered from the codebase, not asked: where the one-shot prompt is kept
One home, per the no-go on a second store. Before GO the draft sits on the idea card in the store Mission Control already has (`.harness/idea-pipeline/`). At GO it is committed in the product's own repository as the spec with its locked finish lines, where the Done contract already lives (`.claude/done/`); the idea card and the Linear ticket then hold a link and the file's hash, never a copy. Resolution: DECIDED (by existing convention; lead's design, open to challenge in the pitch).

## Q9: Allowance cap per idea
**My recommendation:** Jev is hard-stopped at $2 per idea, which leaves room for ten ideas a day inside the $20 cap. The subscription engines need no new cap beyond the two rounds already decided; when one is at its limit the idea waits and never moves to a paid engine. What one Jev run costs has not been measured here, so $2 is an estimate to tighten after the first ideas.
**Phill's answer:** "$1/idea is plenty for Jev & $1 for Obliteration is plenty also"
**Resolution:** DECIDED (override): Jev is hard-stopped at $1 per idea, and abliteration (read from "Obliteration"; the lead's reading) is hard-stopped at $1 per idea. Codex and Cursor keep the two-round limit and wait when at their limit.

Consequences (lead's design, not asked): this answer names abliteration as a fourth red-team voice, which Q7 did not include, so the red team is now Codex, Cursor, Jev and abliteration. It sets a spending limit; it does not by itself switch abliteration on. Two earlier conditions still stand and both are Phill's: his sign-in to the service, and the wording change to the accounts-only rule in `~/.claude/CLAUDE.md`, which today names Jev as the only paid exception. Until both are done the abliteration step is skipped and the card says "not run", never "passed". Lead's cautious defaults, open to override: abliteration stays off CCW ideas the same way Jev does, and its spend counts inside the same $20 a day as Jev. Worst case per idea is $2 of paid spend.

## Q10: What "live" means for an idea with no web page
**My recommendation:** every one-shot prompt names its own live check before GO: one command or one screen that shows the new behaviour in its real place. "Live" means that check was run after merge by an engine that did not build it, and the output is saved on the card. Your Done rule already says a merge is not "working" until the behaviour has been seen running.
**Phill's answer:** "Merged is enough"
**Resolution:** DECIDED (override): for an idea with no web page the method ends at merge. There is no separate after-merge check step for those ideas.

Consequences (lead's design, not asked): the proof for such an idea is all done before merge, at step 8, where another vendor opens the built thing against the locked finish lines; that step is unchanged. An idea with a web page keeps its live check after merge, because this answer was about ideas without one.

Limit that this answer does not change, from the standing rules (`~/.claude/CLAUDE.md`: "A merged fix needs observed runtime behavior before it is called deployed or working"; Done gate): the card's final state for these ideas reads "merged", and the method never writes "live", "working" or "deployed" on a card where nothing was seen running. The step is dropped; the word is not borrowed.

## Q11: Appetite (time budget for the build)
**My recommendation:** two weeks, cut into small pull requests, with week one delivering scout, the panel grill and the one-shot prompt, and week two the red team and the prove step. The answers in this grill roughly doubled the first version (products, CCW, a question screen with a one-hour clock, four red-team voices, spend limits), and the red team cannot start until package A's runner exists.
**Phill's answer:** "One week"
**Resolution:** DECIDED (override): the first version gets one week.

Consequences (lead's design, not asked): the week is fixed, so the scope is what gives. Cut order if it does not fit, last-needed first: abliteration wiring (off anyway until the sign-in and the rule change), Jev for products other than Pi-Dev-Ops (no approval file there yet), the phone copy of each question. Anything cut becomes a card with an owner, not a silent drop. The red team still cannot start before package A's runner exists; if that is not merged inside the week, the week delivers the product field, the scout step, the panel grill and the one-shot prompt, and the red team follows.

---

## Final state

Eleven questions asked; Phill accepted one recommendation (Q1) and overrode ten. Every answer above is his words, verbatim. Text marked "lead's design" or "lead's default" is not his decision and can be challenged in the pitch.

**Decided:**
1. Entry: only ideas Phill marks PROMOTE.
2. Kinds: internal tooling and product ideas. The idea card gains a product; GO files to that product's project; the scout proposes the product and Phill confirms it as the first grill question.
3. Products: Phill's own products and CCW.
4. The grill runs inside the Mission Control Idea panel: one question at a time, the recommended answer as a one-press button, a free-text box.
5. An unanswered question takes the recommended answer, stored as "defaulted, not answered by Phill" and listed at the top of the one-shot prompt.
6. A question waits one hour, round the clock; the card shows the minutes left and the question also goes to the phone channel.
7. Red team: Codex challenges, Cursor stands in when Codex is at its limit, Jev is an added advisory voice (only where a repository has a committed `.jev-approved.json`; today Pi-Dev-Ops only), abliteration is a fourth voice once switched on.
8. A dispute still open after two rounds is settled by the lead, in writing, with one line to Phill. Blocking findings on Tier 1 built code are still fixed until they pass.
9. The one-shot prompt has one home: on the idea card until GO, then in the product's repository beside its finish lines; card and ticket hold a link and hash (answered from the codebase).
10. Paid spend: Jev $1 per idea, abliteration $1 per idea, both hard-stopped. Subscription engines wait when at their limit.
11. An idea with no web page ends at merge and its card reads "merged". An idea with a web page keeps its live check.
12. Appetite: one week.

**Rabbit holes (to be revisited):**
- Whether the one-hour clock pauses outside working hours.
- What one Jev or abliteration run costs is unmeasured; a $1 stop may end a run early. A stopped run is recorded as "not completed", never as a pass.
- At the plan stage the lead settles a dispute it is party to; the written record at GO and merge is the only check.
- Abliteration off CCW, and its spend counted inside the $20 a day, are lead's defaults awaiting Phill's word.
- Approval files for Jev in the product repositories other than Pi-Dev-Ops.
- Whether one week holds; the cut order above applies.

**No-gos (explicitly excluded):**
- A second pipeline, store or panel.
- Auto-merge. Merge is Phill's.
- Any paid engine other than Jev, and abliteration once Phill has signed in and changed the accounts-only rule. No abliteration call before both.
- Jev on CCW code or data without Toby's written approval.
- Moving an idea to a paid engine because a subscription engine is at its limit.
- Writing "live", "working" or "deployed" on a card where nothing was seen running.
- Changing runner labels beyond decision 5.

**Corrections by the lead after the last answer (12/11/2026, from reading the files):**
- Q7 said Jev could join the red team for Pi-Dev-Ops ideas on day one. That was wrong. The lead had checked that `.jev-approved.json` exists, not what it allows. It allows exactly four files under `jev_platform/` and two fixed question templates; an idea's plan or prompt is not on it. Jev needs a new approved question and the prompt's bytes approved in a reviewed commit, and since the prompt is only committed at GO, Jev's turn can only come after GO. Decided item 7 is to be read with this.
- Q6 said each question goes to "the phone channel Mission Control already uses for `/idea`". The server already sends Telegram messages from its watchdogs, but the idea pipeline sends none, so the phone copy is new wiring that reuses an existing sender.
- Decided item 7 calls abliteration "a fourth voice". Phill's answer set a cap for it; treating it as a red-team voice is the lead's reading. It is left out of the first build until the sign-in and the rule change.
- New lead's default: if the product on an idea was defaulted and not confirmed by Phill himself, no paid engine runs for that idea.

**Appetite (Shape Up time budget):** 1w

**Next step:** fold these decisions into the design (`~/session-handoffs/one-shot-idea-method-20261112.md`), answer the pending Codex review of that design, then hand the build to an Opus session through `/spm`.
