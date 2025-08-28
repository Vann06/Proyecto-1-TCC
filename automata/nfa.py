"""Thompson Construction para NFA y simulación."""

from __future__ import annotations
from typing import List, Any, Set

from constants import EPS
from automata.models import State, epsilon_closure, move


class NFA:
  def __init__(self, start: State, accepts: Set[State]):
    self.start = start
    self.accepts = set(accepts)

  def states(self) -> Set[State]:
    # Recorre desde start para obtener todos los estados alcanzables
    seen: Set[State] = set()
    stack = [self.start]
    while stack:
      s = stack.pop()
      if s in seen:
        continue
      seen.add(s)
      for syms, nxts in s.trans.items():
        for n in nxts:
          if n not in seen:
            stack.append(n)
    return seen


def _literal_fragment(sym: str) -> NFA:
  s = State(); t = State()
  if sym == EPS:
    s.add(None, t)  # transición épsilon
  else:
    if len(sym) == 2 and sym[0] == '\\':
      sym = sym[1]
    s.add(sym, t)
  return NFA(s, {t})


def build_afn(postfix_tokens: List[str]) -> Any:
  """Construye un AFN vía Thompson a partir de tokens en notación postfix."""
  stack: List[NFA] = []

  def pop1() -> NFA:
    if not stack:
      raise ValueError("Postfix inválido: pila vacía")
    return stack.pop()

  def pop2() -> tuple[NFA, NFA]:
    b = pop1(); a = pop1()
    return a, b

  for tok in postfix_tokens:
    if tok in {'.', '|', '*', '+', '?'}:
      if tok == '.':
        left, right = pop2()
        # conectar accepts de left -> ε -> start de right
        for acc in left.accepts:
          acc.add(None, right.start)
        stack.append(NFA(left.start, right.accepts))
      elif tok == '|':
        left, right = pop2()
        s = State(); t = State()
        s.add(None, left.start)
        s.add(None, right.start)
        for acc in left.accepts:
          acc.add(None, t)
        for acc in right.accepts:
          acc.add(None, t)
        stack.append(NFA(s, {t}))
      elif tok == '*':
        a = pop1()
        s = State(); t = State()
        s.add(None, a.start)
        s.add(None, t)
        for acc in a.accepts:
          acc.add(None, a.start)
          acc.add(None, t)
        stack.append(NFA(s, {t}))
      elif tok == '+':
        a = pop1()
        s = State(); t = State()
        s.add(None, a.start)
        for acc in a.accepts:
          acc.add(None, a.start)
          acc.add(None, t)
        stack.append(NFA(s, {t}))
      elif tok == '?':
        a = pop1()
        s = State(); t = State()
        s.add(None, a.start)
        s.add(None, t)
        for acc in a.accepts:
          acc.add(None, t)
        stack.append(NFA(s, {t}))
    else:
      # operando literal (incluye escapes y ε)
      stack.append(_literal_fragment(tok))

  if len(stack) != 1:
    raise ValueError("Postfix inválido: elementos remanentes en la pila")
  return stack[0]


def nfa_accepts(afn: Any, w: str) -> bool:
  """Simula un AFN con cierres épsilon sobre la cadena w."""
  curr = epsilon_closure({afn.start})
  for ch in w:
    curr = epsilon_closure(move(curr, ch))
    if not curr:
      return False
  return any(s in afn.accepts for s in curr)
