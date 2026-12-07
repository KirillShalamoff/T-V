import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
COMPILER = ROOT / "funnyc.py"


class JvmBackendTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="funny-jvm-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "sample.funny"
        self.source.write_text(
            """function choose(n: int) returns r: int {
              if (n > 0) { r = n; } else { r = 0 - n; }
            }
            function sum_to(n: int) returns r: int {
              var i: int = 0;
              r = 0;
              while (i < n) {
                i = i + 1;
                r = r + i;
              }
            }
            function factorial(n: int) returns r: int {
              if (n <= 1) { r = 1; }
              else { r = n * factorial(n - 1); }
            }
            function divmod(a: int, b: int) returns q: int, r: int {
              q = a / b;
              r = a - q * b;
            }
            function pair_user(a: int, b: int) returns q: int, r: int {
              q, r = divmod(a, b);
            }
            function grow() returns r: int[] {
              var a: int[];
              a[0] = 42;
              a[3] = 17;
              r = a;
            }
            function copy() returns r: int[] {
              var a: int[] = [1, 2];
              var b: int[] = a;
              b[0] = 99;
              r = a;
            }
            function bool_value(flag: bool) returns r: bool {
              var local: bool = not flag;
              r = local;
            }
            function string_value(n: int) returns r: string {
              r = str(n) + "!";
            }
            function string_size(s: string) returns r: int {
              r = length(s);
            }
            function string_equal(a: string, b: string) returns r: bool {
              r = a == b;
            }
            function divide_by_zero() returns r: int {
              r = 1 / 0;
            }
            function read_oob() returns r: int {
              var a: int[] = [1];
              r = a[1];
            }
            function write_negative() returns r: int {
              var a: int[];
              a[0 - 1] = 2;
              r = 0;
            }
            function assertion() returns r: int {
              assert false;
              r = 9;
            }
            function assertion_skips_trap() returns r: int {
              assert 1 / 0 == 0;
              r = 11;
            }
            """,
            encoding="utf-8",
        )

    def run_funny(self, function, *arguments, extra=()):
        command = [sys.executable, str(COMPILER), "run", str(self.source),
                   "--func", function]
        if arguments:
            command.extend(["--args", *arguments])
        command.extend(extra)
        return subprocess.run(command, text=True, capture_output=True, check=False)

    def test_arithmetic_branch_loop_and_recursion(self):
        self.assertEqual(self.run_funny("choose", "-8").stdout.strip(), "8")
        self.assertEqual(self.run_funny("sum_to", "10").stdout.strip(), "55")
        self.assertEqual(self.run_funny("factorial", "6").stdout.strip(), "720")

    def test_array_growth_and_copy_is_immutable(self):
        self.assertEqual(self.run_funny("grow").stdout.strip(), "[42, 0, 0, 17]")
        self.assertEqual(self.run_funny("copy").stdout.strip(), "[1, 2]")

    def test_multiple_returns_and_call_from_another_function(self):
        self.assertEqual(self.run_funny("divmod", "17", "5").stdout.strip(), "(3, 2)")
        self.assertEqual(self.run_funny("pair_user", "17", "5").stdout.strip(), "(3, 2)")

    def test_boolean_parameters_locals_and_return(self):
        self.assertEqual(self.run_funny("bool_value", "1").stdout.strip(), "false")
        self.assertEqual(self.run_funny("bool_value", "false").stdout.strip(), "true")

    def test_string_calls_comparison_and_length(self):
        self.assertEqual(self.run_funny("string_value", "42").stdout.strip(), "42!")
        self.assertEqual(self.run_funny("string_size", "hello").stdout.strip(), "5")
        self.assertEqual(self.run_funny("string_equal", "same", "same").stdout.strip(), "true")

    def test_jvm_runtime_exceptions_are_reported(self):
        for function, expected in (
            ("divide_by_zero", "EXCEPTION:ArithmeticException:/ by zero"),
            ("read_oob", "EXCEPTION:ArrayIndexOutOfBoundsException:"),
            ("write_negative", "EXCEPTION:ArrayIndexOutOfBoundsException:"),
        ):
            with self.subTest(function=function):
                result = self.run_funny(function)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertTrue(result.stderr.strip().startswith(expected), result.stderr)

    def test_runtime_assertions_are_optional(self):
        skipped = self.run_funny("assertion_skips_trap")
        self.assertEqual(skipped.returncode, 0, skipped.stderr)
        self.assertEqual(skipped.stdout.strip(), "11")
        checked = self.run_funny("assertion", extra=("--runtime-asserts",))
        self.assertEqual(checked.returncode, 2, checked.stderr)
        self.assertTrue(checked.stderr.startswith("EXCEPTION:AssertionError:Funny assertion failed"),
                        checked.stderr)

    def test_compile_can_keep_jasmin(self):
        output = self.root / "compiled"
        result = subprocess.run(
            [sys.executable, str(COMPILER), "compile", str(self.source),
             "-o", str(output), "--keep-j"],
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((output / "sample.j").is_file())
        self.assertTrue((output / "sample.class").is_file())
        custom = self.run_funny("choose", "8", extra=("--class-name", "CustomJvm"))
        self.assertEqual(custom.returncode, 0, custom.stderr)
        self.assertEqual(custom.stdout.strip(), "8")


if __name__ == "__main__":
    unittest.main()
