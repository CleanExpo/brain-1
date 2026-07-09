# Outcome — Margot-for-CCW R&D + grill (2026-07-06)

**What was done.** Full /nexus R&D on Margot as CCW's omni-channel AI brand voice
(phone/email/booking/orders/marketing, 3 sites): 3 research subagents (CCW-CRM repo
recon; Twilio voice architecture + AU recording law; SDS/WHS compliance + Shopify
draft orders + ACCC scarcity limits) plus margot deep-research on omni-channel
persona architecture. /grill-me resolved all 8 open questions; appetite set at 6w
(Brisbane voice-live pilot).

**Evidence paths.** Sketches/07-margot-ccw.md (cited R&D report);
Grills/07-margot-ccw.md (resolved transcript); Pitches/07-margot-ccw.md (shaped);
CCW-CRM recon clone at session scratchpad ccw-crm-recon (HEAD 187606b).

**Key findings.** CCW-CRM already carries a signed-off phone-agent scaffold
(UNI-2140) — extend, don't greenfield; its knowledge layer is empty (no ingestion/
RAG, SDS PDFs never parsed) and draft-order-from-call was never built. Binding
technical constraint = AU-accent STT accuracy, not latency. Legal bright lines:
verbatim-only SDS (Moffatt v Air Canada; ACL s18), live-true scarcity only
(ACCC/Emma Sleep), NSW all-party recording consent via announcement.

**Still missing.** Linear filing blocked — every stored LINEAR_API_KEY is dead
(401), claude.ai connector needs re-auth, Composio key rejected. 17-ticket pack
ready in scratchpad margot-ccw-linear-pack.json. Per-site PBX discovery and SDS
PDF harvest are P0 tickets, not yet started.

**Handoff.** Shaping pack committed to CleanExpo/CCW-CRM PR #239 (docs/margot-knowledge-bot/), reviewer Muzamal9900 (Rana), Toby named in body; local canonical checkout created at ~/CCW-CRM.

**Next action.** Restore Linear auth (/mcp re-auth or fresh lin_api_ key in
~/Pi-CEO/Pi-Dev-Ops/.env.local), create/confirm CCW team, file epic + P0–P2
tickets from the pack.

**Approval requirement.** AU privacy counsel sign-off on the disclosure greeting
before go-live (compliance gate ticket); Phill sign-off to promote pitch status
shaped → ratified.
