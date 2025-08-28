# Modelos de autómatas

from __future__ import annotations
from typing import Dict, Set, List, Tuple, Optional

# Clase que representa un estado en el autómata
class State:
    _id_counter = 0
    @staticmethod
    def reset_ids():
        State._id_counter = 0
    def __init__(self):
        self.id: int = State._id_counter
        State._id_counter += 1
        self.trans: Dict[Optional[str], Set["State"]] = {}
    def add(self, sym: Optional[str], nxt: "State") -> None:
        self.trans.setdefault(sym, set()).add(nxt)
    def __repr__(self) -> str:
        return f"S{self.id}"

# Clase que representa un fragmento de autómata
class Frag:
    def __init__(self, start: State, accepts: Set[State],
                 pos: Dict[State, Tuple[int, int]], width: int):
        self.start = start
        self.accepts = set(accepts)
        self.pos = pos
        self.width = width

# Función para calcular la clausura epsilon
def epsilon_closure(states: Set[State]) -> Set[State]:
    stack = list(states); out = set(states)
    while stack:
        s = stack.pop()
        for nxt in s.trans.get(None, set()):
            if nxt not in out:
                out.add(nxt); stack.append(nxt)
    return out

# Función para mover entre estados
def move(states: Set[State], sym: str) -> Set[State]:
    out: Set[State] = set()
    for s in states:
        for nxt in s.trans.get(sym, set()):
            out.add(nxt)
    return out
