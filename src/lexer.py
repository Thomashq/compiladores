import re
from dataclasses import dataclass

@dataclass
class Tok:
    type: str
    value: str
    line: int
    col: int

KEYWORDS = {"let","print","if","else","while","true","false"}

TOKEN_SPEC = [
    ("WS",      r"[ \t]+"),
    ("NEWLINE", r"\n"),
    ("EQEQ",    r"=="),
    ("NEQ",     r"!="),
    ("LTE",     r"<="),
    ("GTE",     r">="),
    ("FLOAT",   r"\d+\.\d+"),
    ("INT",     r"\d+"),
    ("STRING",  r"\"[^\n\"]*\""),
    ("ID",      r"[A-Za-z_][A-Za-z0-9_]*"),
    ("PLUS",    r"\+"),
    ("MINUS",   r"-"),
    ("MUL",     r"\*"),
    ("DIV",     r"/"),
    ("POW",     r"\^"),
    ("AMP",     r"&"),
    ("LPAR",    r"\("),
    ("RPAR",    r"\)"),
    ("LBRACE",  r"\{"),
    ("RBRACE",  r"\}"),
    ("EQ",      r"="),
    ("LT",      r"<"),
    ("GT",      r">"),
    ("SEMI",    r";"),
    ("COMMA",   r","),
    ("MISMATCH",r"."),
]

MASTER = re.compile("|".join(f"(?P<{n}>{p})" for n,p in TOKEN_SPEC))

def lex(src: str):
    line, col = 1, 1
    for m in MASTER.finditer(src):
        kind = m.lastgroup
        text = m.group()
        if kind == "WS":
            col += len(text); continue
        if kind == "NEWLINE":
            line += 1; col = 1; continue
        if kind == "ID" and text in KEYWORDS:
            yield Tok("KEY", text, line, col)
        elif kind == "MISMATCH":
            raise SyntaxError(f"Caractere inválido '{text}' na linha {line}, col {col}")
        else:
            yield Tok(kind, text, line, col)
        col += len(text)
    yield Tok("EOF", "", line, col)
