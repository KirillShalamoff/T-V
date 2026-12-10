"""Run the expected SAT/UNSAT regression examples in examples/verify."""
from __future__ import annotations

from pathlib import Path

from vc_verify import VerificationError, verify_file


ROOT = Path(__file__).resolve().parent
EXAMPLES = ROOT / "examples" / "verify"
EXPECTED = {
    "sqrt.funny": "unsat",
    "abs.funny": "unsat",
    "sum_to.funny": "unsat",
    "sqrt_bad_inv.funny": "sat",
    "abs_bad_ensures.funny": "sat",
    "bad_assert.funny": "sat",
}


def main() -> int:
    failed = False
    print(f"{'file':<24} {'expected':<10} {'actual':<10} counterexample")
    print("-" * 88)
    for path in sorted(EXAMPLES.glob("*.funny")):
        expected = EXPECTED.get(path.name, "unknown")
        try:
            conditions = verify_file(path)
            if any(item.status == "sat" for item in conditions):
                actual = "sat"
                witness = next((item.counterexample for item in conditions if item.status == "sat"), {})
            elif conditions and all(item.status == "unsat" for item in conditions):
                actual, witness = "unsat", {}
            else:
                actual, witness = "unknown", {}
        except VerificationError as exc:
            actual, witness = "error", {"error": str(exc)}
        summary = ", ".join(f"{name}={value}" for name, value in sorted(witness.items())) or "-"
        print(f"{path.name:<24} {expected:<10} {actual:<10} {summary}")
        failed |= actual != expected
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())