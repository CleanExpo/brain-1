---
type: sketch
component: founder-waiting-items
created: 2026-11-03
---

# Sketch: clear everything waiting on Phill (03/11/2026)

Goal: nothing sits idle waiting on the founder. Each item either moves to an agent with a clear, standing authority or is done by Phill once, never re-asked.

1. DR-970: Disaster Recovery production has been frozen since 28/09. The deploy reads DATABASE_URL and DIRECT_URL from GitHub secrets, a second copy of what Vercel production holds. That copy went stale, then was re-saved malformed.
   - TBD: keep two copies, or make Vercel the one home and have CI read from it.
2. UNI-3146 (staff cards, PR #1332):
   - TBD: two production migrations. A paste file is ready and tested. Who applies them: Phill by hand, or an agent through the Supabase connection with read-back?
   - TBD: the Stripe add-on payment link needs a higher maximum quantity. Who changes it?
   - TBD: Business Pack copy. Keep "One business per card; extras are priced separately" (#1339), or restore "Your main account: add staff cards".
   - The branch conflicts with main in five files; another lane owns that. Resolving them could trigger auto-merge while items are still open.
3. Standing rule: which classes of founder-only action can move to agents, with what guard.

RABBIT HOLES:
NO-GOS:
