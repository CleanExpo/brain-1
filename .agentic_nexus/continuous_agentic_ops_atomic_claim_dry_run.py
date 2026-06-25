#!/usr/bin/env python3
"""Dry-run-only atomic claim proof for the Continuous Agentic Ops supervisor.

Creates an isolated fixture workspace under outputs/continuous_agentic_ops,
claims one local task through a fixture-only atomic claim function, proves a
second worker cannot claim the same task, and writes a proof JSON.

It never touches the live task_queue.jsonl and intentionally does not import
shared backlog code that is outside the clean CAO package scope.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict

BASE_DIR = Path(__file__).resolve().parent
WORKSPACE = BASE_DIR / "outputs" / "continuous_agentic_ops" / "atomic_claim_dry_run_workspace"
PROOF_PATH = BASE_DIR / "outputs" / "continuous_agentic_ops" / "atomic_claim_dry_run_proof.json"
TASK_ID = "cao_atomic_claim_dry_run_task"


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def seed_workspace(force: bool = True) -> None:
    if force and WORKSPACE.exists():
        shutil.rmtree(WORKSPACE)
    (WORKSPACE / "audit").mkdir(parents=True, exist_ok=True)
    task = {
        "task_id": TASK_ID,
        "title": "CAO atomic claim dry-run task",
        "project": "Continuous Agentic Operations Supervisor",
        "source": "continuous_agentic_ops_atomic_claim_dry_run.py",
        "intent": "Prove Mac mini / PC worker claim collision prevention in a fixture workspace.",
        "friction": "multiple local machines could otherwise write the same ticket/repo",
        "gap": "atomic claim proof required before continuous supervisor activation",
        "desired_outcome": "exactly one worker can claim the task; second worker is refused",
        "business_value": "prevents duplicate agent work and false completion",
        "priority": "high",
        "risk_level": "low",
        "status": "queued",
        "required_agent_type": "Local Builder Agent",
        "assigned_agent_id": "safe-local-builder",
        "assigned_worker_id": None,
        "session_file": "examples/session_local_builder.json",
        "required_scopes": ["read:task_queue", "write:fixture_workspace"],
        "evidence_required": ["claim_proof", "refusal_proof"],
        "approval_required": False,
        "diagnostic_required": False,
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    (WORKSPACE / "task_queue.jsonl").write_text(json.dumps(task, sort_keys=False) + "\n", encoding="utf-8")


def _load_tasks(queue_path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in queue_path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _write_tasks(queue_path: Path, tasks: list[dict[str, Any]]) -> None:
    queue_path.write_text("".join(json.dumps(task, sort_keys=False) + "\n" for task in tasks), encoding="utf-8")


def attempt_fixture_claim(workspace: Path, task_id: str, worker_id: str, *, now: datetime, lease_window_minutes: int = 30) -> dict[str, Any]:
    """Fixture-only atomic claim.

    Uses O_CREAT|O_EXCL for a task-specific claim file so the first claimant wins
    and later claimants are refused. This is intentionally local-only and scoped
    to the proof workspace.
    """
    claim_path = workspace / "audit" / f"{task_id}.claim"
    try:
        fd = os.open(str(claim_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return {
            "claim_status": "atomic_task_already_claimed",
            "task_id": task_id,
            "worker_id": worker_id,
            "claim_path": str(claim_path),
        }
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump({"task_id": task_id, "worker_id": worker_id, "claimed_at": now.isoformat()}, fh)
        fh.write("\n")

    queue_path = workspace / "task_queue.jsonl"
    tasks = _load_tasks(queue_path)
    lease_expires = (now + timedelta(minutes=lease_window_minutes)).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    for task in tasks:
        if task.get("task_id") == task_id:
            task["status"] = "claimed"
            task["assigned_worker_id"] = worker_id
            task["claimed_at"] = now.replace(microsecond=0).isoformat().replace("+00:00", "Z")
            task["claim_lease_expires_at"] = lease_expires
            task["updated_at"] = utc_now_iso()
    _write_tasks(queue_path, tasks)
    return {
        "claim_status": "atomic_task_claimed",
        "task_id": task_id,
        "worker_id": worker_id,
        "claim_path": str(claim_path),
        "lease_expires_at": lease_expires,
    }


def run_proof() -> Dict[str, Any]:
    seed_workspace(force=True)
    now = datetime.now(timezone.utc)
    first = attempt_fixture_claim(
        WORKSPACE,
        TASK_ID,
        "mac-mini-supervisor-01",
        now=now,
        lease_window_minutes=30,
    )
    second = attempt_fixture_claim(
        WORKSPACE,
        TASK_ID,
        "pc-worker-01",
        now=now,
        lease_window_minutes=30,
    )
    tasks = _load_tasks(WORKSPACE / "task_queue.jsonl")
    target = tasks[0] if tasks else {}
    proof = {
        "schema_version": 1,
        "proof_status": "passed" if first.get("claim_status") == "atomic_task_claimed" and second.get("claim_status") == "atomic_task_already_claimed" and target.get("assigned_worker_id") == "mac-mini-supervisor-01" else "failed",
        "generated_at": utc_now_iso(),
        "workspace": str(WORKSPACE),
        "proof_path": str(PROOF_PATH),
        "live_task_queue_touched": False,
        "first_claim": first,
        "second_claim": second,
        "final_task_status": target.get("status"),
        "final_assigned_worker_id": target.get("assigned_worker_id"),
        "claim_lease_expires_at": target.get("claim_lease_expires_at"),
        "collision_prevention": first.get("claim_status") == "atomic_task_claimed" and second.get("claim_status") == "atomic_task_already_claimed",
        "prohibited_actions": {
            "op_or_1password_touched": False,
            "supabase_touched": False,
            "psql_touched": False,
            "production_db_touched": False,
            "deployment_occurred": False,
            "secrets_accessed": False,
            "browser_or_computer_use": False,
            "external_operator_execution": False,
        },
    }
    PROOF_PATH.parent.mkdir(parents=True, exist_ok=True)
    PROOF_PATH.write_text(json.dumps(proof, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    return proof


def main() -> int:
    parser = argparse.ArgumentParser(description="Run CAO atomic-claim dry-run proof")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    proof = run_proof()
    print(json.dumps(proof if args.json else {
        "proof_status": proof["proof_status"],
        "proof_path": proof["proof_path"],
        "collision_prevention": proof["collision_prevention"],
        "live_task_queue_touched": proof["live_task_queue_touched"],
    }, indent=2, sort_keys=False))
    return 0 if proof["proof_status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
