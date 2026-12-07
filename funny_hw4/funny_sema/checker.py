"""
checker.py — семантический анализ: имена, области видимости, типы, вывод типов локальных.

Алгоритм (два прохода по программе, затем обход каждой функции):

  Проход 1 (сигнатуры). Для всех функций строим сигнатуру Func(params -> results) и кладём в
      глобальную таблицу функций. Благодаря этому вызовы могут ссылаться на функции, объявленные
      ПОЗЖЕ (взаимная рекурсия). Здесь же: повторные функции, параметры/возвраты без аннотации.
  Проход 2 (тела). Для каждой функции:
      * создаём область видимости с параметрами и возвращаемыми переменными;
      * проверяем requires/ensures (должны быть bool);
      * обходим тело рекурсивно: операторы -> expr() -> тип выражения.
  Типизация — синтез типов снизу вверх: expr(e) вычисляет тип по типам детей и записывает его
  в e.ty. Совместимость проверяет unify().

Вывод типов локальных (бонус): `x = e;` для ещё не объявленного x объявляет локальную x
в ТЕКУЩЕЙ области с типом e (первое корректное присваивание). Дальше x — обычная переменная:
несовместимое присваивание = ошибка. Если RHS ошибочен, тип остаётся «не выведен» и
определится следующим корректным присваиванием; чтение переменной с невыведенным типом — ошибка.

Ошибки не останавливают анализ: выражение с ошибкой получает тип ERROR, который совместим
со всем, поэтому лавины вторичных сообщений нет.
"""
from funny_parser import ast as A
from funny_parser.parser import Diagnostic

from .symtab import Scope, Symbol
from .typesys import (BOOL, ERROR, INT, UNIT, Array, Func, Tuple, from_ast, is_error,
                      unify)

ARITH = {"+", "-", "*", "/"}
ORDER = {"<", "<=", ">", ">="}
EQ = {"==", "!="}
LOGIC = {"and", "or", "=>"}


def _iter_stmts(s):
    """Все операторы поддерева (для предварительного сбора объявлений)."""
    yield s
    if isinstance(s, A.Block):
        for x in s.stmts:
            yield from _iter_stmts(x)
    elif isinstance(s, A.If):
        yield from _iter_stmts(s.then)
        if s.else_:
            yield from _iter_stmts(s.else_)
    elif isinstance(s, A.While):
        yield from _iter_stmts(s.body)


