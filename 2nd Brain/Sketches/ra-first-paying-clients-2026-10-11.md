---
type: sketch
component: ra-first-paying-clients
created: 2026-10-11
status: grilling
---

# RestoreAssist — from "not working" to first paying clients (fat marker)

```
[Stranger] -> landing/pricing -> sign-up -> onboarding -> create job -> capture (photos, moisture,
  sketch) [assigned tech?] -> report (AI? BYOK cliff) -> scope -> invoice -> Stripe checkout (A$99/mo)
  -> homeowner portal link (BROKEN: 500) -> repeat
```

ELEMENTS
- Live prod: restoreassist.app at main dfd0217; DB 233/234 migrations; portal 500 on every token.
- Release path: merge to main => auto-deploy prod (observed sha match; deploy-production.yml never run).
- In flight: mission-control PR (gate running), #2406 form fix (review PASS), portal smoke (re-review),
  assigned-tech field write (building, D-entry ratified "field data only").
- Unverified: Stripe live price/env (STRIPE_PRICE_MONTHLY), Stripe Tax AU, end-to-end stranger -> paid.
- Policy: paid accounts need own AI key (D-006/D-022) => 402 cliff after upgrade.
- GTM: AUD-priced restoration-specific; channels NRPG/DR network, IICRC AU, insurer panels (ENData/Crunchwork).

TBD / RABBIT HOLES
- Who applies the prod migration, and how prod is promoted from now on.
- Release order vs smoke going red (portal smoke would roll back prod until migration applied).
- Merge authority for tonight's PRs.
- Billing go-live proof.
- BYOK policy for paying customers.
- Pilot offer + first 10 names.
- Sandbox demo-ability.

NO-GOS (draft)
- No production DB writes by agents.
