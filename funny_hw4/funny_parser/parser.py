"""
parser.py — LL(1)-парсер Funny: рекурсивный спуск + режим паники.

АЛГОРИТМ РАЗБОРА (рекурсивный спуск, LL(1))
-------------------------------------------
Каждому нетерминалу грамматики (grammar.txt) соответствует метод parse_*. Метод смотрит
ровно на ОДИН текущий токен (self.cur — «lookahead»), решает, какую альтернативу
выбрать, съедает токены и вызывает методы для вложенных нетерминалов. Возвращает узел AST.
Разбор идёт сверху вниз, слева направо, откатов (backtracking) нет — отсюда линейное время.

ВЫРАЖЕНИЯ И ПРИОРИТЕТЫ
----------------------
Приоритет кодируется ГЛУБИНОЙ вызовов: parse_implies -> parse_or -> parse_and -> parse_not
-> parse_cmp -> parse_add -> parse_mul -> parse_unary -> parse_postfix -> parse_primary.
Чем глубже метод, тем сильнее он «склеивает» операнды. Левая рекурсия (a - b - c) не нужна:
левоассоциативные уровни — это цикл `while`, в котором дерево наращивается влево:
    left = parse_mul();  while cur in (+,-):  left = Binary(op, left, parse_mul())
Правоассоциативная импликация — рекурсия в правой части: parse_implies -> parse_implies.
Сравнения неассоциативны: после одного сравнения второе — ошибка.

ОБРАБОТКА ОШИБОК: РЕЖИМ ПАНИКИ (panic mode)
-------------------------------------------
  1. В месте ошибки бросаем ParseError (исключение раскручивает рекурсию).
  2. Ловим его на «границе восстановления»: parse_block (уровень оператора) или
     parse_function (уровень заголовка функции). Ошибку записываем в self.errors.
  3. Синхронизация: пропускаем токены, пока не встретим «надёжную точку»
     (';', '}', начало оператора, 'function', EOF) — и продолжаем разбор, чтобы найти
     следующие ошибки, а не остановиться на первой.
  4. Пропущенная ';' — особый случай «виртуальной вставки» (см. expect_semi).
ГАРАНТИЯ ТЕРМИНАЦИИ: каждый цикл на каждой итерации либо съедает ≥1 токен, либо
завершается; плюс страховка в parse_block и лимит числа ошибок.
"""
from dataclasses import dataclass

from . import ast as A
from .tokens import tokenize

MAX_ERRORS = 100          # после стольких ошибок разбор прекращается (прыжок на EOF)

# Как показывать токены-пунктуацию в сообщениях «ожидается ...».
PUNCT = {
    "LPAREN": "'('", "RPAREN": "')'", "LBRACKET": "'['", "RBRACKET": "']'",
    "LBRACE": "'{'", "RBRACE": "'}'", "COMMA": "','", "SEMI": "';'", "COLON": "':'",
    "PLUS": "'+'", "MINUS": "'-'", "STAR": "'*'", "SLASH": "'/'", "EQ": "'=='",
    "NE": "'!='", "LE": "'<='", "GE": "'>='", "LT": "'<'", "GT": "'>'",
    "ASSIGN": "'='", "ARROW": "'->'", "FAT_ARROW": "'=>'", "PIPE": "'|'",
}
KEYWORDS = {"FUNCTION", "RETURNS", "WHILE", "IF", "ELSE", "ASSERT", "ASSUME", "INVARIANT",
            "LENGTH", "REQUIRES", "ENSURES", "USES", "TRUE", "FALSE", "NOT", "AND", "OR",
            "FORALL", "EXISTS", "TYPE_INT"}
# Токен сравнения -> оператор в AST.
CMP_OPS = {"EQ": "==", "NE": "!=", "LT": "<", "LE": "<=", "GT": ">", "GE": ">="}
# FIRST(stmt): с каких токенов может начинаться оператор. Используется для «виртуальной
# вставки» ';' и для решения «что дальше после ошибки».
STMT_START = {"IDENT", "IF", "WHILE", "ASSERT", "ASSUME", "LBRACE"}


