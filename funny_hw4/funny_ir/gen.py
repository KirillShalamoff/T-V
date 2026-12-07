"""
gen.py — генерация IR из аннотированного AST (HW3).

* Области видимости повторяют funny_sema: тело функции делит область с параметрами, блоки/if/while — свои.
  Затенённая переменная получает IR-имя `x.1`, `x.2`, ...
* and / or / => / not в условиях — вычисление по короткой схеме (ветвления); в значении — 0/1 через ветвления.
* `a[i] = e` -> `a = store a, i, e` (массивы — значения), вложенные `a[i][j] = e` разворачиваются цепочкой load/store.
* requires / ensures / invariant / assume — спецификации, в IR не попадают. `assert` с квантором пропускается.
* returns-переменные инициализируются нулём на входе (в sema нет анализа определённого присваивания).
"""
from funny_parser import ast as A

from .ir import AST_BIN, Block, Func, Instr, Program


class GenError(Exception):
    pass


def _has_quant(e):
    if isinstance(e, A.Quantifier):
        return True
    return any(_has_quant(v) for v in _children(e))


def _children(e):
    for v in vars(e).values():
        if isinstance(v, A.Node):
            yield v
        elif isinstance(v, list):
            for x in v:
                if isinstance(x, A.Node):
                    yield x


