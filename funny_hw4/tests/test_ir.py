import os
import random
import unittest
from copy import deepcopy

from funny_ir import (RunError, allocate, check_coloring, compile_source, optimize, run)
from funny_ir.opt import PASSES

EX = os.path.join(os.path.dirname(__file__), "..", "examples")


def build(src):
    p, errs = compile_source(src)
    assert not errs, errs
    return p


def ops(f):
    return [i.op for b in f.blocks for i in b.all_instrs()]


class TestOpt(unittest.TestCase):
    def test_const_fold(self):
        p = optimize(build("function f() returns (r: int) { r = 2 + 3 * 4; }"))
        f = p.get("f")
        self.assertEqual(run(p, "f", [])[0], (14,))
        self.assertEqual(f.count_instrs(), 1)          # ret 14

    def test_algebra(self):
        p = optimize(build("function f(x: int) returns (r: int) { r = (x * 1 + 0) - 0; }"))
        self.assertNotIn("mul", ops(p.get("f")))
        self.assertNotIn("add", ops(p.get("f")))

    def test_no_fold_div_zero(self):
        p = optimize(build("function f() returns (r: int) { r = 1 / 0; }"))
        self.assertIn("div", ops(p.get("f")))
        with self.assertRaises(RunError):
            run(p, "f", [])

    def test_dce(self):
        p = optimize(build("function f(x: int) returns (r: int) { u = x * 7; r = x; }"), ["dce"])
        self.assertNotIn("mul", ops(p.get("f")))

    def test_dce_keeps_calls(self):
        src = "function g(x: int) returns (r: int) { r = x; } function f(x: int) returns (r: int) { u = g(x); r = 1; }"
        self.assertIn("call", ops(optimize(build(src)).get("f")))

    def test_cse(self):
        src = "function f(x: int, y: int) returns (r: int) { a = x * y; b = y * x; r = a + b; }"
        p = optimize(build(src), ["cse"])
        self.assertEqual(ops(p.get("f")).count("mul"), 1)

    def test_cse_killed_by_assign(self):
        src = "function f(x: int) returns (r: int) { a = x + 1; x = 5; b = x + 1; r = a * 100 + b; }"
        p = build(src)
        q = optimize(deepcopy(p))
        self.assertEqual(run(p, "f", [1])[0], run(q, "f", [1])[0])

    def test_branch_fold(self):
        src = "function f() returns (r: int) { if (1 < 2) r = 5; else r = 6; }"
        p = optimize(build(src))
        self.assertEqual(len(p.get("f").blocks), 1)
        self.assertEqual(run(p, "f", [])[0], (5,))

    def test_flags(self):
        p = build("function f(x: int) returns (r: int) { r = x + 0; }")
        self.assertEqual(optimize(deepcopy(p), []).get("f").count_instrs(), p.get("f").count_instrs())
        self.assertLess(optimize(deepcopy(p), ["fold", "dce"]).get("f").count_instrs(), p.get("f").count_instrs())


class TestSemantics(unittest.TestCase):
    def test_short_circuit(self):
        src = "function f(a: int[], i: int) returns (r: int) { if (i < length(a) and a[i] > 0) r = 1; }"
        p = build(src)
        self.assertEqual(run(p, "f", [[5], 3])[0], (0,))    # a[3] не вычисляется
        self.assertEqual(run(p, "f", [[5], 0])[0], (1,))

    def test_bool_value(self):
        p = build("function f(x: int) returns (r: int) { ok = x > 1 and x < 5; if (ok) r = 1; }")
        self.assertEqual([run(p, "f", [v])[0][0] for v in (0, 2, 9)], [0, 1, 0])

    def test_array_value_semantics(self):
        src = "function f(a: int[]) returns (r: int[]) { b = a; b[0] = 9; r = b; }"
        p = build(src)
        self.assertEqual(run(p, "f", [[1, 2]])[0], ((9, 2),))

    def test_array_2d(self):
        src = "function f(m: int[][]) returns (r: int) { m[1][0] = 7; r = m[1][0] + m[0][0]; }"
        self.assertEqual(run(build(src), "f", [[[1], [2]]])[0], (8,))

    def test_shadowing(self):
        src = "function f() returns (r: int) { x = 1; if (x == 1) { x: int = 5; r = x; } r = r + x; }"
        self.assertEqual(run(build(src), "f", [])[0], (6,))

    def test_div_trunc(self):
        p = build("function f(a: int, b: int) returns (r: int) { r = a / b; }")
        self.assertEqual(run(p, "f", [-7, 2])[0], (-3,))

    def test_assert(self):
        p = build("function f(x: int) { assert x > 0; }")
        run(p, "f", [1])
        with self.assertRaises(RunError):
            run(p, "f", [0])

    def test_multi_return_call(self):
        src = ("function g(x: int) returns (a: int, b: int) { a = x; b = x + 1; }"
               "function f(x: int) returns (r: int) { g(x); r = x; }")
        self.assertEqual(run(build(src), "f", [3])[0], (3,))


