"""interp.py — интерпретатор IR (для проверки «до/после оптимизаций»)."""
from .ir import is_var, wrap32


class RunError(Exception):
    pass


class Interp:
    def __init__(self, prog, max_steps=2_000_000):
        self.prog = prog
        self.max = max_steps
        self.steps = 0

    def val(self, env, a):
        return env.get(a, 0) if is_var(a) else a

    def call(self, name, args):
        f = self.prog.get(name)
        env = dict(zip(f.params, args))
        bm = f.block_map()
        b = f.blocks[0]
        while True:
            for i in b.instrs:
                self.tick()
                self.exec(env, i)
            self.tick()
            t = b.term
            if t.op == "ret":
                return tuple(self.val(env, a) for a in t.args)
            if t.op == "jmp":
                b = bm[t.targets[0]]
            else:
                b = bm[t.targets[0] if self.val(env, t.args[0]) != 0 else t.targets[1]]

    def tick(self):
        self.steps += 1
        if self.steps > self.max:
            raise RunError("превышен лимит шагов")

    def exec(self, env, i):
        op, v = i.op, [self.val(env, a) for a in i.args]
        if op == "call":
            r = self.call(i.callee, v)
            for d, x in zip(i.dsts, r):
                env[d] = x
            return
        if op == "assert":
            if v[0] == 0:
                raise RunError("assert не выполнен")
            return
        d = i.dsts[0]
        if op == "copy": env[d] = v[0]
        elif op == "add": env[d] = wrap32(v[0] + v[1])
        elif op == "sub": env[d] = wrap32(v[0] - v[1])
        elif op == "mul": env[d] = wrap32(v[0] * v[1])
        elif op == "div":
            if v[1] == 0:
                raise RunError("деление на ноль")
            q = abs(v[0]) // abs(v[1])
            env[d] = wrap32(q if (v[0] < 0) == (v[1] < 0) else -q)
        elif op == "lt": env[d] = int(v[0] < v[1])
        elif op == "le": env[d] = int(v[0] <= v[1])
        elif op == "gt": env[d] = int(v[0] > v[1])
        elif op == "ge": env[d] = int(v[0] >= v[1])
        elif op == "eq": env[d] = int(v[0] == v[1])
        elif op == "ne": env[d] = int(v[0] != v[1])
        elif op == "neg": env[d] = wrap32(-v[0])
        elif op == "not": env[d] = int(v[0] == 0)
        elif op == "len": env[d] = len(v[0]) if v[0] != 0 else 0
        elif op == "load":
            a = v[0] if v[0] != 0 else ()
            if not 0 <= v[1] < len(a):
                raise RunError("индекс вне границ")
            env[d] = a[v[1]]
        elif op == "store":
            a = v[0] if v[0] != 0 else ()
            if not 0 <= v[1] < len(a):
                raise RunError("индекс вне границ")
            env[d] = a[:v[1]] + (v[2],) + a[v[1] + 1:]
        else:
            raise RunError(f"неизвестная операция {op}")


def run(prog, name, args, max_steps=2_000_000):
    """args: int или списки/кортежи. Возвращает (кортеж результатов, шаги) либо бросает RunError."""
    conv = lambda x: tuple(map(conv, x)) if isinstance(x, (list, tuple)) else x
    it = Interp(prog, max_steps)
    return it.call(name, [conv(a) for a in args]), it.steps
