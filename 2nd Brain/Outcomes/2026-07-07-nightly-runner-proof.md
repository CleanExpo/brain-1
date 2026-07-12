**Morning CI report — 2026-07-07**

| Repo | Status | Test files | Tests |
|---|---|---|---|
| RestoreAssist (`main`, clean) | ❌ FAIL | 1 failed / 626 passed / 19 skipped (646) | 4370 passed / 99 skipped (4469) |
| Unite-Group (`main`, clean) | ✅ PASS | 487 passed (487) | 2917 passed (2917) |

**RestoreAssist** — the single failure is a suite-load error, not an assertion failure: `lib/ai/__tests__/openrouter.test.ts` fails because `lib/ai/openrouter.ts:19` imports `@ai-sdk/openai`, which cannot be found. Every test that actually ran passed. Run took 96.9s under vitest 4.1.6.

**Unite-Group** — fully green in `apps/web` (vitest 1.6.1), 22.6s wall clock. One stderr line during the run was an intentional error-state test (`HubStatusWidget` HTTP 500 case), not a failure. Slowest suite: `xero/__tests__/client.test.ts` (58 tests, 21.9s).

Both repos on `main` with no dirty files.
