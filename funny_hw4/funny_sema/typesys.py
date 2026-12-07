"""
typesys.py — система типов Funny и унификация.

Типы:
  int, bool            — простые типы (bool существует только у выражений и выведенных локальных:
                          в лексере нет слова `bool`, объявить `x: bool` нельзя);
  T[]                  — массив (int[], int[][] ...), Array(elem);
  unit                 — «ничего» (результат функции без returns);
  (T1, T2)             — Tuple: результат функции с несколькими returns (только как оператор-вызов);
  (P...) -> R          — Func: сигнатура функции (хранится у Function и Call);
  <error>              — ERROR: тип ошибочного выражения. Совместим со всем, чтобы одна ошибка
                          не порождала лавину вторичных.
"""
from dataclasses import dataclass
from typing import Tuple as TupleT


class Ty:
    """Базовый класс типов."""


@dataclass(frozen=True)
class Prim(Ty):
    name: str

    def __str__(self):
        return self.name


@dataclass(frozen=True)
class Array(Ty):
    elem: Ty

    def __str__(self):
        return f"{self.elem}[]"


@dataclass(frozen=True)
class Tuple(Ty):
    items: TupleT[Ty, ...]

    def __str__(self):
        return "(" + ", ".join(map(str, self.items)) + ")"


@dataclass(frozen=True)
class Func(Ty):
    params: TupleT[Ty, ...]
    results: TupleT[Ty, ...]

    def __str__(self):
        ps = "(" + ", ".join(map(str, self.params)) + ")"
        if len(self.results) == 1:
            rs = str(self.results[0])
        else:
            rs = "(" + ", ".join(map(str, self.results)) + ")"
        return f"{ps} -> {rs}"


INT = Prim("int")
BOOL = Prim("bool")
UNIT = Prim("unit")
ERROR = Prim("<error>")


def ARRAY_OF(elem, dims=1):
    t = elem
    for _ in range(dims):
        t = Array(t)
    return t


def is_error(t):
    return t == ERROR


def unify(a, b):
    """Унификация простых типов: совместимы ли a и b.

    Типы здесь без переменных, поэтому унификация сводится к структурному сравнению;
    ERROR унифицируется с чем угодно (подавление каскада ошибок)."""
    if is_error(a) or is_error(b):
        return True
    if isinstance(a, Array) and isinstance(b, Array):
        return unify(a.elem, b.elem)
    if isinstance(a, Tuple) and isinstance(b, Tuple):
        return len(a.items) == len(b.items) and all(unify(x, y) for x, y in zip(a.items, b.items))
    if isinstance(a, Func) and isinstance(b, Func):
        return (len(a.params) == len(b.params) and len(a.results) == len(b.results)
                and all(unify(x, y) for x, y in zip(a.params + a.results, b.params + b.results)))
    return a == b


def from_ast(type_node):
    """funny_parser.ast.Type(name='int', dims=N) -> Ty."""
    return ARRAY_OF(INT, type_node.dims)
