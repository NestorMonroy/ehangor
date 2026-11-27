"""Poblaciones de pruebas: cada prueba pertenece a una sola, según su ruta.

Regla (instrucción 1.2.0, §51 a §53): la población primaria de una prueba es la
naturaleza del mecanismo que verifica, y se deduce del directorio de su
archivo, que refleja el árbol de ese mecanismo. Cada archivo está en un solo
directorio, así que cada prueba cuenta una sola vez:

- `product`: `tests/<componente>/`, componentes del paquete `ehangor/`.
- `verifiers`: verificadores que deciden un gate: `tests/tools/requirements/`,
  `tests/tools/verification/` y `tests/dependency_rules/` (contratos de
  import-linter del gate `architecture`).
- `governance`: controles de gobierno, cumplimiento y convenciones Git:
  `tests/tools/governance/` y `tests/tools/repository/`.
- `documentation`: la construcción real de la documentación
  (`tests/documentation/`) y las herramientas documentales
  (`tests/tools/documentation/`).
- `tools`: otras herramientas de ingeniería: preparación de dependencias
  (`tests/scripts/`), investigación y experimentos (`tests/tools/research/`,
  `tests/tools/experiments/`, `tests/tools/dependencies/`).
- `test-infrastructure`: las guardas de la propia suite (archivos en la raíz
  de `tests/`).

La plataforma (`windows`) y los recursos externos (`network`) son condiciones
de ejecución, no poblaciones: se cuentan aparte, por marcador, sin cambiar la
población primaria. Una ruta que no encaja en la regla es `unclassified`, y una
prueba de la suite exige que no haya ninguna.
"""

import json
from collections import Counter
from collections.abc import Iterable, Mapping
from pathlib import Path, PurePosixPath
from typing import Any

PRODUCT_COMPONENTS = frozenset(
    {
        "command_line",
        "configuration",
        "diagnostics",
        "ffmpeg_discovery",
        "job_queue",
        "job_storage",
        "jobs",
        "media_extraction",
        "workers",
    }
)
TOOL_AREAS = {
    "requirements": "verifiers",
    "verification": "verifiers",
    "governance": "governance",
    "repository": "governance",
    "documentation": "documentation",
    "research": "tools",
    "experiments": "tools",
    "dependencies": "tools",
}
DIRECTORIES = {
    "dependency_rules": "verifiers",
    "documentation": "documentation",
    "scripts": "tools",
}
POPULATIONS = (
    "product",
    "verifiers",
    "governance",
    "documentation",
    "tools",
    "test-infrastructure",
)
UNCLASSIFIED = "unclassified"
OUTCOMES = ("passed", "failed", "error", "skipped", "xfailed", "xpassed", "deselected")
CONDITIONS = ("windows", "network")
# Del resultado más grave al menos grave.
PRECEDENCE = ("failed", "error", "xpassed", "xfailed", "skipped", "passed")


def population_of(path: str) -> tuple[str, str]:
    """Población primaria y área (directorio) de un archivo de pruebas."""
    parts = PurePosixPath(path.replace("\\", "/")).parts
    if len(parts) < 2 or parts[0] != "tests":
        return UNCLASSIFIED, path
    if len(parts) == 2:
        return "test-infrastructure", "tests"
    first = parts[1]
    if first in PRODUCT_COMPONENTS:
        return "product", first
    if first == "tools" and len(parts) > 3 and parts[2] in TOOL_AREAS:
        return TOOL_AREAS[parts[2]], f"tools/{parts[2]}"
    if first in DIRECTORIES:
        return DIRECTORIES[first], first
    return UNCLASSIFIED, first


def node_path(nodeid: str) -> str:
    """Archivo de un identificador de prueba de pytest."""
    return nodeid.split("::", 1)[0]


def empty_counts() -> dict[str, int]:
    """Conteo vacío de resultados."""
    return dict.fromkeys((*OUTCOMES, "total"), 0)


def summarize(
    outcomes: Iterable[tuple[str, str]], deselected: Iterable[tuple[str, set[str]]]
) -> dict[str, Any]:
    """Conteos por población, por área y totales, sin doble conteo.

    `outcomes` son pares (resultado, nodeid) de las pruebas ejecutadas o
    recogidas; `deselected`, pares (nodeid, marcadores) de las deseleccionadas.
    """
    populations = {name: empty_counts() for name in POPULATIONS}
    areas: dict[str, dict[str, int]] = {}
    conditions: dict[str, Counter[str]] = {name: Counter() for name in CONDITIONS}
    entries: list[tuple[str, str, set[str]]] = [
        (outcome, nodeid, set()) for outcome, nodeid in outcomes
    ]
    entries += [("deselected", nodeid, marks) for nodeid, marks in deselected]
    for outcome, nodeid, marks in entries:
        population, area = population_of(node_path(nodeid))
        for counts in (
            populations.setdefault(population, empty_counts()),
            areas.setdefault(area, empty_counts()),
        ):
            counts[outcome] += 1
            counts["total"] += 1
        for condition in CONDITIONS:
            if condition in marks:
                conditions[condition][population] += 1
    totals = empty_counts()
    for counts in populations.values():
        for key, value in counts.items():
            totals[key] += value
    return {
        "rule": "primary population by test file directory (tests/populations.py)",
        "totals": totals,
        "populations": populations,
        "areas": dict(sorted(areas.items())),
        "deselected_by_condition": {
            name: dict(counter) for name, counter in conditions.items()
        },
    }


def from_terminal_stats(stats: Mapping[str, list[Any]]) -> dict[str, Any]:
    """Resumen a partir de las estadísticas del informe de terminal de pytest.

    Una prueba con varios informes (por ejemplo, satisfactoria con un error en
    su limpieza) cuenta una vez, con su resultado más grave.
    """
    final: dict[str, str] = {}
    for outcome in PRECEDENCE:
        for report in stats.get(outcome, []):
            final.setdefault(report.nodeid, outcome)
    deselected = [
        (item.nodeid, {mark.name for mark in item.iter_markers()})
        for item in stats.get("deselected", [])
    ]
    return summarize(
        [(outcome, nodeid) for nodeid, outcome in final.items()], deselected
    )


def table(summary: Mapping[str, Any]) -> list[str]:
    """Líneas de texto con los conteos por población."""
    columns = ("total", "passed", "failed", "error", "skipped", "deselected")
    lines = ["population".ljust(20) + "".join(c.rjust(11) for c in columns)]
    rows = [*summary["populations"].items(), ("TOTAL", summary["totals"])]
    for name, counts in rows:
        if name != "TOTAL" and counts["total"] == 0 and name == UNCLASSIFIED:
            continue
        lines.append(
            name.ljust(20) + "".join(str(counts[c]).rjust(11) for c in columns)
        )
    return lines


def write_summary(path: Path, summary: Mapping[str, Any], **context: Any) -> None:
    """Escribe el resumen en JSON con el contexto de la ejecución."""
    path.write_text(
        json.dumps({**context, **summary}, indent=2, ensure_ascii=False) + "\n",
        "utf-8",
    )
