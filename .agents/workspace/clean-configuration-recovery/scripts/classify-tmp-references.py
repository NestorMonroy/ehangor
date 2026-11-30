"""Clasifica las líneas de ``doc/`` que mencionan ``/tmp/`` según su recuperabilidad.

Criterio léxico explícito (no semántico), por línea de un archivo de texto de
``doc/``:

- ``preserved_location``: la línea nombra también ``.agents/workspace`` o
  ``reference-material/``: el contenido tiene ubicación conservada.
- ``revision_identity``: la línea contiene un SHA de Git o un SHA-256
  (40 o 64 hexadecimales, o un prefijo de 7+ hexadecimales seguido de
  ``…``/``...``): la ruta va acompañada de una identidad verificable.
- ``upstream_url``: la línea contiene una URL ``https://``: la ruta es la
  copia local de una referencia con origen público nombrado.
- ``environment_record``: la ruta es del entorno de la ejecución registrada
  (``.venv/``, ``/tmp/tmp…`` de pytest o un guion del propio repositorio bajo
  ``/tools/``): registra dónde se ejecutó, no un contenido que recuperar.
- ``disposable_declared``: la línea declara la ruta desechable, efímera o no
  conservada (``disposable``, ``desechable``, ``efímer``, ``no se conserv``,
  ``not retained``, ``fuera de Git``).
- ``unresolved``: ninguna de las anteriores.

Una línea recibe la primera clase que cumple. Solo se examinan archivos
versionados (``git ls-files doc``), no la salida de Sphinx. El criterio es por
línea: en tablas de varias líneas la identidad puede estar en una línea vecina
y la línea cuenta como ``unresolved`` (sobreestima esa clase). Escribe en la
salida estándar un JSON con los recuentos por clase y por archivo y, para
``unresolved``, las
líneas (truncadas a 200 caracteres). Uso::

    python3 -I classify-tmp-references.py <raíz-del-clon> > out.json
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

SUFFIXES = {".rst", ".json", ".csv", ".txt", ".tsv"}
HEX_ID = re.compile(r"\b[0-9a-f]{40}\b|\b[0-9a-f]{64}\b|\b[0-9a-f]{7,}(?:…|\.\.\.)")
DISPOSABLE = re.compile(
    r"disposable|desechable|efímer|no se conserv|not retained|fuera de Git",
    re.IGNORECASE,
)


def classify(line: str) -> str:
    """Devuelve la clase de una línea que menciona ``/tmp/``."""
    if ".agents/workspace" in line or "reference-material/" in line:
        return "preserved_location"
    if HEX_ID.search(line):
        return "revision_identity"
    if "https://" in line:
        return "upstream_url"
    if ".venv/" in line or "/tmp/tmp" in line or "/tools/" in line:
        return "environment_record"
    if DISPOSABLE.search(line):
        return "disposable_declared"
    return "unresolved"


def main() -> int:
    """Escribe la clasificación de las menciones de ``/tmp/`` en ``doc/``."""
    root = Path(sys.argv[1]).resolve()
    totals: dict[str, int] = {}
    per_file: dict[str, dict[str, int]] = {}
    unresolved: list[dict[str, object]] = []
    tracked = subprocess.run(
        ["git", "-C", str(root), "ls-files", "doc"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    for name in sorted(tracked):
        path = root / name
        if path.suffix not in SUFFIXES:
            continue
        rel = str(path.relative_to(root))
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "/tmp/" not in line:
                continue
            kind = classify(line)
            totals[kind] = totals.get(kind, 0) + 1
            per_file.setdefault(rel, {}).setdefault(kind, 0)
            per_file[rel][kind] += 1
            if kind == "unresolved":
                unresolved.append(
                    {"file": rel, "line": number, "text": line.strip()[:200]}
                )
    report = {
        "criterion": "léxico por línea; ver docstring del guion",
        "lines_by_class": totals,
        "per_file": per_file,
        "unresolved": unresolved,
    }
    json.dump(report, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
