"""Weakest-precondition verification for typed Funny ASTs using Z3."""
from __future__ import annotations

import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

import ftypes as T
import funny_ast as A
from semantic import analyze


class VerificationError(ValueError):
    pass


@dataclass
class VerificationCondition:
    function: str
    name: str
    formula: str
    smt2: str = ""
    status: str = ""
    counterexample: dict[str, str] = field(default_factory=dict)
    solver_output: str = ""


class SMTEncoder:
    def __init__(self):
        self.symbols: dict[int, str] = {}
        self.display_names: dict[str, str] = {}
        self.sorts: dict[str, str] = {}
        self.declarations: dict[str, str] = {}
        self.functions: dict[str, str] = {}
        self.quantifier_index = 0

    def sort(self, ty) -> str:
        ty = T.zonk(ty)
        if isinstance(ty, T.Prim):
            if ty.name == "int":
                return "Int"
            if ty.name == "bool":
                return "Bool"
        if isinstance(ty, T.ArrayT):
            return f"(Array Int {self.sort(ty.elem)})"
        raise VerificationError(f"SMT verification does not support type {T.show(ty)}")

    def variable(self, symbol) -> str:
        key = id(symbol)
        if key in self.symbols:
            return self.symbols[key]
        name = f"v_{len(self.symbols)}_{re.sub(r'[^A-Za-z0-9_]', '_', symbol.name)}"
        sort = self.sort(symbol.type)
        self.symbols[key] = name
        self.display_names[name] = symbol.name
        self.sorts[name] = sort
        self.declarations[name] = f"(declare-const {name} {sort})"
        return name

    def term(self, node, bindings=None, expanding=()) -> str:
        bindings = {} if bindings is None else bindings
        if isinstance(node, A.Int):
            return str(node.value) if node.value >= 0 else f"(- {abs(node.value)})"
        if isinstance(node, A.Bool):
            return "true" if node.value else "false"
        if isinstance(node, A.Ident):
            symbol = getattr(node, "symbol", None)
            if symbol is None:
                raise VerificationError(f"unbound identifier '{node.name}' in verification expression")
            if id(symbol) in bindings:
                return bindings[id(symbol)]
            return self.variable(symbol)
        if isinstance(node, A.UnaryOp):
            operand = self.term(node.operand, bindings, expanding)
            if node.op == "not":
                return f"(not {operand})"
            if node.op == "-":
                return f"(- {operand})"
            raise VerificationError(f"unsupported unary operator {node.op!r}")
        if isinstance(node, A.BinaryOp):
            left = self.term(node.left, bindings, expanding)
            right = self.term(node.right, bindings, expanding)
            operators = {
                "+": "+", "-": "-", "*": "*", "/": "div",
                "==": "=", "<": "<", "<=": "<=", ">": ">", ">=": ">=",
                "and": "and", "or": "or", "&&": "and", "||": "or",
            }
            if node.op == "!=":
                return f"(not (= {left} {right}))"
            try:
                return f"({operators[node.op]} {left} {right})"
            except KeyError as exc:
                raise VerificationError(f"unsupported binary operator {node.op!r}") from exc
        if isinstance(node, A.ArrayIndex):
            base = self.term(node.base, bindings, expanding)
            index = self.term(node.index, bindings, expanding)
            return f"(select {base} {index})"
        if isinstance(node, A.ArrayLit):
            ty = T.zonk(node.ty)
            if not isinstance(ty, T.ArrayT):
                raise VerificationError("array literal has no concrete array type")
            default = "0" if self.sort(ty.elem) == "Int" else "false"
            result = f"((as const {self.sort(ty)}) {default})"
            for index, value in enumerate(node.elems):
                result = f"(store {result} {index} {self.term(value, bindings, expanding)})"
            return result
        if isinstance(node, A.Quantifier):
            symbol = getattr(node, "symbol", None)
            if symbol is None:
                raise VerificationError(f"unbound quantifier variable '{node.name}'")
            self.quantifier_index += 1
            name = f"q_{self.quantifier_index}_{re.sub(r'[^A-Za-z0-9_]', '_', node.name)}"
            scoped = dict(bindings)
            scoped[id(symbol)] = name
            body = self.term(node.body, scoped, expanding)
            quantifier = "forall" if node.kind == "forall" else "exists"
            return f"({quantifier} (({name} {self.sort(T.array_of(T.PRIMS[node.type_.base], node.type_.dims))})) {body})"
        if isinstance(node, A.Call):
            symbol = getattr(node, "symbol", None)
            kind = getattr(symbol, "kind", None)
            if kind == "formula":
                formula = symbol.node
                key = id(formula)
                if key in expanding:
                    raise VerificationError(f"recursive formula '{formula.name}' cannot be expanded")
                arguments = [self.term(argument, bindings, expanding) for argument in node.args]
                scoped = dict(bindings)
                for param_symbol, argument in zip(formula.param_symbols, arguments):
                    scoped[id(param_symbol)] = argument
                return self.term(formula.body, scoped, (*expanding, key))
            if node.name == "length" and len(node.args) == 1:
                array = self.term(node.args[0], bindings, expanding)
                sort = self.sort(node.args[0].ty)
                declaration = f"(declare-fun funny_length ({sort}) Int)"
                self.functions["funny_length"] = declaration
                return f"(funny_length {array})"
            if node.name == "store" and len(node.args) == 3:
                array, index, value = (self.term(arg, bindings, expanding) for arg in node.args)
                return f"(store {array} {index} {value})"
            raise VerificationError(f"SMT verification cannot translate function call '{node.name}'")
        raise VerificationError(f"SMT verification cannot translate {type(node).__name__}")

    def substitute(self, formula: str, symbol, replacement: str) -> str:
        name = self.variable(symbol)
        return re.sub(rf"(?<![A-Za-z0-9_]){re.escape(name)}(?![A-Za-z0-9_])", replacement, formula)

    def script(self, formula: str) -> str:
        declarations = [*self.declarations.values(), *self.functions.values()]
        return "\n".join([
            "(set-option :produce-models true)",
            "(set-logic ALL)",
            *declarations,
            f"(assert (not {formula}))",
            "(check-sat)",
            "(get-model)",
            "",
        ])


