
import os
from collections import defaultdict

from .constants import NSYM
from .serialize import describe


def _short(text, n=40):
    """Экранирует \\ и \" для DOT и обрезает слишком длинные подписи рёбер."""
    text = text.replace("\\", "\\\\").replace('"', '\\"')
    return text if len(text) <= n else text[:n - 1] + "..."


def _dot(name, nodes, edges, start):
    """Собирает текст DOT-графа.

    nodes: {id: (подпись, принимающее_ли)}
    edges: {(откуда, куда): подпись}
    start: номер стартовой вершины (к ней рисуется стрелка из невидимой точки).
    """
    out = [f"digraph {name} {{", "  rankdir=LR;", "  node [shape=circle, fontsize=10];",
           "  __s [shape=point];", f"  __s -> {start};"]
    for i, (label, acc) in nodes.items():
        # Принимающие состояния рисуем двойным кружком.
        out.append(f'  {i} [label="{label}"' + (", shape=doublecircle" if acc else "") + "];")
    for (a, b), lab in edges.items():
        out.append(f'  {a} -> {b} [label="{_short(lab)}"];')
    out.append("}")
    return "\n".join(out)


def export_dot(art, outdir):
    """Записывает nfa.dot, dfa.dot, min_dfa.dot в папку outdir. art — результат build()."""
    # ---------------- НКА ----------------
    nfa, nacc = art["nfa"], art["nfa_accept"]
    nodes = {i: (nacc[i][1] if i in nacc else str(i), i in nacc) for i in range(len(nfa.trans))}
    edges = {}
    for a, lst in enumerate(nfa.trans):
        for label, b in lst:
            lab = "eps" if label is None else describe(label)
            # Если между двумя вершинами несколько рёбер — объединяем подписи через « | ».
            edges[(a, b)] = (edges[(a, b)] + " | " + lab) if (a, b) in edges else lab
    with open(os.path.join(outdir, "nfa.dot"), "w", encoding="utf-8") as f:
        f.write(_dot("NFA", nodes, edges, art["nfa_start"]))

    def dfa_dot(name, rows, acc, start, trap):
        """DOT для ДКА в «плоском» виде (строки по 129 символам)."""
        nodes = {i: (f"{i}\\n{acc[i]}" if acc[i] else str(i), bool(acc[i])) for i in range(len(rows))}
        nodes[trap] = ("TRAP", False)
        groups = defaultdict(list)           # (из, в) -> список символов
        for a, row in enumerate(rows):
            for sym, b in enumerate(row):
                if b != trap:                # рёбра в ловушку не рисуем: их слишком много
                    groups[(a, b)].append(sym)
        edges = {k: describe(v) for k, v in groups.items()}
        return _dot(name, nodes, edges, start)

    # ---------------- ДКА до минимизации ----------------
    # Ловушка несжатого ДКА — единственное состояние, все переходы которого ведут в него же.
    raw_trap = next(i for i, r in enumerate(art["raw_rows"]) if all(x == i for x in r))
    with open(os.path.join(outdir, "dfa.dot"), "w", encoding="utf-8") as f:
        f.write(dfa_dot("DFA", art["raw_rows"], art["raw_acc"], 0, raw_trap))

    # ---------------- минимальный ДКА ----------------
    d = art["dfa_json"]
    # Таблица хранится сжатой (по классам) — разворачиваем обратно в строки по символам.
    rows = [[d["transitions"][s][d["char_class"][a]] for a in range(NSYM)]
            for s in range(d["num_states"])]
    acc = [d["accepting"].get(str(s)) for s in range(d["num_states"])]
    with open(os.path.join(outdir, "min_dfa.dot"), "w", encoding="utf-8") as f:
        f.write(dfa_dot("MinDFA", rows, acc, d["start"], d["trap"]))
