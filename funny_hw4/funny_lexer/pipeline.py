
import json

from .hopcroft import hopcroft
from .nfa import build_nfa
from .serialize import serialize
from .spec import parse_spec
from .subset import subset_construction


def build(spec_text):
    """Строит автомат по тексту спецификации.

    """
    tokens = parse_spec(spec_text)
    nfa, nstart, naccept = build_nfa(tokens)
    rows, acc, trap = subset_construction(nfa, nstart, naccept)

    # Защита: если какой-то токен принимает пустую строку, лексер зациклится
    # (токен нулевой длины можно «выдавать» бесконечно). Запрещаем такие спецификации.
    if acc[0] is not None:
        raise ValueError(f"token {acc[0]} matches the empty string (not allowed)")

    m_rows, m_acc, m_start, m_trap = hopcroft(rows, acc, 0, trap)
    data = serialize(m_rows, m_acc, m_start, m_trap, tokens)
    return {
        "tokens": tokens,
        "nfa": nfa, "nfa_start": nstart, "nfa_accept": naccept,
        "raw_rows": rows, "raw_acc": acc,
        "dfa_json": data,
        "json_roundtrip": json.loads(json.dumps(data)),
        "stats": {"nfa_states": len(nfa.trans), "dfa_states": len(rows),
                  "min_dfa_states": len(m_rows), "char_classes": data["num_classes"]},
    }
