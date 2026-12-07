"""
CLI HW4.

    python -m funny_ir prog.fn                       # IR до и после оптимизаций + метрики
    python -m funny_ir prog.fn --format json         # то же в JSON
    python -m funny_ir prog.fn --no-cse --no-dce     # отключить отдельные оптимизации (fold, cse, dce, cfg)
    python -m funny_ir prog.fn --only fold,dce       # включить только перечисленные
    python -m funny_ir prog.fn -O0                   # без оптимизаций
    python -m funny_ir prog.fn --dot-cfg out/        # CFG в DOT (до и после) в каталог
    python -m funny_ir prog.fn --conflicts           # граф конфликтов и раскраска
    python -m funny_ir prog.fn --run f 3 "[1,2,3]"   # выполнить f до и после оптимизаций и сравнить
"""
import argparse
import json
import os
import sys
from copy import deepcopy

from . import (PASSES, RunError, allocate, cfg_dot, check_coloring, compile_source, conflict_dot,
               conflict_text, optimize, run)


def metrics(prog, only_temps=True):
    rows = {}
    for f in prog.functions:
        r = allocate(f, only_temps)
        rows[f.name] = {"blocks": len(f.blocks), "instrs": f.count_instrs(),
                        "temps": sum(1 for v in f.variables() if v.startswith("%")),
                        "colors": r["n_colors"]}
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(prog="funny_ir", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("-O0", dest="o0", action="store_true", help="не оптимизировать")
    for p in PASSES:
        ap.add_argument(f"--no-{p}", action="store_true", help=f"отключить {p}")
    ap.add_argument("--only", help="список включённых оптимизаций через запятую")
    ap.add_argument("--no-infer", action="store_true")
    ap.add_argument("--dot-cfg", metavar="DIR", help="записать CFG (DOT) до/после в каталог")
    ap.add_argument("--conflicts", action="store_true", help="граф конфликтов и раскраска (после оптимизаций)")
    ap.add_argument("--all-vars", action="store_true", help="раскрашивать не только временные, но и все переменные")
    ap.add_argument("--dot-conflicts", metavar="DIR", help="граф конфликтов в DOT")
    ap.add_argument("--run", nargs="+", metavar="ARG", help="ФУНКЦИЯ арг... — выполнить до/после и сравнить")
    a = ap.parse_args(argv)

    try:
        text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    except OSError as e:
        print(f"{a.file}: {e}", file=sys.stderr)
        return 2
    before, errs = compile_source(text, not a.no_infer)
    if errs:
        for e in errs:
            print(f"{a.file}:{e}", file=sys.stderr)
        return 1
    if a.o0:
        enabled = []
    elif a.only is not None:
        enabled = [x for x in a.only.split(",") if x]
        bad = [x for x in enabled if x not in PASSES]
        if bad:
            print(f"неизвестные оптимизации: {bad}; доступны {PASSES}", file=sys.stderr)
            return 2
    else:
        enabled = [p for p in PASSES if not getattr(a, "no_" + p)]
    after = optimize(deepcopy(before), enabled)
    mb, ma = metrics(before, not a.all_vars), metrics(after, not a.all_vars)

    if a.format == "json":
        print(json.dumps({"enabled": enabled, "before": before.to_dict(), "after": after.to_dict(),
                          "metrics": {"before": mb, "after": ma}}, ensure_ascii=False, indent=2))
    else:
        print("=== IR до оптимизаций ===\n" + str(before))
        print(f"\n=== IR после оптимизаций ({', '.join(enabled) or 'нет'}) ===\n" + str(after))
        print("\n=== Метрики (до -> после) ===")
        for n in mb:
            b, c = mb[n], ma[n]
            print(f"{n}: блоки {b['blocks']}->{c['blocks']}, инструкции {b['instrs']}->{c['instrs']}, "
                  f"временные {b['temps']}->{c['temps']}, цветов {b['colors']}->{c['colors']}")
    if a.conflicts:
        for f in after.functions:
            r = allocate(f, not a.all_vars)
            assert check_coloring(r)
            print(f"\n=== Граф конфликтов {f.name}: {len(r['nodes'])} вершин, цветов {r['n_colors']} ===")
            print(conflict_text(r))
    for d, kind in ((a.dot_cfg, "cfg"), (a.dot_conflicts, "conf")):
        if d:
            os.makedirs(d, exist_ok=True)
            for tag, prog in (("before", before), ("after", after)):
                for f in prog.functions:
                    if kind == "cfg":
                        s = cfg_dot(f)
                    else:
                        s = conflict_dot(f, allocate(f, not a.all_vars))
                    with open(os.path.join(d, f"{f.name}.{kind}.{tag}.dot"), "w", encoding="utf-8") as fh:
                        fh.write(s)
    if a.run:
        fn, raw = a.run[0], a.run[1:]
        args = [json.loads(x) for x in raw]
        res = []
        for tag, prog in (("до", before), ("после", after)):
            try:
                r, steps = run(prog, fn, args)
                res.append((r, steps))
                print(f"\nrun {fn}{tuple(args)} {tag}: {r}, шагов {steps}")
            except RunError as e:
                res.append(("ошибка: " + str(e), 0))
                print(f"\nrun {fn} {tag}: ошибка: {e}")
        if res[0][0] != res[1][0]:
            print("РЕЗУЛЬТАТЫ РАЗЛИЧАЮТСЯ", file=sys.stderr)
            return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
