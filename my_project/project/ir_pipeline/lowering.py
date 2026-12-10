"""Lower checked HW3 AST to typed, explicit-control-flow three-address IR."""
from __future__ import annotations

from dataclasses import fields, is_dataclass, replace

import ftypes
import funny_ast as A
from ir_pipeline.ir import FunctionIR, Instruction, ModuleIR, Operand


def typename(ty) -> str:
    if ty is None:
        raise ValueError("HW4 requires an annotated AST: call semantic.analyze first")
    return ftypes.show(ftypes.zonk(ty))


def contains_quantifier(node, seen_formulas=None) -> bool:
    if isinstance(node, A.Quantifier):
        return True
    if isinstance(node, A.Call) and getattr(getattr(node, "symbol", None), "kind", None) == "formula":
        seen_formulas = set() if seen_formulas is None else seen_formulas
        formula = node.symbol.node
        key = id(formula)
        if key not in seen_formulas:
            seen_formulas.add(key)
            if contains_quantifier(formula.body, seen_formulas):
                return True
    if isinstance(node, list):
        return any(contains_quantifier(item, seen_formulas) for item in node)
    if is_dataclass(node):
        return any(contains_quantifier(getattr(node, field.name), seen_formulas)
                   for field in fields(node) if field.name != "pos")
    return False


def copy_annotated(node, **changes):
    clone = replace(node, **changes)
    for attribute in ("ty", "symbol", "signature", "return_types"):
        if hasattr(node, attribute):
            setattr(clone, attribute, getattr(node, attribute))
    return clone