def _and(*items: str) -> str:
    items = tuple(item for item in items if item != "true")
    if not items:
        return "true"
    if len(items) == 1:
        return items[0]
    return f"(and {' '.join(items)})"


def _implies(left: str, right: str) -> str:
    return f"(=> {left} {right})"


def _not(formula: str) -> str:
    return f"(not {formula})"


class WeakestPrecondition:
    def __init__(self, function: A.Function, encoder: SMTEncoder):
        self.function = function
        self.encoder = encoder
        self.conditions: list[VerificationCondition] = []
        self.counter = 0

    def add(self, name: str, formula: str) -> None:
        self.counter += 1
        self.conditions.append(VerificationCondition(
            self.function.name, f"{self.counter:02d}_{name}", formula,
        ))

    @staticmethod
    def _incremented_symbols(loop: A.While):
        assignments = []

        def visit(statement):
            if isinstance(statement, A.Assign) and isinstance(statement.target, A.Ident):
                assignments.append((statement.target.symbol, statement.value))
            elif isinstance(statement, A.Block):
                for child in statement.stmts:
                    visit(child)
            elif isinstance(statement, A.If):
                for child in statement.then.stmts:
                    visit(child)
                if statement.else_ is not None:
                    for child in statement.else_.stmts:
                        visit(child)

        for statement in loop.body.stmts:
            visit(statement)
        increments = {}
        for symbol, value in assignments:
            if not isinstance(value, A.BinaryOp) or value.op != "+":
                continue
            left, right = value.left, value.right
            if isinstance(left, A.Ident) and left.symbol is symbol and isinstance(right, A.Int) and right.value >= 0:
                increments[id(symbol)] = symbol
            elif isinstance(right, A.Ident) and right.symbol is symbol and isinstance(left, A.Int) and left.value >= 0:
                increments[id(symbol)] = symbol
        return [symbol for symbol in increments.values()
                if all(value is not None and (isinstance(value, A.Ident) and value.symbol is symbol
                                              or isinstance(value, A.BinaryOp) and value.op == "+"
                                              and ((isinstance(value.left, A.Ident) and value.left.symbol is symbol
                                                    and isinstance(value.right, A.Int) and value.right.value >= 0)
                                                   or (isinstance(value.right, A.Ident) and value.right.symbol is symbol
                                                       and isinstance(value.left, A.Int) and value.left.value >= 0)))
                       for assigned, value in assignments if assigned is symbol)]

    def _wp_sequence(self, statements, post: str, context, label: str, collect: bool) -> str:
        result = post
        for index in range(len(statements) - 1, -1, -1):
            statement = statements[index]
            prefix = statements[:index]
            at_statement = lambda goal: context(self._wp_sequence(
                prefix, goal, lambda item: item, f"{label}_prefix", False))

            if isinstance(statement, A.Assign):
                value = self.encoder.term(statement.value)
                target = statement.target
                if isinstance(target, A.Ident):
                    result = self.encoder.substitute(result, target.symbol, value)
                else:
                    root, indices = target, []
                    while isinstance(root, A.ArrayIndex):
                        indices.append(self.encoder.term(root.index))
                        root = root.base
                    indices.reverse()
                    if not isinstance(root, A.Ident):
                        raise VerificationError("array assignment requires a named array root")
                    array_name = self.encoder.variable(root.symbol)

                    def update(array_term, rest):
                        index_term, *tail = rest
                        nested = update(f"(select {array_term} {index_term})", tail) if tail else value
                        return f"(store {array_term} {index_term} {nested})"

                    result = self.encoder.substitute(result, root.symbol, update(array_name, indices))
            elif isinstance(statement, A.VarDecl):
                if statement.init is not None:
                    value = self.encoder.term(statement.init)
                    result = self.encoder.substitute(result, statement.symbol, value)
            elif isinstance(statement, A.Assert):
                condition = self.encoder.term(statement.expr)
                if collect:
                    self.add(f"assert_at_{statement.pos[0]}_{statement.pos[1]}",
                             at_statement(condition))
                result = _and(condition, result)
            elif isinstance(statement, A.Assume):
                condition = self.encoder.term(statement.expr)
                result = _implies(condition, result)
            elif isinstance(statement, A.If):
                condition = self.encoder.term(statement.cond)
                branch_context = lambda guard: lambda goal: at_statement(_implies(guard, goal))
                then_wp = self._wp_sequence(
                    statement.then.stmts, result, branch_context(condition), f"{label}_then", collect)
                else_wp = (self._wp_sequence(
                    statement.else_.stmts, result, branch_context(_not(condition)), f"{label}_else", collect)
                    if statement.else_ is not None else result)
                result = _and(_implies(condition, then_wp), _implies(_not(condition), else_wp))
            elif isinstance(statement, A.While):
                if statement.invariant is None:
                    raise VerificationError(
                        f"{self.function.name}: loop at {statement.pos[0]}:{statement.pos[1]} needs an invariant")
                invariant_parts = [self.encoder.term(statement.invariant)]
                invariant_parts.extend(
                    f"(>= {self.encoder.variable(symbol)} 0)"
                    for symbol in self._incremented_symbols(statement)
                )
                invariant = _and(*invariant_parts)
                condition = self.encoder.term(statement.cond)
                if collect:
                    self.add(f"loop_init_at_{statement.pos[0]}_{statement.pos[1]}",
                             at_statement(invariant))
                body_context = lambda goal: _implies(_and(invariant, condition), goal)
                body_wp = self._wp_sequence(
                    statement.body.stmts, invariant, body_context, f"{label}_loop_body", collect)
                if collect:
                    self.add(f"loop_preserve_at_{statement.pos[0]}_{statement.pos[1]}",
                             _implies(_and(invariant, condition), body_wp))
                    self.add(f"loop_exit_at_{statement.pos[0]}_{statement.pos[1]}",
                             _implies(_and(invariant, _not(condition)), result))
                result = invariant
            elif isinstance(statement, A.Block):
                result = self._wp_sequence(statement.stmts, result, at_statement, label, collect)
            elif isinstance(statement, A.TupleAssign):
                raise VerificationError("SMT verification does not support tuple assignments")
            else:
                raise VerificationError(f"SMT verification does not support statement {type(statement).__name__}")
        return result

    def generate(self) -> list[VerificationCondition]:
        requires = self.encoder.term(self.function.requires) if self.function.requires is not None else "true"
        ensures = self.encoder.term(self.function.ensures) if self.function.ensures is not None else "true"
        context = lambda goal: _implies(requires, goal)
        body_wp = self._wp_sequence(self.function.body.stmts, ensures, context,
                                    self.function.name, True)
        self.add("postcondition", context(body_wp))
        return self.conditions


