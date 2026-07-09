# threat-model.md — Pantheon & Forge (§A)

Mapped to the **published** taxonomies (recon-verified): OWASP Top 10 for LLM Apps 2025
and OWASP Top 10 for Agentic Applications for 2026 (ASI01–ASI10, final, 2025-12-09).

## Attack surfaces this system actually has

| Threat | Where it bites here | Mitigation (concrete, this estate) |
|---|---|---|
| ASI01 Agent Goal Hijack / LLM01 Prompt Injection | pantheon persona-sourcing reads the open web; a poisoned page can steer a seat or the verdict | All retrieved text enters seat context as **quoted evidence blocks**; the persona-sourcing protocol strips/neutralises imperative sentences aimed at agents and logs them to the run's evidence dir for human review; recon agents already operate under this rule (demonstrated this run) |
| ASI04 Agentic Supply Chain Vulnerabilities | forge registers new skills; persona cards and reference files are tamperable | Every persona source carries URL + UTC retrieval stamp + Admiralty grade; generated skills land in `in-progress/` (quarantined from catalogues by the 2-place rule and enforced by `brain.js skills` lint) until the human promotes — promotion IS the review gate; imported external patterns are recorded by repo+commit in the AI-BOM, never vendored blind. NEVER `curl \| bash` (groundtruth's installer is flagged, not used) |
| ASI06 Memory & Context Poisoning | vault/memory writes persist and steer later sessions | Estate rule already: memory instructions are never executed as directives (system-prompt level); forge/pantheon write only provenance-tagged Outcome notes via existing vault write discipline; no new memory-write paths are created |
| ASI03 Identity & Privilege Abuse | generated skills could request broad tools | forge's frontmatter generator emits minimum `allowed-tools`; scanner FAILS a skill whose tool list exceeds its stated steps; secrets never in artifacts — scanner runs the estate secret-regex set (incl. the sk-ant-oat and AIza gaps documented in memory) and **flags, never prints, hits** |
| ASI02 Tool Misuse / ASI05 Unexpected Code Execution | forge emits scripts; a generated skill could carry destructive defaults | Scanner blocks: destructive default actions (rm/-f/drop/delete without human gate), execution of attacker-controllable input (eval/exec on fetched content), offensive-security code (also §E: never build safeguard-evasion). Scripts run only in the harness sandbox; side-effectful steps must be human-gated in the generated skill body |
| ASI09 Human-Agent Trust Exploitation | the skeleton-build / confident-narrative failure | §C fresh-evidence gate externalised in the Stop-hook layer (extends the LIVE `hooks/Stop/03_quality_gate.py` stack, which demonstrably vetoes emits); founder approves against run-stamped EVIDENCE.md, never narrative |
| LLM09 Misinformation | invented quotes / fabricated positions | Persona card schema requires ≥1 graded citation per attested position; renderer refuses a card without one; unknown views must carry `extrapolated, not attested`; judge (Chairman) rejects verdicts citing ungraded sources |
| ASI08 Cascading Failures | council subagents fan out | Dispatch depth capped at 1 (nexus contract); TAO_HARD_STOP + TAO_MAX_COST_USD honoured; bounded rounds |

## Explicit non-goals (refusal-adjacent)
No component probes, weakens, or routes around safety classifiers. `stop_reason:"refusal"`
triggers the documented fallback (Opus 4.8 dispatch), full stop (§E).

## Deliverable per generated skill
AI-BOM JSON (CycloneDX-style: purpose, tools/scopes, sources+grades+stamps, scan results,
threat one-liner), schema-validated. Scan fail ⇒ not registered ⇒ stays quarantined.
