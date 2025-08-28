# Parser para expresiones regulares

def is_balanced(expression: str) -> bool:
    stack = []
    matching = {')': '(', ']': '[', '}': '{'}
    for ch in expression:
        if ch in '([{':
            stack.append(ch)
        elif ch in ')]}':
            if not stack or stack[-1] != matching[ch]:
                return False
            stack.pop()
    return not stack

def validate_or_raise(expr: str) -> None:
    if not is_balanced(expr):
        raise ValueError("Expresión no balanceada en paréntesis/corchetes/llaves")
