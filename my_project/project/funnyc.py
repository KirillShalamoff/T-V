"""Compile and run Funny programs through semantic analysis and the JVM backend."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from funny_ast import desugar, to_json, to_sexp
from lexer import Lexer
from semantic import analyze
from ir_pipeline.cfg import build_cfg
from ir_pipeline.lowering import lower_program
from ir_pipeline.optimize import OptimizationOptions, optimize_program
from jvm_codegen import CodegenError, assemble_jasmin, generate_jasmin
from vc_verify import VerificationError, verify_file


ROOT = Path(__file__).resolve().parent
RUNTIME_JAR = ROOT / "runtime" / "funny-runtime.jar"
JASMIN_JAR = ROOT / "tools" / "jasmin.jar"
RUNNER_SOURCE = ROOT / "runtime" / "FunnyRunner.java"
RUNNER_BUILD = ROOT / "build" / "runner"
OPTIMIZATIONS = {"const", "algebraic", "dce", "cse"}
JAVA_KEYWORDS = {
    "abstract", "assert", "boolean", "break", "byte", "case", "catch", "char",
    "class", "const", "continue", "default", "do", "double", "else", "enum",
    "extends", "final", "finally", "float", "for", "goto", "if", "implements",
    "import", "instanceof", "int", "interface", "long", "native", "new", "package",
    "private", "protected", "public", "return", "short", "static", "strictfp",
    "super", "switch", "synchronized", "this", "throw", "throws", "transient",
    "try", "void", "volatile", "while", "true", "false", "null", "_", "record",
    "sealed", "permits", "yield", "var",
}


def default_class_name(file_path: Path) -> str:
    stem = file_path.stem
    result = re.sub(r"[^A-Za-z0-9_$]", "_", stem)
    if not result or not re.match(r"[A-Za-z_$]", result):
        result = "_" + result
    if result in JAVA_KEYWORDS:
        result += "_Funny"
    return result


def compile_source(source: Path, out_dir: Path, class_name: str | None,
                   optimizations: set[str], runtime_asserts: bool, keep_j: bool) -> str:
    if not source.is_file():
        raise FileNotFoundError(f"Funny source file not found: {source}")
    if not RUNTIME_JAR.is_file():
        raise FileNotFoundError(f"Funny runtime jar not found: {RUNTIME_JAR}")
    if not JASMIN_JAR.is_file():
        raise FileNotFoundError(f"Jasmin jar not found: {JASMIN_JAR}")
    chosen_name = class_name or default_class_name(source)
    analysis = analyze(source.read_text(encoding="utf-8"))
    if not analysis.ok:
        _print_diagnostics(analysis.errors)
        raise ValueError("Funny analysis failed")
    module = lower_program(analysis.program)
    options = OptimizationOptions(
        const_prop="const" in optimizations,
        algebra="algebraic" in optimizations,
        dce="dce" in optimizations,
        cse="cse" in optimizations,
    )
    module = optimize_program(module, options)
    jasmin = generate_jasmin(module, chosen_name, runtime_asserts=runtime_asserts)
    out_dir.mkdir(parents=True, exist_ok=True)
    j_file = out_dir / f"{chosen_name}.j"
    j_file.write_text(jasmin, encoding="utf-8")
    assemble_jasmin(j_file, out_dir, JASMIN_JAR)
    if not keep_j:
        j_file.unlink(missing_ok=True)
    return chosen_name


def build_runner() -> Path:
    if not RUNNER_SOURCE.is_file():
        raise FileNotFoundError(f"JVM runner source not found: {RUNNER_SOURCE}")
    RUNNER_BUILD.mkdir(parents=True, exist_ok=True)
    runner_class = RUNNER_BUILD / "FunnyRunner.class"
    stale = (not runner_class.exists()
             or runner_class.stat().st_mtime < RUNNER_SOURCE.stat().st_mtime
             or runner_class.stat().st_mtime < RUNTIME_JAR.stat().st_mtime)
    if stale:
        completed = subprocess.run(
            ["javac", "-cp", str(RUNTIME_JAR), "-d", str(RUNNER_BUILD), str(RUNNER_SOURCE)],
            text=True, capture_output=True,
        )
        if completed.returncode:
            raise RuntimeError(f"javac failed (exit {completed.returncode}):\n"
                               f"{(completed.stderr or completed.stdout).strip()}")
    return RUNNER_BUILD


def _optimization_options(parser: argparse.ArgumentParser, command: str) -> None:
    parser.add_argument("--opt", default="const,algebraic,dce,cse",
                        help="comma-separated optimizations: const,algebraic,dce,cse")
    parser.add_argument("--no-opt", action="store_true", help="disable all optimizations")
    parser.add_argument("--runtime-asserts", action="store_true",
                        help="emit runtime checks for assert and assume")
    if command == "compile":
        parser.add_argument("--keep-j", action="store_true", help="retain generated Jasmin source")


def _selected_optimizations(args) -> set[str]:
    selected = set() if getattr(args, "no_opt", False) else {
        item.strip() for item in args.opt.split(",") if item.strip()
    }
    unknown = selected - OPTIMIZATIONS
    if unknown:
        raise ValueError(f"unknown optimization(s): {', '.join(sorted(unknown))}")
    return selected


def _diagnostic_text(diagnostic) -> str:
    code = diagnostic.code
    if not code:
        code = "LEX" if any(word in diagnostic.message for word in
                            ("unexpected character", "unterminated string")) else "SYNTAX"
    return f"{diagnostic.severity}[{code}]: {diagnostic.message} at {diagnostic.line}:{diagnostic.col}"


def _print_diagnostics(diagnostics) -> None:
    for diagnostic in diagnostics:
        print(_diagnostic_text(diagnostic), file=sys.stderr)


def _read_source(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise FileNotFoundError(f"cannot read Funny source {path}: {exc}") from exc


def _display_cfg(module, dot: bool) -> str:
    cfgs = [build_cfg(function) for function in module.functions]
    if dot:
        return "\n".join(cfg.to_dot().rstrip() for cfg in cfgs) + "\n"
    lines = []
    for cfg in cfgs:
        lines.append(f"CFG {cfg.name}:")
        for block in cfg.blocks:
            predecessors = ", ".join(sorted(block.predecessors)) or "-"
            successors = ", ".join(sorted(block.successors)) or "-"
            lines.append(f"  {block.label}  preds=[{predecessors}] succ=[{successors}]")
            lines.extend(f"    {instruction}" for instruction in block.instructions)
    return "\n".join(lines) + "\n"


def _inspection_command(args) -> int:
    source_text = _read_source(args.file)
    if args.command == "tokens":
        lexer = Lexer(source_text)
        tokens = lexer.tokens()
        for token in tokens:
            print(f"{token.kind:<10} {token.lexeme!r} {token.line}:{token.col}")
        analysis = analyze(source_text)
        if not analysis.ok:
            _print_diagnostics(analysis.errors)
            return 1
        return 0

    analysis = analyze(source_text)
    if not analysis.ok:
        _print_diagnostics(analysis.errors)
        return 1
    if args.command == "ast":
        program = desugar(analysis.program) if args.desugar else analysis.program
        print(to_json(program) if args.json else to_sexp(program))
        return 0

    module = lower_program(analysis.program)
    if args.command == "tac":
        print(module.text(), end="")
        return 0
    if args.command == "cfg":
        print(_display_cfg(module, args.dot), end="")
        return 0
    if args.command == "opt":
        selected = _selected_optimizations(args)
        options = OptimizationOptions(
            const_prop="const" in selected,
            algebra="algebraic" in selected,
            dce="dce" in selected,
            cse="cse" in selected,
        )
        optimized = optimize_program(module, options)
        before_count = sum(len(function.instructions) for function in module.functions)
        after_count = sum(len(function.instructions) for function in optimized.functions)
        print("=== IR before optimization ===")
        print(module.text(), end="")
        print("=== IR after optimization ===")
        print(optimized.text(), end="")
        print(f"Instructions: {before_count} -> {after_count} (removed {before_count - after_count})")
        return 0
    return 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="funnyc")
    subparsers = parser.add_subparsers(dest="command", required=True)
    compile_parser = subparsers.add_parser("compile", help="compile a Funny source to JVM bytecode")
    compile_parser.add_argument("file", type=Path)
    compile_parser.add_argument("-o", "--out-dir", type=Path)
    compile_parser.add_argument("--class-name")
    _optimization_options(compile_parser, "compile")

    run_parser = subparsers.add_parser("run", help="compile and run a Funny function")
    run_parser.add_argument("file", type=Path)
    run_parser.add_argument("--func", required=True)
    run_parser.add_argument("--args", nargs="*", default=[])
    run_parser.add_argument("-o", "--out-dir", type=Path)
    run_parser.add_argument("--class-name")
    _optimization_options(run_parser, "run")

    tokens_parser = subparsers.add_parser("tokens", help="print lexer tokens")
    tokens_parser.add_argument("file", type=Path)

    ast_parser = subparsers.add_parser("ast", help="print the parsed AST")
    ast_parser.add_argument("file", type=Path)
    ast_parser.add_argument("--desugar", action="store_true", help="rewrite array assignments as store calls")
    ast_parser.add_argument("--json", action="store_true", help="print JSON instead of S-expression")

    tac_parser = subparsers.add_parser("tac", help="print unoptimized TAC IR")
    tac_parser.add_argument("file", type=Path)

    cfg_parser = subparsers.add_parser("cfg", help="print CFG blocks and edges")
    cfg_parser.add_argument("file", type=Path)
    cfg_parser.add_argument("--dot", action="store_true", help="print Graphviz DOT")

    opt_parser = subparsers.add_parser("opt", help="print IR before and after optimization")
    opt_parser.add_argument("file", type=Path)
    opt_parser.add_argument("--opt", default="const,algebraic,dce,cse",
                            help="comma-separated optimizations: const,algebraic,dce,cse")

    verify_parser = subparsers.add_parser("verify", help="verify contracts with weakest preconditions and Z3")
    verify_parser.add_argument("file", type=Path)
    verify_parser.add_argument("--dump-smt", type=Path, help="write each verification condition as .smt2")

    args = parser.parse_args(argv)
    try:
        if args.command == "verify":
            conditions = verify_file(args.file, args.dump_smt)
            for condition in conditions:
                if condition.status == "unsat":
                    print(f"{condition.function}.{condition.name}: VERIFIED (unsat)")
                else:
                    print(f"{condition.function}.{condition.name}: FAILED ({condition.status})")
                    if condition.counterexample:
                        values = ", ".join(f"{name}={value}"
                                            for name, value in sorted(condition.counterexample.items()))
                        print(f"  counterexample: {values}")
            failures = [condition for condition in conditions if condition.status != "unsat"]
            print(f"Verdict: {'VERIFIED' if not failures else 'FAILED'} "
                  f"({len(conditions) - len(failures)}/{len(conditions)} VCs unsat)")
            return 1 if failures else 0
        if args.command in {"tokens", "ast", "tac", "cfg", "opt"}:
            return _inspection_command(args)
        selected = _selected_optimizations(args)
        source = args.file.resolve()
        class_name = args.class_name or default_class_name(source)
        if args.out_dir is None and args.command == "compile":
            output = source.parent / "build" / class_name
        else:
            output = args.out_dir.resolve() if args.out_dir else None
        if args.command == "compile":
            compile_source(source, output, class_name, selected, args.runtime_asserts, args.keep_j)
            print(output / f"{class_name}.class")
            return 0

        with tempfile.TemporaryDirectory(prefix="funnyc-") as temporary:
            run_dir = output or Path(temporary)
            compile_source(source, run_dir, class_name, selected, args.runtime_asserts, keep_j=False)
            runner_dir = build_runner()
            classpath = ":".join(map(str, (run_dir.resolve(), RUNTIME_JAR, runner_dir)))
            completed = subprocess.run(
                ["java", "-cp", classpath, "FunnyRunner", class_name, args.func, *args.args],
                check=False,
            )
            return completed.returncode
    except (CodegenError, VerificationError, FileNotFoundError, RuntimeError, ValueError, OSError) as exc:
        if str(exc) != "Funny analysis failed":
            print(f"funnyc: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