def _parse_counterexample(output: str, display_names: dict[str, str]) -> dict[str, str]:
    values = {}
    pattern = re.compile(
        r"\(define-fun\s+([^\s()]+)\s+\(\)\s+([^\s()]+)\s+((?:\(-\s+\d+\))|[^()\s]+)\s*\)",
        re.DOTALL,
    )
    for match in pattern.finditer(output):
        name, _, value = match.groups()
        values[display_names.get(name, name)] = value.replace(" ", "")
    return values


def check_condition(condition: VerificationCondition, encoder: SMTEncoder) -> VerificationCondition:
    executable = shutil.which("z3")
    if executable is None:
        raise VerificationError("Z3 executable not found in PATH (install z3 and retry)")
    condition.smt2 = encoder.script(condition.formula)
    completed = subprocess.run([executable, "-smt2", "-in"], input=condition.smt2,
                               text=True, capture_output=True, check=False)
    output = completed.stdout + completed.stderr
    condition.solver_output = output
    match = re.search(r"(?m)^\s*(sat|unsat|unknown)\s*$", output)
    if match is None:
        raise VerificationError(f"Z3 failed for {condition.name}: {output.strip() or completed.returncode}")
    condition.status = match.group(1)
    if condition.status == "sat":
        condition.counterexample = _parse_counterexample(output, encoder.display_names)
    elif condition.status == "unknown":
        raise VerificationError(f"Z3 returned unknown for {condition.name}: {output.strip()}")
    return condition


def verify_source(source: str, dump_smt: str | Path | None = None) -> list[VerificationCondition]:
    analysis = analyze(source)
    if not analysis.ok:
        diagnostics = "\n".join(
            f"{item.severity}[{item.code or 'SYNTAX'}]: {item.message} at {item.line}:{item.col}"
            for item in analysis.errors
        )
        raise VerificationError(diagnostics)
    output_dir = Path(dump_smt) if dump_smt is not None else None
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for function in analysis.program.functions:
        encoder = SMTEncoder()
        conditions = WeakestPrecondition(function, encoder).generate()
        for condition in conditions:
            check_condition(condition, encoder)
            if output_dir is not None:
                filename = f"{function.name}_{condition.name}.smt2"
                (output_dir / filename).write_text(condition.smt2, encoding="utf-8")
            results.append(condition)
    return results


def verify_file(path: str | Path, dump_smt: str | Path | None = None) -> list[VerificationCondition]:
    source_path = Path(path)
    try:
        source = source_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise VerificationError(f"cannot read {source_path}: {exc}") from exc
    return verify_source(source, dump_smt)