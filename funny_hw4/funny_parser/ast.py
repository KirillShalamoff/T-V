"""
ast.py — узлы AST языка Funny, сериализация (JSON-словарь, текстовое дерево) и desugar.

Каждый узел — dataclass; у всех есть позиция pos=(line, col) начала конструкции.
Формат JSON описан в docs/AST.md.
"""
import json
from dataclasses import dataclass, field, fields, replace
from typing import List, Optional, Tuple

Pos = Tuple[int, int]


@dataclass
class Node:
    pos: Optional[Pos] = field(default=None, kw_only=True, repr=False)

    @property
    def kind(self):
        return type(self).__name__


# ----------------------------------------------------------------- типы / верхний уровень
@dataclass
class Type(Node):
    name: str            # сейчас только "int"
    dims: int = 0        # 0 — int, 1 — int[], 2 — int[][] ...


@dataclass
class Param(Node):
    name: str
    type: Optional[Type] = None      # тип можно опустить


@dataclass
class Function(Node):
    name: str
    params: List[Param]
    returns: List[Param]
    requires: List[Node]
    ensures: List[Node]
    uses: List[str]
    body: Optional[Node]             # Block (None, если тело разобрать не удалось)


@dataclass
class Program(Node):
    functions: List[Function]


# ----------------------------------------------------------------- операторы
@dataclass
class Block(Node):
    stmts: List[Node]


@dataclass
class VarDecl(Node):
    name: str
    type: Type
    init: Optional[Node] = None


@dataclass
class Assign(Node):
    name: str
    value: Node


@dataclass
class IndexAssign(Node):
    """a[i]...[k] = e  (сахар; desugar превращает в Assign с Store)."""
    target: Node         # цепочка Index над Var
    value: Node


@dataclass
class If(Node):
    cond: Node
    then: Node
    else_: Optional[Node] = None


@dataclass
class While(Node):
    cond: Node
    invariants: List[Node]
    body: Node


@dataclass
class Assert(Node):
    expr: Node


@dataclass
class Assume(Node):
    expr: Node


@dataclass
class CallStmt(Node):
    call: Node           # Call


# ----------------------------------------------------------------- выражения
@dataclass
class IntLit(Node):
    value: int


@dataclass
class BoolLit(Node):
    value: bool


@dataclass
class Var(Node):
    name: str


@dataclass
class Unary(Node):
    op: str              # "-" | "not"
    operand: Node


@dataclass
class Binary(Node):
    op: str              # + - * / == != < <= > >= and or =>
    left: Node
    right: Node


@dataclass
class Index(Node):
    base: Node
    index: Node


@dataclass
class Call(Node):
    name: str
    args: List[Node]


@dataclass
class Length(Node):
    expr: Node


@dataclass
class Quantifier(Node):
    quant: str           # "forall" | "exists"
    var: str
    type: Optional[Type]
    body: Node


@dataclass
class Store(Node):
    """Функциональное обновление: копия array, где array[index] = value."""
    array: Node
    index: Node
    value: Node


# ----------------------------------------------------------------- аннотации (HW3)
# Семантический анализатор (funny_sema) вешает на узлы ДОПОЛНИТЕЛЬНЫЕ атрибуты — они не
# поля dataclass, поэтому HW2-снапшоты не меняются. Если атрибута нет, он не выводится.
#   ty       — тип выражения / переменной / функции (Function.ty — сигнатура)
#   sig      — сигнатура вызываемой функции (у Call)
#   declares — True у Assign, который неявно ОБЪЯВИЛ локальную переменную (вывод типа)
#   decl     — (line, col) места объявления переменной (у Var)
#   symbols  — таблица символов функции (у Function): список словарей
ANNOTATIONS = ("ty", "sig", "declares", "decl", "symbols")


def _annotations(node, with_pos):
    out = {}
    for name in ANNOTATIONS:
        v = getattr(node, name, None)
        if v is None:
            continue
        if name == "decl":
            if with_pos:
                out[name] = {"line": v[0], "col": v[1]}
        elif name == "symbols":
            out[name] = [({k: x for k, x in d.items() if k not in ("line", "col")}
                          if not with_pos else dict(d)) for d in v]
        else:
            out[name] = v if isinstance(v, (bool, int, str)) else str(v)
    return out


