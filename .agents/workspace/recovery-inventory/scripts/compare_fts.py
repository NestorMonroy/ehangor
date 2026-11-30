"""Compara una salida de fts_segments.py con la matriz de la evidencia publicada.

Herramienta de verificación de la recuperación (no es un medio original del
experimento). Uso, desde la raíz del repositorio::

    python3 -I .agents/workspace/transcript-full-text-search/scripts/fts_segments.py \
        > out.json
    python3 -I .agents/workspace/recovery-inventory/scripts/compare_fts.py out.json \
        doc/quality/experiments/transcript-full-text-search.json

Termina con 0 si la matriz derivada es igual a ``results.matrix`` y con 1 si no.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def derived_matrix(raw: dict) -> dict[str, dict[str, list[str]]]:
    """Convierte la salida bruta en la forma ``transcript@start_s-end_s`` publicada."""
    return {
        tokenizer: {
            query: [f"{m['transcript']}@{m['start_s']}-{m['end_s']}" for m in matches]
            for query, matches in queries.items()
        }
        for tokenizer, queries in raw["runs"].items()
    }


def main() -> int:
    """Compara y devuelve el código de salida."""
    raw = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    published = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    matrix = derived_matrix(raw)
    equal = matrix == published["results"]["matrix"]
    cells = sum(len(queries) for queries in matrix.values())
    print(
        json.dumps({"matrix_equal": equal, "tokenizers": len(matrix), "cells": cells})
    )
    return 0 if equal else 1


if __name__ == "__main__":
    sys.exit(main())
