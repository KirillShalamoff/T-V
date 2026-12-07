"""
tokens.py — интеграция с лексером проекта (funny_lexer, HW1/P02).

Лексер возвращает пары (имя, лексема) без позиций. Но при keep_skip=True он отдаёт
ВСЕ лексемы подряд (включая пробелы и комментарии), без пропусков, поэтому позицию
каждого токена можно восстановить, суммируя длины предыдущих лексем. Сам лексер
при этом не меняется.

Дополнительно:
  * подряд идущие ERROR-лексемы (недопустимые символы) склеиваются в один токен ERROR;
  * в конец добавляется служебный токен EOF.
"""
from dataclasses import dataclass

from funny_lexer import DEFAULT_SPEC, DFA, build

_DFA = None


def get_dfa():
    """Строит ДКА по вшитой спецификации один раз (около 0.05 с)."""
    global _DFA
    if _DFA is None:
        _DFA = DFA(build(DEFAULT_SPEC)["json_roundtrip"])
    return _DFA


@dataclass(frozen=True)
class Token:
    kind: str       # имя токена из спецификации лексера, либо "ERROR" / "EOF"
    lexeme: str
    line: int       # 1-based
    col: int        # 1-based (в символах)

    @property
    def end_col(self):
        return self.col + len(self.lexeme)


def tokenize(text):
    """Текст -> список Token (без WS/COMMENT), заканчивается токеном EOF."""
    out = []
    line, col = 1, 1          # позиция НАЧАЛА следующей лексемы (1-based)
    # Лексер (ДКА + правило максимального совпадения) возвращает лексемы подряд, без дыр:
    # конкатенация лексем == исходный текст. Поэтому позиция = сумма длин предыдущих лексем.
    for kind, lexeme in get_dfa().tokenize(text, keep_skip=True):
        if kind not in ("WS", "COMMENT"):                 # пробелы и комментарии парсеру не нужны
            # Склейка: соседние недопустимые символы («переменная») -> один токен ERROR,
            # чтобы не выдавать по ошибке на каждую букву.
            if kind == "ERROR" and out and out[-1].kind == "ERROR" \
                    and out[-1].line == line and out[-1].end_col == col:
                prev = out[-1]
                out[-1] = Token("ERROR", prev.lexeme + lexeme, prev.line, prev.col)
            else:
                out.append(Token(kind, lexeme, line, col))
        # Сдвигаем позицию на длину лексемы. Если внутри есть '\n' (так бывает только у WS),
        # строка растёт, а столбец считается от последнего перевода строки.
        # '\r\n' работает: '\r' — просто символ в конце строки.
        nl = lexeme.count("\n")
        if nl:
            line += nl
            col = len(lexeme) - lexeme.rfind("\n")
        else:
            col += len(lexeme)
    out.append(Token("EOF", "", line, col))
    return out
