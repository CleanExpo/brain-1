#!/usr/bin/env python3
"""Brain-1 post-ingest loop: ingest -> index -> git publish -> SQL/corpus.

SOP: seek-latest-before-task (Wiki/seek-latest-before-task.md). Run after every wiki
ingest, and with --seek before starting any task that depends on the vault.

Usage:
  python3 post_ingest.py --seek          # fetch published main, fast-forward/merge, report
  python3 post_ingest.py                 # refresh OKF indexes, commit them, merge
                                         # origin/main, push main, sync Supabase wiki_pages
  python3 post_ingest.py --full-sync     # same, but sync every page, not only changed ones
  python3 post_ingest.py --from-hook     # called by .git/hooks/post-commit (detached)
  python3 post_ingest.py --status        # print the last run's status JSON

Outcome is one of PASS, FAIL or UNAVAILABLE per stage, written to
~/.local/state/brain1-post-ingest/status.json (publish runs only; --seek writes
seek-status.json, so --status always shows the last publish). Never force-pushes, never stages
anything except index.md files the indexer rewrote, never prints a credential.
Exit codes: 0 all stages PASS; 1 a stage FAILED; 2 a stage was UNAVAILABLE
(e.g. no credential, another run holds the lock); 3 merge conflict (aborted, BLOCKED).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

# Default to the vault this file lives in, so the loop works wherever a machine keeps its
# checkout (MacBook ~/2nd-brain, Mini "~/2nd Brain"). A fixed home path made the Mini report
# UNAVAILABLE (UNI-3311, 11/11/2026).
REPO = Path(os.environ.get("BRAIN1_REPO", str(Path(__file__).resolve().parents[2]))).resolve()
INDEX_ROOTS = [REPO / "2nd Brain", REPO / "Wiki"]
OKF = REPO / "2nd Brain" / "_system" / "okf-index.py"
SYNC = Path(os.environ.get(
    "BRAIN1_SYNC_SCRIPT",
    str(Path.home() / "Pi-Dev-Ops" / "scripts" / "sync_wiki_to_supabase.py")))
ENV_STORE = Path.home() / ".hermes" / ".env"
ENV_KEY = "SUPABASE_UNITE_GROUP_SERVICE_KEY"
STATE = Path.home() / ".local" / "state" / "brain1-post-ingest"
LOCK = STATE / "lock"
GUARD = "BRAIN1_POST_INGEST_RUNNING"


def git(*args: str, check: bool = False) -> subprocess.CompletedProcess:
    env = dict(os.environ, **{GUARD: "1"})
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True,
                          text=True, env=env, check=check)


def write_status(status: dict) -> None:
    STATE.mkdir(parents=True, exist_ok=True)
    status["finished_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    # A seek run never overwrites the publish record: status.json (what --status prints)
    # always describes the last publish run, so its PASS means index+push+corpus passed.
    name = "seek-status.json" if status.get("mode") == "seek" else "status.json"
    (STATE / name).write_text(json.dumps(status, indent=2), encoding="utf-8")


def ahead_behind() -> tuple[int, int]:
    out = git("rev-list", "--left-right", "--count", "HEAD...origin/main").stdout.split()
    return (int(out[0]), int(out[1])) if len(out) == 2 else (-1, -1)


def seek(status: dict) -> int:
    """Seek latest: fetch the published source and reconcile before work starts."""
    if git("fetch", "-q", "origin").returncode != 0:
        status["seek"] = "UNAVAILABLE: git fetch failed"
        return 2
    ahead, behind = ahead_behind()
    status["before"] = {"ahead": ahead, "behind": behind}
    if behind > 0:
        r = git("merge", "--no-edit", "origin/main")
        if r.returncode != 0:
            git("merge", "--abort")
            status["seek"] = "BLOCKED: merge conflict with origin/main; resolve by hand"
            return 3
    ahead, behind = ahead_behind()
    status["after"] = {"ahead": ahead, "behind": behind}
    status["seek"] = "PASS" if behind == 0 else "FAIL: still behind origin/main"
    return 0 if behind == 0 else 1


def refresh_indexes(status: dict) -> int:
    if not OKF.exists():
        status["index"] = f"UNAVAILABLE: {OKF} missing"
        return 2
    for root in INDEX_ROOTS:
        if root.is_dir():
            r = subprocess.run([sys.executable, str(OKF), str(root)], capture_output=True, text=True)
            if r.returncode != 0:
                status["index"] = f"FAIL: okf-index.py on {root.name}: {r.stderr.strip()[:300]}"
                return 1
    # Keep only indexes whose content changed (drop date-only churn), per wiki-ingest step 6.
    changed = []
    for line in git("diff", "--numstat", "--", ":(glob)**/index.md").stdout.splitlines():
        parts = line.split("\t", 2)
        if len(parts) != 3:
            continue
        path = parts[2].strip('"')
        if parts[0] == "1" and parts[1] == "1":
            git("checkout", "--", path)
        else:
            changed.append(path)
    # Drop new index.md files in folders git does not track (e.g. skipped image dumps).
    for path in git("ls-files", "--others", "--exclude-standard", "--",
                    ":(glob)**/index.md").stdout.splitlines():
        folder = str(Path(path).parent)
        tracked = git("ls-files", "--", folder).stdout.strip()
        if tracked:
            changed.append(path)
        else:
            (REPO / path).unlink(missing_ok=True)
    if changed:
        git("add", "--", *changed)
        r = git("commit", "-q", "-m",
                "index: refresh OKF indexes (post-ingest loop)\n\n"
                "Generated by 2nd Brain/_system/post_ingest.py "
                "(SOP seek-latest-before-task).")
        if r.returncode != 0:
            status["index"] = f"FAIL: commit: {(r.stderr or r.stdout).strip()[:300]}"
            return 1
    status["index"] = f"PASS ({len(changed)} index files committed)"
    return 0


def publish(status: dict) -> int:
    branch = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if branch != "main":
        status["publish"] = f"UNAVAILABLE: on branch {branch}, publish runs from main only"
        return 2
    rc = seek(status)
    if rc != 0:
        status["publish"] = "BLOCKED: could not reconcile with origin/main"
        return rc
    ahead, _ = ahead_behind()
    if ahead > 0:
        r = git("push", "origin", "HEAD:main")
        if r.returncode != 0:
            status["publish"] = f"FAIL: push: {r.stderr.strip()[-300:]}"
            return 1
    git("fetch", "-q", "origin")
    head = git("rev-parse", "HEAD").stdout.strip()
    remote = git("rev-parse", "origin/main").stdout.strip()
    status["head"], status["origin_main"] = head, remote
    status["publish"] = "PASS" if head == remote else "FAIL: HEAD != origin/main after push"
    return 0 if head == remote else 1


def resolve_key() -> str:
    if not ENV_STORE.exists():
        return ""
    for line in ENV_STORE.read_text(encoding="utf-8").splitlines():
        if line.startswith(ENV_KEY + "="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def sync_corpus(status: dict, full: bool) -> int:
    if not SYNC.exists():
        status["corpus"] = f"UNAVAILABLE: {SYNC} missing"
        return 2
    key = resolve_key()
    if not key:
        status["corpus"] = f"UNAVAILABLE: {ENV_KEY} not found in its store"
        return 2
    env = dict(os.environ, SUPABASE_SERVICE_ROLE_KEY=key,
               BRAIN1_WIKI_DIR=str(REPO / "2nd Brain" / "Wiki"))
    args = [sys.executable, str(SYNC)] + ([] if full else ["--since-last"])
    r = subprocess.run(args, capture_output=True, text=True, env=env)
    STATE.mkdir(parents=True, exist_ok=True)
    (STATE / "last-sync.log").write_text(r.stdout + r.stderr, encoding="utf-8")
    lines = [ln for ln in r.stdout.splitlines() if ln.strip()]
    summary = lines[-1].strip() if lines else ""
    failed = sum(1 for ln in lines if ln.lstrip().startswith("x "))
    if r.returncode != 0 or failed:
        status["corpus"] = f"FAIL: {summary} ({failed} page errors, rc={r.returncode})"
        return 1
    status["corpus"] = f"PASS: {summary}"
    return 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seek", action="store_true")
    ap.add_argument("--full-sync", action="store_true")
    ap.add_argument("--from-hook", action="store_true")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args(argv)
    if a.status:
        p = STATE / "status.json"
        print(p.read_text() if p.exists() else '{"result": "UNKNOWN: never run"}')
        return 0
    if a.from_hook and os.environ.get(GUARD):
        return 0  # commit made by this loop itself; do not recurse
    STATE.mkdir(parents=True, exist_ok=True)
    try:
        LOCK.mkdir()
    except FileExistsError:
        if time.time() - LOCK.stat().st_mtime < 1800:
            print("UNAVAILABLE: another post-ingest run holds the lock")
            return 2
        LOCK.rmdir()
        LOCK.mkdir()
    status: dict = {"mode": "seek" if a.seek else "publish", "repo": str(REPO)}
    try:
        if a.seek:
            rc = seek(status)
        else:
            rc = refresh_indexes(status)
            if rc == 0:
                rc = publish(status)
            if rc == 0:
                rc = sync_corpus(status, a.full_sync)
        status["result"] = {0: "PASS", 1: "FAIL", 2: "UNAVAILABLE", 3: "BLOCKED"}.get(rc, "FAIL")
        write_status(status)
        print(json.dumps(status, indent=2))
        return rc
    finally:
        LOCK.rmdir()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
