---
type: grill
component: pdo-goal-analyze-async
sketch: ../Sketches/14-pdo-goal-analyze-async.md
status: resolved
created: 2026-11-08
---

# Grill transcript — pdo-goal-analyze-async

## Q1: Where does the analysis job's state live?
**My recommendation:** In the server's memory plus a create-only result file beside the existing evidence packets, with a restart shown honestly as "lost, resubmit". No new database table, so no migration and no Tier 1 data review for Stage 1; Supabase can come later without rework.
**Phill's answer:** "Not default. Store analysis jobs in the database from day one. Each job gets one record holding: the goal, its status (queued, running, finished, failed, interrupted), the start time, the last-progress time, the finished result, and links to the evidence it used. If the server restarts mid-run, the job is found on startup, marked "interrupted", and retried once automatically. If it fails again, the screen shows "failed" with the reason. Nothing is ever shown as running when it is not. One home for the data: the result is stored in the job record, with no separate result files. Do the migration and the full review now, so this does not need rebuilding later."
**Resolution:** DECIDED — Supabase table (service-role only, same pattern as `goal_projects`, migration `supabase/migrations/20260827115200_goal_projects.sql`); five statuses; one automatic retry after interruption; result held in the record; Tier 1 review (migration).

Codebase facts gathered after Q1: Railway runs `uvicorn ... --workers 1` (`railway.pi-dev-ops.json`); the Mini also runs a local Pi-Dev-Ops server (board card M-PDO-LOCAL-STALE), so more than one server process can share the same database.

## Q2: When two servers can see the same job, how is it decided which one runs or retries it?
**My recommendation:** A server must claim a job before touching it, in one database update that only succeeds if nobody holds a live claim; the claim carries the server's name and expires unless refreshed by the last-progress time. Startup recovery only takes jobs whose claim has expired, so a restart can never start the same analysis twice.
**Phill's answer:** "Default, with two additions. 1. Every claim gets a new attempt number. Every write to the job (progress, result, status) only succeeds if it carries the current attempt number. A server whose claim has expired and been taken over cannot write anything; its late result is rejected and logged. 2. The retry count is stored on the job record and increased as part of the same claim update. A job is retried once at most, whichever server picks it up. After that it is marked "failed" with the reason."
**Resolution:** DECIDED — atomic conditional claim with server name and expiry; attempt number incremented on every claim and required on every write (fencing); retry count incremented in the same claim update; maximum one retry across all servers, then "failed" with reason. Note: fencing stops a stale server writing, but cannot stop it spending one model call it already started; that waste is bounded by the claim lifetime (Q3).

## Q3: How long does a claim last, and how does a running server keep it alive while a single model call runs for up to two minutes?
**My recommendation:** The running server refreshes its claim every 15 seconds from a separate timer, not from the model call; a claim expires 60 seconds after its last refresh; and each attempt has a hard 5-minute limit (model limit 4 minutes inside it), after which the attempt counts as failed. Three missed refreshes in a row are needed before another server may take over, so one network blip cannot cause a duplicate run.
**Phill's answer:** "Default, with one addition. The 5-minute attempt limit is written into the job record as a deadline when the claim is taken. Any server treats a claim as expired once that deadline has passed, even if the refresh timer is still running, so a hung attempt cannot hold a job for ever. If the running server cannot refresh its claim for 45 seconds, or finds its attempt number has been replaced, it stops the model call straight away and writes nothing."
**Resolution:** DECIDED — refresh every 15 s; claim expires 60 s after last refresh; attempt deadline (claim time + 5 min) stored on the record and enforced by every server; model call limit 4 min; running server aborts the model call and writes nothing after 45 s without a successful refresh or on seeing its attempt number replaced.

Codebase fact gathered after Q3: the model call today is `subprocess.run` inside `asyncio.to_thread` in `app/server/provider_execution.py` (line ~20). Cancelling the waiting task does not stop that process; it runs to its own timeout. That file is frozen (`.github/frozen-paths.txt`, founder-ratified 22/10/2026); unfreezing needs a separate PR that changes only the manifest.

