"""
ый всегда ведёт в ловушку (TRAP).
"""
import argparse
import json
import os
import sys

from .dot_export import export_dot
from .pipeline import build
from .runtime import DFA
from .serialize import write_csv
from .spec import DEFAULT_SPEC
from .testing import load_custom_tests, run_tests


def main(argv=None):
    """Точка входа CLI. Возвращает код возврата: 0 — всё хорошо, 1 — есть упавшие тесты."""
    # RawDescriptionHelpFormatter сохраняет переводы строк в docstring модуля (справка -h).
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--spec", help="файл со спецификацией токенов (по умолчанию вшитая)")
    ap.add_argument("--outdir", default="out", help="куда писать результаты (по умолчанию ./out)")
    ap.add_argument("--no-tests", action="store_true", help="не запускать тесты")
    ap.add_argument("--tokenize", metavar="STR",
                    help="токенизировать строку (поддерживает \\n, \\t, \\r)")
    ap.add_argument("--seed", type=int, default=12345,
                    help="зерно для случайных тестов (по умолчанию 12345)")
    ap.add_argument("--dot", action="store_true",
                    help="сохранить nfa.dot, dfa.dot, min_dfa.dot (Graphviz)")
    ap.add_argument("--tests", metavar="FILE.json", help="свои тесты (JSON: ключи match и lex)")
    ap.add_argument("--no-builtin-tests", action="store_true",
                    help="не запускать вшитые match/lex тесты (дифференциальные остаются)")
    args = ap.parse_args(argv)

    # 1. Читаем спецификацию и строим автомат (весь конвейер: pipeline.build).
    spec = open(args.spec, encoding="utf-8").read() if args.spec else DEFAULT_SPEC
    art = build(spec)
    st = art["stats"]
    print(f"NFA: {st['nfa_states']} states | DFA: {st['dfa_states']} | "
          f"minimal DFA: {st['min_dfa_states']} (trap = state {art['dfa_json']['trap']}) | "
          f"char classes: {st['char_classes']}")

    # 2. Сохраняем сериализованный автомат: JSON (главный) и CSV (таблица + классы).
    os.makedirs(args.outdir, exist_ok=True)
    with open(os.path.join(args.outdir, "dfa.json"), "w", encoding="utf-8") as f:
        json.dump(art["dfa_json"], f, ensure_ascii=False, indent=1)
    write_csv(art["dfa_json"], args.outdir)
    print(f"saved: {args.outdir}/dfa.json, dfa_table.csv, dfa_classes.csv")
    if args.dot:
        export_dot(art, args.outdir)
        print(f"saved: {args.outdir}/nfa.dot, dfa.dot, min_dfa.dot")

    # 3. Если попросили — токенизируем строку из командной строки.
    if args.tokenize is not None:
        # Командная строка не умеет передавать "\n" как перевод строки, поэтому для
        # ASCII-аргументов с «\» расшифровываем escape-последовательности вручную.
        text = args.tokenize.encode("utf-8").decode("unicode_escape", errors="ignore") \
            if "\\" in args.tokenize and args.tokenize.isascii() else args.tokenize
        for t in DFA(art["json_roundtrip"]).tokenize(text):
            print(t)

    if args.no_tests:
        return 0

    # 4. Тесты: встроенные + (необязательно) свои из JSON.
    custom = load_custom_tests(args.tests) if args.tests else None
    results = run_tests(art, args.seed, custom, builtin=not args.no_builtin_tests)
    for r in results:
        # Печатаем: основные тесты, свои тесты, итоговые строки проверок и ВСЕ упавшие.
        if (r["kind"] in ("match", "lex") or r["kind"].startswith("custom")
                or r["status"] == "FAIL" or "(" in r["kind"] or r["kind"].startswith("differential")):
            print(f"[{r['status']}] {r['kind']:<7} {r['input']!r:<40} -> {r['actual']!r}"
                  + ("" if r["status"] == "PASS" else f"   (expected {r['expected']!r})"))

    failed = sum(r["status"] == "FAIL" for r in results)
    with open(os.path.join(args.outdir, "test_report.json"), "w", encoding="utf-8") as f:
        json.dump({"total": len(results), "failed": failed, "results": results},
                  f, ensure_ascii=False, indent=1)
    print(f"\nTests: {len(results) - failed}/{len(results)} passed, "
          f"report: {args.outdir}/test_report.json")
    return 1 if failed else 0       # ненулевой код возврата — для CI/скриптов


if __name__ == "__main__":
    sys.exit(main())
