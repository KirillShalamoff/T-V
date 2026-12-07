"""
serialize.py — превращение минимального ДКА в переносимый формат (JSON и CSV).

"""
import csv
import os

from .constants import ASCII, NSYM, OTHER


def disp_char(c):

    if c == OTHER:
        return "non-ASCII"
    return chr(c) if 32 < c < 127 else f"\\x{c:02X}"


def describe(codes):
    #Сжато записывает множество кодов символов: подряд идущие -> диапазон «a-z».
    codes = sorted(codes)
    parts, i = [], 0
    while i < len(codes):
        j = i
        # Растягиваем диапазон, пока коды идут подряд (OTHER в диапазон не склеиваем).
        while j + 1 < len(codes) and codes[j + 1] == codes[j] + 1 and codes[j + 1] != OTHER:
            j += 1
        if i == j:
            parts.append(disp_char(codes[i]))
        else:
            parts.append(f"{disp_char(codes[i])}-{disp_char(codes[j])}")
        i = j + 1
    return " ".join(parts)


def serialize(rows, acc, start, trap, tokens):
    # --- Сжатие столбцов в классы эквивалентности символов. ---
    col_to_cls = {}      # столбец (кортеж по всем состояниям) -> номер класса
    char_class = []      # char_class[c] = номер класса символа c
    cls_members = []     # cls_members[k] = список символов класса k
    for a in range(NSYM):
        col = tuple(r[a] for r in rows)       # столбец символа a
        if col not in col_to_cls:             # такого столбца ещё не было -> новый класс
            col_to_cls[col] = len(cls_members)
            cls_members.append([])
        k = col_to_cls[col]
        char_class.append(k)
        cls_members[k].append(a)

    # Сжатая таблица: берём столбец любого (первого) члена класса.
    table = [[r[members[0]] for members in cls_members] for r in rows]

    return {
        "alphabet": {
            "ascii": ASCII,
            "other_symbol": OTHER,
            "note": "char_class[c] for c<128; non-ASCII chars use char_class[128]",
        },
        "start": start,                              # стартовое состояние
        "trap": trap,                                # состояние-ловушка
        "num_states": len(rows),
        "num_classes": len(cls_members),
        "char_class": char_class,                    # код символа -> класс
        "class_desc": [describe(m) for m in cls_members],   # описание классов (для людей)
        "transitions": table,                        # transitions[состояние][класс] -> состояние
        # Принимающие состояния: {"номер состояния": "имя токена"}. Ключи — строки (JSON).
        "accepting": {str(s): t for s, t in enumerate(acc) if t is not None},
        "skip": [n for n, _, sk in tokens if sk],    # имена токенов-«skip»
        "tokens": [{"name": n, "regex": rx, "skip": sk} for n, rx, sk in tokens],
    }


def write_csv(d, outdir):

    with open(os.path.join(outdir, "dfa_table.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["state", "start", "trap", "accept"] + [f"c{k}" for k in range(d["num_classes"])])
        for s, row in enumerate(d["transitions"]):
            w.writerow([s, int(s == d["start"]), int(s == d["trap"]),
                        d["accepting"].get(str(s), "")] + row)
    with open(os.path.join(outdir, "dfa_classes.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["class", "chars"])
        for k, desc in enumerate(d["class_desc"]):
            w.writerow([f"c{k}", desc])
