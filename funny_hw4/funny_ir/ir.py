"""
ir.py — формат промежуточного представления Funny (трёхадресный код + базовые блоки).

Программа = список функций; функция = список базовых блоков (первый — входной, метка `entry`).
Блок = линейный список инструкций + ровно один терминатор (jmp / br / ret).

Операнды: целая константа (Python int; bool = 0/1) или имя переменной (str).
Переменные: пользовательские (`x`, при затенении `x.1`), временные `%t1`, `%t2`, ...
Переменные могут присваиваться много раз (это НЕ SSA).
Типы переменных — строки sema: "int", "bool", "int[]", ... (`Func.types`).

Инструкции (dst = результат):
    d = copy a               d = add|sub|mul|div a, b      d = lt|le|gt|ge|eq|ne a, b
    d = neg a                d = not a                     (not a = 1 если a == 0, иначе 0)
    d = len a                d = load a, i                 d = store a, i, v   (НОВЫЙ массив)
    d = call f(a, ...)       d1, d2 = call f(...)          call f(...)
    assert a                 (ошибка выполнения, если a == 0)
Терминаторы:
    jmp L                    br c, Ltrue, Lfalse           ret a, b, ...   (значения returns-переменных)

Семантика: int — 32 бита со знаком (переполнение заворачивается), деление усекает к нулю (как idiv в JVM),
массивы — значения: `store` создаёт копию, `a[i] = e` из Funny == `a = store a, i, e`.
"""
import re
from dataclasses import dataclass, field

BIN = {"add", "sub", "mul", "div", "lt", "le", "gt", "ge", "eq", "ne"}
UNARY = {"neg", "not", "len"}
AST_BIN = {"+": "add", "-": "sub", "*": "mul", "/": "div", "<": "lt", "<=": "le",
           ">": "gt", ">=": "ge", "==": "eq", "!=": "ne"}
COMMUTATIVE = {"add", "mul", "eq", "ne"}
TERMS = {"jmp", "br", "ret"}
IMPURE = {"call", "assert"}          # нельзя удалять, даже если результат не нужен


def wrap32(x):
    x &= 0xFFFFFFFF
    return x - (1 << 32) if x >= (1 << 31) else x


def is_var(x):
    return isinstance(x, str)


def is_temp(name):
    return name.startswith("%")


def is_ref(ty):
    return "[]" in (ty or "")


@dataclass
class Instr:
    op: str
    dsts: list = field(default_factory=list)
    args: list = field(default_factory=list)
    callee: str = None
    targets: list = field(default_factory=list)

    def uses(self):
        return [a for a in self.args if is_var(a)]

    def __str__(self):
        a = ", ".join(map(str, self.args))
        if self.op == "jmp":
            return f"jmp {self.targets[0]}"
        if self.op == "br":
            return f"br {self.args[0]}, {self.targets[0]}, {self.targets[1]}"
        if self.op == "ret":
            return "ret" + (" " + a if a else "")
        if self.op == "assert":
            return f"assert {a}"
        if self.op == "call":
            lhs = ", ".join(self.dsts) + " = " if self.dsts else ""
            return f"{lhs}call {self.callee}({a})"
        return f"{', '.join(self.dsts)} = {self.op} {a}"

    def to_dict(self):
        d = {"op": self.op}
        if self.dsts:
            d["dsts"] = list(self.dsts)
        if self.args:
            d["args"] = list(self.args)
        if self.callee:
            d["callee"] = self.callee
        if self.targets:
            d["targets"] = list(self.targets)
        return d


@dataclass
class Block:
    label: str
    instrs: list = field(default_factory=list)
    term: Instr = None

    def succs(self):
        return list(self.term.targets) if self.term is not None else []

    def all_instrs(self):
        return self.instrs + ([self.term] if self.term is not None else [])


@dataclass
class Func:
    name: str
    params: list            # имена параметров (IR-имена)
    returns: list           # имена returns-переменных
    blocks: list
    types: dict = field(default_factory=dict)

    def block_map(self):
        return {b.label: b for b in self.blocks}

    def count_instrs(self):
        return sum(len(b.instrs) + 1 for b in self.blocks)

    def variables(self):
        vs = list(self.params) + list(self.returns)
        for b in self.blocks:
            for i in b.all_instrs():
                vs += i.dsts + i.uses()
        return list(dict.fromkeys(vs))

    def __str__(self):
        ps = ", ".join(f"{p}: {self.types.get(p, '?')}" for p in self.params)
        rs = ", ".join(f"{r}: {self.types.get(r, '?')}" for r in self.returns)
        out = [f"func {self.name}({ps}) -> ({rs})"]
        for b in self.blocks:
            out.append(f"  {b.label}:")
            out += [f"    {i}" for i in b.all_instrs()]
        return "\n".join(out)

    def to_dict(self):
        return {"name": self.name,
                "params": [{"name": p, "type": self.types.get(p)} for p in self.params],
                "returns": [{"name": r, "type": self.types.get(r)} for r in self.returns],
                "blocks": [{"label": b.label, "instrs": [i.to_dict() for i in b.instrs],
                            "term": b.term.to_dict()} for b in self.blocks]}


@dataclass
class Program:
    functions: list

    def get(self, name):
        for f in self.functions:
            if f.name == name:
                return f
        raise KeyError(name)

    def __str__(self):
        return "\n\n".join(map(str, self.functions))

    def to_dict(self):
        return {"functions": [f.to_dict() for f in self.functions]}
