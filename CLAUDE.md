# brain-1 agent rules (Claude Code entry point)

## Guardrails (every session)

- **Never wait on a step you can do.** Do every part of the request, then the next useful one. Stop only for money,
  production or live data, secrets, deletion or a merge.
- **Never spend money.** Never touch production or a live database without the gate.
- **This repo is public.** Never write a secret, client data or private personal detail into it.
- **Prove it.** Say "done" only with a tool result from this session. Say plainly what was not checked.
- **Australian and New Zealand by default:** Australian English, DD/MM/YYYY, AEST/AEDT; give the NZ position where it differs.
- **Review lane:** use the reviewer the release gate currently accepts. The founder's newest instruction wins.

Start every task with `/spm`; it picks skills from the skills library index. Don't load skills that aren't needed.

## The repo

The estate's shared knowledge. The vault is the `2nd Brain/` folder: read `2nd Brain/CLAUDE.md` before writing any note.
Find a known fact with `node "2nd Brain/_system/brain.js" find "<question>"`; check the indexes with the same file and `check`.
At the start and end of any task, follow `2nd Brain/Wiki/seek-latest-before-task.md`.

<!-- TRD-INTEGRATION-START -->
## Mandatory Truth, Research & Deliver gate
Before declaring factual reports, training, scopes, reviews or research verified, invoke the `trd-truth-research-deliver` skill in this repository. Collect original evidence, independently challenge with Claude and JEV, and obtain a PASS from the trusted executable gate before release. HOLD/BLOCK is not release-ready. Do not invent source facts or reviewer attestations. See `.trd/README.md`.
<!-- TRD-INTEGRATION-END -->
