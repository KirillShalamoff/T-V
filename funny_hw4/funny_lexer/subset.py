
from collections import defaultdict

from .constants import NSYM
from .nfa import eps_closure


def subset_construction(nfa, start, accept):
    #Строит ПОЛНЫЙ ДКА над алфавитом из 129 символов (ASCII + OTHER).
    # s0 — стартовое состояние ДКА: ε-замыкание стартового состояния НКА.
    s0 = eps_closure(nfa, {start})

    ids = {s0: 0}       # множество состояний НКА -> номер состояния ДКА
    order = [s0]        # очередь на обработку (она же список по номерам)
    rows, acc = [], []
    i = 0
    while i < len(order):
        S = order[i]    # обрабатываем очередное множество


        # Отдельной функции move() нет: за один проход по рёбрам всех состояний из S
        # собираем сразу move(S, c) для ВСЕХ символов c: словарь «символ -> цели».
        moves = defaultdict(set)
        for s in S:
            for label, t in nfa.trans[s]:
                if label is not None:         # ε-рёбра здесь не нужны, они в eps_closure
                    for c in label:
                        moves[c].add(t)

        # Строка таблицы переходов этого состояния: по одному переходу на каждый символ.
        row = []
        for c in range(NSYM):
            if c in moves:
                tgt = eps_closure(nfa, moves[c])
            else:
                tgt = frozenset()             # переходов нет -> ловушка (∅)
            if tgt not in ids:                # новое множество -> новое состояние ДКА
                ids[tgt] = len(order)
                order.append(tgt)
            row.append(ids[tgt])
        rows.append(row)

        # Какой токен принимает это состояние?
        # Берём все принимающие состояния НКА внутри S и выбираем с МИНИМАЛЬНЫМ приоритетом
        # (кортеж (приоритет, имя) сравнивается по приоритету). Так «function» -> FUNCTION.
        hit = [accept[s] for s in S if s in accept]
        acc.append(min(hit)[1] if hit else None)
        i += 1

    # Ловушка гарантированно существует: символ OTHER ни у кого не имеет переходов.
    return rows, acc, ids[frozenset()]