# ----------------------------------------------------------------- сериализация
def to_dict(node, with_pos=True):
    """AST -> вложенные dict/list/скаляры (годится для json.dumps).
    Обход рефлексивный: поля берутся из dataclass, поэтому новый узел сериализуется сам."""
    if isinstance(node, Node):
        d = {"kind": node.kind}
        for f in fields(node):
            if f.name == "pos":
                continue
            d[f.name] = to_dict(getattr(node, f.name), with_pos)
        d.update(_annotations(node, with_pos))
        if with_pos and node.pos:
            d["pos"] = {"line": node.pos[0], "col": node.pos[1]}
        return d
    if isinstance(node, list):
        return [to_dict(x, with_pos) for x in node]
    return node


def to_tree(node, with_pos=False):
    """Человекочитаемое дерево с отступами."""
    lines = []

    def scalar(v):
        if isinstance(v, bool):
            return str(v).lower()
        return json.dumps(v, ensure_ascii=False) if isinstance(v, str) else str(v)

    def walk(n, indent, label):
        pad = "  " * indent
        pre = f"{label}: " if label else ""
        if isinstance(n, Node):
            scal, kids = [], []
            for f in fields(n):
                if f.name == "pos":
                    continue
                v = getattr(n, f.name)
                if isinstance(v, (Node, list)):
                    kids.append((f.name, v))
                elif v is not None:
                    scal.append(f"{f.name}={scalar(v)}")
            at = f" @{n.pos[0]}:{n.pos[1]}" if with_pos and n.pos else ""
            ty = getattr(n, "ty", None)                      # аннотация типа (HW3)
            tys = f" : {ty}" if ty is not None else ""
            if getattr(n, "declares", False):
                tys += " [объявление]"
            lines.append(f"{pad}{pre}{n.kind}" + ("".join(" " + s for s in scal)) + tys + at)
            for name, v in kids:
                if isinstance(v, list):
                    if v:
                        lines.append(f"{pad}  {name}:")
                        for x in v:
                            walk(x, indent + 2, "")
                else:
                    walk(v, indent + 1, name)
        else:
            lines.append(f"{pad}{pre}{scalar(n)}")

    walk(node, 0, "")
    return "\n".join(lines)


# ----------------------------------------------------------------- desugar
def _lower_index_assign(target, value, pos):
    # Идея: обновление элемента = присваивание нового (функционально скопированного) массива.
    # Для вложенных индексов идём снаружи внутрь, оборачивая значение в Store на каждом шаге.
    # a[i] = e        ->  a = Store(a, i, e)
    # a[i][j] = e     ->  a = Store(a, i, Store(a[i], j, e))
    if isinstance(target, Var):
        return Assign(target.name, value, pos=pos)
    return _lower_index_assign(
        target.base, Store(target.base, target.index, value, pos=target.pos), pos)


def desugar(node):
    """Возвращает копию AST, где a[i] = e заменено на a = Store(a, i, e).
    Рекурсивный обход statement-узлов; через dataclasses.replace строятся НОВЫЕ узлы,
    исходное дерево не меняется. Выражения не трогаем — IndexAssign бывает только оператором."""
    if isinstance(node, Program):
        return replace(node, functions=[desugar(f) for f in node.functions])
    if isinstance(node, Function):
        return replace(node, body=desugar(node.body) if node.body else None)
    if isinstance(node, Block):
        return replace(node, stmts=[desugar(s) for s in node.stmts])
    if isinstance(node, IndexAssign):
        return _lower_index_assign(node.target, node.value, node.pos)
    if isinstance(node, If):
        return replace(node, then=desugar(node.then),
                       else_=desugar(node.else_) if node.else_ else None)
    if isinstance(node, While):
        return replace(node, body=desugar(node.body))
    return node
