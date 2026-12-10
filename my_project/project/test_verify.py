import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from vc_verify import verify_file, verify_source


ROOT = Path(__file__).resolve().parent
EXAMPLES = ROOT / "examples" / "verify"
COMPILER = ROOT / "funnyc.py"


@unittest.skipUnless(shutil.which("z3"), "z3 executable is required for VC verification")
class VerificationTests(unittest.TestCase):
    def test_correct_examples_are_proved(self):
        for filename in ("sqrt.funny", "abs.funny", "sum_to.funny"):
            with self.subTest(filename=filename):
                conditions = verify_file(EXAMPLES / filename)
                self.assertTrue(conditions)
                self.assertTrue(all(item.status == "unsat" for item in conditions),
                                [(item.name, item.status) for item in conditions])

    def test_incorrect_examples_have_counterexamples(self):
        for filename in ("sqrt_bad_inv.funny", "abs_bad_ensures.funny", "bad_assert.funny"):
            with self.subTest(filename=filename):
                conditions = verify_file(EXAMPLES / filename)
                failed = [item for item in conditions if item.status == "sat"]
                self.assertTrue(failed, [(item.name, item.status) for item in conditions])
                self.assertTrue(all(item.counterexample for item in failed))

    def test_quantifiers_and_array_theory(self):
        programs = (
            "q(n: int) returns r: bool ensures forall(j: int | j == j) { r = true; }",
            "q(a: int[]) returns r: bool ensures a[0] == a[0] { r = true; }",
        )
        for program in programs:
            with self.subTest(program=program):
                conditions = verify_source(program)
                self.assertTrue(conditions)
                self.assertTrue(all(item.status == "unsat" for item in conditions),
                                [(item.name, item.status) for item in conditions])

    def test_verify_cli_and_smt_dump(self):
        with tempfile.TemporaryDirectory(prefix="funny-vc-") as temporary:
            result = subprocess.run(
                [sys.executable, str(COMPILER), "verify", str(EXAMPLES / "sqrt.funny"),
                 "--dump-smt", temporary],
                text=True, capture_output=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("VERIFIED (unsat)", result.stdout)
            smt_files = list(Path(temporary).glob("*.smt2"))
            self.assertEqual(len(smt_files), 4)
            self.assertTrue(all("(check-sat)" in path.read_text(encoding="utf-8")
                                and "(get-model)" in path.read_text(encoding="utf-8")
                                for path in smt_files))

            failed = subprocess.run(
                [sys.executable, str(COMPILER), "verify", str(EXAMPLES / "bad_assert.funny")],
                text=True, capture_output=True, check=False,
            )
            self.assertEqual(failed.returncode, 1, failed.stdout)
            self.assertIn("FAILED (sat)", failed.stdout)
            self.assertIn("counterexample:", failed.stdout)


if __name__ == "__main__":
    unittest.main()