"""Lista las rutas de clave en las que difieren dos documentos JSON.

Uso: ``python3 -I diff-json-paths.py <publicado.json> <regenerado.json>``.
Escribe ``{"identical_bytes": bool, "differing_paths": [...]}`` en la salida
estándar. Las listas se comparan enteras (una lista distinta es una ruta).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def walk(a: object, b: object, path: str, out: list[str]) -> None:
    """Acumula en ``out`` las rutas cuyo valor difiere."""
    if isinstance(a, dict) and isinstance(b, dict):
        for key in sorted(set(a) | set(b)):
            walk(a.get(key), b.get(key), f"{path}.{key}", out)
    elif a != b:
        out.append(path or ".")


def main() -> int:
    """Escribe la comparación de los dos archivos."""
    first, second = Path(sys.argv[1]), Path(sys.argv[2])
    out: list[str] = []
    walk(
        json.loads(first.read_text(encoding="utf-8")),
        json.loads(second.read_text(encoding="utf-8")),
        "",
        out,
    )
    report = {
        "identical_bytes": first.read_bytes() == second.read_bytes(),
        "differing_paths": out,
    }
    json.dump(report, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