## Q4: To stop the model call "straight away", which route do we take, given the shared model runner is frozen?
**My recommendation:** Open the separate one-file unfreeze PR for `provider_execution.py` only, then add a stoppable process (start it, and on cancel kill it) to the shared runner, so every caller gets real cancellation and there is still one model runner. A second, goal-only runner would break the "one router" consolidation the freeze exists to protect.
**Phill's answer:** "Unfreeze, with these conditions. 1. The unfreeze PR covers provider_execution.py only. The freeze is restored in the same PR or immediately after it merges. 2. Stopping is optional and backward compatible: callers that never ask to stop behave exactly as they do today. 3. A stop ends the whole process group, including any child processes the model tools start, so nothing keeps running in the background. 4. Add a test that starts a deliberately long call, stops it, and proves it ended within 5 seconds with no processes left behind. Run it so you see it fail before the fix and pass after. 5. Every part of the system uses this runner, so it gets a full independent review, not a single quick round." Correction to Q3: "stopping a call saves the usage it has not yet spent. Usage already spent stays spent."
**Resolution:** DECIDED — unfreeze `provider_execution.py` only; optional, backward-compatible stop; kill the whole process group; red-then-green test (ends within 5 s, no processes left); full independent review (Tier 1 treatment).
Sequencing fact (from `.github/frozen-paths.txt`): the guard reads the manifest at the PR's base AND head, so a manifest edit cannot unfreeze a file in the same PR that changes it, and re-adding the line in the change PR would block that PR. Order is therefore: (a) manifest-only unfreeze PR, merged by Phill; (b) runner change PR; (c) manifest-only re-freeze PR opened the moment (b) merges. "Restored in the same PR" is not possible under the guard; "immediately after" is the path.

## Q5: How does the dashboard learn the job has finished?
**My recommendation:** The dashboard asks for the job's status every 3 seconds with a short request (well inside the proxy's 25-second default), and stops asking when the status is finished, failed or interrupted-and-not-retrying. This reuses the existing proxy unchanged; a live stream would need new proxy rules for no gain at a 1-2 minute job.
**Phill's answer:** "Default, with these additions. 1. If a status check fails (network error, timeout, server error), the screen shows "Can't reach the server, retrying" and keeps checking with growing gaps (3, 6, 12, then 30 seconds). It never keeps showing the last status as if it were current. 2. While the job runs, show the elapsed time and when it last made progress. If the last progress is older than the claim expiry (60 seconds), show "Stalled, recovering" instead of "Running". 3. Pause checking while the browser tab is hidden and check straight away when it comes back. 4. Stop checking on finished, failed or interrupted, and show the final result or the reason it failed."
**Resolution:** DECIDED — poll every 3 s; failed checks show "Can't reach the server, retrying" with backoff 3/6/12/30 s and never a stale status; show elapsed and last-progress times; "Stalled, recovering" when last progress > 60 s; pause while the tab is hidden, check at once on return; stop on a final state and show result or reason.
Consistency note against Q1/Q2: "interrupted" is followed by one automatic retry, so an interrupted job with a retry left is not final. The screen shows "Interrupted, retrying" and keeps checking; the final states are "finished" and "failed" (an interrupted job with no retry left becomes "failed" with the reason, per Q2). Evidence for figures used: proxy default 25 s and goal limit 100 s in `dashboard/lib/pi-ceo-proxy-timeout.ts`; analysis duration 57-107 s measured 08/11/2026 (receipts in `~/session-handoffs/reviews/pi-goal-connected-20261108/`).

## Q6: What happens if the same goal is submitted twice (double-click, page refresh, two tabs)?
**My recommendation:** Each form submission carries a one-time key made by the browser; the same key always returns the same job. Separately, if the same goal for the same project already has a queued or running job, the server returns that job instead of starting a second analysis, so a refresh or second tab never pays for the model twice.
**Phill's answer:** "Default, with these additions. 1. "One active job per goal per project" is enforced by a unique rule in the database (on goal and project, while status is queued or running), not by checking first and then inserting. Two simultaneous submissions can never both create a job. 2. If a one-time key is reused with a different goal or project, the server rejects it with a clear error instead of returning the earlier job. 3. Add a test that fires two identical submissions at the same moment and proves only one job and one model call exist."
**Resolution:** DECIDED — Postgres partial unique index on (project, normalised-goal hash) while status is active; one-time key unique on the table, and a key reused with different goal/project is rejected with a clear error; concurrent-submission test proving one job and one model call.
Implementation note: "active" must also cover an interrupted job that still has its retry, otherwise a resubmission during the retry window would start a second job. Active set = queued, running, interrupted-with-retry-left. The goal is stored with a SHA-256 of its normalised text so the unique rule does not index long free text.

Access (answered from the codebase, not asked): the table follows `goal_projects` — RLS on, service role only; jobs are read and created only through the existing authenticated analyze routes (`require_auth`, `require_rate_limit` in `app/server/routes/goal_ticket.py`).

