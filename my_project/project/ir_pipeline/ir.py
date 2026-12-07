"""Stable, JSON-serializable, typed three-address intermediate representation.

No operand embeds HW3 AST or Symbol instances. The code generator can consume the
output of ModuleIR.to_dict() without rerunning semantic analysis.
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Any, Dict, List, Optional, Tuple
import json


@dataclass(frozen=True)
class Operand:
    # ЗАЩИТА_HW4_В09: Операнды имеют kind=const/temp/var, value и семантический type.
    kind: str  # 'const', 'temp', 'var'
    value: Any
    type: str

    def __post_init__(self):
        if self.kind not in ("const", "temp", "var"):
            raise ValueError(f"unsupported IR operand kind {self.kind!r}")

    def __str__(self):
        if self.kind == "const":
            return json.dumps(self.value, ensure_ascii=False)
        return str(self.value)

    def to_dict(self):
        return {"kind": self.kind, "value": self.value, "type": self.type}

    @classmethod
    def from_dict(cls, value):
        return cls(**value)


@dataclass
class Instruction:
    # ЗАЩИТА_HW4_В08: Поле op задаёт класс IR-команды; см. __str__ и Lowerer.emit.
    op: str
    dst: Optional[Operand] = None
    args: Tuple[Operand, ...] = ()
    operator: Optional[str] = None
    target: Optional[str] = None
    false_target: Optional[str] = None
    callee: Optional[str] = None
    signature: Optional[str] = None
    label: Optional[str] = None
    pos: Optional[Tuple[int, int]] = None
    dsts: List[Operand] = field(default_factory=list)

    def __post_init__(self):
        self.args = tuple(self.args)
        self.dsts = list(self.dsts)

    def copy(self, **changes):
        return replace(self, **changes)

    def uses(self) -> set[str]:
        return {str(x.value) for x in self.args if x.kind in ("temp", "var")}

    def defs(self) -> set[str]:
        return {str(x.value) for x in (*self.dsts, *((self.dst,) if self.dst is not None else ()))
                if x.kind in ("temp", "var")}

    # ЗАЩИТА_HW4_В06: Сериализуемый контракт инструкции для будущего JVM-кодогена.
    def to_dict(self):
        return {
            "op": self.op, "dst": self.dst.to_dict() if self.dst else None,
            "args": [a.to_dict() for a in self.args], "operator": self.operator,
            "target": self.target, "false_target": self.false_target,
            "callee": self.callee, "signature": self.signature,
            "label": self.label, "pos": list(self.pos) if self.pos else None,
            "dsts": [x.to_dict() for x in self.dsts],
        }

    @classmethod
    def from_dict(cls, data):
        copy = dict(data)
        copy["dst"] = Operand.from_dict(copy["dst"]) if copy.get("dst") else None
        copy["dsts"] = [Operand.from_dict(x) for x in copy.get("dsts", [])]
        copy["args"] = tuple(Operand.from_dict(a) for a in copy.get("args", []))
        copy["pos"] = tuple(copy["pos"]) if copy.get("pos") else None
        return cls(**copy)

    def __str__(self):
        if self.op == "label":
            return f"{self.label}:"
        if self.op == "jump":
            return f"jump {self.target}"
        if self.op == "branch":
            return f"branch {self.args[0]} ? {self.target} : {self.false_target}"
        if self.op == "return":
            return f"return {', '.join(map(str, self.args))}"
        if self.op in ("assert", "assume"):
            return f"{self.op} {self.args[0]}"
        lhs = f"{self.dst} = " if self.dst else ""
        if self.op == "const":
            return lhs + f"const {self.args[0]} : {self.dst.type}"
        if self.op == "move":
            return lhs + f"move {self.args[0]}"
        if self.op == "binop":
            return lhs + f"{self.args[0]} {self.operator} {self.args[1]}"
        if self.op == "unop":
            return lhs + f"{self.operator} {self.args[0]}"
        if self.op == "call":
            outputs = self.dsts or ([self.dst] if self.dst is not None else [])
            lhs = ", ".join(map(str, outputs)) + " = " if outputs else ""
            return lhs + f"call {self.callee}({', '.join(map(str, self.args))}) [{self.signature}]"
        if self.op == "array_new":
            return lhs + f"array_new [{', '.join(map(str, self.args))}] : {self.dst.type}"
        if self.op == "array_get":
            return lhs + f"array_get {self.args[0]}[{self.args[1]}]"
        if self.op == "array_with":
            return lhs + f"array_with {self.args[0]}[{self.args[1]}], {self.args[2]}"
        return lhs + f"{self.op}({', '.join(map(str, self.args))})"


@dataclass
class FunctionIR:
    name: str
    params: List[Operand]
    result: Operand
    return_type: str
    instructions: List[Instruction] = field(default_factory=list)
    locals: List[Operand] = field(default_factory=list)
    results: List[Operand] = field(default_factory=list)
    return_types: List[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.results:
            self.results = [self.result]
        if not self.return_types:
            self.return_types = [self.return_type]

    def to_dict(self):
        return {
            "name": self.name, "params": [x.to_dict() for x in self.params],
            "result": self.result.to_dict(), "return_type": self.return_type,
            "results": [x.to_dict() for x in self.results], "return_types": list(self.return_types),
            "locals": [x.to_dict() for x in self.locals],
            "instructions": [x.to_dict() for x in self.instructions],
        }

    @classmethod
    def from_dict(cls, d):
        first_result = Operand.from_dict(d["result"])
        first_type = d["return_type"]
        return cls(d["name"], [Operand.from_dict(x) for x in d["params"]],
                   first_result, first_type,
                   [Instruction.from_dict(x) for x in d["instructions"]],
                   [Operand.from_dict(x) for x in d["locals"]],
                   [Operand.from_dict(x) for x in d.get("results", [d["result"]])],
                   d.get("return_types", [first_type]))

    # ЗАЩИТА_HW4_В11: Текстовый человекочитаемый дамп функции (JSON создаёт to_dict).
    def text(self) -> str:
        params = ", ".join(f"{p}:{p.type}" for p in self.params)
        if len(self.results) == 1:
            returns = self.return_type
        else:
            returns = ", ".join(f"{r}:{t}" for r, t in zip(self.results, self.return_types))
        lines = [f"function {self.name}({params}) -> {returns}:"]
        for ins in self.instructions:
            lines.append(str(ins) if ins.op == "label" else f"  {ins}")
        return "\n".join(lines)


@dataclass
class ModuleIR:
    functions: List[FunctionIR]
    version: int = 1

    # ЗАЩИТА_HW4_В06_JSON: JSON v1 фиксирует имя формата и все функции.
    def to_dict(self):
        return {"ir_version": self.version, "functions": [f.to_dict() for f in self.functions]}

    @classmethod
    def from_dict(cls, d):
        if d["ir_version"] != 1:
            raise ValueError("unknown IR format version")
        return cls([FunctionIR.from_dict(f) for f in d["functions"]], d["ir_version"])

    def text(self):
        return "\n\n".join(f.text() for f in self.functions) + "\n"

    def clone(self):
        return self.from_dict(self.to_dict())


def operand_types(function: FunctionIR) -> Dict[str, str]:
    known = {str(v.value): v.type for v in (*function.params, *function.results, *function.locals)}
    for inst in function.instructions:
        for v in (*inst.args, *inst.dsts, *((inst.dst,) if inst.dst is not None else ())):
            if v.kind != "const":
                known[str(v.value)] = v.type
    return known
