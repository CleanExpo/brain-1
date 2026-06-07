#!/usr/bin/env python3
"""Local-only Continuous Agentic Operations Supervisor status/refill prototype.

This script does not execute external work. It reads local Agentic Nexus queue,
worker registry, DoD registry, and existing dashboard status artifacts, then writes
founder-only local status JSON plus dry-run job proposals.

Safety invariants: no OP/1Password, no Supabase, no psql, no production DB, no
deploy, no browser/Computer Use, no email, no Stripe/payments, no external
operator execution, no destructive action.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

BASE_DIR = Path(__file__).resolve().parent
TASK_QUEUE_PATH = BASE_DIR / "task_queue.jsonl"
WORKER_REGISTRY_PATH = BASE_DIR / "worker_registry.jsonl"
STATUS_PATH = BASE_DIR / "dashboard" / "latest_continuous_agentic_ops_status.json"
DRY_RUN_JOBS_PATH = BASE_DIR / "outputs" / "continuous_agentic_ops" / "dry_run_job_emissions.json"
AUDIT_PATH = BASE_DIR / "audit" / "continuous_agentic_ops_audit.jsonl"
EVIDENCE_PATH = BASE_DIR / "evidence" / "evidence_ledger.jsonl"
UNITE_HUB_DOD_REGISTRY_PATH = Path("/Users/phillmcgurk/Unite-Hub/project_dod_registry.jsonl")
RESTOREASSIST_DOD_STATUS_PATH = BASE_DIR / "dashboard" / "latest_restoreassist_dod_gap_closure_status.json"
DAILY_OPS_STATUS_PATH = BASE_DIR / "dashboard" / "latest_daily_ops_status.json"

PROHIBITED_ACTIONS: Dict[str, bool] = {
    "op_or_1password_touched": False,
    "supabase_touched": False,
    "psql_touched": False,
    "production_db_touched": False,
    "deployment_occurred": False,
    "secrets_accessed": False,
    "browser_or_computer_use": False,
    "email_sent": False,
    "stripe_or_payments_touched": False,
    "external_operator_execution": False,
    "new_vendor_introduced": False,
    "destructive_action": False,
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_iso(value: Any) -> Optional[datetime]:
    if not isinstance(value, str) or not value.strip():
        return None
    raw = value.strip()
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(raw)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def read_jsonl(path: Path) -> Tuple[List[Dict[str, Any]], List[str]]:
    if not path.exists():
        return [], [f"missing: {path}"]
    records: List[Dict[str, Any]] = []
    errors: List[str] = []
    with path.open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                obj = json.loads(stripped)
            except json.JSONDecodeError as exc:
                errors.append(f"{path.name}:{line_no}: {exc}")
                continue
            if isinstance(obj, dict):
                records.append(obj)
            else:
                errors.append(f"{path.name}:{line_no}: not a JSON object")
    return records, errors


def read_json(path: Path) -> Tuple[Dict[str, Any], Optional[str]]:
    if not path.exists():
        return {}, f"missing: {path}"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return {}, f"unreadable: {path}: {exc}"
    return data if isinstance(data, dict) else {}, None


def count_by(records: Iterable[Dict[str, Any]], key: str) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for rec in records:
        value = str(rec.get(key) or "unknown")
        counts[value] = counts.get(value, 0) + 1
    return counts


def stale_claims(tasks: List[Dict[str, Any]], now: datetime) -> List[Dict[str, Any]]:
    stale: List[Dict[str, Any]] = []
    for task in tasks:
        if task.get("status") != "claimed":
            continue
        exp = parse_iso(task.get("claim_lease_expires_at"))
        if exp is None:
            stale.append({
                "task_id": task.get("task_id"),
                "reason": "missing_or_invalid_claim_lease_expires_at",
                "claim_lease_expires_at": task.get("claim_lease_expires_at"),
                "assigned_worker_id": task.get("assigned_worker_id"),
            })
        elif exp <= now:
            stale.append({
                "task_id": task.get("task_id"),
                "reason": "claim_lease_expired",
                "claim_lease_expires_at": task.get("claim_lease_expires_at"),
                "assigned_worker_id": task.get("assigned_worker_id"),
            })
    return stale


def summarize_coverage_gaps(registry: List[Dict[str, Any]]) -> Dict[str, Any]:
    projects: List[Dict[str, Any]] = []
    gap_jobs: List[Dict[str, Any]] = []
    for project in registry:
        reqs = project.get("requirements") or []
        if not isinstance(reqs, list):
            reqs = []
        passed = [r for r in reqs if isinstance(r, dict) and r.get("status") == "passed"]
        missing = [r for r in reqs if isinstance(r, dict) and r.get("status") in ("missing", "failed", "blocked")]
        pct = round((len(passed) / len(reqs) * 100), 1) if reqs else 0.0
        projects.append({
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "coverage_pct": pct,
            "passed": len(passed),
            "requirements": len(reqs),
            "missing_or_blocked": len(missing),
            "completion_threshold_pct": round(float(project.get("completion_threshold") or 0) * 100, 1),
            "false_done_prevention_active": bool(project.get("false_done_prevention_active")),
        })
        for rank, req in enumerate(missing, start=1):
            if not isinstance(req, dict):
                continue
            gap_jobs.append({
                "job_id": f"cao-dod-gap-{project.get('project_id')}-{req.get('requirement_id')}",
                "source": "continuous_agentic_ops_supervisor.py",
                "dry_run_only": True,
                "project_id": project.get("project_id"),
                "project_name": project.get("project_name"),
                "requirement_id": req.get("requirement_id"),
                "priority": req.get("priority"),
                "hard_gate": bool(req.get("hard_gate")),
                "probe_type": req.get("probe_type"),
                "status": req.get("status"),
                "statement": req.get("description"),
                "recommended_action": "create safe local builder job only if probe has executable oracle and no prohibited boundary",
                "rank_within_project": rank,
            })
    projects.sort(key=lambda p: (p["coverage_pct"], p["project_id"] or ""))
    gap_jobs.sort(key=lambda j: (0 if j.get("hard_gate") else 1, str(j.get("priority") or "P9"), str(j.get("project_id") or "")))
    return {
        "projects": projects,
        "next_project_to_reconcile": projects[0] if projects else None,
        "coverage_gap_count": len(gap_jobs),
        "dry_run_gap_jobs": gap_jobs[:20],
    }


def build_status(write_audit: bool = False, write_evidence: bool = False) -> Dict[str, Any]:
    now_iso = utc_now_iso()
    now_dt = parse_iso(now_iso) or datetime.now(timezone.utc)
    tasks, task_errors = read_jsonl(TASK_QUEUE_PATH)
    workers, worker_errors = read_jsonl(WORKER_REGISTRY_PATH)
    dod_registry, dod_errors = read_jsonl(UNITE_HUB_DOD_REGISTRY_PATH)
    daily_ops, daily_err = read_json(DAILY_OPS_STATUS_PATH)
    restoreassist_dod, ra_err = read_json(RESTOREASSIST_DOD_STATUS_PATH)
    coverage = summarize_coverage_gaps(dod_registry)
    blocked = [t for t in tasks if str(t.get("status") or "").startswith("blocked")]
    claimed = [t for t in tasks if t.get("status") == "claimed"]
    queued = [t for t in tasks if t.get("status") in ("queued", "claim_pending")]
    status = {
        "schema_version": 1,
        "status": "local_supervisor_ready" if not task_errors else "local_supervisor_degraded",
        "generated_at": now_iso,
        "supervisor": {
            "name": "Continuous Agentic Operations Supervisor",
            "mode": "local_only_founder_visible",
            "external_execution_enabled": False,
            "production_execution_enabled": False,
            "blocked_op_lane_status": ((daily_ops.get("blocked_op_lane") or {}).get("status") or "parked"),
            "blocked_op_lane_reason": ((daily_ops.get("blocked_op_lane") or {}).get("reason") or "1Password CLI auth remains blocked; token path must not be retried"),
        },
        "queue": {
            "queue_path": str(TASK_QUEUE_PATH),
            "queue_size": len(tasks),
            "queued_jobs": len(queued),
            "claimed_jobs": len(claimed),
            "active_jobs": len(claimed),
            "blocked_jobs": len(blocked),
            "status_counts": count_by(tasks, "status"),
            "stale_claims": stale_claims(tasks, now_dt),
        },
        "workers": {
            "worker_registry_path": str(WORKER_REGISTRY_PATH),
            "machine_workers": len(workers),
            "status_counts": count_by(workers, "status"),
            "workers": [{
                "worker_id": w.get("worker_id"),
                "machine_id": w.get("machine_id") or w.get("host_id") or w.get("worker_id"),
                "machine_role": w.get("machine_role"),
                "status": w.get("status"),
                "current_task_id": w.get("current_task_id"),
                "last_heartbeat_at": w.get("last_heartbeat_at"),
            } for w in workers],
        },
        "coverage": coverage,
        "restoreassist_dod": {
            "coverage_pct": restoreassist_dod.get("coverage_pct") or restoreassist_dod.get("coverage_after_pct"),
            "status": restoreassist_dod.get("status") or restoreassist_dod.get("judgement") or "observed_from_existing_dashboard_if_present",
        },
        "senior_pm_conductor": {
            "status": "ready_for_local_refill_loop",
            "last_pm_refill": daily_ops.get("updated_at") or daily_ops.get("verification_updated_at"),
            "maintain_next_actions": "15-20 safe local actions from DoD gaps, forward-planner branches, and dashboard risks",
            "next_autonomous_project": (coverage.get("next_project_to_reconcile") or {}).get("project_id"),
        },
        "reviewer_gate": {
            "status": "designed_clean_context_required",
            "builder_context_visible_to_reviewer": False,
            "blocks_false_completion": True,
        },
        "dry_run_job_emissions": {
            "path": str(DRY_RUN_JOBS_PATH),
            "count": len(coverage.get("dry_run_gap_jobs") or []),
            "dry_run_only": True,
        },
        "input_errors": [e for e in (task_errors + worker_errors + dod_errors + ([daily_err] if daily_err else []) + ([ra_err] if ra_err else [])) if e],
        "safety_6a": PROHIBITED_ACTIONS | {"blocked_op_lane_preserved": True},
        "next_board_decision": "approve_controlled_real_supervisor_activation_after_clean_context_review_and_worker_gate_signoff",
    }
    STATUS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATUS_PATH.write_text(json.dumps(status, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    DRY_RUN_JOBS_PATH.parent.mkdir(parents=True, exist_ok=True)
    DRY_RUN_JOBS_PATH.write_text(json.dumps({
        "schema_version": 1,
        "generated_at": now_iso,
        "dry_run_only": True,
        "jobs": coverage.get("dry_run_gap_jobs") or [],
        "prohibited_actions": PROHIBITED_ACTIONS,
    }, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    audit_record = {
        "timestamp": now_iso,
        "event_type": "continuous_agentic_ops_supervisor_status_generated",
        "status_path": str(STATUS_PATH),
        "dry_run_jobs_path": str(DRY_RUN_JOBS_PATH),
        "queue_size": len(tasks),
        "coverage_gap_count": coverage.get("coverage_gap_count"),
        "next_project_to_reconcile": (coverage.get("next_project_to_reconcile") or {}).get("project_id"),
        "prohibited_actions": PROHIBITED_ACTIONS,
        "blocked_op_lane_preserved": True,
        "generated_by": "continuous_agentic_ops_supervisor.py",
    }
    if write_audit:
        AUDIT_PATH.parent.mkdir(parents=True, exist_ok=True)
        with AUDIT_PATH.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(audit_record, sort_keys=False) + "\n")
    if write_evidence:
        EVIDENCE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with EVIDENCE_PATH.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({
                "timestamp": now_iso,
                "event_type": "continuous_agentic_ops_supervisor_evidence",
                "evidence_type": "local_status_generation",
                "status_path": str(STATUS_PATH),
                "dry_run_jobs_path": str(DRY_RUN_JOBS_PATH),
                "supervisor_status": status["status"],
                "safety_6a": status["safety_6a"],
                "generated_by": "continuous_agentic_ops_supervisor.py",
            }, sort_keys=False) + "\n")
    return status


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate local Continuous Agentic Ops supervisor status")
    parser.add_argument("--write-audit", action="store_true")
    parser.add_argument("--write-evidence", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    status = build_status(write_audit=args.write_audit, write_evidence=args.write_evidence)
    if args.json:
        print(json.dumps(status, indent=2, sort_keys=False))
    else:
        print(json.dumps({
            "status": status["status"],
            "status_path": str(STATUS_PATH),
            "dry_run_jobs_path": str(DRY_RUN_JOBS_PATH),
            "queue_size": status["queue"]["queue_size"],
            "coverage_gap_count": status["coverage"]["coverage_gap_count"],
            "next_project_to_reconcile": (status["coverage"].get("next_project_to_reconcile") or {}).get("project_id"),
            "blocked_op_lane_preserved": status["safety_6a"]["blocked_op_lane_preserved"],
        }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
