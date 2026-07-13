#!/usr/bin/env python3
"""
Queue-hygiene guard — keeps the nexus work-discovery queue clean at the SINK.

The phantom-evidence / dead-sediment items in Decisions/continuous-work-queue.jsonl
are produced by a live hermes gateway LLM agent (not a patchable generator), so
this deterministic guard runs AFTER it and self-heals the queue every pass:

  DROP an item (older than --stale-days) if EITHER
    (a) it cites evidence_paths but NONE of them exist on disk  [hallucinated], OR
    (b) its status/level is a dead state (carry_forward/blocked/skipped)  [sediment]
  KEEP everything else. Items newer than --stale-days are always kept (write-race
  grace). Unparseable lines are kept verbatim (never lose data).

Reversible: the full pre-prune queue is copied to _archive/queue-hygiene-last-backup.jsonl
and dropped items are appended to _archive/queue-hygiene-pruned-<date>.jsonl.

Usage:
  python3 queue_hygiene_guard.py --dry-run           # report only, no writes
  python3 queue_hygiene_guard.py                      # prune in place
  python3 queue_hygiene_guard.py --stale-days 7
"""
import argparse, json, os, shutil, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

BRAIN = Path(__file__).resolve().parent.parent           # ~/2nd-brain
QUEUE = BRAIN / "Decisions" / "continuous-work-queue.jsonl"
ARCHIVE = BRAIN / "Decisions" / "_archive"
DEAD = {"carry_forward", "blocked", "skipped"}


def evidence_all_missing(item: dict) -> bool:
    evs = item.get("evidence_paths") or []
    if not evs:
        return False                                     # no evidence cited → not "hallucinated"
    def exists(e):
        if not isinstance(e, str):
            return False
        p = Path(e) if os.path.isabs(e) else (BRAIN / e)
        return p.exists()
    return not any(exists(e) for e in evs)


def is_stale(item: dict, cutoff: str) -> bool:
    g = (item.get("generated_at") or item.get("created_at") or "")[:10]
    return g != "" and g < cutoff                        # empty date → treated as fresh (kept)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--queue", default=str(QUEUE))
    ap.add_argument("--stale-days", type=int, default=3)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    qpath = Path(args.queue)
    if not qpath.exists():
        print(f"queue not found: {qpath}"); return 2
    cutoff = (datetime.now(timezone.utc) - timedelta(days=args.stale_days)).date().isoformat()

    keep, pruned, bad = [], [], 0
    for line in qpath.read_text(errors="ignore").splitlines():
        s = line.strip()
        if not s:
            continue
        try:
            item = json.loads(s)
        except Exception:
            keep.append(line); bad += 1; continue        # keep unparseable verbatim
        drop = is_stale(item, cutoff) and (evidence_all_missing(item) or
                                           (item.get("status") or item.get("level")) in DEAD)
        (pruned if drop else keep).append(line if not drop else json.dumps(item, ensure_ascii=False))

    total = len(keep) + len(pruned)
    print(f"queue: {qpath}")
    print(f"  total parsed+kept-bad: {total + 0}  (unparseable kept: {bad})")
    print(f"  KEEP: {len(keep)}   PRUNE: {len(pruned)}   (stale cutoff < {cutoff})")
    if not pruned:
        print("  nothing to prune — queue is clean."); return 0
    if args.dry_run:
        print("  [dry-run] no writes. Sample pruned:")
        for l in pruned[:3]:
            d = json.loads(l); print(f"    - {d.get('id','?')} status={d.get('status') or d.get('level')} evid_missing={evidence_all_missing(d)}")
        return 0

    ARCHIVE.mkdir(parents=True, exist_ok=True)
    shutil.copy2(qpath, ARCHIVE / "queue-hygiene-last-backup.jsonl")     # full undo anchor
    today = datetime.now(timezone.utc).date().isoformat()
    with (ARCHIVE / f"queue-hygiene-pruned-{today}.jsonl").open("a") as f:
        f.write("\n".join(pruned) + "\n")
    tmp = qpath.with_suffix(".jsonl.tmp")
    tmp.write_text("\n".join(keep) + ("\n" if keep else ""))
    os.replace(tmp, qpath)                                               # atomic
    print(f"  pruned {len(pruned)} → _archive/queue-hygiene-pruned-{today}.jsonl; backup → queue-hygiene-last-backup.jsonl")
    return 0


if __name__ == "__main__":
    sys.exit(main())
