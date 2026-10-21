---
type: wiki
name: Safety — autonomy levels, kill switch and one-tap approval (D7)
description: Autonomy levels and ONE kill switch for coding agents, one-tap founder approval for merge and deploy (SHA-bound Telegram card), prompt injection defence, append-only audit log, blast radius
updated: 2026-10-22
council: D7
---

# Safety and governance (D7)

## Bottom line

1. **Run the agents at "Approver" level, not "Observer".** The best-known public autonomy scale defines L4 Approver as "works on its own, brings the user in only for risky or pre-specified situations" and L5 Observer as full autonomy with monitoring ([Knight Institute / Feng et al.](https://knightcolumbia.org/content/levels-of-autonomy-for-ai-agents-1)). Our existing L0-L3 ladder (`autonomy-ladder`) already matches L4: L0-L2 run free, L3 (merge, prod deploy, secrets, deletes, spend) stops for the founder.
2. **One tap is only safe if the tap is bound to exactly what it approves.** Approval fatigue is real: about 93% of manual Claude Code prompts are accepted ([Anthropic](https://www.anthropic.com/engineering/claude-code-auto-mode)). So ask rarely, and make each ask a card showing the PR, the head SHA and the check result, valid only for that SHA.
3. **Replace our two kill switches with one HALT record** that every executor reads before each step, written by three doors (Telegram, Mission Control button, local file). Budget caps trip it rather than being a second switch.
4. **Our phone gate has never approved anything** (161 verdicts, 0 approvals; memory `phone-gate-approve-button-was-never-wired`). That memory is 42 days old and the Pi-Dev-Ops checkout it cites was stale; re-probe `/api/telegram/intake/status` before building. Fixing the return path is slice 1.

## Frameworks

**Autonomy levels.** Feng et al. define five levels by the human's role: Operator, Collaborator, Consultant, Approver, Observer, and argue autonomy is a design choice separate from capability ([Knight Institute](https://knightcolumbia.org/content/levels-of-autonomy-for-ai-agents-1)). Our ladder adds reversibility: the higher of reversibility and domain breadth sets the tier (local file `skills/autonomy-ladder/SKILL.md`). OWASP's agentic list frames the same idea as "least agency" ([OWASP GenAI](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/); the page body did not list the items when fetched, so item names come from secondary coverage: [Speakeasy](https://www.speakeasy.com/blog/owasp-agentic-top-10-explained)) [UNVERIFIED against the OWASP PDF].

**Claude Code permission modes.** Modes run from `default` (reads only) through `acceptEdits`, plan, auto, to `bypassPermissions` (everything, "isolated containers and VMs only"). Deny rules block in every mode including bypass; writes to protected paths are never auto-approved outside bypass ([Claude Code docs](https://code.claude.com/docs/en/permission-modes)). Auto mode uses a reasoning-blind classifier (sees user messages and tool calls, not the agent's prose or tool output), a server-side injection probe on tool results, and stops the session after 3 consecutive or 20 total denials. Anthropic's own numbers: 0.4% false positives but a 17% miss rate on overeager actions in a 52-case set, so "not a replacement for careful human review on high-stakes infrastructure" ([Anthropic](https://www.anthropic.com/engineering/claude-code-auto-mode)). Lesson: a classifier is a cheap L1/L2 filter, never the L3 gate.

**Codex.** Approval policy is separate from sandbox. `on-request` asks before leaving the sandbox or using the network; `never` disables prompts; `granular` keeps chosen categories interactive. Sandbox `workspace-write` keeps `.git` read-only and network off by default; `danger-full-access` is "not recommended" ([OpenAI Codex docs](https://learn.chatgpt.com/docs/agent-approvals-security)). Same pattern: contain first, ask second.

**GitHub environments.** Required reviewers (up to six, one must approve), "prevent self-review", wait timer and deployment-branch rules ([GitHub docs](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-deployments/managing-environments-for-deployment)). A rejected job fails the workflow, and approval releases the environment's secrets ([GitHub docs](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-deployments/reviewing-deployments)). This is server-side enforcement of record for deploys, independent of any agent.

**Interruptibility.** A 2026 consensus document summarises OpenAI's governance paper as requiring interruptibility via privileges outside the agent's reasoning loop ([Singapore Consensus](https://arxiv.org/pdf/2608.14611)) [UNVERIFIED: secondary summary; the OpenAI page returned 403 to us]. DeepMind's Frontier Safety Framework v3 reportedly added shutdown-resistance risk ([SiliconANGLE](https://siliconangle.com/2025/09/22/google-deepmind-expands-frontier-ai-safety-framework-counter-manipulation-shutdown-risks/)) [UNVERIFIED: primary text not read].

**Prompt injection.** Anthropic's guidance: treat every web page, document and ad as untrusted, limit what a browsing agent can do, layer training + classifiers + red teaming; even 1.4% attack success is "meaningful risk" ([Anthropic](https://www.anthropic.com/news/prompt-injection-defenses)). Codex says to treat web results as untrusted and be careful enabling network ([OpenAI Codex docs](https://learn.chatgpt.com/docs/agent-approvals-security)). NIST CAISI is collecting input on constraining and monitoring agent access ([NIST](https://www.nist.gov/news-events/news/2026/01/caisi-issues-request-information-about-securing-ai-agent-systems)).

## One-tap approval design

**What needs a tap (L3 only):** merge to a protected branch, production deploy, secret change, delete, new spend. Everything else (build, test, review, open PR, push feature branch) runs un-asked. Fewer asks means each ask is read.

**The card (Telegram inline button, one tap):**
- Plain-English line: "Merge PR #123 'Fix X' to main on RestoreAssist."
- Bound facts: head SHA (short), GitHub required-checks result, independent reviewer verdict, files-changed count, estimated cost, rollback in one sentence.
- Buttons: Approve / Reject / Open in Mission Control. Nothing else.
- Expiry: valid for that SHA only and a short window (suggest 24h, matching the existing release-review expiry). A new commit voids the card and a fresh one is sent.

**Return path (the broken part), per the [Telegram Bot API](https://core.telegram.org/bots/api#callbackquery):**
1. Webhook registered with `secret_token` (sent in `X-Telegram-Bot-Api-Secret-Token`) and `allowed_updates` containing `callback_query`. Our three files set `allowed_updates` to conflicting values without it, and `setWebhook` is exclusive, so exactly one owner must set it.
2. Set `TELEGRAM_OWNED_BOT_ID` (the RA-7434 guard refuses setWebhook without it); decide the single poller first (`getUpdates` cannot run alongside a webhook).
3. Handler checks `from.id` equals the founder's Telegram id, the nonce is unused, and the SHA still equals the PR head; then records the approval and answers the callback.
4. The executor, not the bot, re-verifies SHA, checks and expiry immediately before acting. Fails closed on any mismatch or if the store is unreachable.

**Enforcement of record:** for deploys, configure a GitHub environment with the founder as required reviewer, self-review prevented and deployment branches restricted. The agent's token must not hold merge or approve rights. Whether the Telegram tap can drive GitHub's approval via API: [UNVERIFIED; the reviewing-deployments page did not describe an API]. Fallback: the button opens GitHub's "Review deployments" page.

**Higher-risk variant:** secrets and deletes use the button to open Mission Control, which asks for a passkey or Touch ID. Still one tap plus a biometric. [UNVERIFIED: Telegram account-takeover resistance; treat a lost phone as a threat and HALT on it.]

**Proof it works:** a synthetic "approve test" card the founder taps weekly; the dashboard shows last successful tap time. A gate with zero approvals ever must read RED, not idle.

## One kill switch

**Name it HALT.** A single record (`halt: {on, by, at, reason}`) in the control store. It replaces `TAO_MAX_COST_USD` + `~/.claude/HARD_STOP` and the Telegram swarm switch.

- **Readers (every executor, every step):** mesh runner before each dispatch and task step, the PreToolUse hook on each of the three machines, the database write path, and the deploy and merge executors. Per the OpenAI summary above, the switch must live outside the model's reasoning loop.
- **Writers (three doors, one record):** Telegram `/halt` (founder id only), a red button in Mission Control, and `touch ~/.claude/HARD_STOP` as the offline fallback, mirrored into the record by a local watcher.
- **Budget caps feed it:** exceeding the per-run or weekly cost cap sets HALT with reason "budget", not a separate mechanism.
- **Fail closed:** each machine holds a short lease it must renew; if it cannot read HALT for N minutes it takes no new work. Unreachable equals halted.
- **Resume:** founder only, one tap, showing the reason.
- **Test:** monthly drill on all three machines, result shown on the dashboard. An untested switch is UNPROVEN.

## Blast radius, injection and audit (compact rules)

- **Blast radius:** worktree per task, sandbox on, `.git` and config paths protected, deny rules (valid in every mode), no prod credentials in the build lane, tokens without merge scope, branch protection on main, tested rollback before any L3 ask. Per our ladder: where prod is reachable from a shell, use a vetted whitelist or no shell.
- **Injection:** vault and web text is data. Agents reading untrusted pages get no secret access and no merge path; browsing and building never share a session. Anything a fetched page asks for that the founder did not request is ignored and logged.
- **Audit log:** append-only record per action: actor, tier, SHA, tap message id, outcome. Approvals and HALT events included. (Hash-chaining entries is our suggestion, not a source claim.)

## Musk lens

Delete first: two kill switches become one; the overlapping approval paths (phone gate, UG command-centre, PDO gate, chat prompts) become one card; approvals for L0-L2 vanish. Simplify: one record, one handler, one card format. Speed up: card readable in five seconds. Automate last: auto-attach the evidence (checks, review, rollback) to the card. Do not automate the tap.

## Trump lens

The scarce asset is the founder's thumb. Spend it only on merge, deploy, secrets, deletes and spend, and make each tap unmistakably worth it. Headline outcome: "Nothing ships without your tap, and one button stops everything." Leverage: GitHub environments and branch protection already enforce this server-side for free, so the agent cannot talk its way past it.

## Open questions

1. Is Telegram enough identity for merge-level taps, or do merges also need the passkey step? (Founder decision.)
2. Is the live webhook still `last_webhook_ok:false`? Re-probe before slice 1.
3. Does GitHub expose an approval API usable from the callback handler? Not confirmed.
4. Where does HALT live so it works when the database is down? (Candidate: shared file plus database mirror; unresolved.)
5. Do existing scoped grants (CARSI conveyor auto-merge) stay outside the tap rule? Brief says yes; confirm they also honour HALT.
6. Primary text of OpenAI's governance paper and DeepMind FSF v3 still unread.

## Sources (accessed 2026-10-22)

- https://knightcolumbia.org/content/levels-of-autonomy-for-ai-agents-1
- https://code.claude.com/docs/en/permission-modes
- https://www.anthropic.com/engineering/claude-code-auto-mode
- https://www.anthropic.com/news/prompt-injection-defenses
- https://learn.chatgpt.com/docs/agent-approvals-security
- https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-deployments/managing-environments-for-deployment
- https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-deployments/reviewing-deployments
- https://core.telegram.org/bots/api#callbackquery
- https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- https://www.speakeasy.com/blog/owasp-agentic-top-10-explained
- https://www.nist.gov/news-events/news/2026/01/caisi-issues-request-information-about-securing-ai-agent-systems
- https://arxiv.org/pdf/2608.14611
- https://siliconangle.com/2025/09/22/google-deepmind-expands-frontier-ai-safety-framework-counter-manipulation-shutdown-risks/
- Internal: ~/.claude/skills/autonomy-ladder/SKILL.md; memory phone-gate-approve-button-was-never-wired.md (09/09/2026, stale)
