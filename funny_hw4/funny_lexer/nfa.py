"""
Идея Томпсона: у КАЖДОЙ регулярки (и подрегулярки) есть «фрагмент» НКА ровно с
одним входным состоянием и одним выходным. Из фрагментов маленьких частей
склеиваются фрагменты побольше. ε-переходы — «бесплатные» стрелки без чтения символа.
"""
from .constants import ASCII


class NFA:
    """Граф НКА. Состояния — целые числа 0, 1, 2, ... (индексы в списке trans).
    """

    def __init__(self):
        self.trans = []

    def new(self):
        """Создать новое состояние без рёбер и вернуть его номер."""
        self.trans.append([])
        return len(self.trans) - 1

    def add(self, s, label, t):
        """Добавить ребро s --label--> t (label=None означает ε)."""
        self.trans[s].append((label, t))


class RegexParser:
    #Рекурсивный спуск по регулярке; сразу строит фрагменты НКА (start, end).
    def __init__(self, nfa, text):
        self.nfa = nfa       # НКА, в который добавляем состояния
        self.t = text        # разбираемая регулярка
        self.i = 0           # текущая позиция чтения в text

    def peek(self):
        """Посмотреть текущий символ, не сдвигая позицию. None, если текст кончился."""
        return self.t[self.i] if self.i < len(self.t) else None

    def parse(self):
        """Точка входа: разобрать всю регулярку, вернуть фрагмент (start, end)."""
        frag = self.alt()
        # Если после разбора что-то осталось (например, лишняя «)») — это ошибка.
        if self.i != len(self.t):
            raise ValueError(f"unexpected {self.t[self.i]!r} at {self.i} in {self.t!r}")
        return frag

    # ------------------------------------------------------------------ alt: a|b
    def alt(self):
        """Выбор: concat ('|' concat)*."""
        frags = [self.concat()]
        while self.peek() == "|":
            self.i += 1                       # съели '|'
            frags.append(self.concat())
        if len(frags) == 1:                   # альтернативы нет — вернуть как есть
            return frags[0]
        n = self.nfa
        s, e = n.new(), n.new()               # новый общий вход и выход
        for a, b in frags:
            n.add(s, None, a)                 # вход --ε--> начало ветки
            n.add(b, None, e)                 # конец ветки --ε--> выход
        return s, e

    # --------------------------------------------------------------- concat: ab
    def concat(self):
        """Склейка: repeat*, пока не встретим '|', ')' или конец текста."""
        frags = []
        while self.peek() not in (None, "|", ")"):
            frags.append(self.repeat())
        n = self.nfa
        if not frags:
            # Пустая регулярка (например, ветка в «a|»): фрагмент из ε-перехода.
            s, e = n.new(), n.new()
            n.add(s, None, e)
            return s, e
        # Соединяем конец каждого фрагмента с началом следующего ε-ребром.
        for (_, e1), (s2, _) in zip(frags, frags[1:]):
            n.add(e1, None, s2)
        return frags[0][0], frags[-1][1]

    # ------------------------------------------------------------ repeat: a* a+ a?
    def repeat(self):
        """Атом с необязательными постфиксами * + ? (можно цепочкой: a+?)."""
        a, b = self.atom()                    # (вход, выход) повторяемого фрагмента
        n = self.nfa
        while self.peek() in ("*", "+", "?"):
            op = self.t[self.i]
            self.i += 1
            s, e = n.new(), n.new()           # новая «обёртка» вокруг фрагмента
            n.add(s, None, a)                 # войти во фрагмент
            n.add(b, None, e)                 # выйти из фрагмента
            if op in "*?":
                n.add(s, None, e)             # можно пропустить фрагмент (0 раз)
            if op in "*+":
                n.add(b, None, a)             # можно повторить (петля назад)
            a, b = s, e
        return a, b

    # ------------------------------------------------------------------- atom
    def atom(self):
        """Минимальная единица: группа, класс символов, '.', экранирование или литерал."""
        c = self.peek()
        n = self.nfa
        if c is None:
            raise ValueError("unexpected end of regex")
        if c in "*+?":
            raise ValueError(f"nothing to repeat before {c!r}")

        if c == "(":                          # группа: ( alt )
            self.i += 1
            f = self.alt()
            if self.peek() != ")":
                raise ValueError("missing ')'")
            self.i += 1
            return f

        # Для всех остальных случаев фрагмент — одно ребро s --метка--> e.
        if c == "[":
            label = self.char_class()
        elif c == ".":
            self.i += 1
            # '.' = любой ASCII-символ, кроме перевода строки \n (как в Python re).
            label = frozenset(range(ASCII)) - {10}
        elif c == "\\":
            label = frozenset([self.escape()])
        else:
            self.i += 1
            if ord(c) >= ASCII:
                raise ValueError(f"non-ASCII literal {c!r} in regex")
            label = frozenset([ord(c)])
        s, e = n.new(), n.new()
        n.add(s, label, e)
        return s, e

    def escape(self):
        """Разбор \\-последовательности; возвращает код символа.

        \\n \\t \\r — управляющие; \\xHH — символ по hex-коду; любой другой символ
        после \\ берётся как есть (так экранируются метасимволы: \\( \\* \\| и т.д.).
        """
        assert self.peek() == "\\"
        self.i += 1
        c = self.peek()
        if c is None:
            raise ValueError("dangling backslash")
        self.i += 1
        if c == "n":
            return 10
        if c == "t":
            return 9
        if c == "r":
            return 13
        if c == "x":
            h = self.t[self.i:self.i + 2]     # ровно две hex-цифры
            self.i += 2
            return int(h, 16)
        return ord(c)

    def class_char(self):
        """Один символ внутри [...] (с учётом экранирования); возвращает его код."""
        c = self.peek()
        if c is None:
            raise ValueError("unterminated [")
        if c == "\\":
            return self.escape()
        self.i += 1
        return ord(c)

    def char_class(self):
        """Класс [abc], [a-z], [^...]. Возвращает frozenset кодов (только ASCII)."""
        self.i += 1                           # съели '['
        neg = self.peek() == "^"              # [^...] — отрицание
        if neg:
            self.i += 1
        codes = set()
        first = True
        # `first`: ']' сразу после '[' считается обычным символом, а не концом класса.
        while self.peek() != "]" or first:
            first = False
            lo = self.class_char()
            # Диапазон «lo-hi». «-» перед «]» — просто символ '-', не диапазон.
            if self.peek() == "-" and self.i + 1 < len(self.t) and self.t[self.i + 1] != "]":
                self.i += 1
                hi = self.class_char()
                if hi < lo:
                    raise ValueError("bad range in class")
                codes.update(range(lo, hi + 1))
            else:
                codes.add(lo)
        self.i += 1                           # съели ']'
        codes = {c for c in codes if c < ASCII}   # не-ASCII в классах игнорируем
        if neg:
            # Отрицание считаем относительно ASCII; OTHER ни в какой класс не входит.
            codes = set(range(ASCII)) - codes
        return frozenset(codes)


def build_nfa(tokens):

    nfa = NFA()
    start = nfa.new()
    accept = {}
    for prio, (name, rx, _skip) in enumerate(tokens):
        s, e = RegexParser(nfa, rx).parse()   # НКА этого токена
        nfa.add(start, None, s)               # общий старт --ε--> его вход
        accept[e] = (prio, name)              # его выход — принимающий для токена
    return nfa, start, accept


def eps_closure(nfa, states):

    stack, seen = list(states), set(states)
    while stack:
        s = stack.pop()
        for label, t in nfa.trans[s]:
            if label is None and t not in seen:
                seen.add(t)
                stack.append(t)
    return frozenset(seen)
