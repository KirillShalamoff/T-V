"""
CLI семантического анализа Funny.

    python -m funny_sema prog.fn                    # аннотированный AST (дерево с типами)
    python -m funny_sema prog.fn --format json      # аннотированный AST в JSON
    python -m funny_sema prog.fn --symbols          # + таблицы символов функций
    python -m funny_sema prog.fn --no-infer         # отключить вывод типов локальных (бонус)
    python -m funny_sema - < prog.fn                # stdin

Диагностика (синтаксическая и семантическая) — в stderr: файл:строка:столбец: ошибка: сообщение.
Код возврата: 0 — ошибок нет, 1 — есть ошибки, 2 — файл не прочитан.
"""
import argparse
import json
import sys

from funny_parser.ast import to_dict, to_tree

from . import analyze


def _caret(src_lines, d):
    if 1 <= d.line <= len(src_lines):
        line = src_lines[d.line - 1].rstrip("\r")
        return f"    {line}\n    {' ' * (d.col - 1)}^"
    return ""


def _symbols_text(prog):
    out = []
    for f in prog.functions:
        out.append(f"function {f.name}: {getattr(f, 'ty', '?')}")
        for s in getattr(f, "symbols", []):
            extra = "  (выведен)" if s.get("inferred") else ""
            out.append(f"  {'  ' * s['scope']}{s['name']}: {s['ty']}  [{s['kind']}, {s['line']}:{s['col']}]{extra}")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="funny_sema", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="файл с программой на Funny или '-' (stdin)")
    ap.add_argument("--format", choices=["tree", "json"], default="tree")
    ap.add_argument("--no-pos", action="store_true", help="не выводить позиции в AST")
    ap.add_argument("--no-infer", action="store_true",
                    help="не выводить типы локальных переменных (присваивание неизвестному имени — ошибка)")
    ap.add_argument("--symbols", action="store_true", help="вывести таблицы символов")
    args = ap.parse_args(argv)

    name = "<stdin>" if args.file == "-" else args.file
    try:
        text = sys.stdin.read() if args.file == "-" else open(args.file, encoding="utf-8").read()
    except OSError as e:
        print(f"{name}: не удалось прочитать файл: {e}", file=sys.stderr)
        return 2

    prog, syn, sem = analyze(text, infer_locals=not args.no_infer)
    errors = [("syntax", d) for d in syn] + [("semantic", d) for d in sem]

    src_lines = text.split("\n")
    for phase, d in errors:
        tag = "синтаксическая ошибка" if phase == "syntax" else "ошибка"
        print(f"{name}:{d.line}:{d.col}: {tag}: {d.message}", file=sys.stderr)
        c = _caret(src_lines, d)
        if c:
            print(c, file=sys.stderr)

    with_pos = not args.no_pos
    if args.format == "json":
        out = {"ok": not errors,
               "ast": None if syn else to_dict(prog, with_pos),
               "errors": [dict(d.to_dict(), phase=p) for p, d in errors]}
        print(json.dumps(out, ensure_ascii=False, indent=2))
    elif not syn:
        print(to_tree(prog, with_pos))
        if args.symbols:
            print("\n" + _symbols_text(prog))

    if errors:
        print(f"найдено ошибок: {len(errors)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
