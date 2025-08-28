# utils/file_reader.py
from pathlib import Path
from typing import List, Union

PathLike = Union[str, Path]

def read_regex_list(path: PathLike) -> List[str]:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"No existe el archivo: {p}")
    lines: List[str] = []
    for raw in p.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        lines.append(line)
    return lines


def read_words_list(path: PathLike) -> List[str]:
    """Lee lista de palabras. Usa 'ε' para representar cadena vacía.

    - Ignora líneas vacías y comentarios (# al inicio), igual que regex.
    - Convierte líneas exactamente iguales a 'ε' en ''.
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"No existe el archivo: {p}")
    words: List[str] = []
    for raw in p.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line == 'ε':
            words.append('')
        else:
            words.append(line)
    return words
