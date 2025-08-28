# Shunting Yard Algorithm for Regex

# regex/shunting_yard.py
from __future__ import annotations
from typing import List, Tuple

# Precedencias (mayor = más fuerte)
PREC = {'*': 3, '+': 3, '?': 3, '.': 2, '|': 1}
LEFT_ASSOC = {'.', '|'}          # asoc. izquierda
RIGHT_UNARY = {'*', '+', '?'}    # unarios

EPS = 'ε'  # si quieres usar epsilon como operando literal

# ---------------- utilidades de tokenización ----------------

def _next_token(s: str, i: int) -> Tuple[str, int]:
    """Devuelve (token, next_index). Agrupa escapes como '\\x'."""
    if i >= len(s):
        return '', i
    c = s[i]
    if c == '\\' and i + 1 < len(s):
        return s[i:i+2], i + 2
    return c, i + 1

def _is_operand(tok: str) -> bool:
    """Un operando es: alfanumérico de 1 char, ε, o literal escapado."""
    if tok == EPS:
        return True
    if len(tok) == 2 and tok[0] == '\\':   # \*, \|, \(
        return True
    return len(tok) == 1 and tok.isalnum()

def _should_concat(left_tok: str, right_tok: str) -> bool:
    """Regla clásica: (opnd | ) | * | + | ?)  seguido de  (opnd | ()  ⇒ insertar '.'"""
    left_ok  = _is_operand(left_tok) or left_tok in {')', '*', '+', '?'}
    right_ok = _is_operand(right_tok) or right_tok in {'('}
    return left_ok and right_ok

# ---------------- clases de caracteres ----------------

def _expand_ranges(s: str) -> List[str]:
    """Expande rangos tipo a-z, A-Z, 0-9. No soporta negación [^...] en esta base."""
    out: List[str] = []
    i = 0
    while i < len(s):
        if i + 2 < len(s) and s[i+1] == '-' and s[i].isalnum() and s[i+2].isalnum():
            start, end = s[i], s[i+2]
            if ord(start) <= ord(end):
                for code in range(ord(start), ord(end)+1):
                    out.append(chr(code))
                i += 3
                continue
        out.append(s[i])
        i += 1
    return out

def _expand_charclass(content: str) -> str:
    """
    Convierte 'a-z0-3X' -> '(a|b|...|z|0|1|2|3|X)'.
    Escapes dentro de [] se tratan como literales de 2 chars (p.ej. '\]').
    """
    # separar en piezas cuidando escapes
    raw: List[str] = []
    i = 0
    while i < len(content):
        if content[i] == '\\' and i+1 < len(content):
            raw.append(content[i:i+2]); i += 2
        else:
            raw.append(content[i]); i += 1

    # unir y expandir rangos solo en elementos no escapados de 1 char
    plain = ''.join(ch for ch in raw if not (len(ch) == 2 and ch[0] == '\\'))
    escs  = [ch for ch in raw if len(ch) == 2 and ch[0] == '\\']

    expanded = _expand_ranges(plain)
    # reintroducir escapes como literales independientes
    expanded += [e[1] for e in escs]

    if len(expanded) == 1:
        return expanded[0]  # [a] -> a
    return '(' + '|'.join(expanded) + ')'

def _expand_classes(expr: str) -> str:
    """
    Reemplaza secuencias [ ... ] por uniones.
    No soporta anidamiento de [] (raro en regex clásicas de este proyecto).
    """
    out = []
    i = 0; n = len(expr)
    while i < n:
        if expr[i] == '\\' and i+1 < n:  # preserva escapes fuera de []
            out.append(expr[i:i+2]); i += 2; continue
        if expr[i] == '[':
            j = i+1
            depth = 1
            while j < n and depth == 1:
                if expr[j] == '\\' and j+1 < n:
                    j += 2; continue
                if expr[j] == ']':
                    depth -= 1
                    if depth == 0: break
                j += 1
            if j >= n or expr[j] != ']':
                raise ValueError("Clase de caracteres no cerrada con ]")
            content = expr[i+1:j]
            out.append(_expand_charclass(content))
            i = j + 1
        else:
            out.append(expr[i]); i += 1
    return ''.join(out)

def tokenize_with_concatenation(regex: str) -> List[str]:
    s = regex.replace(' ', '')
    s = _expand_classes(s)

    # tokenizar (respetando escapes)
    raw: List[str] = []
    i = 0
    while i < len(s):
        tok, i = _next_token(s, i)
        if not tok:
            break
        raw.append(tok)

    # insertar '.'
    tokens: List[str] = []
    for j, tok in enumerate(raw):
        tokens.append(tok)
        if j + 1 < len(raw):
            nxt = raw[j + 1]
            if _should_concat(tok, nxt):
                tokens.append('.')
    return tokens

# ---------------- Shunting Yard ----------------

def shunting_yard_tokens(tokens: List[str]) -> List[str]:
    output: List[str] = []
    stack:  List[str] = []
    for tok in tokens:
        if _is_operand(tok):
            output.append(tok)
        elif tok == '(':
            stack.append(tok)
        elif tok == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            if not stack:
                raise ValueError("Paréntesis desbalanceados")
            stack.pop()
        elif tok in PREC:
            while (stack and stack[-1] in PREC and
                   (PREC[stack[-1]] > PREC[tok] or
                    (PREC[stack[-1]] == PREC[tok] and tok in LEFT_ASSOC))):
                output.append(stack.pop())
            stack.append(tok)
        else:
            raise ValueError(f"Token desconocido: {tok}")
    while stack:
        top = stack.pop()
        if top in {'(', ')'}:
            raise ValueError("Paréntesis desbalanceados al final")
        output.append(top)
    return output

def to_postfix_tokens(regex: str) -> List[str]:
    return shunting_yard_tokens(tokenize_with_concatenation(regex))

def to_postfix_str(regex: str) -> str:
    return ' '.join(to_postfix_tokens(regex))
