#!/usr/bin/env python3
"""Website OS register self-audit.

Lists every piece with a blank or invalid field and every unknown piece on a
customer path. Exit 1 when either list is non-empty, exit 2 when the register
cannot be read. The charter's rule: a piece the system does not know is a defect;
the site cannot be called ready while an unknown sits on a customer path.
Usage: python3 -I website-os-register-audit.py <website-os-register.json>
"""
import json
import sys

REQUIRED_TEXT = [
    "name", "lives_at", "purpose", "state", "check",
    "customer_sees_on_failure", "fix_or_owner", "status", "priority",
]
REQUIRED_LIST = ["evidence", "failure_modes"]
VALID_STATUS = {"known", "partial", "unknown"}


def blank_fields(e):
    blanks = []
    for k in REQUIRED_TEXT:
        if not str(e.get(k) or "").strip():
            blanks.append(k)
    for k in REQUIRED_LIST:
        if not e.get(k):
            blanks.append(k)
    if not e.get("depends_on") and not e.get("depended_by"):
        blanks.append("depends_on/depended_by")
    if e.get("on_customer_path") is None:
        blanks.append("on_customer_path")
    status = str(e.get("status") or "").lower()
    if status not in VALID_STATUS:
        blanks.append("status(invalid)")
    if str(e.get("check") or "").strip().upper() == "NONE" and status == "known":
        blanks.append("check(NONE but status known)")
    ev = " ".join(str(x) for x in (e.get("evidence") or [])).lower()
    if status == "known" and ("model knowledge" in ev or "lead:" in ev):
        blanks.append("evidence(lead or model knowledge but status known)")
    return blanks


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            reg = json.load(f)
    except Exception as e:  # noqa: BLE001
        print(f"AUDIT UNPROVEN: cannot read register: {e}")
        return 2
    layers = reg.get("layers") or {}
    if not layers:
        print("AUDIT UNPROVEN: register holds no layers")
        return 2
    defects, unknown_on_path, total = [], [], 0
    for nn, L in sorted(layers.items()):
        for e in L.get("entries") or []:
            total += 1
            status = str(e.get("status") or "").lower()
            b = blank_fields(e)
            if b and status != "unknown":
                defects.append((e.get("id"), b))
            if status == "unknown" and e.get("on_customer_path"):
                unknown_on_path.append((e.get("id"), e.get("priority"), e.get("fix_or_owner")))
    print(f"pieces={total} layers={len(layers)} blank_field_defects={len(defects)} unknown_on_customer_path={len(unknown_on_path)}")
    for d in defects:
        print(f"DEFECT {d[0]}: {', '.join(d[1])}")
    for u in unknown_on_path:
        print(f"UNKNOWN-ON-PATH {u[0]} ({u[1] or 'P?'}): owner {u[2] or 'unassigned'}")
    if defects or unknown_on_path:
        print("AUDIT FAIL: the site cannot be called ready")
        return 1
    print("AUDIT PASS: no blank field, no unknown on a customer path")
    return 0


if __name__ == "__main__":
    sys.exit(main())
