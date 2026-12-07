"""
tests_data.py — данные тестов (только данные, без логики).
[Слайд п.9: Тесты]

Логика прогона лежит в testing.py. Здесь — списки, которые легко читать и править.
Тесты написаны под СТАНДАРТНУЮ спецификацию Funny (spec.DEFAULT_SPEC). Если вы
подставили свою спецификацию (--spec), эти тесты закономерно могут падать:
используйте --no-builtin-tests и свои тесты (--tests файл.json).
"""

# Базовые ключевые слова из задания. Используются в тестах и как «кирпичики»
# для случайных строк в дифференциальном тесте (см. testing.py).
KEYWORDS = ["function", "returns", "while", "if", "else", "assert", "assume", "invariant", "length"]

# ---------------------------------------------------------------------------
# MATCH_TESTS: пары (строка, ожидаемый_токен_или_None).
# Проверяется метод DFA.match(): ВСЯ строка должна быть ровно одним токеном.
# None значит «строка не является токеном целиком» (отказ или ловушка).
# Покрытие по заданию: пустая строка; WS (пробелы/табы/CRLF); 0, 00, 01;
# идентификаторы с «_»; ключевые слова; разделители; операторы; комментарии;
# символы вне языка и non-ASCII (должны попасть в ловушку).
# ---------------------------------------------------------------------------
MATCH_TESTS = [
    # пустая строка
    ("", None),
    # пробелы / табы / CRLF
    (" ", "WS"), ("\t", "WS"), ("\r\n", "WS"), ("\n", "WS"), (" \t\r\n  \t", "WS"),
    # числа
    ("0", "INT"), ("00", None), ("01", None), ("10", "INT"), ("123456", "INT"), ("-1", None), ("1.5", None),
    # идентификаторы
    ("x", "IDENT"), ("_", "IDENT"), ("__", "IDENT"), ("_a1", "IDENT"), ("a_b_c", "IDENT"),
    ("x1", "IDENT"), ("1x", None), ("Function", "IDENT"), ("functions", "IDENT"),
    ("func", "IDENT"), ("length1", "IDENT"), ("_while", "IDENT"), ("iff", "IDENT"),
    # разделители
    ("(", "LPAREN"), (")", "RPAREN"), ("[", "LBRACKET"), ("]", "RBRACKET"),
    ("{", "LBRACE"), ("}", "RBRACE"), (",", "COMMA"), (";", "SEMI"), (":", "COLON"),
    ("()", None),
    # операторы
    ("+", "PLUS"), ("-", "MINUS"), ("*", "STAR"), ("/", "SLASH"),
    ("==", "EQ"), ("!=", "NE"), ("<=", "LE"), (">=", "GE"), ("<", "LT"), (">", "GT"), ("=", "ASSIGN"),
    ("===", None), ("=<", None), ("!", None), ("&&", None), ("<>", None),
    # комментарии
    ("//", "COMMENT"), ("// hello", "COMMENT"), ("//x y z 123 +-*/", "COMMENT"),
    ("//a\nb", None), ("//a\r", None), ("/ /", None), ("/*x*/", None),
    # вне языка / вне алфавита (ловушка)
    ("@", None), ("#", None), ("$", None), ("%", None), ('"', None), ("'", None),
    (".", None), ("\\", None), ("\x00", None), ("\x7f", None), ("\x0b", None),
    ("é", None), ("ы", None), ("переменная", None), ("a\u00e9", None), ("\u00e9a", None),
    ("// \u00e9", None), ("日本語", None), ("😀", None),
    # ключевые слова и операторы из полной спецификации Funny
    ("->", "ARROW"), ("=>", "FAT_ARROW"), ("|", "PIPE"), ("\u2192", None), ("<-", None), ("||", None),
    ("int", "TYPE_INT"), ("integer", "IDENT"), ("true1", "IDENT"), ("notx", "IDENT"), ("int[]", None),
] + [(k, k.upper()) for k in KEYWORDS + ["requires", "ensures", "uses", "true", "false", "not",
                                         "and", "or", "forall", "exists"]]