class FuncGen:
    def __init__(self, f):
        self.f = f
        self.blocks = []
        self.cur = None
        self.ntemp = 0
        self.nlabel = 0
        self.used = set()
        self.types = {}
        self.scopes = [{}]
        self.start(self.new_block("entry"))

    # ---- блоки
    def new_block(self, hint="L"):
        if hint == "entry":
            b = Block("entry")
        else:
            self.nlabel += 1
            b = Block(f"{hint}{self.nlabel}")
        return b

    def start(self, b):
        if self.cur is not None and self.cur.term is None:
            self.cur.term = Instr("jmp", targets=[b.label])
        self.blocks.append(b)
        self.cur = b

    def emit(self, i):
        if self.cur.term is not None:             # код после терминатора — в недостижимый блок
            self.start(self.new_block("dead"))
        self.cur.instrs.append(i)

    def term(self, i):
        if self.cur.term is not None:
            self.start(self.new_block("dead"))
        self.cur.term = i

    # ---- переменные
    def temp(self, ty):
        self.ntemp += 1
        n = f"%t{self.ntemp}"
        self.types[n] = ty
        return n

    def declare(self, name, ty):
        ir = name
        k = 0
        while ir in self.used:
            k += 1
            ir = f"{name}.{k}"
        self.used.add(ir)
        self.scopes[-1][name] = ir
        self.types[ir] = ty
        return ir

    def lookup(self, name):
        for s in reversed(self.scopes):
            if name in s:
                return s[name]
        raise GenError(f"неизвестная переменная {name}")

    # ---- функция
    def run(self):
        f = self.f
        params = [self.declare(p.name, str(p.ty)) for p in f.params]
        rets = [self.declare(r.name, str(r.ty)) for r in f.returns]
        for r, p in zip(rets, f.returns):
            if "[]" not in str(p.ty):
                self.emit(Instr("copy", [r], [0]))
        if f.body is not None:
            for s in f.body.stmts:
                self.stmt(s)
        self.term(Instr("ret", args=list(rets)))
        return Func(f.name, params, rets, self.blocks, self.types)

    # ---- операторы
    def stmt(self, s):
        getattr(self, "s_" + s.kind)(s)

    def scoped(self, s):
        self.scopes.append({})
        if isinstance(s, A.Block):
            for x in s.stmts:
                self.stmt(x)
        else:
            self.stmt(s)
        self.scopes.pop()

    def s_Block(self, s):
        self.scoped(s)

    def s_VarDecl(self, s):
        v = self.expr(s.init) if s.init is not None else 0
        ir = self.declare(s.name, str(s.ty))
        if s.init is not None or s.type.dims == 0:
            self.emit(Instr("copy", [ir], [v]))

    def s_Assign(self, s):
        v = self.expr(s.value)
        if getattr(s, "declares", False):
            ir = self.declare(s.name, str(s.ty))
        else:
            ir = self.lookup(s.name)
        self.emit(Instr("copy", [ir], [v]))

    def s_IndexAssign(self, s):
        self.store_into(s.target, self.expr(s.value))

    def store_into(self, target, val):
        if isinstance(target, A.Var):
            self.emit(Instr("copy", [self.lookup(target.name)], [val]))
            return
        base = self.expr(target.base)
        idx = self.expr(target.index)
        nb = self.temp(str(target.base.ty))
        self.emit(Instr("store", [nb], [base, idx, val]))
        self.store_into(target.base, nb)

    def s_If(self, s):
        lt, lend = self.new_block("then"), self.new_block("endif")
        lf = self.new_block("else") if s.else_ is not None else lend
        self.cond(s.cond, lt.label, lf.label)
        self.start(lt)
        self.scoped(s.then)
        if s.else_ is not None:
            self.term(Instr("jmp", targets=[lend.label]))
            self.start(lf)
            self.scoped(s.else_)
        self.start(lend)

    def s_While(self, s):
        lh, lb, le = self.new_block("while"), self.new_block("body"), self.new_block("endwhile")
        self.start(lh)
        self.cond(s.cond, lb.label, le.label)
        self.start(lb)
        self.scoped(s.body)
        self.term(Instr("jmp", targets=[lh.label]))
        self.start(le)

    def s_Assert(self, s):
        if _has_quant(s.expr):
            return
        self.emit(Instr("assert", args=[self.expr(s.expr)]))

    def s_Assume(self, s):
        pass

    def s_CallStmt(self, s):
        self.call(s.call, True)

    # ---- условия
    def cond(self, e, lt, lf):
        if isinstance(e, A.Binary) and e.op in ("and", "or", "=>"):
            mid = self.new_block("sc")
            if e.op == "and":
                self.cond(e.left, mid.label, lf)
            elif e.op == "or":
                self.cond(e.left, lt, mid.label)
            else:                                   # a => b  ==  not a or b
                self.cond(e.left, mid.label, lt)
            self.start(mid)
            self.cond(e.right, lt, lf)
        elif isinstance(e, A.Unary) and e.op == "not":
            self.cond(e.operand, lf, lt)
        elif isinstance(e, A.BoolLit):
            self.term(Instr("jmp", targets=[lt if e.value else lf]))
        else:
            self.term(Instr("br", args=[self.expr(e)], targets=[lt, lf]))

    # ---- выражения
    def expr(self, e):
        return getattr(self, "e_" + e.kind)(e)

    def e_IntLit(self, e):
        return e.value

    def e_BoolLit(self, e):
        return 1 if e.value else 0

    def e_Var(self, e):
        return self.lookup(e.name)

    def e_Unary(self, e):
        if e.op == "not":
            return self.un("not", self.expr(e.operand), "bool")
        return self.un("neg", self.expr(e.operand), "int")

    def un(self, op, a, ty):
        t = self.temp(ty)
        self.emit(Instr(op, [t], [a]))
        return t

    def e_Binary(self, e):
        if e.op in AST_BIN:
            a, b = self.expr(e.left), self.expr(e.right)
            t = self.temp(str(e.ty))
            self.emit(Instr(AST_BIN[e.op], [t], [a, b]))
            return t
        t = self.temp("bool")
        lt, lf, le = self.new_block("true"), self.new_block("false"), self.new_block("join")
        self.cond(e, lt.label, lf.label)
        self.start(lt)
        self.emit(Instr("copy", [t], [1]))
        self.term(Instr("jmp", targets=[le.label]))
        self.start(lf)
        self.emit(Instr("copy", [t], [0]))
        self.start(le)
        return t

    def e_Index(self, e):
        a, i = self.expr(e.base), self.expr(e.index)
        t = self.temp(str(e.ty))
        self.emit(Instr("load", [t], [a, i]))
        return t

    def e_Store(self, e):
        a, i, v = self.expr(e.array), self.expr(e.index), self.expr(e.value)
        t = self.temp(str(e.ty))
        self.emit(Instr("store", [t], [a, i, v]))
        return t

    def e_Length(self, e):
        return self.un("len", self.expr(e.expr), "int")

    def e_Quantifier(self, e):
        raise GenError("кванторы вне спецификаций не поддерживаются в IR")

    def e_Call(self, e):
        return self.call(e, False)

    def call(self, e, as_stmt):
        args = [self.expr(a) for a in e.args]
        res = e.sig.results
        dsts = [self.temp(str(r)) for r in res] if (not as_stmt or res) else []
        self.emit(Instr("call", dsts, args, callee=e.name))
        return dsts[0] if dsts and not as_stmt else None


def generate(prog):
    """Аннотированный AST (без ошибок sema) -> ir.Program."""
    return Program([FuncGen(f).run() for f in prog.functions])
