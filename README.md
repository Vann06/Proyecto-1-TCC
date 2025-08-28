# Proyecto 1 – Autómatas desde Expresiones Regulares

Base del compilador de autómatas: infix→postfix (Shunting Yard), AFN (Thompson), AFD (subconjuntos), minimización, y simulación.

## Estado actual
- Paso 1 (infix → postfix) implementado en `regex/shunting_yard.py` y expuesto en `main.py`.
- Resto de pasos tienen stubs (`NotImplementedError`) para completar:
  - `automata/nfa.py` (Thompson + simulación AFN)
  - `automata/dfa.py` (subset + simulación AFD)
  - `automata/dfa_minimizer.py` (minimización)
  - `utils/graph_visualizer.py` (exportar PNG)

## Requisitos
- Python 3.13 (proyecto configurado para >=3.13)
  - pyenv/Windows Store/Oficial. Archivo `.python-version` incluye `3.13.0`.
- No hay dependencias externas (por ahora).

## Instalación (Windows PowerShell)
1) Verifica Python 3.13:
   - `python --version`
   - Si no es 3.13, instala Python 3.13 y asegúrate de que `python` apunte a esa versión.
2) (Opcional) Crea y activa un venv:
   - `python -m venv .venv`
   - `.\\.venv\\Scripts\\Activate.ps1`

## Cómo ejecutar
- Interactivo (menú):
  - `python .\\main.py`
- Paso 1 rápido (archivo batch): usa opción 6 del menú. Por defecto lee `inputs/regex_list.txt` y genera `outputs/reports/postfix_batch.txt`.

## Arquitectura
- `regex/`
  - `parser.py`: validaciones simples (paréntesis balanceados).
  - `shunting_yard.py`: tokenización con clases `[a-z]`, inserción de concatenación y conversión a postfix.
- `automata/` (por completar): `nfa.py`, `dfa.py`, `dfa_minimizer.py`, `models.py` (estructuras base).
- `utils/`: `file_reader.py` y `graph_visualizer.py` (stubs para dibujar).

## Próximos pasos sugeridos
- Implementar Thompson en `automata/nfa.py` usando `automata/models.py`.
- Implementar subset en `automata/dfa.py` y simulación.
- Implementar minimización (Hopcroft o particiones).
- Completar `utils/graph_visualizer.py` con Graphviz o networkx (si se autoriza añadir deps).

## Notas
- El símbolo de épsilon es `ε` (configurable en `constants.py`).
- En `main.py`, opciones 2-5 capturan `NotImplementedError` hasta que completes los módulos.
