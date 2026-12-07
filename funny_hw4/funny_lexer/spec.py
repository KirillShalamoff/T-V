

# r''' ... ''' — «сырая» строка: обратные слэши в регулярках не надо удваивать.
DEFAULT_SPEC = r'''
# --- skip ---
!WS: [ \t\r\n]+
!COMMENT: //[^\r\n]*
# --- ключевые слова (раньше IDENT => выше приоритет) ---
FUNCTION: function
RETURNS: returns
WHILE: while
IF: if
ELSE: else
ASSERT: assert
ASSUME: assume
INVARIANT: invariant
LENGTH: length
REQUIRES: requires
ENSURES: ensures
USES: uses
TRUE: true
FALSE: false
NOT: not
AND: and
OR: or
FORALL: forall
EXISTS: exists
TYPE_INT: int
# --- идентификаторы и числа ---
IDENT: [A-Za-z_][A-Za-z0-9_]*
INT: 0|[1-9][0-9]*
# --- разделители ---
LPAREN: \(
RPAREN: \)
LBRACKET: \[
RBRACKET: \]
LBRACE: \{
RBRACE: \}
COMMA: ,
SEMI: ;
COLON: :
# --- операторы ---
PLUS: \+
MINUS: -
STAR: \*
SLASH: /
EQ: ==
NE: !=
LE: <=
GE: >=
LT: <
GT: >
ASSIGN: =
ARROW: ->
FAT_ARROW: =>
PIPE: \|
'''


def parse_spec(text):

    toks, seen = [], set()
    for ln in text.splitlines():
        # Пустые строки и строки-комментарии пропускаем.
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        if ":" not in ln:
            raise ValueError(f"bad spec line: {ln!r}")

        # Делим ТОЛЬКО по первому двоеточию: регулярка сама может содержать «:»
        # (например, токен COLON: «COLON: :»).
        name, rx = ln.split(":", 1)
        name, rx = name.strip(), rx.strip()

        # Восклицательный знак перед именем = токен «skip».
        skip = name.startswith("!")
        name = name.lstrip("!")

        if not name or not rx:
            raise ValueError(f"bad spec line: {ln!r}")
        if name in seen:
            raise ValueError(f"duplicate token {name}")
        seen.add(name)
        toks.append((name, rx, skip))
    return toks
