
from collections import defaultdict

from .constants import NSYM


def hopcroft(rows, acc, start, trap):
    n = len(rows)

    # inv[a][t] — список состояний s, у которых δ(s, a) = t («обратные» рёбра).
    # Нужны, чтобы быстро найти X = {s : δ(s,a) ∈ A} для разделителя A.
    inv = [defaultdict(list) for _ in range(NSYM)]
    for s in range(n):
        for a in range(NSYM):
            inv[a][rows[s][a]].append(s)

    # --- Шаг 1: начальное разбиение по принимаемому токену. ---
    groups = defaultdict(set)
    for s in range(n):
        groups[acc[s]].add(s)               # ключ: имя токена или None
    P = [frozenset(g) for g in groups.values()]   # текущее разбиение
    W = list(P)                                    # рабочий список разделителей

    # --- Шаг 2: уточнение. ---
    while W:
        A = W.pop()                          # очередной разделитель
        for a in range(NSYM):
            # X — состояния, которые по символу a попадают в A.
            X = set()
            for t in A:
                X.update(inv[a].get(t, ()))
            if not X:
                continue

            # Пробуем разрезать каждый блок Y разбиения по X.
            newP = []
            for Y in P:
                inter = Y & X                # часть Y, ведущая в A по a
                if inter and inter != Y:     # Y разрезается на две непустые части
                    diff = Y - X             # часть Y, НЕ ведущая в A по a
                    newP += [inter, diff]
                    if Y in W:
                        # Y ещё не обработан как разделитель: заменяем его двумя частями.
                        W.remove(Y)
                        W += [inter, diff]
                    else:
                        # Y уже был обработан: достаточно добавить МЕНЬШУЮ часть
                        # (в этом и состоит экономия Хопкрофта: O(n log n)).
                        W.append(inter if len(inter) <= len(diff) else diff)
                else:
                    newP.append(Y)           # Y не разрезается — оставляем
            P = newP

    # --- Шаг 3: блоки -> состояния минимального ДКА. ---
    block_of = {s: b for b, blk in enumerate(P) for s in blk}   # состояние -> номер блока

    # Перенумерация обходом в ширину от стартового блока. num[блок] = новый номер.
    order, num = [block_of[start]], {block_of[start]: 0}
    q = 0
    while q < len(order):
        b = order[q]
        q += 1
        rep = next(iter(P[b]))               # представитель блока (все эквивалентны)
        for a in range(NSYM):
            nb = block_of[rows[rep][a]]
            if nb not in num:
                num[nb] = len(order)
                order.append(nb)

    # Строим таблицу минимального ДКА: берём представителя каждого блока.
    m_rows, m_acc = [], []
    for b in order:
        rep = next(iter(P[b]))
        m_rows.append([num[block_of[rows[rep][a]]] for a in range(NSYM)])
        m_acc.append(acc[rep])
    return m_rows, m_acc, num[block_of[start]], num[block_of[trap]]
