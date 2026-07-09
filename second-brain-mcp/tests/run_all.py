"""Run every suite as a subprocess and aggregate. Exit 0 only if ALL green.

This is what `docker build` RUNs and what `docker run … test` re-runs:
green build == all suites green.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent

SUITES = [
    "run_tests.py",          # 39 checks — core engine
    "test_multidevice.py",   # 10 checks — two-device semantics
    "test_registry.py",      # registry, auto-detect, loud failures
    "test_inheritance.py",   # read-down / write-local
    "test_isolation.py",     # sibling isolation, both server modes
    "test_hardening.py",     # adversarial-review regressions
    "smoke_real_fastmcp.py", # real stdio handshake, both server modes
]


def main() -> None:
    failures = []
    for suite in SUITES:
        print(f"\n=== {suite} " + "=" * max(0, 60 - len(suite)))
        result = subprocess.run([sys.executable, str(TESTS_DIR / suite)])
        if result.returncode != 0:
            failures.append(suite)
    print("\n" + "=" * 64)
    if failures:
        print(f"FAILED suites: {', '.join(failures)}")
        sys.exit(1)
    print(f"ALL {len(SUITES)} SUITES GREEN")


if __name__ == "__main__":
    main()
