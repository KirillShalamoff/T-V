"""
CLI парсера Funny.

    python -m funny_parser prog.fn                 # AST (дерево) в stdout
    python -m funny_parser prog.fn --format json   # AST в JSON
    python -m funny_parser - < prog.fn             # чтение из stdin
    python -m funny_parser prog.fn --tokens        # только токены с позициями

Диагностика: stderr, формат  файл:строка:столбец: ошибка: сообщение  + строка с кареткой.
Код возврата: 0 — ошибок нет, 1 — есть синтаксические/лексические ошибки, 2 — нет файла.
"""
import argparse
import json
import sys

from .ast import desugar, to_dict, to_tree
from .parser import parse_tokens
from .tokens import tokenize


def _caret(src_lines, d):
    if 1 <= d.line <= len(src_lines):
        line = src_lines[d.line - 1].rstrip("\r")
        return f"    {line}\n    {' ' * (d.col - 1)}^"
    return ""


def main(argv=None):
    ap = argparse.ArgumentParser(prog="funny_parser", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="файл с программой на Funny или '-' (stdin)")
    ap.add_argument("--format", choices=["tree", "json"], default="tree", help="формат AST")
    ap.add_argument("--no-pos", action="store_true", help="не выводить позиции в AST")
    ap.add_argument("--desugar", action="store_true",
                    help="раскрыть a[i] = e в a = Store(a, i, e)")
    ap.add_argument("--tokens", action="store_true", help="вывести токены с позициями и выйти")
    ap.add_argument("--max-errors", type=int, default=100)
    args = ap.parse_args(argv)

    name = "<stdin>" if args.file == "-" else args.file
    try:
        text = sys.stdin.read() if args.file == "-" else open(args.file, encoding="utf-8").read()
    except OSError as e:
        print(f"{name}: не удалось прочитать файл: {e}", file=sys.stderr)
        return 2

    toks = tokenize(text)
    if args.tokens:
        for t in toks:
            print(f"{t.line}:{t.col}\t{t.kind}\t{t.lexeme!r}")
        return 0

    prog, errors = parse_tokens(toks, args.max_errors)
    if args.desugar:
        prog = desugar(prog)
    with_pos = not args.no_pos

    src_lines = text.split("\n")
    for d in errors:
        print(f"{name}:{d.line}:{d.col}: ошибка: {d.message}", file=sys.stderr)
        c = _caret(src_lines, d)
        if c:
            print(c, file=sys.stderr)

    if args.format == "json":
        out = {"ok": not errors,
               "ast": None if errors else to_dict(prog, with_pos),
               "errors": [d.to_dict() for d in errors]}
        print(json.dumps(out, ensure_ascii=False, indent=2))
    elif not errors:
        print(to_tree(prog, with_pos))

    if errors:
        print(f"найдено ошибок: {len(errors)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
