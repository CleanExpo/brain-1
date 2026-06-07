#!/usr/bin/env python3
"""Focused tests for the Continuous Agentic Operations Supervisor local prototype."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import continuous_agentic_ops_atomic_claim_dry_run as claim_dry_run
import continuous_agentic_ops_supervisor as supervisor


class ContinuousAgenticOpsSupervisorTests(unittest.TestCase):
    def test_atomic_claim_dry_run_has_single_winner_and_no_live_queue_touch(self) -> None:
        proof = claim_dry_run.run_proof()
        self.assertEqual(proof["proof_status"], "passed")
        self.assertEqual(proof["first_claim"]["claim_status"], "atomic_task_claimed")
        self.assertEqual(proof["second_claim"]["claim_status"], "atomic_task_already_claimed")
        self.assertTrue(proof["collision_prevention"])
        self.assertFalse(proof["live_task_queue_touched"])
        self.assertFalse(proof["prohibited_actions"]["production_db_touched"])
        self.assertFalse(proof["prohibited_actions"]["external_operator_execution"])

    def test_stale_claim_detection_shape(self) -> None:
        now = datetime(2026, 6, 7, 3, 40, tzinfo=timezone.utc)
        tasks = [
            {"task_id": "fresh", "status": "claimed", "claim_lease_expires_at": "2026-06-07T04:00:00Z"},
            {"task_id": "stale", "status": "claimed", "claim_lease_expires_at": "2026-06-07T03:00:00Z", "assigned_worker_id": "pc-worker-01"},
            {"task_id": "bad", "status": "claimed", "claim_lease_expires_at": "not-a-date"},
            {"task_id": "queued", "status": "queued"},
        ]
        stale = supervisor.stale_claims(tasks, now)
        self.assertEqual([s["task_id"] for s in stale], ["stale", "bad"])
        self.assertEqual(stale[0]["reason"], "claim_lease_expired")
        self.assertEqual(stale[1]["reason"], "missing_or_invalid_claim_lease_expires_at")

    def test_coverage_gap_job_emission_shape_and_next_project(self) -> None:
        registry = [
            {"project_id": "green", "project_name": "Green", "completion_threshold": 0.9, "false_done_prevention_active": True,
             "requirements": [{"requirement_id": "g1", "status": "passed"}]},
            {"project_id": "carsi", "project_name": "CARSI", "completion_threshold": 0.9, "false_done_prevention_active": True,
             "requirements": [
                 {"requirement_id": "c1", "status": "passed", "priority": "P1", "hard_gate": False, "probe_type": "path_exists", "description": "ok"},
                 {"requirement_id": "c2", "status": "missing", "priority": "P0", "hard_gate": True, "probe_type": "command", "description": "missing executable oracle"},
             ]},
        ]
        summary = supervisor.summarize_coverage_gaps(registry)
        self.assertEqual(summary["next_project_to_reconcile"]["project_id"], "carsi")
        self.assertEqual(summary["coverage_gap_count"], 1)
        job = summary["dry_run_gap_jobs"][0]
        self.assertTrue(job["dry_run_only"])
        self.assertEqual(job["project_id"], "carsi")
        self.assertEqual(job["recommended_action"], "create safe local builder job only if probe has executable oracle and no prohibited boundary")

    def test_status_generation_writes_founder_status_and_preserves_safety(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_s:
            tmp = Path(tmp_s)
            task_queue = tmp / "task_queue.jsonl"
            worker_registry = tmp / "worker_registry.jsonl"
            dod_registry = tmp / "dod.jsonl"
            daily_status = tmp / "daily.json"
            restore_status = tmp / "ra.json"
            status_path = tmp / "status.json"
            dry_jobs = tmp / "jobs.json"
            task_queue.write_text(json.dumps({"task_id": "t1", "status": "queued"}) + "\n", encoding="utf-8")
            worker_registry.write_text(json.dumps({"worker_id": "w1", "status": "available", "machine_role": "mac-mini-supervisor"}) + "\n", encoding="utf-8")
            dod_registry.write_text(json.dumps({"project_id": "carsi", "project_name": "CARSI", "completion_threshold": 0.9, "false_done_prevention_active": True, "requirements": [{"requirement_id": "r1", "status": "missing", "priority": "P0", "hard_gate": True, "probe_type": "path_exists", "description": "artifact missing"}]}) + "\n", encoding="utf-8")
            daily_status.write_text(json.dumps({"blocked_op_lane": {"status": "parked"}, "updated_at": "2026-06-07T00:00:00Z"}), encoding="utf-8")
            restore_status.write_text(json.dumps({"coverage_pct": 100, "status": "green"}), encoding="utf-8")
            with mock.patch.object(supervisor, "TASK_QUEUE_PATH", task_queue), \
                 mock.patch.object(supervisor, "WORKER_REGISTRY_PATH", worker_registry), \
                 mock.patch.object(supervisor, "UNITE_HUB_DOD_REGISTRY_PATH", dod_registry), \
                 mock.patch.object(supervisor, "DAILY_OPS_STATUS_PATH", daily_status), \
                 mock.patch.object(supervisor, "RESTOREASSIST_DOD_STATUS_PATH", restore_status), \
                 mock.patch.object(supervisor, "STATUS_PATH", status_path), \
                 mock.patch.object(supervisor, "DRY_RUN_JOBS_PATH", dry_jobs):
                status = supervisor.build_status()
            self.assertEqual(status["status"], "local_supervisor_ready")
            self.assertEqual(status["queue"]["queue_size"], 1)
            self.assertEqual(status["workers"]["machine_workers"], 1)
            self.assertEqual(status["coverage"]["next_project_to_reconcile"]["project_id"], "carsi")
            self.assertTrue(status["safety_6a"]["blocked_op_lane_preserved"])
            self.assertFalse(status["safety_6a"]["production_db_touched"])
            self.assertFalse(status["safety_6a"]["deployment_occurred"])
            self.assertTrue(status_path.exists())
            self.assertTrue(dry_jobs.exists())

    def test_reviewer_gate_shape(self) -> None:
        status = supervisor.build_status()
        self.assertEqual(status["reviewer_gate"]["status"], "designed_clean_context_required")
        self.assertFalse(status["reviewer_gate"]["builder_context_visible_to_reviewer"])
        self.assertTrue(status["reviewer_gate"]["blocks_false_completion"])


if __name__ == "__main__":
    unittest.main()