@dataclass
class Diagnostic:
    """Одна ошибка: позиция (1-based) и текст."""
    line: int
    col: int
    message: str

    def __str__(self):
        return f"{self.line}:{self.col}: {self.message}"

    def to_dict(self):
        return {"line": self.line, "col": self.col, "message": self.message}


class ParseError(Exception):
    """Внутреннее исключение для раскрутки рекурсии до границы восстановления."""
    def __init__(self, diag):
        super().__init__(str(diag))
        self.diag = diag


def kind_name(kind):
    """Имя токена для фраз «ожидается X»."""
    if kind in PUNCT:
        return PUNCT[kind]
    if kind == "IDENT":
        return "идентификатор"
    if kind == "INT":
        return "число"
    if kind == "EOF":
        return "конец файла"
    return f"'{kind.lower().replace('type_', '')}'"       # ключевые слова: IF -> 'if'


def describe(tok):
    """Как показать НАЙДЕННЫЙ токен: «идентификатор 'x'», «число 3», «'+'»."""
    if tok.kind == "EOF":
        return "конец файла"
    if tok.kind == "IDENT":
        return f"идентификатор '{tok.lexeme}'"
    if tok.kind == "INT":
        return f"число {tok.lexeme}"
    if tok.kind in KEYWORDS:
        return f"ключевое слово '{tok.lexeme}'"
    return f"'{tok.lexeme}'"


