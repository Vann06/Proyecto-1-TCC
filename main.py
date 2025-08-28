# main.py

from pathlib import Path
from typing import Optional
from constants import REPORT_DIR
from regex.parser import validate_or_raise
from regex.shunting_yard import to_postfix_tokens
from automata.nfa import build_afn
from utils.graph_visualizer import draw_afn

DEFAULT_FILE = Path("inputs/regex_list.txt")

# Estado en memoria S
_last_regex: Optional[str] = None
_last_postfix: Optional[list[str]] = None
_last_afn = None

# ----------------- Paso 1: infix -> postfix -----------------
def step1_postfix(r: str) -> list[str]:
    validate_or_raise(r)
    pf = to_postfix_tokens(r)
    print(f"\n[ infijo  ] {r}")
    print(f"[ tokens  ] {pf}")
    print(f"[ postfix ] {' '.join(pf)}")
    return pf

# ----------------- Menú -----------------
def menu():
    global _last_regex, _last_postfix, _last_afn

    while True:
        print("\n" + "="*66)
        print("Proyecto 1 – Shunting Yard → Thompson NFA")
        print("1) Ingresar expresión regular (infijo) y generar postfix + AFN (imagen)")
        print("0) Salir")
        op = input("Elige (0-1): ").strip()

        if op == "1":
            r = input("  Expresión regular (infijo): ").strip()
            try:
                _last_regex = r
                _last_postfix = step1_postfix(r)
                REPORT_DIR.joinpath("last_postfix.txt").write_text(" ".join(_last_postfix)+"\n", encoding="utf-8")
                _last_afn = build_afn(_last_postfix)
                out = Path("outputs/afn_current.png")
                draw_afn(_last_afn, str(out))
                print(f"  [AFN] Imagen: {out} (o .dot si no hay Graphviz)")
            except Exception as e:
                print("  [error]", e)
            input("\n[ENTER] para continuar...")

        elif op == "0":
            print("Exit")
            break
        else:
            print("  Opción no válida.")

if __name__ == "__main__":
    menu()
