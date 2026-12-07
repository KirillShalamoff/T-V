"""cfg.py — граф потока управления: предшественники, достижимость, живость, DOT."""
from .ir import is_var


def preds(f):
    p = {b.label: [] for b in f.blocks}
    for b in f.blocks:
        for s in b.succs():
            if s in p and b.label not in p[s]:
                p[s].append(b.label)
    return p


def reachable(f):
    bm, seen, stack = f.block_map(), set(), [f.blocks[0].label]
    while stack:
        l = stack.pop()
        if l in seen:
            continue
        seen.add(l)
        stack += bm[l].succs()
    return seen


def liveness(f):
    """Классический итеративный анализ живости. Возвращает (live_in, live_out): label -> set(var)."""
    use, dfn = {}, {}
    for b in f.blocks:
        u, d = set(), set()
        for i in b.all_instrs():
            u |= {x for x in i.uses() if x not in d}
            d |= set(i.dsts)
        use[b.label], dfn[b.label] = u, d
    live_in = {b.label: set() for b in f.blocks}
    live_out = {b.label: set() for b in f.blocks}
    bm = f.block_map()
    changed = True
    while changed:
        changed = False
        for b in reversed(f.blocks):
            out = set()
            for s in b.succs():
                out |= live_in[s]
            inn = use[b.label] | (out - dfn[b.label])
            if out != live_out[b.label] or inn != live_in[b.label]:
                live_out[b.label], live_in[b.label] = out, inn
                changed = True
    return live_in, live_out


def _esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def cfg_dot(f, title=None):
    out = [f'digraph "{_esc(title or f.name)}" {{', '  node [shape=box, fontname="monospace"];']
    for b in f.blocks:
        body = "\\l".join(_esc(str(i)) for i in b.all_instrs()) + "\\l"
        out.append(f'  "{b.label}" [label="{b.label}:\\l{body}"];')
    for b in f.blocks:
        t = b.term
        if t.op == "br":
            out.append(f'  "{b.label}" -> "{t.targets[0]}" [label="T"];')
            out.append(f'  "{b.label}" -> "{t.targets[1]}" [label="F"];')
        elif t.op == "jmp":
            out.append(f'  "{b.label}" -> "{t.targets[0]}";')
    out.append("}")
    return "\n".join(out)