class TestDifferential(unittest.TestCase):
    """Результаты до и после оптимизаций совпадают на случайных входах, для всех подмножеств проходов."""

    def check(self, src, fn, gen, n=40, subsets=None):
        base = build(src)
        rnd = random.Random(1)
        subsets = subsets or [PASSES, ["fold"], ["cse"], ["dce"], ["cfg"], ["fold", "dce"]]
        for en in subsets:
            opt = optimize(deepcopy(base), en)
            for _ in range(n):
                args = gen(rnd)
                try:
                    r1 = run(base, fn, args)[0]
                except RunError:
                    r1 = "err"
                try:
                    r2 = run(opt, fn, args)[0]
                except RunError:
                    r2 = "err"
                self.assertEqual(r1, r2, (en, args))

    def test_calc(self):
        self.check(open(f"{EX}/arith.fn").read(), "calc", lambda r: [r.randint(-200, 200)])
        self.check(open(f"{EX}/arith.fn").read(), "fact", lambda r: [r.randint(0, 12)])

    def test_bubble(self):
        self.check(open(f"{EX}/bubble.fn").read(), "bubble_sort",
                   lambda r: [[r.randint(-9, 9) for _ in range(r.randint(0, 7))]])

    def test_sum(self):
        def g(r):
            a = [r.randint(-5, 5) for _ in range(5)]
            return [a, r.randint(-1, 6)]
        self.check(open(f"{EX}/sum.fn").read(), "sum", g)

    def test_random_programs(self):
        rnd = random.Random(7)
        for _ in range(60):
            lines = []
            for k in range(rnd.randint(3, 8)):
                a, b = rnd.choice(["x", "y", "r", "1", "0", "3"]), rnd.choice(["x", "y", "r", "2", "1", "0"])
                v = rnd.choice(["x", "y", "r", "t"])
                e = f"{a} {rnd.choice(['+', '-', '*'])} {b}"
                if rnd.random() < 0.3:
                    lines.append(f"if ({a} < {b} or {b} == 1) {v} = {e}; else {v} = {b};")
                else:
                    lines.append(f"{v} = {e};")
            body = "t = 0; " + " ".join(lines)
            src = f"function f(x: int, y: int) returns (r: int) {{ {body} }}"
            self.check(src, "f", lambda r: [r.randint(-5, 5), r.randint(-5, 5)], n=8)


class TestRegalloc(unittest.TestCase):
    def test_valid_coloring(self):
        for fn in ("arith.fn", "bubble.fn", "sum.fn"):
            for opt in (False, True):
                p = build(open(f"{EX}/{fn}").read())
                if opt:
                    optimize(p)
                for f in p.functions:
                    for only_temps in (True, False):
                        self.assertTrue(check_coloring(allocate(f, only_temps)))

    def test_reuse(self):
        p = build("function f(x: int) returns (r: int) { r = (x + 1) + (x + 2) + (x + 3); }")
        res = allocate(p.get("f"))
        self.assertLess(res["n_colors"], len(res["nodes"]))


if __name__ == "__main__":
    unittest.main()
