---
type: wiki
updated: 2026-07-18
---

# Verified-Data Plane — cold-audit protocol + compliant cross-model verification (16/07/2026)

The founder's directive ("remove all cache… 5 runs… confirm all the data… CLIProxyAPI method…
accurate data without the noise") produced a standing verification method, all evidence durable.
Repo spec: Unite-Group `.spm/2026-07-16-verified-data-plane-spec.md` (PR #860) + reconciliation
`.spm/2026-07-16-audit-reconciliation.md`. Raw archives: `~/.claude/nexus-audits/2026-07-16/`.

## The measured facts (why the protocol is shaped this way)

- **Cold battery**: 5 identical cache-purged runs (`.next`, webpack/vite caches, eslintcache,
  tsbuildinfo deleted each time; vitest `--no-cache`) → 5/5 identical green. Repetition without
  caches is the reproducibility proof.
- **Two-pass fleet**: two cold 70-agent sweeps reconciled to **66 canonical defects; 67% blind
  reproduction; zero contradicted findings**. Single-pass recall ≈65–80%; precision near-100%
  on adversarially-verified findings. Pass 2 found 3 new P1s in surfaces pass 1 had read —
  one pass never exhausts the P1 space, two come close.
- **Coverage prose is unverified**: the only factual error in 101 raw confirmed findings lived
  in a finder's narrative coverage note, not a verified finding. Only file:line-verified
  findings may drive tickets or "done" claims.
- **Session-limit poisoning**: a fleet whose agents die on limits returns an empty result that
  looks clean — DISCARD and re-run, never report.
- **The sweep is also a regression gate**: the post-fix confirmation sweep (61 agents) verified
  all 8 P1s CLEARED **and** caught a regression the fix wave itself introduced (⌘K dead on
  8 sub-decks, 4 independent lenses) — fixed same day (#864).

## Cross-model verification (the CLIProxyAPI decision)

CLIProxyAPI **REJECTED for Claude legs** on double-verified primary evidence: Anthropic terms
prohibit Pro/Max OAuth outside Claude Code/Claude.ai (current Consumer Terms fetched live +
the Feb-2026 clarification); real bans in the tool's own tracker (#2211, #3467, #2599 — the
last also shows OAuth-proxied usage billed as paid overage); plaintext tokens on disk.
**Approved pattern**: official Claude Code fleet + official Codex CLI side-by-side —
`codex exec --sandbox read-only` as the per-P1 cross-verifier (Codex precision-only, never
autonomous-loop). Proven same day: 8 P1s cross-checked → 4 confirmed, 3 narrowed, 1 wording
REFUTED correctly (a parse guard existed; its recovery path was the actual defect) — the
correction landed before anyone built against the overstated claim. Broader routing stays
Board-gated on UNI-2379/UNI-2386.

**Addendum (18/07/2026) — headless codex is dead; `gpt-oss:120b-cloud` is the working local
cross-vendor reviewer.** `codex exec` returns 0 bytes / hangs headless on BOTH Macs
(positive-controlled repeatedly) — a 0-byte review is never PASS, never a fallback to green. For
the [[nexus-task-bootstrap]] pr-release-gate the proven cross-vendor reviewer is
`ollama run gpt-oss:120b-cloud` (OpenAI open-weights ≠ the Claude author; the estate's designated
validator). It emits the reviewer-report JSON itself; strip ollama's terminal redraw codes before
parsing. **Trap:** do not feed the reviewer a false premise from a stale review-request doc — a
Claude second-read caught a false "no macOS tests" claim that gpt-oss missed *because it was
asserted in the prompt*. Verify test-harness claims yourself first.

## Outcome on the Nexus

8 P1s (UNI-2390–2397) fixed, merged (#861–#864 + #856 rate-limit companion), and
sweep-confirmed CLEARED on main `70733585`; regression UNI-2398 caught and closed. The
runner plane's pre-arming blockers are gone — UNI-2385 arming is code-safe; the binding
product blocker remains the prod credential plane (F1–F7). See [[nexus-operating-model]] §15.
