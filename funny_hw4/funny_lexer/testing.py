
import json
import random
import re

from .constants import ASCII, OTHER
from .nfa import eps_closure
from .runtime import DFA
from .tests_data import KEYWORDS, LEX_TESTS, MATCH_TESTS


def nfa_match(nfa, start, accept, text):

    cur = eps_closure(nfa, {start})
    for ch in text:
        c = ord(ch)
        if c >= ASCII:                       # в регулярках non-ASCII нет -> сразу отказ
            return None
        # move: все цели рёбер, помеченных символом c, из любого текущего состояния.
        nxt = {t for s in cur for (l, t) in nfa.trans[s] if l is not None and c in l}
        if not nxt:
            return None
        cur = eps_closure(nfa, nxt)
    hit = [accept[s] for s in cur if s in accept]
    return min(hit)[1] if hit else None     # при конфликте — меньший приоритет


def raw_match(rows, acc, start, text):
    """прогон по НЕСЖАТОМУ и НЕМИНИМИЗИРОВАННОМУ ДКА (после subset construction).

    Ловит ошибки минимизации и сжатия таблицы в классы символов.
    """
    s = start
    for ch in text:
        o = ord(ch)
        s = rows[s][o if o < ASCII else OTHER]
    return acc[s]


def load_custom_tests(path):
    """Читает свои тесты из JSON.

    Формат:
        {"match": [[строка, токен|null], ...],
         "lex":   [[строка, [[токен, лексема], ...]], ...]}
    Любой из ключей можно опустить. Спецсимволы пишутся по правилам JSON (\\n, \\u00e9).
    """
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or not set(data) <= {"match", "lex"}:
        raise ValueError('tests file must be an object with keys "match" and/or "lex"')
    match = [(str(t), e) for t, e in data.get("match", [])]
    lex = [(str(t), [tuple(x) for x in e]) for t, e in data.get("lex", [])]
    return match, lex


def run_tests(art, seed=12345, custom=None, builtin=True):
    """Запускает все проверки. Возвращает список результатов-словарей:
        {"kind", "input", "expected", "actual", "status": "PASS"|"FAIL"}.

    art     — результат pipeline.build();
    seed    — зерно генератора случайных строк (воспроизводимость);
    custom  — (match, lex) из load_custom_tests() либо None;
    builtin — запускать ли встроенные match/lex-тесты.
    """
    # Берём ДКА из JSON-«круга»: проверяем именно то, что будет записано в файл.
    dfa = DFA(art["json_roundtrip"])
    results = []

    def rec(kind, inp, exp, act):
        """Записать результат одного теста."""
        results.append({"kind": kind, "input": inp, "expected": exp, "actual": act,
                        "status": "PASS" if exp == act else "FAIL"})

    # --- 1-2. Встроенные match- и lex-тесты. ---
    if builtin:
        for text, exp in MATCH_TESTS:
            rec("match", text, exp, dfa.match(text))
        for text, exp in LEX_TESTS:
            rec("lex", text, [list(t) for t in exp], [list(t) for t in dfa.tokenize(text)])

    # --- 3. Пользовательские тесты. ---
    if custom:
        for text, exp in custom[0]:
            rec("custom-match", text, exp, dfa.match(text))
        for text, exp in custom[1]:
            rec("custom-lex", text, [list(t) for t in exp], [list(t) for t in dfa.tokenize(text)])

    # --- Эталон №3: модуль re. Те же регулярки, полное совпадение, тот же приоритет. ---
    rx = [(n, re.compile(r)) for n, r, _ in art["tokens"]]

    def ref(s):
        """Ожидаемый ответ по `re`: первый подходящий токен в порядке спецификации."""
        if any(ord(c) >= ASCII for c in s):  # non-ASCII никогда не токен
            return None
        for n, r in rx:
            if r.fullmatch(s):
                return n
        return None

    def agree(s):
        """Вернуть (эталон, (minDFA, НКА, несжатый ДКА)) для строки s."""
        e = ref(s)
        return e, (dfa.match(s),
                   nfa_match(art["nfa"], art["nfa_start"], art["nfa_accept"], s),
                   raw_match(art["raw_rows"], art["raw_acc"], 0, s))

    # --- 4. Покрытие алфавита: все 128 ASCII-символов + по одному non-ASCII из разных блоков
    #        Unicode (латиница-расширенная, кириллица, CJK, эмодзи). ---
    bad = 0
    for c in list(range(ASCII)) + [0xE9, 0x44F, 0x65E5, 0x1F600]:
        s = chr(c)
        e, got = agree(s)
        if any(g != e for g in got):         # хоть одна реализация расходится с эталоном
            bad += 1
            rec("char", s, e, got)           # сохраняем только упавшие
    # Итоговая строка: ожидаем 0 расхождений.
    rec("char-coverage(all 128 ASCII + non-ASCII)", "<single chars>", 0, bad)

    # --- 5a. Все пары «интересных» символов (границы токенов, операторы, мусор). ---
    interesting = list("abz_AZ09/=!<>+-*()[]{},;: \t\r\n.@\x00\x7f") + ["é"]
    bad = 0
    for a in interesting:
        for b in interesting:
            e, got = agree(a + b)
            if any(g != e for g in got):
                bad += 1
                rec("pair", a + b, e, got)
    rec("differential pairs", f"{len(interesting) ** 2} strings", 0, bad)

    # --- 5b. Случайные строки из «кусочков» языка (с фиксированным seed). ---
    rnd = random.Random(seed)
    pieces = (KEYWORDS
              + ["requires", "ensures", "uses", "int", "true", "not", "and", "->", "=>", "|"]
              + ["x", "_", "0", "1", "9", "//", "==", "!=", "<=", ">=", " ", "\t", "\r\n", "\n",
                 "(", ")", "[", "]", "{", "}", ",", "+", "-", "*", "/", "=", "<", ">", "!",
                 "é", "@", "a1"])
    bad = 0
    N = 4000
    for _ in range(N):
        # Склеиваем 1-4 случайных кусочка...
        s = "".join(rnd.choice(pieces) for _ in range(rnd.randint(1, 4)))
        # ...и в 30% случаев обрезаем: получаются незаконченные токены.
        if rnd.random() < 0.3:
            s = s[:rnd.randint(0, len(s))]
        e, got = agree(s)
        if any(g != e for g in got):
            bad += 1
            rec("random", s, e, got)
    rec("differential random (DFA = minDFA = NFA = python re)", f"{N} strings, seed={seed}", 0, bad)
    return results
