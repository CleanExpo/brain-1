# HeyGen Render Failure — Recovery Runbook
Date: 2026-08-23
Status: BLOCKED — waiting on Phill's HeyGen dashboard check

## Symptom
All 5 course intro video renders fail with:
```
✗ <slug>: HeyGen render failed: "unknown"
```

Fails identically on `avatar_v` and `avatar_iv` engines. Voice audio (ElevenLabs) generates fine — uploads to Cloudinary successfully. HeyGen accepts the render job (returns a `video_id`), then ~10 seconds later (2 polls at 5s intervals) returns `status: "failed", error: "unknown"`.

## Diagnosis
Server-side render failure at HeyGen, not a script bug:
- 32 earlier renders succeeded (same script, same avatar, same engines)
- Failure is fast and deterministic (2 polls, not the 180-attempt timeout)
- No HTTP errors — job is accepted then marked failed

Most likely causes (in order):
1. **Avatar engine entitlement expired** — `avatar_v`/`avatar_iv` may require a paid add-on that lapsed
2. **HeyGen account credit exhaustion** — account shows jobs as "failed" when credits run out
3. **API key rotated or scoped-down** — key may have lost render permissions
4. **Avatar deleted/deactivated** — the Phill McGurk avatar may have been removed

## What Phill Needs to Check (5 minutes)
Log into https://app.heygen.com:
1. **Billing/Credits** — any remaining? Check plan tier
2. **Avatars** — is the "Phill McGurk" avatar still active? Does it show supported engines?
3. **API keys** — is the key still valid? Regenerate if in doubt
4. **Recent render attempts** — the dashboard usually shows failure reasons the API doesn't

## Once Unblocked — Retry Command
```bash
cd /Users/phill-mac/CARSI
gh workflow run generate-course-intro-videos.yml \
  --ref carsi/intro-video-catalogue-update-v2 \
  -f mode=generate \
  -f limit=5 \
  -f engine=avatar_iv \
  -f expressiveness=high
```

The 5 briefs are already authored (in PR #690). The results file is restored. The script will skip the 32 already-rendered courses and only attempt the 5 pending.

## 5 Courses Pending
- `carpet-cleaning-technician-fundamentals`
- `ccw-carsi-truckmount-operations`
- `commercial-floor-care-schools-childcare`
- `floor-care-onboarding-operational-readiness`
- `timber-floor-assessment-restoration`

## Evidence
- Failed run (avatar_v): https://github.com/CleanExpo/CARSI/actions/runs/32610518449
- Failed run (avatar_iv): https://github.com/CleanExpo/CARSI/actions/runs/32610726762
- Successful voice uploads: 5 MP3s in Cloudinary under `carsi/course-intro-audio/`
