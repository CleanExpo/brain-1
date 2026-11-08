---
type: outcome
component: developer-docs-digest
status: shipped
created: 2026-10-21
---

# Developer docs digest — first ingest (21/10/2026)

**What was done.** Founder asked (21/10): "start checking for latest develop docs and storing them in the 2nd brain and use /spm to make sure we are implementing and using the latest documents, updates, agents, and skills". New folder `Wiki/vendor-docs/` with 9 digests and a deadline index:

- 7 vendor pages distilled from the Unite-Group official-docs scout (`automation/nexus-docs-intelligence` @ `c6e4fe36f2`, fetched 2026-10-17, 36 sources, cumulative since the 2026-07-12 baseline).
- `synthex-stack.md` and `claude-code-codex.md` from direct official-docs research on 21/10, with coordinator re-checks at the top of each page.

**What it changed in live work.**
- PR #1042 moved from sanitize-html 2.18.0 to **2.18.1**: 2.18.0 throws `RangeError` on 5000-deep nested `<iframe>` input (reproduced; 2.17.5 and 2.18.1 do not). Candidate `fb54a4cd8` in worktree `deps-sanitize-html-2` on the Mini; the Mini push instructions were changed to never push the 2.18.0 commit `c2b08f2`.
- Next.js: Synthex main locks 16.3.8; the 14/10 security release (two critical RCEs, one high DoS) is fixed only in 16.4.1. Exposure check: no `use cache`, no Server Actions, sharp 0.35.5 (the documented workaround). Upgrade queued as a recommendation.

**Evidence.** `node _system/brain.js find "sanitize-html nested iframe GHSA-c9rx"` → `Wiki/vendor-docs/synthex-stack.md`; research reports were kept in the session scratchpad and copied into the two pages verbatim below their coordinator notes.

**Still missing.**
- The weekly scout cannot deliver: every scheduled run since September fails at `createPullRequest` ("GitHub Actions is not permitted to create or approve pull requests"). Fix is a repository permission change — founder decision.
- Nothing here refreshes automatically yet; the digests are a 21/10 snapshot.
- Codex pages moved to learn.chatgpt.com and the scout captured only navigation for them (UNPROVEN in `openai.md`).
- Vault commits: this vault has a large uncommitted backlog, so these files are not committed.

**Next action.** /spm spec for a weekly loop: scout fetch (Unite-Group) → distil → `Wiki/vendor-docs/` → deadline index → flag drift in active repos and skills.

**Approval needed.** Allow GitHub Actions to open PRs in CleanExpo/Unite-Group (or a scoped token) so the scout's weekly output lands.