# ---------------------------------------------------------------------------
# LEX_TESTS: пары (текст, список ожидаемых токенов [(имя, лексема), ...]).
# Проверяется DFA.tokenize(): правило максимального совпадения, пропуск WS/COMMENT,
# ('ERROR', символ) для непокрытых символов.
# Примеры: «01» -> INT(0) INT(1); «a//b» -> один IDENT (остальное — комментарий);
# «x é y» -> IDENT, ERROR(é), IDENT.
# ---------------------------------------------------------------------------
LEX_TESTS = [
    ("", []),
    (" \t\r\n  ", []),
    ("00", [("INT", "0"), ("INT", "0")]),
    ("01", [("INT", "0"), ("INT", "1")]),
    ("1a", [("INT", "1"), ("IDENT", "a")]),
    ("-1", [("MINUS", "-"), ("INT", "1")]),
    ("_a1 b_2", [("IDENT", "_a1"), ("IDENT", "b_2")]),
    ("function f(x) returns y", [("FUNCTION", "function"), ("IDENT", "f"), ("LPAREN", "("),
                                 ("IDENT", "x"), ("RPAREN", ")"), ("RETURNS", "returns"), ("IDENT", "y")]),
    ("while if else assert assume invariant length",
     [(k.upper(), k) for k in ["while", "if", "else", "assert", "assume", "invariant", "length"]]),
    ("lengthy iffy", [("IDENT", "lengthy"), ("IDENT", "iffy")]),
    ("a[i]{b},c;d:e", [("IDENT", "a"), ("LBRACKET", "["), ("IDENT", "i"), ("RBRACKET", "]"),
                       ("LBRACE", "{"), ("IDENT", "b"), ("RBRACE", "}"), ("COMMA", ","),
                       ("IDENT", "c"), ("SEMI", ";"), ("IDENT", "d"), ("COLON", ":"), ("IDENT", "e")]),
    ("a+b-c*d/e", [("IDENT", "a"), ("PLUS", "+"), ("IDENT", "b"), ("MINUS", "-"), ("IDENT", "c"),
                   ("STAR", "*"), ("IDENT", "d"), ("SLASH", "/"), ("IDENT", "e")]),
    ("a==b!=c<=d>=e<f>g=h", [("IDENT", "a"), ("EQ", "=="), ("IDENT", "b"), ("NE", "!="), ("IDENT", "c"),
                             ("LE", "<="), ("IDENT", "d"), ("GE", ">="), ("IDENT", "e"), ("LT", "<"),
                             ("IDENT", "f"), ("GT", ">"), ("IDENT", "g"), ("ASSIGN", "="), ("IDENT", "h")]),
    ("===", [("EQ", "=="), ("ASSIGN", "=")]),
    ("=<", [("ASSIGN", "="), ("LT", "<")]),
    ("x // comment\ny", [("IDENT", "x"), ("IDENT", "y")]),
    ("x // comment\r\ny", [("IDENT", "x"), ("IDENT", "y")]),
    ("a//b", [("IDENT", "a")]),
    ("a/b", [("IDENT", "a"), ("SLASH", "/"), ("IDENT", "b")]),
    ("// only comment", []),
    ("x é y", [("IDENT", "x"), ("ERROR", "é"), ("IDENT", "y")]),
    ("日本", [("ERROR", "日"), ("ERROR", "本")]),
    ("!x", [("ERROR", "!"), ("IDENT", "x")]),
    ("a @ b # c", [("IDENT", "a"), ("ERROR", "@"), ("IDENT", "b"), ("ERROR", "#"), ("IDENT", "c")]),
    ("int[]", [("TYPE_INT", "int"), ("LBRACKET", "["), ("RBRACKET", "]")]),
    ("a->b=>c", [("IDENT", "a"), ("ARROW", "->"), ("IDENT", "b"), ("FAT_ARROW", "=>"), ("IDENT", "c")]),
    ("a \u2192 b", [("IDENT", "a"), ("ERROR", "\u2192"), ("IDENT", "b")]),
    ("forall(x: int | x > 0)", [("FORALL", "forall"), ("LPAREN", "("), ("IDENT", "x"), ("COLON", ":"),
                                ("TYPE_INT", "int"), ("PIPE", "|"), ("IDENT", "x"), ("GT", ">"),
                                ("INT", "0"), ("RPAREN", ")")]),
    ("not true and false or x", [("NOT", "not"), ("TRUE", "true"), ("AND", "and"), ("FALSE", "false"),
                                 ("OR", "or"), ("IDENT", "x")]),
    ("while(i<=n){i=i+1;}",
     [("WHILE", "while"), ("LPAREN", "("), ("IDENT", "i"), ("LE", "<="), ("IDENT", "n"), ("RPAREN", ")"),
      ("LBRACE", "{"), ("IDENT", "i"), ("ASSIGN", "="), ("IDENT", "i"), ("PLUS", "+"), ("INT", "1"),
      ("SEMI", ";"), ("RBRACE", "}")]),
]
