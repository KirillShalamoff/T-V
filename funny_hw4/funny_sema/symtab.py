"""
symtab.py — таблицы символов с областями видимости.

Scope — одна область (функция, блок, тело квантора). У неё есть родитель; поиск идёт
от текущей области вверх (лексическая видимость), а повторное объявление проверяется
только в ТЕКУЩЕЙ области (затенение во вложенных блоках разрешено).
"""
from dataclasses import dataclass, field
from typing import Dict, Optional

from .typesys import Ty


@dataclass
class Symbol:
    name: str
    ty: Optional[Ty]          # None — тип ещё не выведен (локальная без аннотации)
    kind: str                 # param | return | local | quant
    pos: tuple                # (line, col) объявления
    inferred: bool = False    # объявлена неявно первым присваиванием
    reported: bool = False    # про «тип не выведен» уже сообщили
    record: dict = field(default_factory=dict, repr=False)   # строка в таблице символов функции


class Scope:
    def __init__(self, parent=None):
        self.parent = parent
        self.depth = 0 if parent is None else parent.depth + 1
        self.names: Dict[str, Symbol] = {}

    def lookup(self, name):
        s = self
        while s is not None:
            if name in s.names:
                return s.names[name]
            s = s.parent
        return None

    def declare(self, sym):
        """Объявить символ. Если имя в этой области уже есть — вернуть старый символ (и не затирать)."""
        old = self.names.get(sym.name)
        if old is not None:
            return old
        self.names[sym.name] = sym
        return None
