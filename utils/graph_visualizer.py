# Visualización de fragmentos de autómatas

# utils/graph_visualizer.py
from __future__ import annotations
from typing import Any
import subprocess
import shutil
from pathlib import Path

from constants import EPS, GRAPH_DIR


def _esc_label(s: str) -> str:
    return s.replace('\\', r'\\').replace('"', r'\"')


def draw_afn(afn: Any, out_png: str) -> None:
    """Dibuja un AFN en formato PNG usando Graphviz si está disponible.

    - Si `dot` no está instalado, genera un archivo .dot junto al PNG esperado
      y muestra un mensaje para renderizar manualmente (dot -Tpng ...).
    """
    # asegurar carpeta
    out_path = Path(out_png)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # recolectar estados transitables si existe método; si no, intentar mejor esfuerzo
    try:
        states = list(afn.states())  # type: ignore[attr-defined]
    except Exception:
        # fallback: un solo estado conocido
        states = [afn.start]  # type: ignore[attr-defined]

    start = getattr(afn, 'start', None)
    accepts = set(getattr(afn, 'accepts', []))

    lines: list[str] = []
    lines.append('digraph NFA {')
    lines.append('  rankdir=LR;')
    lines.append('  node [shape=circle];')
    lines.append('  start [shape=point];')
    if start is not None:
        lines.append(f'  start -> {start!r};')

    # nodos de aceptación
    for s in states:
        if s in accepts:
            lines.append(f'  {s!r} [shape=doublecircle];')

    # transiciones
    for s in states:
        trans = getattr(s, 'trans', {})
        for sym, nxts in trans.items():  # type: ignore[assignment]
            label = EPS if sym is None else str(sym)
            label = _esc_label(label)
            for t in nxts:
                lines.append(f'  {s!r} -> {t!r} [label="{label}"];')

    lines.append('}')
    dot_src = '\n'.join(lines)

    dot_path = out_path.with_suffix('.dot')
    dot_path.write_text(dot_src, encoding='utf-8')

    dot = shutil.which('dot')
    if dot:
        try:
            subprocess.run([dot, '-Tpng', str(dot_path), '-o', str(out_path)], check=True)
            return
        except subprocess.CalledProcessError:
            pass

    # Fallback: no Graphviz. Dejar el .dot y avisar por stdout.
    print(f"[grafica] Graphviz no encontrado. Archivo DOT generado: {dot_path}. "
          f"Puedes renderizar con: dot -Tpng '{dot_path}' -o '{out_path}'")


def draw_dfa(dfa: Any, out_png: str) -> None:
    """Se eliminó draw_dfa; solo necesitamos visualización de AFN para este alcance."""
    out_path = Path(out_png)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    states = list(dfa.states()) if hasattr(dfa, 'states') else []
    start = getattr(dfa, 'start', None)
    accepts = set(getattr(dfa, 'accepts', []))
    trans = getattr(dfa, 'trans', {})

    # Crear nombres determinísticos (q0, q1, ...)
    name_of = {s: f"q{i}" for i, s in enumerate(states)}
    if start is not None and start not in name_of:
        name_of[start] = f"q{len(name_of)}"  # por si no apareció en states()

    lines: list[str] = []
    lines.append('digraph DFA {')
    lines.append('  rankdir=LR;')
    lines.append('  node [shape=circle];')
    lines.append('  start [shape=point];')
    if start is not None:
        lines.append(f"  start -> {name_of.get(start, _esc_label(repr(start)))};")

    for s, label in name_of.items():
        if s in accepts:
            lines.append(f"  {label} [shape=doublecircle];")

    for s, label in name_of.items():
        for a, dest in trans.get(s, {}).items():
            dlabel = name_of.get(dest)
            if dlabel is None:
                dlabel = _esc_label(repr(dest))
            lines.append(f"  {label} -> {dlabel} [label=\"{_esc_label(str(a))}\"];")

    lines.append('}')
    dot_src = '\n'.join(lines)
    dot_path = out_path.with_suffix('.dot')
    dot_path.write_text(dot_src, encoding='utf-8')

    dot = shutil.which('dot')
    if dot:
        try:
            subprocess.run([dot, '-Tpng', str(dot_path), '-o', str(out_path)], check=True)
            return
        except subprocess.CalledProcessError:
            pass

    print(f"[grafica] Graphviz no encontrado. Archivo DOT generado: {dot_path}. "
          f"Puedes renderizar con: dot -Tpng '{dot_path}' -o '{out_path}'")
