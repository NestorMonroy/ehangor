"""Comprueba que cada ficha de la auditoría de ADR identifica los 17 puntos.

Uso: ``python -I check-adr-audit-points.py <adr-audit.md>``.

Una ficha empieza con ``### ADR-NNNN`` y su texto está en la línea siguiente.
Es completa si los puntos ``1.`` a ``17.`` aparecen en orden y ninguno se
agrupa en un rango de puntos (por ejemplo, del 4 al 10). Código de salida 1 si
alguna ficha está incompleta (evidencia discriminante: el estado de
``8dd4824`` falla).
"""

import re
import sys

EN_DASH = "\N{EN DASH}"
POINT_RANGE = re.compile(
    rf"(?:^| )(?:[4-9]|1[0-7]){EN_DASH}(?:[4-9]|1[0-7])\. ",
)


def find_problems(lines: list[str]) -> tuple[int, list[tuple[str, object]]]:
    """Devuelve el número de fichas y las fichas incompletas."""
    entries = 0
    problems: list[tuple[str, object]] = []
    for index, line in enumerate(lines):
        if not line.startswith("### ADR-"):
            continue
        entries += 1
        body = lines[index + 1]
        position = 0
        for number in range(1, 18):
            match = re.compile(rf"(?:^| ){number}\. ").search(body, position)
            if match is None:
                problems.append((line, number))
                break
            position = match.end()
        if POINT_RANGE.search(body):
            problems.append((line, "rango"))
    return entries, problems


def main() -> int:
    """Imprime el resultado y devuelve el código de salida."""
    with open(sys.argv[1], encoding="utf-8") as audit:
        lines = audit.read().splitlines()
    entries, problems = find_problems(lines)
    print("fichas", entries, "incompletas", len(problems))
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