## Q7: How long are analysis jobs kept?
**My recommendation:** Keep finished and failed jobs for 90 days, then delete them with a daily clean-up; the record holds the result and links to the evidence packet, never copied source text, so deleting it removes nothing that exists only there. Ninety days covers a full quarter of planning look-back without the table growing for ever.
**Phill's answer:** "Default, 90 days with daily clean-up"
**Resolution:** DECIDED — finished and failed jobs deleted 90 days after they end, by a daily clean-up; active jobs are never deleted by it.

## Q8: When does the new table reach the live database?
**My recommendation:** The migration ships in the pull request and is proven first on a throwaway database (the repository's existing pgTAP check plus the concurrency tests); it is applied to the live Pi-Dev-Ops database only after you merge, and the new analysis path stays switched off until the table is confirmed present. Applying it before merge would put an unreviewed table into the live database.
**Phill's answer:** "Default, apply after merge with the path switched off"
**Resolution:** DECIDED — migration proven on a throwaway database (existing pgTAP check + concurrency tests) inside the PR; applied to the live database only after Phill merges; new analysis path behind a switch that stays off until the table is confirmed present.

## Q9: What single result proves this is done?
**My recommendation:** The same real goal ("Finalise RestoreAssist for Stage 1") is submitted through the new submit-then-check path with live Linear, GitHub and model, and returns real model-written tickets with no fallback, on the exact commit under review. Alongside it, three planted-failure tests must each go red on the old code and green on the new: server killed mid-run (interrupted, retried once, finishes), long model call stopped (ends within 5 s, no processes left), two simultaneous submissions (one job, one model call).
**Phill's answer:** "Default, real run plus the three failure tests"
**Resolution:** DECIDED.

---

## Final state

**Decided:**
- Q1 Jobs live in one Supabase table from day one (service role only, RLS on); statuses queued, running, finished, failed, interrupted; result stored in the record, evidence by link; restart -> interrupted -> one automatic retry -> failed with reason; Tier 1 review.
- Q2 Atomic conditional claim; attempt number bumped per claim and required on every write; retry count bumped in the same update; one retry at most across all servers.
- Q3 Refresh 15 s, expiry 60 s after last refresh, attempt deadline (claim + 5 min) on the record and enforced by every server, model limit 4 min; runner stops the model call and writes nothing after 45 s without refresh or on losing its attempt.
- Q4 Unfreeze `provider_execution.py` only (manifest-only PR first, re-freeze PR immediately after the change merges); optional backward-compatible stop; kill the whole process group; red-then-green test (ends within 5 s, nothing left running); full independent review.
- Q5 Poll every 3 s; failed checks show "Can't reach the server, retrying" with 3/6/12/30 s backoff; elapsed and last-progress shown; "Stalled, recovering" past 60 s; pause while hidden; final states finished and failed ("Interrupted, retrying" keeps polling).
- Q6 Partial unique index on (project, goal hash) while active (incl. interrupted with retry left); one-time key unique, reuse with different content rejected; simultaneous-submission test (one job, one model call).
- Q7 Finished/failed jobs deleted 90 days after ending by a daily clean-up.
- Q8 Migration proven on a throwaway database in the PR; applied live only after Phill merges; feature switch off until the table is confirmed.
- Q9 Done = real RestoreAssist goal through submit-then-check with live sources and no fallback on the exact commit, plus three red-then-green planted-failure tests (server kill, model stop, double submit).

**Rabbit holes (to be revisited):**
- `--effort` / thinking control: the shared runner accepts a `thinking` argument but never passes it to `claude --print` (low effort measured 57-71 s vs 96-107 s default). Decide with the runner unfreeze whether to wire it; not required for this pitch.
- Owner of the daily clean-up schedule: reuse the existing Pi-Dev-Ops scheduler; confirm which one is live (board card M-NEXUS-CRON-HEALTH reports Vercel crons off).

**No-gos (explicitly excluded):**
- A second, goal-only model runner.
- Separate result files on disk.
- Applying the migration to the live database before merge.
- Raising the proxy or Vercel time limits to make the synchronous call fit.

**Appetite (Shape Up time budget):** 1w

**Next step:** promote to `Pitches/14-pdo-goal-analyze-async.md`, then build in this order: (a) manifest-only unfreeze PR, (b) runner stop + process-group test, (c) re-freeze PR, (d) migration + job store + claim/fencing + clean-up, (e) API submit/status routes, (f) dashboard polling, (g) Done contract revised to the Q9 criteria.
