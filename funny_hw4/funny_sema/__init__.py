"""funny_sema — семантический анализ Funny (HW3): таблицы символов, типизация, вывод типов локальных."""
from funny_parser import parse_source

from .checker import check_program
from .typesys import ARRAY_OF, BOOL, ERROR, INT, UNIT, Array, Func, Tuple, unify

__all__ = ["analyze", "check_program", "INT", "BOOL", "UNIT", "ERROR", "Array", "Func",
           "Tuple", "unify", "ARRAY_OF"]


def analyze(text, infer_locals=True):
    """Текст программы -> (Program, синтаксические_ошибки, семантические_ошибки).

    Если синтаксические ошибки есть, AST после восстановления неполон, поэтому
    семантика не запускается (вторая список пуст). Иначе AST аннотируется на месте."""
    prog, syntax_errors = parse_source(text)
    if syntax_errors:
        return prog, syntax_errors, []
    return prog, [], check_program(prog, infer_locals)
