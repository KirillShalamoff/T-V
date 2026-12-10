"""Run frontend, HW4 IR/optimization, and JVM integration suites."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SUITES = (
    ("Frontend (run_tests.py)", [sys.executable, "run_tests.py"]),
    ("IR and optimizations", [sys.executable, "-m", "unittest", "ir_pipeline.tests.test_ir_pipeline"]),
    ("JVM backend", [sys.executable, "-m", "unittest", "test_jvm"]),
    ("VC verification", [sys.executable, "-m", "unittest", "test_verify"]),
)


def main() -> int:
    results = []
    for label, command in SUITES:
        completed = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
        results.append((label, completed.returncode))
        output = completed.stdout + completed.stderr
        print(f"\n=== {label} ===")
        if completed.returncode == 0:
            summaries = [line for line in output.splitlines()
                         if "ИТОГО:" in line or "Ran " in line or line.strip() == "OK"
                         or "ВСЁ ПРОШЛО" in line]
            print("\n".join(summaries) if summaries else "PASS")
        else:
            print(output.rstrip())
            print(f"FAILED (exit {completed.returncode})")
    print("\n=== Итог ===")
    for label, status in results:
        print(f"{'PASS' if status == 0 else 'FAIL'}  {label}")
    passed = sum(status == 0 for _, status in results)
    print(f"Наборы тестов: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