class Parser:
    def __init__(self, tokens, max_errors=MAX_ERRORS):
        self.toks = tokens            # весь поток токенов (последний — EOF)
        self.i = 0                    # индекс текущего токена
        self.errors = []              # накопленные Diagnostic
        self.max_errors = max_errors

    # ================================================================ утилиты
    @property
    def cur(self):
        """Текущий токен (lookahead в 1 токен — это и есть «1» в LL(1))."""
        return self.toks[self.i]

    def at(self, *kinds):
        return self.cur.kind in kinds

    def advance(self):
        """Съесть текущий токен. EOF не съедается — индекс не выходит за массив."""
        t = self.toks[self.i]
        if t.kind != "EOF":
            self.i += 1
        return t

    def accept(self, kind):
        """Если текущий токен нужного вида — съесть и вернуть его, иначе None."""
        if self.cur.kind == kind:
            return self.advance()
        return None

    def prev_end(self):
        """Позиция сразу ПОСЛЕ предыдущего токена — туда «вставилась бы» пропущенная ';'."""
        if self.i == 0:
            return (self.cur.line, self.cur.col)
        p = self.toks[self.i - 1]
        return (p.line, p.end_col)

    def report(self, diag):
        """Записать ошибку (не бросая исключения)."""
        # Две ошибки в одной позиции — это обычно один и тот же сбой, второй раз не пишем.
        if self.errors and (self.errors[-1].line, self.errors[-1].col) == (diag.line, diag.col):
            return
        if len(self.errors) >= self.max_errors:
            self.i = len(self.toks) - 1       # прыгаем на EOF: все циклы быстро закончатся
            return
        self.errors.append(diag)

    def fail(self, msg, tok=None, at=None):
        """Бросить ParseError с позицией токена (или явной позицией at)."""
        tok = tok or self.cur
        line, col = at or (tok.line, tok.col)
        raise ParseError(Diagnostic(line, col, msg))

    def unexpected(self, what, tok=None, at=None):
        """Ошибка «ожидается what, найдено ...» + контекстные подсказки."""
        tok = tok or self.cur
        # ERROR-токен пришёл из лексера — это лексическая ошибка, говорим о символе.
        if tok.kind == "ERROR":
            self.fail(f"недопустимый символ '{tok.lexeme}' (ожидается {what})", tok, at)
        hint = ""
        # '=' там, где ждали что-то другое, — частая опечатка вместо '=='.
        if tok.kind == "ASSIGN" and not what.startswith("выражение"):
            hint = " (для сравнения используйте '==')"
        # Лексер режет «01» на INT(0) INT(1) — объясняем это про ведущие нули.
        elif tok.kind == "INT" and self.i > 0:
            p = self.toks[self.i - 1]
            if p.kind == "INT" and p.lexeme == "0" and (p.line, p.end_col) == (tok.line, tok.col):
                hint = " (числа с ведущими нулями недопустимы)"
        self.fail(f"ожидается {what}, найдено {describe(tok)}{hint}", tok, at)

    def expect(self, kind, what=None, open_tok=None):
        """Съесть токен вида kind или сообщить об ошибке.
        open_tok — открывающая скобка: добавляем её позицию в сообщение."""
        if self.cur.kind == kind:
            return self.advance()
        what = what or kind_name(kind)
        if open_tok is not None and self.cur.kind != "ERROR":
            what += f" (закрывающая для '{open_tok.lexeme}' из {open_tok.line}:{open_tok.col})"
        self.unexpected(what)

    def expect_semi(self, after="оператора"):
        """Ожидаем ';' в конце оператора.

        «Виртуальная вставка»: если ';' нет, но дальше видно начало нового оператора
        или '}' — запоминаем ошибку у конца предыдущего токена и ПРОДОЛЖАЕМ без
        пропуска токенов. Так одна забытая ';' не съедает следующий оператор.
        Иначе (дальше мусор) — бросаем исключение и уходим в режим паники."""
        if self.accept("SEMI"):
            return
        if self.cur.kind in STMT_START or self.cur.kind in ("RBRACE", "EOF"):
            line, col = self.prev_end()
            self.report(Diagnostic(line, col, f"ожидается ';' после {after}"))
            return
        self.unexpected(f"';' после {after}")

    # ================================================================ синхронизация
    def sync_stmt(self):
        """Паника на уровне оператора: пропускаем токены до «надёжной точки»."""
        while True:
            k = self.cur.kind
            if k == "SEMI":
                self.advance()        # ';' — конец сломанного оператора, съедаем и выходим
                return
            # IDENT намеренно НЕ точка синхронизации: иначе хвост сломанного оператора
            # (`if (x = 1) r = 0`) разбирался бы как новый оператор и сыпал каскад ошибок.
            if k in ("RBRACE", "EOF", "FUNCTION", "IF", "WHILE", "ASSERT", "ASSUME", "LBRACE"):
                return
            self.advance()

    def sync_header(self):
        """Паника в заголовке функции: пропускаем до '{' (тела), 'function' или EOF."""
        while self.cur.kind not in ("LBRACE", "FUNCTION", "EOF"):
            self.advance()

    # ================================================================ верхний уровень
    def parse_program(self):
        # program = function { function } EOF
        start = self.cur
        funcs = []
        if self.at("EOF"):
            self.report(Diagnostic(start.line, start.col,
                                   "пустая программа: ожидалась хотя бы одна функция ('function ...')"))
        while not self.at("EOF"):
            if self.at("FUNCTION"):
                funcs.append(self.parse_function())
            else:
                # На верхнем уровне только функции: всё остальное — «лишний токен».
                t = self.cur
                if t.kind == "ERROR":
                    self.report(Diagnostic(t.line, t.col, f"недопустимый символ '{t.lexeme}'"))
                elif t.kind == "RBRACE":
                    self.report(Diagnostic(t.line, t.col, "лишняя '}' без соответствующей '{'"))
                else:
                    self.report(Diagnostic(
                        t.line, t.col,
                        f"лишний токен {describe(t)}: ожидается 'function' или конец файла"))
                # Паника: пропускаем до следующей функции (токен не 'function', значит ≥1 съедим).
                while not self.at("FUNCTION", "EOF"):
                    self.advance()
        return A.Program(funcs, pos=(start.line, start.col))

    def parse_function(self):
        # function = 'function' IDENT '(' [params] ')' ['returns' ...] {requires|ensures|uses} block
        kw = self.advance()                                # 'function'
        name, params, returns, requires, ensures, uses = "", [], [], [], [], []
        try:
            name = self.expect("IDENT", "имя функции").lexeme
            lp = self.expect("LPAREN", "'(' после имени функции")
            params = self.parse_params("RPAREN")
            self.expect("RPAREN", open_tok=lp)
            if self.accept("RETURNS"):
                returns = self.parse_returns()
            # Спецификации: любое число и в любом порядке (выбор по текущему токену).
            while self.at("REQUIRES", "ENSURES", "USES"):
                k = self.advance().kind
                if k == "REQUIRES":
                    requires.append(self.parse_expr())
                elif k == "ENSURES":
                    ensures.append(self.parse_expr())
                else:
                    uses.append(self.expect("IDENT", "имя после 'uses'").lexeme)
                    while self.accept("COMMA"):
                        uses.append(self.expect("IDENT", "имя после ','").lexeme)
            if not self.at("LBRACE"):
                self.unexpected("'{' (начало тела функции) или requires/ensures")
        except ParseError as e:
            # Граница восстановления №1: ошибка в заголовке -> пропускаем до тела.
            self.report(e.diag)
            self.sync_header()
        # Тело разбираем, даже если заголовок был сломан, — чтобы найти ошибки и в нём.
        body = self.parse_block() if self.at("LBRACE") else None
        return A.Function(name, params, returns, requires, ensures, uses, body,
                          pos=(kw.line, kw.col))

    def parse_params(self, close):
        # params = param { ',' param }     (пустой список, если сразу закрывающая скобка)
        params = []
        if self.at(close):
            return params
        while True:
            params.append(self.parse_param())
            if not self.accept("COMMA"):
                return params

    def parse_param(self):
        # param = IDENT [ ':' type ]   — решение по одному токену: есть ':' или нет
        t = self.expect("IDENT", "имя параметра")
        ty = self.parse_type() if self.accept("COLON") else None
        return A.Param(t.lexeme, ty, pos=(t.line, t.col))

    def parse_returns(self):
        # returns = '(' [params] ')' | param    — различаем по '(' против IDENT
        if self.at("LPAREN"):
            lp = self.advance()
            ps = self.parse_params("RPAREN")
            self.expect("RPAREN", open_tok=lp)
            return ps
        return [self.parse_param()]

    def parse_type(self):
        # type = 'int' { '[' ']' }   — каждая пара [] увеличивает размерность массива
        t = self.expect("TYPE_INT", "тип 'int'")
        dims = 0
        while self.at("LBRACKET"):
            lb = self.advance()
            self.expect("RBRACKET", open_tok=lb)
            dims += 1
        return A.Type("int", dims, pos=(t.line, t.col))

    # ================================================================ операторы
    def parse_block(self):
        # block = '{' { stmt } '}'
        lb = self.expect("LBRACE")
        stmts = []
        while True:
            if self.at("RBRACE"):
                self.advance()
                break
            # Дошли до EOF или до 'function', а '}' не было => блок не закрыт.
            # ('function' внутри блока невозможен, это почти наверняка забытая '}'.)
            if self.at("EOF", "FUNCTION"):
                t = self.cur
                self.report(Diagnostic(
                    t.line, t.col,
                    f"не закрыта '{{' из {lb.line}:{lb.col}: найдено {describe(t)}, ожидается '}}'"))
                break
            start = self.i
            try:
                stmts.append(self.parse_stmt())
            except ParseError as e:
                # Граница восстановления №2: ошибка в операторе -> пропускаем его остаток.
                self.report(e.diag)
                self.sync_stmt()
                if self.i == start:        # страховка: прогресс обязателен (нет зацикливания)
                    self.advance()
        return A.Block(stmts, pos=(lb.line, lb.col))

    def parse_stmt(self):
        """Выбор альтернативы по первому токену (FIRST-множества попарно не пересекаются)."""
        t = self.cur
        k = t.kind
        pos = (t.line, t.col)
        if k == "LBRACE":
            return self.parse_block()
        if k == "IF":
            self.advance()
            cond = self.parse_expr()
            then = self.parse_stmt()
            # «Висящий else»: 'else' жадно присоединяется к ближайшему if — просто потому,
            # что внутренний parse_stmt проверяет 'else' раньше внешнего.
            els = self.parse_stmt() if self.accept("ELSE") else None
            return A.If(cond, then, els, pos=pos)
        if k == "WHILE":
            self.advance()
            cond = self.parse_expr()
            invs = []
            while self.accept("INVARIANT"):          # 0+ инвариантов
                invs.append(self.parse_expr())
            return A.While(cond, invs, self.parse_stmt(), pos=pos)
        if k in ("ASSERT", "ASSUME"):
            self.advance()
            e = self.parse_expr()
            self.expect_semi(f"'{t.lexeme}'")
            return (A.Assert if k == "ASSERT" else A.Assume)(e, pos=pos)
        if k == "IDENT":
            return self.parse_ident_stmt()
        self.unexpected("оператор")

    def parse_ident_stmt(self):
        """Оператор, начинающийся с идентификатора. Левая факторизация: общий префикс IDENT
        съедаем один раз, а вид оператора определяем по СЛЕДУЮЩЕМУ токену — так остаётся LL(1)."""
        t = self.advance()
        pos = (t.line, t.col)
        if self.accept("COLON"):                            # x: int [= e];   объявление
            ty = self.parse_type()
            init = self.parse_expr() if self.accept("ASSIGN") else None
            self.expect_semi("объявления")
            return A.VarDecl(t.lexeme, ty, init, pos=pos)
        if self.at("LPAREN"):                               # f(args);   вызов-оператор
            call = self.parse_call_rest(t)
            self.expect_semi("вызова")
            return A.CallStmt(call, pos=pos)
        if self.at("LBRACKET", "ASSIGN"):                   # x = e;   |   a[i]..[k] = e;
            target = A.Var(t.lexeme, pos=pos)
            indexed = False
            # Цепочка индексов строит вложенные Index: a[i][j] -> Index(Index(a,i), j)
            while self.at("LBRACKET"):
                lb = self.advance()
                idx = self.parse_expr()
                self.expect("RBRACKET", open_tok=lb)
                target = A.Index(target, idx, pos=(lb.line, lb.col))
                indexed = True
            self.expect("ASSIGN", "'=' в присваивании")
            value = self.parse_expr()
            self.expect_semi("присваивания")
            if indexed:
                return A.IndexAssign(target, value, pos=pos)    # сахар, раскрывается desugar()
            return A.Assign(t.lexeme, value, pos=pos)
        self.unexpected(f"'=', '[', '(' или ':' после идентификатора '{t.lexeme}'")

    # ================================================================ выражения
    # Каждый уровень приоритета — свой метод; вызывает следующий (более сильный) уровень.
    def parse_expr(self):
        return self.parse_implies()

    def parse_implies(self):
        # expr = or_e [ '=>' expr ]  — правая ассоциативность: правый операнд снова parse_implies
        left = self.parse_or()
        if self.at("FAT_ARROW"):
            t = self.advance()
            return A.Binary("=>", left, self.parse_implies(), pos=(t.line, t.col))
        return left

    def parse_or(self):
        # левоассоциативный цикл: a or b or c -> ((a or b) or c)
        left = self.parse_and()
        while self.at("OR"):
            t = self.advance()
            left = A.Binary("or", left, self.parse_and(), pos=(t.line, t.col))
        return left

    def parse_and(self):
        left = self.parse_not()
        while self.at("AND"):
            t = self.advance()
            left = A.Binary("and", left, self.parse_not(), pos=(t.line, t.col))
        return left

    def parse_not(self):
        # not слабее сравнения: «not a == b» = not (a == b); рекурсия допускает «not not x»
        if self.at("NOT"):
            t = self.advance()
            return A.Unary("not", self.parse_not(), pos=(t.line, t.col))
        return self.parse_cmp()

    def parse_cmp(self):
        # НЕассоциативность: не цикл, а ровно одно необязательное сравнение.
        left = self.parse_add()
        if self.cur.kind in CMP_OPS:
            t = self.advance()
            right = self.parse_add()
            if self.cur.kind in CMP_OPS:                     # a < b < c — запрещено
                self.fail("сравнения неассоциативны: используйте скобки или 'and' "
                          f"(найдено {describe(self.cur)} после '{t.lexeme}')")
            return A.Binary(CMP_OPS[t.kind], left, right, pos=(t.line, t.col))
        return left

    def parse_add(self):
        left = self.parse_mul()
        while self.at("PLUS", "MINUS"):
            t = self.advance()
            left = A.Binary(t.lexeme, left, self.parse_mul(), pos=(t.line, t.col))
        return left

    def parse_mul(self):
        left = self.parse_unary()
        while self.at("STAR", "SLASH"):
            t = self.advance()
            left = A.Binary(t.lexeme, left, self.parse_unary(), pos=(t.line, t.col))
        return left

    def parse_unary(self):
        # унарный минус сильнее * и /: «-a * b» = (-a) * b
        if self.at("MINUS"):
            t = self.advance()
            return A.Unary("-", self.parse_unary(), pos=(t.line, t.col))
        return self.parse_postfix()

    def parse_postfix(self):
        # postfix = primary { '[' expr ']' }  — индексация, самый сильный уровень
        e = self.parse_primary()
        while self.at("LBRACKET"):
            lb = self.advance()
            idx = self.parse_expr()
            self.expect("RBRACKET", open_tok=lb)
            e = A.Index(e, idx, pos=(lb.line, lb.col))
        return e

    def parse_primary(self):
        t = self.cur
        k = t.kind
        pos = (t.line, t.col)
        if k == "INT":
            self.advance()
            return A.IntLit(int(t.lexeme), pos=pos)
        if k in ("TRUE", "FALSE"):
            self.advance()
            return A.BoolLit(k == "TRUE", pos=pos)
        if k == "IDENT":
            self.advance()
            if self.at("LPAREN"):                            # IDENT '(' — вызов, иначе переменная
                return self.parse_call_rest(t)
            return A.Var(t.lexeme, pos=pos)
        if k == "LENGTH":
            self.advance()
            lp = self.expect("LPAREN", "'(' после 'length'")
            e = self.parse_expr()
            self.expect("RPAREN", open_tok=lp)
            return A.Length(e, pos=pos)
        if k == "LPAREN":                                    # скобки возвращают внутреннее
            lp = self.advance()                              # выражение как есть (узла «Paren» нет)
            e = self.parse_expr()
            self.expect("RPAREN", open_tok=lp)
            return e
        if k in ("FORALL", "EXISTS"):
            self.advance()
            v = self.expect("IDENT", f"имя переменной после '{t.lexeme}'")
            ty = self.parse_type() if self.accept("COLON") else None
            if not self.accept("PIPE"):                      # разделитель '|' (или '=>')
                self.expect("FAT_ARROW", "'|' перед телом квантора")
            body = self.parse_implies()                      # тело тянется максимально вправо
            return A.Quantifier(t.lexeme, v.lexeme, ty, body, pos=pos)
        self.unexpected("выражение")

    def parse_call_rest(self, name_tok):
        # Хвост вызова после имени: '(' [ expr { ',' expr } ] ')'
        lp = self.expect("LPAREN")
        args = []
        if not self.at("RPAREN"):
            while True:
                args.append(self.parse_expr())
                if not self.accept("COMMA"):
                    break
        self.expect("RPAREN", open_tok=lp)
        return A.Call(name_tok.lexeme, args, pos=(name_tok.line, name_tok.col))


# ====================================================================== публичный API
def parse_tokens(tokens, max_errors=MAX_ERRORS):
    """Список Token -> (Program, [Diagnostic])."""
    p = Parser(tokens, max_errors)
    try:
        prog = p.parse_program()
    except RecursionError:
        # Очень глубокая вложенность скобок исчерпывает стек Python — даём диагностику, а не падение.
        t = p.cur
        p.errors.append(Diagnostic(t.line, t.col, "слишком глубокая вложенность"))
        prog = A.Program([], pos=(1, 1))
    except ParseError as e:                                  # не должно случаться; страховка
        p.errors.append(e.diag)
        prog = A.Program([], pos=(1, 1))
    return prog, p.errors


def parse_source(text, max_errors=MAX_ERRORS):
    """Текст программы -> (Program, [Diagnostic]). Пустой список ошибок => разбор успешен."""
    return parse_tokens(tokenize(text), max_errors)
