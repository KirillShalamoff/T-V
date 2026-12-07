"""
regalloc.py — граф конфликтов по живости и жадная раскраска временных (%t...).

Две переменные конфликтуют, если одна определяется, пока другая жива (для `d = copy s` пара (d, s) не считается
конфликтом). В граф входят только временные; примитивные и ссылочные (массивы) временные не делят «регистр»
(у JVM разные слоты/типы), поэтому между классами добавлены рёбра. Раскраска: вершины по убыванию степени,
каждой — наименьший цвет, не занятый соседями. Цвет = номер регистра/слота.
"""
from .cfg import liveness
from .ir import is_ref, is_temp


def interference(f, only_temps=True):
    _, live_out = liveness(f)
    nodes = [v for v in f.variables() if is_temp(v) or not only_temps]
    ns = set(nodes)
    edges = {v: set() for v in nodes}

    def add(a, b):
        if a != b and a in ns and b in ns:
            edges[a].add(b)
            edges[b].add(a)
    for b in f.blocks:
        live = set(live_out[b.label])
        for ins in reversed(b.all_instrs()):
            live_after = set(live)
            for d in ins.dsts:
                for l in live_after:
                    if ins.op == "copy" and l == ins.args[0]:
                        continue
                    add(d, l)
            for i, d in enumerate(ins.dsts):          # несколько результатов одной инструкции тоже конфликтуют
                for d2 in ins.dsts[i + 1:]:
                    add(d, d2)
            live -= set(ins.dsts)
            live |= set(ins.uses())
    for a in nodes:
        for c in nodes:
            if is_ref(f.types.get(a)) != is_ref(f.types.get(c)):
                add(a, c)
    return nodes, edges


def color(nodes, edges):
    order = sorted(nodes, key=lambda v: (-len(edges[v]), v))
    col = {}
    for v in order:
        used = {col[n] for n in edges[v] if n in col}
        c = 0
        while c in used:
            c += 1
        col[v] = c
    return col


def allocate(f, only_temps=True):
    nodes, edges = interference(f, only_temps)
    col = color(nodes, edges)
    return {"nodes": nodes, "edges": {v: sorted(e) for v, e in edges.items()}, "colors": col,
            "n_colors": (max(col.values()) + 1) if col else 0}


def check_coloring(res):
    return all(res["colors"][a] != res["colors"][b] for a, es in res["edges"].items() for b in es)


def conflict_text(res):
    out = []
    for v in res["nodes"]:
        out.append(f"{v} [color {res['colors'][v]}]: " + (", ".join(res["edges"][v]) or "-"))
    return "\n".join(out)


def conflict_dot(f, res):
    palette = ["#ff9999", "#99ccff", "#99ff99", "#ffe699", "#d9b3ff", "#ffb380", "#b3ffe6", "#e6e6e6"]
    out = [f'graph "{f.name}_conflicts" {{', "  node [style=filled];"]
    for v in res["nodes"]:
        c = res["colors"][v]
        out.append(f'  "{v}" [label="{v}\\nc{c}", fillcolor="{palette[c % len(palette)]}"];')
    seen = set()
    for a, es in res["edges"].items():
        for b in es:
            if (b, a) not in seen:
                seen.add((a, b))
                out.append(f'  "{a}" -- "{b}";')
    out.append("}")
    return "\n".join(out)
