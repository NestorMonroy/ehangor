"""Informes narrativos identificados por una versión operativa o una fecha.

Comprueba que la raíz documental no contenga un documento narrativo cuyo nombre
lo identifique como el informe, el cumplimiento, el cierre o el estado de una
ejecución concreta: un término de informe (`report`, `informe`, `compliance`,
`closure`, `summary`, `status`, `execution`, `instruction`…) junto a una
versión operativa o una fecha (`1-2-1`, `1.2.1`, `1_2_1`, `2026-11-28`, `v3`).
Es la familia que la instrucción ehangor 1.2.1 (§34 y §41) prohíbe ampliar:
`report-1-1-0.md`, `report-1-2-0.md`, `report-1-2-1.md`, `compliance-1-2-1.md`,
sus variantes en RST y las equivalentes con fecha. La ejecución de una
instrucción se registra en el registro de ejecuciones
(`project-management/execution-register.md`), no en un documento nuevo.

**No prohíbe números, fechas ni versiones en general:** solo la combinación de
un término de informe con una versión o una fecha en un documento narrativo.
Quedan fuera, sin excepción que declarar:

- La evidencia estructurada (`.json`, `.csv`, `.sqlite3`…), que puede llevar la
  ejecución en su nombre (§37): `closure-1-2-0-checks.json`.
- Los identificadores de producto de trabajo y los registros de una tarea:
  `adr-0038-…`, `uc-03-…`, `t42-results.md`, `t33-process-tree-termination.md`.
- El material de terceros (por omisión, `knowledge-base/references/`).

Un documento que deba llevar ese nombre por una razón justificada se admite con
`--allow RUTA` (relativa a la raíz), que se informa aparte; añadirlo a una
orden versionada exige la decisión que lo justifique.

Uso, desde la raíz del repositorio:

    uv run python -m tools.documentation.check_report_identity --root docs/source

Salidas: 0 si no hay ningún informe por versión; 1 si hay alguno (se lista cada
ruta con el término y la versión encontrados); 2 (sin veredicto) si la raíz no
existe o no contiene ningún documento narrativo. Límite conocido: un nombre que
use un identificador de sesión arbitrario (sin versión ni fecha) no se detecta;
lo cubre la revisión del estándar de gestión de configuración.
"""

import argparse
import re
import sys
from dataclasses import dataclass
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath

from tools.documentation.layout import DOCUMENTATION_ROOT, THIRD_PARTY_MATERIAL

PASS, FAIL, REFUSED = 0, 1, 2
NARRATIVE_SUFFIXES = (".md", ".rst", ".txt", ".html")
REPORT_TERMS = (
    "report",
    "reports",
    "informe",
    "informes",
    "compliance",
    "cumplimiento",
    "closure",
    "cierre",
    "summary",
    "resumen",
    "status",
    "estado",
    "execution",
    "ejecucion",
    "instruction",
    "instruccion",
    "response",
    "respuesta",
)
TOKEN = re.compile(r"[a-z]+|\d+")
VERSION = re.compile(
    r"(?<![a-z0-9])(?:\d+[-._]\d+[-._]\d+|v\d+(?:[-._]\d+)*)(?![a-z0-9])"
)
# Material de terceros (no se modifica) y la salida de la construcción, que
# Sphinx deja dentro de la raíz documental (`doc/_build`) con copias de las
# fuentes: contarla inflaría la población y examinaría copias, no documentos.
DEFAULT_EXCLUDE = (f"{THIRD_PARTY_MATERIAL.as_posix()}/**", "_build/**")


@dataclass(frozen=True)
class Finding:
    """Documento narrativo cuyo nombre lo identifica como informe de una ejecución."""

    path: PurePosixPath
    term: str
    version: str


def classify(name: str) -> tuple[str, str] | None:
    """Término de informe y versión del nombre base, o None si no los tiene juntos."""
    stem = name.lower()
    for suffix in NARRATIVE_SUFFIXES:
        if stem.endswith(suffix):
            stem = stem[: -len(suffix)]
            break
    version = VERSION.search(stem)
    if version is None:
        return None
    words = set(TOKEN.findall(stem))
    term = next((term for term in REPORT_TERMS if term in words), None)
    if term is None:
        return None
    return term, version.group(0)


def narrative_documents(root: Path, exclude: list[str]) -> list[PurePosixPath]:
    """Documentos narrativos de la raíz, relativos a ella y sin los excluidos."""
    documents = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in NARRATIVE_SUFFIXES:
            continue
        relative = PurePosixPath(path.relative_to(root).as_posix())
        if any(fnmatchcase(relative.as_posix(), pattern) for pattern in exclude):
            continue
        documents.append(relative)
    return documents


def check(
    documents: list[PurePosixPath], allowed: set[str]
) -> tuple[list[Finding], list[Finding]]:
    """Informes por versión encontrados y los admitidos expresamente."""
    findings: list[Finding] = []
    admitted: list[Finding] = []
    for document in documents:
        match = classify(document.name)
        if match is None:
            continue
        finding = Finding(document, *match)
        (admitted if document.as_posix() in allowed else findings).append(finding)
    return findings, admitted


def main(arguments: list[str] | None = None) -> int:
    """Comprueba la raíz indicada y devuelve 0, 1 o 2."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--root", type=Path, default=DOCUMENTATION_ROOT)
    parser.add_argument("--exclude", action="append", default=list(DEFAULT_EXCLUDE))
    parser.add_argument("--allow", action="append", default=[])
    options = parser.parse_args(arguments)
    if not options.root.is_dir():
        print(f"REFUSED: documentation root not found: {options.root}")
        return REFUSED
    documents = narrative_documents(options.root, options.exclude)
    if not documents:
        print(f"REFUSED: no narrative documents under {options.root}")
        return REFUSED
    findings, admitted = check(documents, set(options.allow))
    for finding in findings:
        print(
            f"{finding.path}: per-version report name "
            f"(term '{finding.term}', version '{finding.version}')"
        )
    for finding in admitted:
        print(f"{finding.path}: admitted by --allow")
    print(
        f"report identity: {len(documents)} narrative documents; "
        f"{len(findings)} per-version reports; {len(admitted)} admitted"
    )
    return FAIL if findings else PASS


if __name__ == "__main__":
    sys.exit(main())
