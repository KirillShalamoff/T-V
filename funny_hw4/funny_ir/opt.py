"""
opt.py — оптимизации IR. Каждая включается/выключается по имени (см. PASSES, флаги CLI --no-<имя> / --only).

  fold   — локальное (в блоке) распространение констант и копий + свёртка констант + алгебраические упрощения
           (x+0, x*1, x*0, x-x, x/1, eq x,x, not not x ...). Деление на константный 0 не сворачивается.
  cse    — устранение общих подвыражений в блоке (чистые операции; заменяет повтор на copy)
  dce    — локальное удаление мёртвого кода: инструкция без побочных эффектов, результат которой не живёт
           дальше (глобальная живость нужна только для live-out блока). call и assert никогда не удаляются.
           Замечание: удаляются и load/store/div, т.е. возможная ошибка выполнения в мёртвом коде пропадает.
  cfg    — упрощение графа: br с константным условием -> jmp, склейка цепочек блоков, удаление недостижимых.
"""
from .cfg import liveness, preds, reachable
from .ir import AST_BIN, COMMUTATIVE, IMPURE, Instr, is_var, wrap32

PASSES = ["fold", "cse", "dce", "cfg"]
PURE = {"copy", "add", "sub", "mul", "div", "lt", "le", "gt", "ge", "eq", "ne", "neg", "not", "len", "load", "store"}


def _eval(op, a, b=None):
    if op == "add": return wrap32(a + b)
    if op == "sub": return wrap32(a - b)
    if op == "mul": return wrap32(a * b)
    if op == "div":
        if b == 0:
            return None
        q = abs(a) // abs(b)
        return wrap32(q if (a < 0) == (b < 0) else -q)
    if op == "lt": return int(a < b)
    if op == "le": return int(a <= b)
    if op == "gt": return int(a > b)
    if op == "ge": return int(a >= b)
    if op == "eq": return int(a == b)
    if op == "ne": return int(a != b)
    if op == "neg": return wrap32(-a)
    if op == "not": return int(a == 0)
    return None


def simplify(op, args, defs):
    """Вернуть операнд (значение результата) или None. defs — определения в блоке: var -> Instr (для not not)."""
    ints = [not is_var(a) for a in args]
    if op in ("add", "sub", "mul", "div", "lt", "le", "gt", "ge", "eq", "ne") and all(ints):
        return _eval(op, *args)
    if op in ("neg", "not") and ints[0]:
        return _eval(op, args[0])
    if op in ("add", "sub", "mul", "div", "eq", "ne", "lt", "le", "gt", "ge") and len(args) == 2:
        a, b = args
        if op == "add":
            if b == 0 and not is_var(b): return a
            if a == 0 and not is_var(a): return b
        if op == "sub":
            if not is_var(b) and b == 0: return a
            if a == b and is_var(a): return 0
        if op == "mul":
            for x, y in ((a, b), (b, a)):
                if not is_var(y) and y == 1: return x
                if not is_var(y) and y == 0: return 0
        if op == "div" and not is_var(b) and b == 1:
            return a
        if a == b and is_var(a):
            if op in ("eq", "le", "ge"): return 1
            if op in ("ne", "lt", "gt"): return 0
    if op == "neg" and is_var(args[0]):
        d = defs.get(args[0])
        if d is not None and d.op == "neg":
            return d.args[0]
    return None


