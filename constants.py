# Constantes para el autómata

from pathlib import Path

EPS = 'ε'

# carpetas de salida
OUTPUT_DIR = Path("outputs")
GRAPH_DIR = OUTPUT_DIR / "graphs"
REPORT_DIR = OUTPUT_DIR / "reports"

for d in (GRAPH_DIR, REPORT_DIR):
    d.mkdir(parents=True, exist_ok=True)