class Lowerer:
    # ЗАЩИТА_HW4_В01: Вход только после HW3: нужны semantic-аннотации scope/ty/symbol.
    def __init__(self, function: A.Function):
        if not hasattr(function, "scope") or not hasattr(function, "ty"):
            raise ValueError("function has no HW3 semantic annotations")
        self.source = function
        self.code: list[Instruction] = []
        self.var_by_symbol: dict[int, Operand] = {}
        self.all_vars: list[Operand] = []
        self.temp_no = 0
        self.label_no = 0

        params = [self.variable(function.scope.symbols[name]) for name in function.params]
        return_symbols = getattr(function, "return_symbols",
                                 [function.scope.symbols[name] for name in function.return_names])
        results = [self.variable(symbol) for symbol in return_symbols]
        return_types = function.ty.ret if isinstance(function.ty.ret, list) else [function.ty.ret]
        self.ir = FunctionIR(function.name, params, results[0], typename(return_types[0]),
                             self.code, self.all_vars, results,
                             [typename(ty) for ty in return_types])
        self.array_initializers: list[Operand] = []
        self.array_initializers.extend(result for result in results if result.type.startswith("array<"))

        def collect_locals(scope):
            for symbol in scope.symbols.values():
                if symbol.kind == "local":
                    operand = self.variable(symbol)
                    if operand.type.startswith("array<"):
                        self.array_initializers.append(operand)
            for child in scope.children:
                collect_locals(child)

        collect_locals(function.scope)

    def variable(self, symbol) -> Operand:
        if symbol is None:
            raise ValueError("missing Symbol in annotated AST")
        key = id(symbol)  # avoids aliasing a shadowed local with the same text name
        if key not in self.var_by_symbol:
            op = Operand("var", f"{symbol.name}@{len(self.all_vars)}", typename(symbol.type))
            self.var_by_symbol[key] = op
            self.all_vars.append(op)
        return self.var_by_symbol[key]

    # ЗАЩИТА_HW4_В05: Компилятор, а не пользователь, создаёт уникальные временные %tN.
    # ЗАЩИТА_HW4_В12: Нумерация временных ведётся внутри одной функции.
    def temporary(self, type_: str) -> Operand:
        self.temp_no += 1
        return Operand("temp", f"%t{self.temp_no}", type_)

    # ЗАЩИТА_HW4_В12_LABEL: В метке есть имя функции, назначение и счётчик.
    def new_label(self, purpose: str) -> str:
        self.label_no += 1
        return f"{self.source.name}_{purpose}_{self.label_no}"

    def emit(self, op, *, pos=None, **kwargs):
        self.code.append(Instruction(op, pos=pos, **kwargs))

    def mark(self, label):
        self.emit("label", label=label)

    def checked_var(self, ident: A.Ident) -> Operand:
        return self.variable(getattr(ident, "symbol", None))

    def literal(self, value, ty, pos=None):
        dst = self.temporary(ty)
        self.emit("const", dst=dst, args=(Operand("const", value, ty),), pos=pos)
        return dst

    # ЗАЩИТА_HW4_В04: AST-выражения по типам узлов переводятся в плоский TAC.
    def expression(self, node) -> Operand:
        if isinstance(node, A.Int):
            if not -(2**31) <= node.value <= 2**31 - 1:
                raise ValueError(f"integer literal {node.value} at {node.pos} is outside JVM int32")
            return self.literal(node.value, typename(node.ty), node.pos)
        if isinstance(node, A.Bool):
            return self.literal(node.value, "bool", node.pos)
        if isinstance(node, A.Str):
            return self.literal(node.value, "string", node.pos)
        if isinstance(node, A.Ident):
            return self.checked_var(node)
        if isinstance(node, A.ArrayLit):
            values = tuple(self.expression(x) for x in node.elems)
            result = self.temporary(typename(node.ty))
            self.emit("array_new", dst=result, args=values, pos=node.pos)
            return result
        if isinstance(node, A.ArrayIndex):
            base = self.expression(node.base)
            idx = self.expression(node.index)
            result = self.temporary(typename(node.ty))
            self.emit("array_get", dst=result, args=(base, idx), pos=node.pos)
            return result
        if isinstance(node, A.Call):
            if getattr(node.symbol, "kind", None) == "formula":
                return self.expression(self.inline_formula(node))
            return self.call_outputs(node)[0]
        if isinstance(node, A.UnaryOp):
            # The token 2147483648 by itself doesn't fit JVM int, but the
            # *expression* -2147483648 is the representable INT_MIN.
            if node.op == "-" and isinstance(node.operand, A.Int) and node.operand.value == 2**31:
                return self.literal(-(2**31), "int", node.pos)
            value = self.expression(node.operand)
            result = self.temporary(typename(node.ty))
            self.emit("unop", dst=result, args=(value,), operator=node.op, pos=node.pos)
            return result
        # ЗАЩИТА_HW4_В07: Одна binop-инструкция = один оператор; x+a+b даёт два binop и move.
        if isinstance(node, A.BinaryOp):
            if node.op in ("and", "or"):
                return self.short_circuit(node)
            left = self.expression(node.left)
            right = self.expression(node.right)
            result = self.temporary(typename(node.ty))
            self.emit("binop", dst=result, args=(left, right), operator=node.op, pos=node.pos)
            return result
        raise TypeError(f"unsupported AST expression: {node!r}")

    def inline_formula(self, call: A.Call):
        formula = call.symbol.node
        bindings = {id(symbol): arg for symbol, arg in zip(formula.param_symbols, call.args)}
        return self._substitute_formula(formula.body, bindings, {id(formula)})

    def _substitute_formula(self, node, bindings, expanding):
        if isinstance(node, A.Ident):
            return bindings.get(id(getattr(node, "symbol", None)), node)
        if isinstance(node, A.Call):
            args = [self._substitute_formula(arg, bindings, expanding) for arg in node.args]
            if getattr(node.symbol, "kind", None) == "formula":
                formula = node.symbol.node
                if id(formula) in expanding:
                    raise ValueError(f"recursive formula '{formula.name}' cannot be lowered")
                nested = {id(symbol): arg for symbol, arg in zip(formula.param_symbols, args)}
                return self._substitute_formula(formula.body, nested, expanding | {id(formula)})
            return copy_annotated(node, args=args)
        if isinstance(node, A.BinaryOp):
            return copy_annotated(node,
                                  left=self._substitute_formula(node.left, bindings, expanding),
                                  right=self._substitute_formula(node.right, bindings, expanding))
        if isinstance(node, A.UnaryOp):
            return copy_annotated(node, operand=self._substitute_formula(node.operand, bindings, expanding))
        if isinstance(node, A.ArrayIndex):
            return copy_annotated(node,
                                  base=self._substitute_formula(node.base, bindings, expanding),
                                  index=self._substitute_formula(node.index, bindings, expanding))
        if isinstance(node, A.ArrayLit):
            return copy_annotated(node, elems=[self._substitute_formula(item, bindings, expanding)
                                               for item in node.elems])
        if isinstance(node, A.Quantifier):
            return copy_annotated(node, body=self._substitute_formula(node.body, bindings, expanding))
        return node

    def assertion(self, expression, pos=None):
        if expression is not None and not contains_quantifier(expression):
            self.emit("assert", args=(self.expression(expression),), pos=pos or expression.pos)

    def call_outputs(self, node: A.Call) -> list[Operand]:
        args = tuple(self.expression(arg) for arg in node.args)
        types = node.return_types
        outputs = [self.temporary(typename(ty)) for ty in types]
        symbol = node.symbol
        kind = "builtin:" if symbol.kind == "builtin" else ""
        if len(outputs) == 1:
            self.emit("call", dst=outputs[0], args=args, callee=kind + node.name,
                      signature=typename(node.signature), pos=node.pos)
        else:
            self.emit("call", dsts=outputs, args=args, callee=kind + node.name,
                      signature=typename(node.signature), pos=node.pos)
        return outputs

    def short_circuit(self, node: A.BinaryOp) -> Operand:
        # RHS isn't evaluated when LHS already determines the outcome.
        left = self.expression(node.left)
        rhs_label = self.new_label("logic_rhs")
        shortcut_label = self.new_label("logic_short")
        end_label = self.new_label("logic_end")
        result = self.temporary("bool")
        if node.op == "and":
            self.emit("branch", args=(left,), target=rhs_label, false_target=shortcut_label)
            short_value = False
        else:
            self.emit("branch", args=(left,), target=shortcut_label, false_target=rhs_label)
            short_value = True
        self.mark(rhs_label)
        right = self.expression(node.right)
        self.emit("move", dst=result, args=(right,))
        self.emit("jump", target=end_label)
        self.mark(shortcut_label)
        self.emit("const", dst=result, args=(Operand("const", short_value, "bool"),))
        self.emit("jump", target=end_label)
        self.mark(end_label)
        return result

    def block(self, block):
        for statement in block.stmts:
            self.statement(statement)

    def statement(self, s):
        if isinstance(s, A.Block):
            self.block(s)
        elif isinstance(s, A.VarDecl):
            dst = self.variable(s.symbol)
            if s.init is not None:
                src = self.expression(s.init)
                self.emit("move", dst=dst, args=(src,), pos=s.pos)
        elif isinstance(s, A.Assign):
            if isinstance(s.target, A.Ident):
                dst = self.checked_var(s.target)
                src = self.expression(s.value)
                self.emit("move", dst=dst, args=(src,), pos=s.pos)
            else:
                chain = []
                target = s.target
                while isinstance(target, A.ArrayIndex):
                    chain.append(target)
                    target = target.base
                chain.reverse()
                base = self.expression(target)
                arrays = [base]
                indices = []
                for depth, indexed in enumerate(chain):
                    idx = self.expression(indexed.index)
                    indices.append(idx)
                    if depth < len(chain) - 1:
                        nested = self.temporary(typename(indexed.ty))
                        self.emit("array_get", dst=nested, args=(arrays[-1], idx), pos=indexed.pos)
                        arrays.append(nested)
                value = self.expression(s.value)
                for arr, idx in reversed(list(zip(arrays, indices))):
                    updated = self.temporary(arr.type)
                    self.emit("array_with", dst=updated, args=(arr, idx, value), pos=s.pos)
                    value = updated
                dst = self.checked_var(target)
                self.emit("move", dst=dst, args=(value,), pos=s.pos)
        elif isinstance(s, A.TupleAssign):
            outputs = self.call_outputs(s.value)
            for target, output in zip(s.targets, outputs):
                dst = self.checked_var(target)
                self.emit("move", dst=dst, args=(output,), pos=s.pos)
        # ЗАЩИТА_HW4_В10: if превращаем в branch + метки yes/no/end + jump.
        elif isinstance(s, A.If):
            yes = self.new_label("if_true")
            no = self.new_label("if_false")
            end = self.new_label("if_end")
            cond = self.expression(s.cond)
            self.emit("branch", args=(cond,), target=yes, false_target=no, pos=s.pos)
            self.mark(yes)
            self.block(s.then)
            self.emit("jump", target=end)
            self.mark(no)
            if s.else_ is not None:
                self.block(s.else_)
            self.emit("jump", target=end)
            self.mark(end)
        # ЗАЩИТА_HW4_В10_LOOP: while превращаем в cond/body/end с обратным jump.
        elif isinstance(s, A.While):
            head = self.new_label("while_cond")
            body = self.new_label("while_body")
            end = self.new_label("while_end")
            self.emit("jump", target=head)
            self.mark(head)
            if s.invariant is not None:
                self.assertion(s.invariant, s.invariant.pos)
            cond = self.expression(s.cond)
            self.emit("branch", args=(cond,), target=body, false_target=end, pos=s.pos)
            self.mark(body)
            self.block(s.body)
            self.emit("jump", target=head)
            self.mark(end)
        elif isinstance(s, A.Assert):
            self.assertion(s.expr, s.pos)
        elif isinstance(s, A.Assume):
            if not contains_quantifier(s.expr):
                self.emit("assume", args=(self.expression(s.expr),), pos=s.pos)
        else:
            raise TypeError(f"unsupported statement in HW4: {s!r}")

    # ЗАЩИТА_HW4_В08_RETURN: В Funny нет оператора return: возвращаем именованный result.
    def lower(self) -> FunctionIR:
        f = self.source
        self.mark(f"{f.name}_entry")
        for array in self.array_initializers:
            self.emit("array_new", dst=array, args=(), pos=f.pos)
        self.assertion(f.requires)
        self.block(f.body)
        self.assertion(f.ensures)
        self.emit("return", args=tuple(self.ir.results), pos=f.pos)
        return self.ir


def lower_program(program: A.Program) -> ModuleIR:
    return ModuleIR([Lowerer(f).lower() for f in program.functions])