def fold(f):
    changed = False
    for b in f.blocks:
        env, defs = {}, {}

        def kill(x):
            env.pop(x, None)
            defs.pop(x, None)
            for k in [k for k, v in env.items() if v == x]:
                del env[k]
            for k in [k for k, d in defs.items() if x in d.args]:
                del defs[k]

        for ins in b.all_instrs():
            new_args = [env.get(a, a) if is_var(a) else a for a in ins.args]
            if new_args != ins.args:
                ins.args = new_args
                changed = True
            if ins.op in PURE and ins.op != "copy" and ins.op in (set(AST_BIN.values()) | {"neg", "not"}):
                r = simplify(ins.op, ins.args, defs)
                if r is not None:
                    ins.op, ins.args = "copy", [r]
                    changed = True
            elif ins.op == "br" and not is_var(ins.args[0]):
                ins.op, ins.targets, ins.args = "jmp", [ins.targets[0] if ins.args[0] != 0 else ins.targets[1]], []
                changed = True
            for d in ins.dsts:
                kill(d)
            if ins.op == "copy":
                d, a = ins.dsts[0], ins.args[0]
                if a != d:
                    env[d] = a
            elif ins.op == "neg":
                defs[ins.dsts[0]] = ins
    return changed


def cse(f):
    changed = False
    for b in f.blocks:
        avail = {}                     # (op,args) -> var
        for ins in b.instrs:
            key = None
            if ins.op in PURE and ins.op not in ("copy",) and ins.dsts:
                args = tuple(ins.args)
                if ins.op in COMMUTATIVE:
                    args = tuple(sorted(args, key=str))
                key = (ins.op, args)
                if key in avail:
                    ins.op, ins.args = "copy", [avail[key]]
                    changed = True
                    key = None
            for d in ins.dsts:
                for k in [k for k, v in avail.items() if v == d or d in k[1]]:
                    del avail[k]
            if key is not None and ins.dsts[0] not in key[1]:
                avail[key] = ins.dsts[0]
    return changed


def dce(f):
    changed = False
    _, live_out = liveness(f)
    for b in f.blocks:
        live = set(live_out[b.label]) | set(b.term.uses())
        keep = []
        for ins in reversed(b.instrs):
            if ins.op in PURE and not (set(ins.dsts) & live):
                changed = True
                continue
            live -= set(ins.dsts)
            live |= set(ins.uses())
            keep.append(ins)
        b.instrs = keep[::-1]
    return changed


def cfg_simplify(f):
    changed = False
    for b in f.blocks:
        t = b.term
        if t.op == "br" and t.targets[0] == t.targets[1]:
            b.term = Instr("jmp", targets=[t.targets[0]])
            changed = True
    # проброс через пустые блоки (только jmp)
    bm = f.block_map()
    fwd = {l: x.term.targets[0] for l, x in bm.items()
           if not x.instrs and x.term.op == "jmp" and x.term.targets[0] != l and l != f.blocks[0].label}

    def res(l):
        seen = set()
        while l in fwd and l not in seen:
            seen.add(l)
            l = fwd[l]
        return l
    for b in f.blocks:
        nt = [res(x) for x in b.term.targets]
        if nt != b.term.targets:
            b.term.targets, changed = nt, True
    # недостижимые
    r = reachable(f)
    if len(r) != len(f.blocks):
        f.blocks = [b for b in f.blocks if b.label in r]
        changed = True
    # склейка A -jmp-> B, если B имеет единственного предшественника
    merged = True
    while merged:
        merged = False
        p, bm = preds(f), f.block_map()
        for a in f.blocks:
            if a.term.op == "jmp":
                bl = a.term.targets[0]
                if bl != a.label and bl != f.blocks[0].label and p[bl] == [a.label]:
                    bb = bm[bl]
                    a.instrs += bb.instrs
                    a.term = bb.term
                    f.blocks.remove(bb)
                    merged = changed = True
                    break
    return changed


FUNCS = {"fold": fold, "cse": cse, "dce": dce, "cfg": cfg_simplify}


def optimize_func(f, enabled=PASSES, max_rounds=20):
    for _ in range(max_rounds):
        ch = False
        for name in PASSES:
            if name in enabled:
                ch |= FUNCS[name](f)
        if not ch:
            break
    return f


def optimize(prog, enabled=PASSES):
    for f in prog.functions:
        optimize_func(f, enabled)
    return prog