class Checker:
    def __init__(self, infer_locals=True):
        self.infer = infer_locals
        self.errors = []
        self.funcs = {}            # имя -> Function (с аннотацией .ty = Func)
        self.scope = None
        self.symbols = []          # таблица символов текущей функции
        self.decls = {}            # имя -> [позиции явных/выведенных объявлений] в текущей функции

    # ------------------------------------------------------------------ утилиты
    def err(self, pos, msg):
        line, col = pos or (1, 1)
        self.errors.append(Diagnostic(line, col, msg))

    def expect(self, actual, expected, node, ctx):
        """Проверить совместимость; при несовпадении — ошибка в позиции узла."""
        if not unify(expected, actual):
            self.err(node.pos, f"{ctx}: ожидается {expected}, получено {actual}")
            return False
        return True

    def push(self):
        self.scope = Scope(self.scope)

    def pop(self):
        self.scope = self.scope.parent

    def declare(self, name, ty, kind, pos, inferred=False):
        sym = Symbol(name, ty, kind, pos, inferred)
        old = self.scope.declare(sym)
        if old is not None:
            extra = ""
            if old.inferred:
                extra = " (это присваивание неявно объявило переменную — объявите её явно раньше)"
            self.err(pos, f"повторное объявление '{name}' "
                          f"(первое объявление в {old.pos[0]}:{old.pos[1]}){extra}")
            return old
        sym.record = {"name": name, "ty": str(ty) if ty is not None else "?", "kind": kind,
                      "scope": self.scope.depth, "line": pos[0], "col": pos[1]}
        if inferred:
            sym.record["inferred"] = True
        self.symbols.append(sym.record)
        self.decls.setdefault(name, []).append(pos)
        return sym

    def missing_name(self, name, pos):
        """Объяснить, почему имя не найдено: опечатка / ещё не объявлено / вне области видимости."""
        ds = self.decls.get(name, [])
        earlier = [d for d in ds if d < pos]
        later = [d for d in ds if d > pos]
        if earlier:
            d = earlier[-1]
            self.err(pos, f"'{name}' недоступна в этой области видимости "
                          f"(объявлена в {d[0]}:{d[1]}, но вне текущего блока)")
        elif later:
            d = later[0]
            self.err(pos, f"'{name}' используется до объявления (объявлена в {d[0]}:{d[1]})")
        else:
            self.err(pos, f"неизвестное имя '{name}'")

    # ------------------------------------------------------------------ программа
    def check_program(self, prog):
        # Проход 1: сигнатуры
        for f in prog.functions:
            self.build_signature(f)
            if f.name in self.funcs:
                old = self.funcs[f.name]
                self.err(f.pos, f"функция '{f.name}' уже определена в {old.pos[0]}:{old.pos[1]}")
            else:
                self.funcs[f.name] = f
        # Проход 2: тела
        for f in prog.functions:
            self.check_function(f)
        self.errors.sort(key=lambda d: (d.line, d.col))     # стабильно: порядок по тексту
        return self.errors

    def build_signature(self, f):
        def typed(params, what):
            out = []
            for p in params:
                if p.type is None:
                    self.err(p.pos, f"у {what} '{p.name}' функции '{f.name}' нет явного типа "
                                    f"(например, '{p.name}: int')")
                    p.ty = ERROR
                else:
                    p.ty = from_ast(p.type)
                out.append(p.ty)
            return tuple(out)
        ps = typed(f.params, "параметра")
        rs = typed(f.returns, "возвращаемой переменной")
        f.ty = Func(ps, rs)

    # ------------------------------------------------------------------ функция
    def check_function(self, f):
        self.scope = Scope(None)
        self.symbols = []
        # явные объявления локальных — для понятных сообщений «до объявления / вне области»
        self.decls = {}
        if f.body is not None:
            for s in _iter_stmts(f.body):
                if isinstance(s, A.VarDecl):
                    self.decls.setdefault(s.name, []).append(s.pos)
        explicit = self.decls
        self.decls = {}
        for p in f.params:
            self.declare(p.name, p.ty, "param", p.pos)
        for r in f.returns:
            self.declare(r.name, r.ty, "return", r.pos)
        # явные объявления становятся известны после того, как заполнены param/return
        for name, ps in explicit.items():
            self.decls.setdefault(name, []).extend(ps)

        for e in f.requires:
            self.expect_bool(e, "requires")
        for e in f.ensures:
            self.expect_bool(e, "ensures")
        for u in f.uses:
            if u not in self.funcs:
                self.err(f.pos, f"uses: неизвестная функция '{u}'")
        if f.body is not None:
            # тело функции делит область с параметрами: повторное объявление параметра — ошибка
            for st in f.body.stmts:
                self.stmt(st)
        f.symbols = self.symbols

    # ------------------------------------------------------------------ операторы
    def stmt(self, s):
        getattr(self, "s_" + s.kind)(s)

    def body(self, s):
        """Тело if/while: всегда своя область (даже для одиночного оператора)."""
        self.push()
        if isinstance(s, A.Block):
            for st in s.stmts:
                self.stmt(st)
        else:
            self.stmt(s)
        self.pop()

    def s_Block(self, s):
        self.push()
        for st in s.stmts:
            self.stmt(st)
        self.pop()

    def s_VarDecl(self, s):
        ty = from_ast(s.type)
        if s.init is not None:                      # init проверяем ДО объявления: `x: int = x` не видит себя
            it = self.expr(s.init)
            self.expect(it, ty, s.init, f"инициализация '{s.name}'")
        self.declare(s.name, ty, "local", s.pos)
        s.ty = ty

    def s_Assign(self, s):
        rt = self.expr(s.value)
        sym = self.scope.lookup(s.name)
        if sym is None:
            if not self.infer:
                self.missing_name(s.name, s.pos)
                s.ty = ERROR
                return
            # Вывод типа: первое присваивание объявляет локальную переменную
            ty = None if is_error(rt) else rt
            sym = self.declare(s.name, ty, "local", s.pos, inferred=True)
            s.ty = ty if ty is not None else ERROR
            if ty is not None:
                s.declares = True
            return
        if sym.ty is None:                          # тип ещё не выведен
            if is_error(rt):
                s.ty = ERROR
                return
            sym.ty = rt
            sym.record["ty"] = str(rt)
            s.ty = rt
            s.declares = True
            return
        if not unify(sym.ty, rt):
            how = ""
            if sym.inferred:
                how = f" (тип выведен из первого присваивания в {sym.pos[0]}:{sym.pos[1]})"
            self.err(s.value.pos, f"присваивание '{s.name}': переменная имеет тип {sym.ty}, "
                                  f"значение имеет тип {rt}{how}")
        s.ty = sym.ty

    def s_IndexAssign(self, s):
        tt = self.expr(s.target)                    # проверяет базу, индексы и даёт тип элемента
        vt = self.expr(s.value)
        self.expect(vt, tt, s.value, "присваивание элементу массива")
        s.ty = tt

    def s_If(self, s):
        self.expect_bool(s.cond, "условие 'if'")
        self.body(s.then)
        if s.else_ is not None:
            self.body(s.else_)

    def s_While(self, s):
        self.expect_bool(s.cond, "условие 'while'")
        for inv in s.invariants:
            self.expect_bool(inv, "инвариант цикла")
        self.body(s.body)

    def s_Assert(self, s):
        self.expect_bool(s.expr, "'assert'")

    def s_Assume(self, s):
        self.expect_bool(s.expr, "'assume'")

    def s_CallStmt(self, s):
        self.call(s.call, as_stmt=True)

    def expect_bool(self, e, ctx):
        self.expect(self.expr(e), BOOL, e, ctx)

    # ------------------------------------------------------------------ выражения
    def expr(self, e):
        t = getattr(self, "e_" + e.kind)(e)
        e.ty = t
        return t

    def e_IntLit(self, e):
        return INT

    def e_BoolLit(self, e):
        return BOOL

    def e_Var(self, e):
        sym = self.scope.lookup(e.name)
        if sym is None:
            self.missing_name(e.name, e.pos)
            return ERROR
        if sym.ty is None:
            if not sym.reported:
                sym.reported = True
                self.err(e.pos, f"не удалось вывести тип '{e.name}': нет корректного присваивания "
                                f"(переменная появилась в {sym.pos[0]}:{sym.pos[1]})")
            return ERROR
        e.decl = sym.pos
        return sym.ty

    def e_Unary(self, e):
        t = self.expr(e.operand)
        if e.op == "-":
            self.expect(t, INT, e.operand, "операнд унарного '-'")
            return INT
        self.expect(t, BOOL, e.operand, "операнд 'not'")
        return BOOL

    def e_Binary(self, e):
        lt, rt = self.expr(e.left), self.expr(e.right)
        op = e.op
        if op in ARITH or op in ORDER:
            self.expect(lt, INT, e.left, f"левый операнд '{op}'")
            self.expect(rt, INT, e.right, f"правый операнд '{op}'")
            return INT if op in ARITH else BOOL
        if op in EQ:
            if not unify(lt, rt):
                self.err(e.pos, f"операнды '{op}' должны иметь один тип: {lt} и {rt}")
            return BOOL
        # and / or / =>
        self.expect(lt, BOOL, e.left, f"левый операнд '{op}'")
        self.expect(rt, BOOL, e.right, f"правый операнд '{op}'")
        return BOOL

    def e_Index(self, e):
        bt = self.expr(e.base)
        it = self.expr(e.index)
        self.expect(it, INT, e.index, "индекс массива")
        if is_error(bt):
            return ERROR
        if not isinstance(bt, Array):
            self.err(e.pos, f"индексация: ожидается массив, получено {bt}")
            return ERROR
        return bt.elem

    def e_Length(self, e):
        t = self.expr(e.expr)
        if not is_error(t) and not isinstance(t, Array):
            self.err(e.pos, f"length: ожидается массив, получено {t}")
        return INT

    def e_Store(self, e):                           # появляется после desugar
        at = self.expr(e.array)
        it = self.expr(e.index)
        vt = self.expr(e.value)
        self.expect(it, INT, e.index, "индекс массива")
        if is_error(at):
            return ERROR
        if not isinstance(at, Array):
            self.err(e.pos, f"обновление массива: ожидается массив, получено {at}")
            return ERROR
        self.expect(vt, at.elem, e.value, "новое значение элемента")
        return at

    def e_Quantifier(self, e):
        ty = from_ast(e.type) if e.type is not None else INT    # без аннотации — int
        self.push()
        self.declare(e.var, ty, "quant", e.pos)
        self.expect_bool(e.body, f"тело '{e.quant}'")
        self.pop()
        return BOOL

    def e_Call(self, e):
        t = self.call(e, as_stmt=False)
        return t

    def call(self, e, as_stmt):
        arg_types = [self.expr(a) for a in e.args]
        fn = self.funcs.get(e.name)
        if fn is None:
            self.err(e.pos, f"неизвестная функция '{e.name}'")
            e.ty = ERROR
            return ERROR
        sig = fn.ty
        e.sig = sig
        if len(e.args) != len(sig.params):
            self.err(e.pos, f"неверное число аргументов в вызове '{e.name}': "
                            f"ожидается {len(sig.params)}, передано {len(e.args)}")
        else:
            for i, (a, at, pt) in enumerate(zip(e.args, arg_types, sig.params), 1):
                self.expect(at, pt, a, f"аргумент {i} вызова '{e.name}'")
        n = len(sig.results)
        if n == 1:
            res = sig.results[0]
        elif n == 0:
            res = UNIT
        else:
            res = Tuple(sig.results)
        if not as_stmt:
            if n == 0:
                self.err(e.pos, f"функция '{e.name}' ничего не возвращает — "
                                f"её результат нельзя использовать в выражении")
                res = ERROR
            elif n > 1:
                self.err(e.pos, f"функция '{e.name}' возвращает несколько значений ({n}) — "
                                f"в выражении поддерживается только одно")
                res = ERROR
        e.ty = res
        return res


def check_program(prog, infer_locals=True):
    """Аннотирует AST на месте (атрибуты ty/sig/decl/declares/symbols), возвращает [Diagnostic]."""
    c = Checker(infer_locals)
    try:
        return c.check_program(prog)
    except RecursionError:
        c.err((1, 1), "слишком глубокая вложенность: анализ прерван")
        return c.errors
