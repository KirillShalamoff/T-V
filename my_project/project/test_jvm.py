import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from semantic import analyze
from ir_pipeline.interpreter import ImmutableIntArray, Interpreter
from ir_pipeline.lowering import lower_program
from ir_pipeline.optimize import OptimizationOptions, optimize_program


ROOT = Path(__file__).resolve().parent
COMPILER = ROOT / "funnyc.py"
OPTIMIZED = ("--opt=const,algebraic,dce,cse",)
NO_OPT = ("--no-opt",)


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
            function grow_ok() returns r: bool {
              var a: int[];
              a[0] = 42;
              a[3] = 17;
              r = length(a) == 4 and a[0] == 42 and a[1] == 0 and a[2] == 0 and a[3] == 17;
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
            function assert_bad() returns r: int {
              assert false;
              r = 1;
            }
            function assume_bad() returns r: int {
              assume false;
              r = 2;
            }
            function requires_bad(n: int) returns r: int
              requires n > 10
            {
              r = n;
            }
            function ensures_bad() returns r: int
              ensures false
            {
              r = 3;
            }
            function invariant_bad() returns r: int {
              var i: int = 0;
              r = 4;
              while (i < 0) invariant false {
                i = i + 1;
              }
            }
            function contracts_valid(n: int) returns r: int
              requires n >= 0
              ensures r >= 0
            {
              var i: int = 0;
              r = 0;
              while (i < n) invariant i <= n {
                i = i + 1;
                r = r + i;
              }
              assert r >= 0;
              assume n >= 0;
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

    def compile_source(self, source: str, name="negative.funny"):
        path = self.root / name
        path.write_text(source, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(COMPILER), "compile", str(path),
             "-o", str(self.root / f"out-{name}")],
            text=True, capture_output=True, check=False,
        )

    @staticmethod
    def _format_interpreter(value):
        if isinstance(value, ImmutableIntArray):
            return "[" + ", ".join(map(str, value.values)) + "]"
        if isinstance(value, tuple):
            return "(" + ", ".join(map(str, value)) + ")"
        if isinstance(value, bool):
            return str(value).lower()
        return str(value)

    def _interpreter_result(self, function, args, optimized):
        analysis = analyze(self.source.read_text(encoding="utf-8"))
        self.assertTrue(analysis.ok, analysis.errors)
        module = lower_program(analysis.program)
        if optimized:
            module = optimize_program(
                module,
                OptimizationOptions(const_prop=True, algebra=True, dce=True, cse=True),
            )
        return Interpreter(module).run(function, args)

    def test_arithmetic_branch_loop_and_recursion(self):
        self.assertEqual(self.run_funny("choose", "-8").stdout.strip(), "8")
        self.assertEqual(self.run_funny("sum_to", "10").stdout.strip(), "55")
        self.assertEqual(self.run_funny("factorial", "6").stdout.strip(), "720")

    def test_array_growth_and_copy_is_immutable(self):
        self.assertEqual(self.run_funny("grow").stdout.strip(), "[42, 0, 0, 17]")
        self.assertEqual(self.run_funny("grow_ok").stdout.strip(), "true")
        self.assertEqual(self.run_funny("copy").stdout.strip(), "[1, 2]")

    def test_multiple_returns_and_call_from_another_function(self):
        self.assertEqual(self.run_funny("divmod", "17", "5").stdout.strip(), "(3, 2)")
        self.assertEqual(self.run_funny("pair_user", "17", "5").stdout.strip(), "(3, 2)")
        output = self.root / "multi-return"
        compiled = subprocess.run(
            [sys.executable, str(COMPILER), "compile", str(self.source), "-o", str(output),
             "--no-opt", "--keep-j"],
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(compiled.returncode, 0, compiled.stderr)
        jasmin = (output / "sample.j").read_text(encoding="utf-8")
        self.assertIn(".method public static divmod(II)[I", jasmin)
        self.assertIn("iaload", jasmin)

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

    def test_runtime_assertions_cover_all_contract_forms(self):
        cases = (
            ("assert_bad", ()),
            ("assume_bad", ()),
            ("requires_bad", ("0",)),
            ("ensures_bad", ()),
            ("invariant_bad", ()),
        )
        for function, arguments in cases:
            with self.subTest(function=function):
                normal = self.run_funny(function, *arguments)
                self.assertEqual(normal.returncode, 0, normal.stderr)
                checked = self.run_funny(function, *arguments, extra=("--runtime-asserts",))
                self.assertEqual(checked.returncode, 2, checked.stderr)
                self.assertTrue(checked.stderr.startswith("EXCEPTION:AssertionError:"), checked.stderr)

    def test_valid_contracts_run_with_runtime_checks_enabled(self):
        result = self.run_funny("contracts_valid", "5", extra=("--runtime-asserts",))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "15")

    def test_jvm_matches_interpreter_with_and_without_optimizations(self):
        cases = (
            ("sum_to", [8], ["8"]),
            ("grow", [], []),
            ("copy", [], []),
            ("pair_user", [17, 5], ["17", "5"]),
        )
        for function, values, cli_args in cases:
            for optimized, flags in ((False, NO_OPT), (True, OPTIMIZED)):
                with self.subTest(function=function, optimized=optimized):
                    expected = self._format_interpreter(
                        self._interpreter_result(function, values.copy(), optimized)
                    )
                    actual = self.run_funny(function, *cli_args, extra=flags)
                    self.assertEqual(actual.returncode, 0, actual.stderr)
                    self.assertEqual(actual.stdout.strip(), expected)

    def test_compile_time_errors_report_position_and_codes(self):
        cases = (
            ("function f() returns r: int { r = ; }", "at 1:", None),
            ("function f() returns r: int { r = true; }", "E201", None),
            ("function f(p: int) returns r: int { p = 2; r = p; }", "E211", None),
            ("function f(a: int[]) returns r: int { a[0] = 2; r = 0; }", "E211", None),
            ("function f() returns r: int { r = missing(1); }", "E104", None),
            ("function g(a: int) returns r: int { r = a; } "
             "function f() returns r: int { r = g(); }", "E204", None),
            ("function g(a: int) returns r: int { r = a; } "
             "function f() returns r: int { r = g(true); }", "E205", None),
            ("function g() returns q: int, r: int { q = 1; r = 2; } "
             "function f() returns r: int { var a: int; var b: int; var c: int; "
             "a, b, c = g(); r = a; }", "E212", None),
            ("function g() returns q: int, r: int { q = 1; r = 2; } "
             "function f() returns r: int { var a: bool; var b: int; "
             "a, b = g(); r = b; }", "E201", None),
        )
        for index, (source, expected, _) in enumerate(cases):
            with self.subTest(index=index, expected=expected):
                result = self.compile_source(source, f"invalid-{index}.funny")
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertIn(expected, result.stderr)
                self.assertRegex(result.stderr, r"at \d+:\d+")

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
