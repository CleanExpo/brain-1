# Work claiming and leases across machines

Sources: https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html · https://www.postgresql.org/docs/current/sql-select.html (The Locking Clause) · https://code.claude.com/docs/en/agent-teams (file-locked task claims)
Fetched: 23/10/2026
What this is for: guaranteeing one Linear issue is worked by exactly one session across MacBook, Mac Mini and Windows, and recovering when a worker dies.

## Patterns that work
1. **Lease = claim + expiry + heartbeat.** Worker sets `claimed_by`, `lease_expires_at = now() + ttl`, renews every `ttl/3`. TTL about 3x heartbeat tolerates two missed beats. Expiry is judged by the DATABASE clock (`now()`), never the worker's clock.
2. **Atomic compare-and-set claim.** One `UPDATE ... WHERE (unclaimed OR expired) RETURNING`. Zero rows back = someone else has it. No read-then-write.
3. **Fencing token.** Monotonic counter bumped on every claim. Every side effect (git push, Linear write, PR) carries it; the receiver rejects stale tokens. Kleppmann: Redlock "does not produce any number that is guaranteed to increase every time a client acquires a lock." Without fencing, a paused worker whose lease expired can still write.
4. **Queue pop with `FOR UPDATE SKIP LOCKED`.** Many pollers, no blocking. Postgres doc: "Skipping locked rows provides an inconsistent view of the data, so this is not suitable for general purpose work, but can be used to avoid lock contention with multiple consumers accessing a queue-like table."
5. **Git branch as ownership marker.** Branch `agent/<ISSUE-ID>` pushed with `git push origin HEAD:refs/heads/agent/<id>` fails if the branch exists with different history (non-fast-forward), so first-push-wins. Good as a visible secondary marker; weak as the primary lock (no expiry, no fencing, cleanup needed). Never force-push to steal it. (Inference from git's non-fast-forward rule, not from a fetched source.)
6. **Idempotent side effects.** Key Linear writes and webhooks on `Linear-Delivery` / issue ID + fencing token so retries do nothing twice.

## Minimal SQL (Postgres)
```sql
create table work_claim (
  issue_id         text primary key,          -- Linear issue id
  claimed_by       text,                      -- machine:account:session_id
  fencing_token    bigint not null default 0,
  lease_expires_at timestamptz,
  status           text not null default 'queued' -- queued|running|done|failed
);

-- Claim one specific issue (CAS). 0 rows = lost the race.
update work_claim
   set claimed_by = $1,
       fencing_token = fencing_token + 1,
       lease_expires_at = now() + interval '90 seconds',
       status = 'running'
 where issue_id = $2
   and status in ('queued','running')
   and (claimed_by is null or lease_expires_at < now())
returning fencing_token;

-- Or pop the best available item without blocking other pollers.
with next as (
  select issue_id from work_claim
   where status = 'queued' or (status = 'running' and lease_expires_at < now())
   order by issue_id            -- replace with rank: security, clean data, speed
   limit 1
   for update skip locked)
update work_claim w
   set claimed_by = $1, fencing_token = w.fencing_token + 1,
       lease_expires_at = now() + interval '90 seconds', status = 'running'
  from next where w.issue_id = next.issue_id
returning w.issue_id, w.fencing_token;

-- Heartbeat: only the current holder with the current token can renew.
update work_claim set lease_expires_at = now() + interval '90 seconds'
 where issue_id = $1 and claimed_by = $2 and fencing_token = $3;
-- 0 rows => you lost the lease: stop work immediately, do not push.
```
Heartbeat every 30 s with a 90 s lease. Wire it from Claude Code hooks: `SessionStart` claims, a background loop or `PostToolUse` renews, `Stop`/`SessionEnd` releases (`status='done'`, `claimed_by=null`).

## What fails
- **Clock skew.** Workers comparing their own clock to an expiry. Fix: compute expiry and compare with DB `now()` only.
- **Zombie workers.** Process paused (sleep, GC, laptop lid, network partition) past lease expiry, then resumes and writes. Fix: fencing token checked at every write; worker checks heartbeat result before each push.
- **Lease too short.** Long tool calls (test suites) outlive the TTL. Fix: heartbeat from a separate loop, not from the agent turn.
- **Lease too long.** Dead worker blocks the issue for the whole TTL. 90 s is a reasonable middle.
- **Read-then-write claims.** Two pollers both see "free". Always CAS in one statement.
- **Two sources of truth.** Linear `delegate` plus a DB lease can disagree. Pick the DB as authority; mirror to Linear; reconcile on a timer.
- **File locks across machines.** Agent-team task claims use local file locking: same machine only. Not usable across the fleet.
- **Redis single-node locks** are fine for efficiency, not for correctness (Kleppmann). Use Postgres (already in the estate) or a consensus store.
- **Usage-limit stalls.** A worker paused on a Max-plan 5h limit still holds its lease. Either keep heartbeating while paused (and say so on Linear) or release and requeue with `not_before = resets_at`.
