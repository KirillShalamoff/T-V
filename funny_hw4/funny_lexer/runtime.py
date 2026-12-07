"""
runtime.py — исполнение ДКА по сериализованной таблице.
[Слайд п.8: Прогон строки (run_dfa)]

Этот модуль НЕ знает ни про регулярки, ни про НКА: ему нужен только словарь,
который записан в dfa.json. То есть те же ~40 строк можно переписать на любом языке
и запускать готовый автомат.
"""
from .constants import ASCII, OTHER


class DFA:
    """Исполнитель ДКА. Создаётся из словаря (содержимое dfa.json)."""

    def __init__(self, d):
        self.cls = d["char_class"]          # код символа -> класс эквивалентности
        self.table = d["transitions"]       # table[состояние][класс] -> состояние
        self.start = d["start"]
        self.trap = d["trap"]
        # В JSON ключи словарей — строки, поэтому переводим номера состояний в int.
        self.acc = {int(k): v for k, v in d["accepting"].items()}
        self.skip = set(d["skip"])          # токены, которые не попадают в вывод

    def step(self, s, ch):
        """Один шаг автомата: из состояния s по символу ch.

        Любой символ с кодом >= 128 превращается в OTHER — для него в таблице
        всегда заготовлен переход в ловушку.
        """
        o = ord(ch)
        return self.table[s][self.cls[o if o < ASCII else OTHER]]

    def match(self, text):
        """ПОЛНОЕ совпадение: вся строка должна быть ровно одним токеном.

        Возвращает имя токена или None (если строка не токен целиком,
        пустая, либо в процессе мы угодили в ловушку).
        """
        s = self.start
        for ch in text:
            s = self.step(s, ch)
            if s == self.trap:              # из ловушки выхода нет — дальше читать смысла нет
                return None
        return self.acc.get(s)              # None, если s не принимающее

    def tokenize(self, text, keep_skip=False):
        """Разбиение текста на токены по правилу МАКСИМАЛЬНОГО СОВПАДЕНИЯ (longest match).

        Для каждой позиции:
          1. идём по автомату как можно дальше, запоминая последнюю позицию,
             в которой автомат был в принимающем состоянии;
          2. останавливаемся в ловушке или в конце текста;
          3. откатываемся к запомненной позиции и выдаём токен.
        Если принимающей позиции не было — выдаём ('ERROR', символ), сдвигаемся на 1.

        Токены «skip» (пробелы, комментарии) в результат не попадают,
        если не передан keep_skip=True.
        Возвращает список пар (имя_токена, лексема).
        """
        out, pos, n = [], 0, len(text)
        while pos < n:
            s, i, last = self.start, pos, None   # last = (конец_лексемы, токен)
            while i < n:
                s = self.step(s, text[i])
                if s == self.trap:
                    break
                i += 1
                if s in self.acc:
                    last = (i, self.acc[s])      # запоминаем самое длинное совпадение
            if last:
                end, name = last
                if keep_skip or name not in self.skip:
                    out.append((name, text[pos:end]))
                pos = end                        # продолжаем после лексемы
            else:
                out.append(("ERROR", text[pos]))  # символ не начинает ни один токен
                pos += 1
        return out
