"""funny_parser — LL(1)-парсер языка Funny (рекурсивный спуск) поверх funny_lexer."""
from .ast import to_dict, to_tree, desugar
from .parser import parse_source, parse_tokens, Diagnostic
from .tokens import tokenize, Token

__all__ = ["parse_source", "parse_tokens", "Diagnostic", "tokenize", "Token",
           "to_dict", "to_tree", "desugar"]
