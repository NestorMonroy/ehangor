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
población primaria. La dependencia de ffmpeg (instrucción 1.2.1, §116) también
se cuenta aparte, con todos sus resultados: una prueba depende de ffmpeg si
usa un accesorio que ejecuta ffmpeg o ffprobe (`FFMPEG_FIXTURES`) o si
comprueba la build gestionada (`FFMPEG_TESTS`); `tests/conftest.py` le pone el
marcador `ffmpeg`, que clasifica y no deselecciona. Una ruta que no encaja en
la regla es `unclassified`, y una prueba de la suite exige que no haya ninguna.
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
DEPENDENCY = "ffmpeg"
# Accesorios de tests/command_line/conftest.py que ejecutan ffmpeg o ffprobe.
FFMPEG_FIXTURES = frozenset(
    {"dash_manifest_url", "webm_dash_manifest_url", "stream_types"}
)
# Pruebas que necesitan la build gestionada (descargarla, ejecutarla o leerla).
MANAGED_BUILD_TESTS = "tests/ffmpeg_discovery/test_managed_ffmpeg_build.py::"
FFMPEG_TESTS = frozenset(
    MANAGED_BUILD_TESTS + name
    for name in (
        "test_dated_url_still_gives_the_build_of_the_manifest",
        "test_managed_program_starts_and_reports_its_version",
        "test_locator_uses_the_managed_build_when_nothing_is_configured",
        "test_obtained_build_has_exactly_the_files_of_the_manifest",
        "test_obtained_license_is_the_lgpl_of_the_build",
    )
)


def depends_on_ffmpeg(nodeid: str, fixturenames: Iterable[str]) -> bool:
    """Indica si una prueba necesita un ffmpeg ejecutable o la build gestionada."""
    return nodeid.split("[", 1)[0] in FFMPEG_TESTS or bool(
        FFMPEG_FIXTURES & set(fixturenames)
    )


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
    outcomes: Iterable[tuple[str, str]],
    deselected: Iterable[tuple[str, set[str]]],
    executed_marks: Mapping[str, set[str]] | None = None,
) -> dict[str, Any]:
    """Conteos por población, por área y totales, sin doble conteo.

    `outcomes` son pares (resultado, nodeid) de las pruebas ejecutadas o
    recogidas; `deselected`, pares (nodeid, marcadores) de las deseleccionadas;
    `executed_marks`, los marcadores de las ejecutadas, para contar la dependencia de
    ffmpeg con todos sus resultados.
    """
    populations = {name: empty_counts() for name in POPULATIONS}
    areas: dict[str, dict[str, int]] = {}
    conditions: dict[str, Counter[str]] = {name: Counter() for name in CONDITIONS}
    entries: list[tuple[str, str, set[str]]] = [
        (outcome, nodeid, set((executed_marks or {}).get(nodeid, set())))
        for outcome, nodeid in outcomes
    ]
    dependent = empty_counts()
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
            if outcome == "deselected" and condition in marks:
                conditions[condition][population] += 1
        if DEPENDENCY in marks:
            dependent[outcome] += 1
            dependent["total"] += 1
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
        "dependencies": {DEPENDENCY: dependent},
    }


def from_terminal_stats(stats: Mapping[str, list[Any]]) -> dict[str, Any]:
    """Resumen a partir de las estadísticas del informe de terminal de pytest.

    Una prueba con varios informes (por ejemplo, satisfactoria con un error en
    su limpieza) cuenta una vez, con su resultado más grave.
    """
    final: dict[str, str] = {}
    marks: dict[str, set[str]] = {}
    for outcome in PRECEDENCE:
        for report in stats.get(outcome, []):
            final.setdefault(report.nodeid, outcome)
            keywords = getattr(report, "keywords", {}) or {}
            if DEPENDENCY in keywords:
                marks.setdefault(report.nodeid, set()).add(DEPENDENCY)
    deselected = [
        (item.nodeid, {mark.name for mark in item.iter_markers()})
        for item in stats.get("deselected", [])
    ]
    return summarize(
        [(outcome, nodeid) for nodeid, outcome in final.items()], deselected, marks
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
    dependent = summary.get("dependencies", {}).get(DEPENDENCY)
    if dependent:
        lines.append(
            f"({DEPENDENCY})".ljust(20)
            + "".join(str(dependent[c]).rjust(11) for c in columns)
        )
    return lines


def write_summary(path: Path, summary: Mapping[str, Any], **context: Any) -> None:
    """Escribe el resumen en JSON con el contexto de la ejecución."""
    path.write_text(
        json.dumps({**context, **summary}, indent=2, ensure_ascii=False) + "\n",
        "utf-8",
    )
