#!/usr/bin/env python3
"""CAO-only dashboard generator for the clean Continuous Agentic Ops package.

This intentionally renders only the Continuous Agentic Operations Supervisor
status so the clean branch does not import unrelated local dashboard backlog.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
STATUS_PATH = BASE_DIR / "dashboard" / "latest_continuous_agentic_ops_status.json"
SUMMARY_PATH = BASE_DIR / "DASHBOARD_STATUS_SUMMARY.md"
FEED_PATH = BASE_DIR / "dashboard_status_feed.jsonl"


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def load_status() -> dict[str, Any]:
    if not STATUS_PATH.exists():
        return {
            "status": "missing",
            "status_path": str(STATUS_PATH),
            "product_surface": "continuous_agentic_ops_supervisor",
        }
    return json.loads(STATUS_PATH.read_text(encoding="utf-8"))


def render_summary(status: dict[str, Any]) -> str:
    prohibited = status.get("prohibited_actions") or {}
    lines = [
        "# Agentic Nexus Dashboard Status Summary",
        "",
        f"Generated at: {utc_now_iso()}",
        "",
        "## Continuous Agentic Operations Supervisor",
        "",
        f"- Status: `{status.get('status') or status.get('supervisor_status') or status.get('proof_status') or 'unknown'}`",
        f"- Product surface: `{status.get('product_surface', 'continuous_agentic_ops_supervisor')}`",
        f"- Atomic claim ready: `{status.get('atomic_claim_ready', status.get('collision_prevention', 'unknown'))}`",
        f"- Dry-run gap jobs emitted: `{status.get('dry_run_gap_jobs_emitted', status.get('dry_run_jobs_emitted', 'unknown'))}`",
        f"- Human go/no-go preserved: `{status.get('human_go_no_go_preserved', True)}`",
        f"- Market/live launch disabled: `{status.get('market_launch_action_disabled', True)}`",
        "",
        "### Safety rendering",
        "",
        f"- deployment occurred: `{prohibited.get('deployment_occurred', False)}`",
        f"- production DB touched: `{prohibited.get('production_db_touched', False)}`",
        f"- secrets exposed/accessed: `{prohibited.get('secrets_accessed', False)}`",
        f"- OP/1Password retried: `{prohibited.get('op_or_1password_touched', False)}`",
        f"- Supabase touched: `{prohibited.get('supabase_touched', False)}`",
        f"- external execution enabled: `{prohibited.get('external_operator_execution', False)}`",
        f"- live runner enabled: `{prohibited.get('live_runner_enabled', False)}`",
        f"- BLOCKED-OP touched: `{prohibited.get('blocked_op_touched', False)}`",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    status = load_status()
    SUMMARY_PATH.write_text(render_summary(status), encoding="utf-8")
    FEED_PATH.write_text(json.dumps({"generated_at": utc_now_iso(), "surface": "continuous_agentic_ops_supervisor", "status": status}, sort_keys=False) + "\n", encoding="utf-8")
    print(json.dumps({"summary_path": str(SUMMARY_PATH), "feed_path": str(FEED_PATH), "status_path": str(STATUS_PATH)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
