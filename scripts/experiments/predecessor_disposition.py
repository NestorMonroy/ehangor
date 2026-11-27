"""Inventario del predecesor y matriz de disposición hacia ehangor.

Uso, desde la raíz de ehangor:

    uv run python -m scripts.experiments.predecessor_disposition \
        --predecessor /ruta/al/clon/de/queued-media-downloader \
        --commit d40f2d1b621c53b7fa1f45beb4294aeff5154e93 \
        --output docs/source/project-management/succession/predecessor-inventory.md

Lee el árbol del commit indicado con `git ls-tree` y `git show` (no modifica el
clon), cuenta sus elementos con el AST de Python y asigna a cada archivo una
disposición comparando su contenido con el de su destino en ehangor. La
comparación normaliza la identidad del producto y los destinos de los enlaces
de Markdown, de modo que un archivo que solo cambió de nombre o de ubicación se
clasifica como movido o renombrado, y uno con otros cambios como actualizado.
"""

import argparse
import ast
import re
import subprocess
import sys
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

PACKAGE_BEFORE = "queued_media_downloader"
PACKAGE_AFTER = "ehangor"
LINK_TARGET = re.compile(r"\]\([^)\s]*\)")
IDENTITY = (
    ("queued_media_downloader", "ehangor"),
    ("QUEUED_MEDIA_DOWNLOADER_", "EHANGOR_"),
    ("queued-media-downloader", "ehangor"),
)
# Destinos de la documentación, en orden: el primero que coincide (README de
# cada área y archivos que cambiaron de responsabilidad, después las carpetas).
DOCUMENT_RULES = (
    ("doc/requirements/vision.md", "docs/source/product/vision.md"),
    (
        "doc/product-management/product-roadmap.md",
        "docs/source/product/product-roadmap.md",
    ),
    (
        "doc/product-management/business-model-and-case.md",
        "docs/source/business/business-model-and-case.md",
    ),
    ("doc/notes/README.md", "docs/source/architecture/decisions/index.md"),
    ("doc/requirements/", "docs/source/requirements/"),
    ("doc/design/", "docs/source/architecture/"),
    ("doc/notes/experiments/", "docs/source/quality/experiments/"),
    ("doc/notes/", "docs/source/architecture/decisions/"),
    ("doc/process/", "docs/source/engineering/"),
    ("doc/project-management/", "docs/source/project-management/"),
    ("doc/reference/", "docs/source/knowledge-base/references/"),
)
# Registros de iteraciones cerradas: se conservan como antecedente.
HISTORICAL_DOCUMENTS = (
    "doc/project-management/iteration-plan-e1.md",
    "doc/project-management/evaluation-guide-e1.md",
    "doc/project-management/iteration-plan-e2.md",
    "doc/project-management/pre-acceptance-audit.md",
    "doc/project-management/t42-results.md",
    "doc/notes/experiments/",
)
SPECIFIC_DESTINATIONS = {
    "vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/SOURCE.md": (
        "third_party/ffmpeg/SOURCE.md"
    ),
    "tests/vendor/test_vendored_ffmpeg.py": (
        "tests/ffmpeg_discovery/test_managed_ffmpeg_build.py"
    ),
    f"{PACKAGE_BEFORE}/ffmpeg_discovery/vendored_build.py": (
        f"{PACKAGE_AFTER}/ffmpeg_discovery/managed_build.py"
    ),
}


@dataclass(frozen=True, slots=True)
class Disposition:
    """Disposición de un archivo del predecesor."""

    path: str
    kind: str
    responsibility: str
    state: str
    disposition: str
    destination: str
    justification: str
    relations: str
    evidence: str
    result: str


def git_lines(repository: Path, *arguments: str) -> list[str]:
    """Salida de un comando de Git en líneas; un fallo se propaga."""
    output = subprocess.run(
        ["git", *arguments],
        cwd=repository,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return output.splitlines()


def blob(repository: Path, commit: str, path: str) -> bytes:
    """Contenido de un archivo en un commit."""
    return subprocess.run(
        ["git", "show", f"{commit}:{path}"],
        cwd=repository,
        check=True,
        capture_output=True,
    ).stdout


def destination_of(path: str) -> str:
    """Ruta que el archivo ocupa en ehangor, o cadena vacía si no pasó."""
    if path in SPECIFIC_DESTINATIONS:
        return SPECIFIC_DESTINATIONS[path]
    if path.startswith("vendor/") or path == ".gitattributes":
        return ""
    if path.startswith(f"{PACKAGE_BEFORE}/"):
        return PACKAGE_AFTER + path[len(PACKAGE_BEFORE) :]
    for prefix, replacement in DOCUMENT_RULES:
        if path == prefix:
            return replacement
        if prefix.endswith("/") and path.startswith(prefix):
            return replacement + path[len(prefix) :]
    return path


def kind_of(path: str) -> str:
    """Tipo de elemento según su ubicación y extensión."""
    rules: tuple[tuple[Callable[[str], bool], str], ...] = (
        (lambda p: p.startswith("vendor/") and "/bin/" in p, "binario de terceros"),
        (lambda p: p.endswith("LICENSE.txt") or p == "LICENSE", "licencia"),
        (lambda p: p.endswith(".sql"), "migración"),
        (lambda p: p.startswith("tests/") and p.endswith(".py"), "prueba"),
        (lambda p: p.startswith("scripts/experiments/"), "experimento"),
        (lambda p: p.startswith("scripts/"), "script"),
        (lambda p: p.startswith(f"{PACKAGE_BEFORE}/"), "código fuente"),
        (lambda p: "/notes/adr-" in p, "ADR"),
        (lambda p: p.startswith("doc/notes/experiments/"), "evidencia"),
        (lambda p: p.startswith("doc/reference/"), "material de referencia"),
        (lambda p: p.startswith("doc/"), "documentación"),
        (lambda p: p.endswith(".md"), "documentación"),
    )
    for matches, kind in rules:
        if matches(path):
            return kind
    return "configuración"


def responsibility_of(path: str) -> str:
    """Responsabilidad principal del archivo."""
    parts = path.split("/")
    if parts[0] == PACKAGE_BEFORE and len(parts) > 2:
        return f"componente {parts[1]}"
    if parts[0] == "tests" and len(parts) > 2:
        return f"pruebas de {parts[1]}"
    if parts[0] == "doc" and len(parts) > 1:
        return f"documentación: {parts[1]}"
    if parts[0] == "vendor":
        return "dependencia ffmpeg"
    return {"scripts": "automatización", "tests": "pruebas"}.get(parts[0], "proyecto")


def normalized(text: str) -> str:
    """Texto sin la identidad del producto ni los destinos de los enlaces."""
    for before, after in IDENTITY:
        text = text.replace(before, after)
    return LINK_TARGET.sub("](…)", text)


def classify(
    path: str, before: bytes, after: bytes | None, destination: str
) -> tuple[str, str]:
    """Disposición y justificación de un archivo."""
    if not destination:
        return "EXCLUDE", (
            "Binario o configuración de Git LFS de ffmpeg: no se versiona "
            "(ADR-0038); se obtiene con scripts.acquire_ffmpeg y se verifica "
            "contra third_party/ffmpeg/SOURCE.md"
        )
    if after is None:
        return "EXCLUDE", "No está en ehangor"
    if path in SPECIFIC_DESTINATIONS and path.endswith(".py"):
        return "REPLACE", "Sustituido por la build gestionada (ADR-0038)"
    if path.startswith(HISTORICAL_DOCUMENTS):
        return "ARCHIVE", "Registro de una iteración o experimento cerrado"
    return _compare(path, before, after, destination)


def _compare(
    path: str, before: bytes, after: bytes, destination: str
) -> tuple[str, str]:
    """Disposición de un archivo que pasó a ehangor, según su contenido."""
    same = before == after
    equivalent = normalized(before.decode(errors="replace")) == (
        normalized(after.decode(errors="replace"))
    )
    if destination == path:
        if same:
            return "PRESERVE", "Sin cambios"
        if equivalent:
            return "RENAME", "Solo cambia la identidad del producto (ADR-0037)"
        return "UPDATE", "Contenido reconciliado en la transición"
    if same or equivalent:
        operation = "RENAME" if path.startswith(f"{PACKAGE_BEFORE}/") else "MOVE"
        return operation, "Cambia de ubicación o de nombre; contenido equivalente"
    return "UPDATE", "Cambia de ubicación y su contenido se reconcilió"


def dispositions(predecessor: Path, commit: str, successor: Path) -> list[Disposition]:
    """Disposición de cada archivo versionado del predecesor."""
    rows = []
    for path in git_lines(predecessor, "ls-tree", "-r", "--name-only", commit):
        destination = destination_of(path)
        target = successor / destination if destination else None
        after = target.read_bytes() if target and target.is_file() else None
        disposition, justification = classify(
            path, blob(predecessor, commit, path), after, destination
        )
        rows.append(
            Disposition(
                path=path,
                kind=kind_of(path),
                responsibility=responsibility_of(path),
                state="histórico"
                if path.startswith(HISTORICAL_DOCUMENTS)
                else "vigente",
                disposition=disposition,
                destination=destination,
                justification=justification,
                relations=_relations(path, disposition),
                evidence=_evidence(path),
                result="comprobado"
                if after is not None or not destination
                else "falta",
            )
        )
    return rows


def _relations(path: str, disposition: str) -> str:
    """Relaciones que el cambio afecta."""
    if path.startswith("doc/") and disposition in {"MOVE", "UPDATE", "ARCHIVE"}:
        return "enlaces relativos reescritos"
    if path.startswith(f"{PACKAGE_BEFORE}/"):
        return "imports y contratos de import-linter"
    if disposition == "EXCLUDE":
        return "ADR-0005, ADR-0020, UC-01 A1 y A2"
    return "—"


def _evidence(path: str) -> str:
    """Comprobación que respalda la disposición."""
    if path.startswith(("doc/", "README")):
        return "check_requirements_model (enlaces) y docs"
    if path.startswith("vendor/"):
        return "SHA-256 del manifiesto y scripts.acquire_ffmpeg"
    return "run_checks (siete verificaciones)"


@dataclass(frozen=True, slots=True)
class CodeCounts:
    """Elementos del código Python."""

    modules: int
    packages: int
    classes: Counter[str]
    functions: int
    methods: int


def class_kind(node: ast.ClassDef) -> str:
    """Protocol, dataclass, enum, excepción o clase."""
    bases = {ast.unparse(base) for base in node.bases}
    decorators = {ast.unparse(decorator) for decorator in node.decorator_list}
    if "Protocol" in bases:
        return "Protocol"
    if any(decorator.startswith("dataclass") for decorator in decorators):
        return "dataclass"
    if bases & {"Enum", "StrEnum", "IntEnum"}:
        return "enum"
    if any(base.endswith(("Error", "Exception")) for base in bases):
        return "excepción"
    return "clase"


def code_counts(sources: dict[str, bytes]) -> CodeCounts:
    """Cuenta módulos, paquetes, clases, funciones y métodos."""
    classes: Counter[str] = Counter()
    functions = methods = 0
    for source in sources.values():
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                classes[class_kind(node)] += 1
                methods += sum(
                    isinstance(item, ast.FunctionDef | ast.AsyncFunctionDef)
                    for item in node.body
                )
        functions += sum(
            isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
            for node in tree.body
        )
    packages = sum(path.endswith("__init__.py") for path in sources)
    return CodeCounts(len(sources), packages, classes, functions, methods)


def test_counts(sources: dict[str, bytes]) -> tuple[int, int]:
    """Funciones de prueba y fixtures declaradas (sin expandir parámetros)."""
    tests = fixtures = 0
    for source in sources.values():
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, ast.FunctionDef):
                tests += node.name.startswith("test_")
                fixtures += any(
                    ast.unparse(decorator).startswith("pytest.fixture")
                    for decorator in node.decorator_list
                )
    return tests, fixtures


def render(commit: str, rows: list[Disposition], predecessor: Path) -> str:
    """Documento Markdown con el inventario y la matriz."""
    paths = [row.path for row in rows]

    def python_sources(prefix: str) -> dict[str, bytes]:
        return {
            path: blob(predecessor, commit, path)
            for path in paths
            if path.startswith(prefix) and path.endswith(".py")
        }

    code = code_counts(python_sources(f"{PACKAGE_BEFORE}/"))
    tests, fixtures = test_counts(python_sources("tests/"))
    by_kind = Counter(row.kind for row in rows)
    by_disposition = Counter(row.disposition for row in rows)
    lines = [
        "# Inventario del predecesor y matriz de disposición",
        "",
        "- **Generado por:** `scripts/experiments/predecessor_disposition.py`; "
        "no se edita a mano.",
        f"- **Predecesor:** `queued-media-downloader`, commit `{commit}`.",
        "- **Destino:** el árbol de trabajo de ehangor en el que se ejecutó.",
        "",
        "## 1. Censo",
        "",
        "| Elemento | Cantidad |",
        "|---|---|",
        f"| Archivos versionados | {len(rows)} |",
        *(f"| Archivos: {kind} | {count} |" for kind, count in sorted(by_kind.items())),
        f"| Paquetes de Python (`__init__.py`) | {code.packages} |",
        f"| Módulos de Python del paquete | {code.modules} |",
        *(
            f"| Clases: {kind} | {count} |"
            for kind, count in sorted(code.classes.items())
        ),
        f"| Funciones de módulo | {code.functions} |",
        f"| Métodos | {code.methods} |",
        f"| Funciones de prueba (sin expandir parámetros) | {tests} |",
        f"| Fixtures de pytest | {fixtures} |",
        "",
        "## 2. Disposiciones",
        "",
        "| Disposición | Archivos |",
        "|---|---|",
        *(f"| `{name}` | {count} |" for name, count in sorted(by_disposition.items())),
        "",
        "## 3. Matriz por archivo",
        "",
        "| Procedencia | Tipo | Responsabilidad | Estado | Disposición | Destino "
        "| Justificación | Relaciones afectadas | Evidencia | Resultado |",
        "|---|---|---|---|---|---|---|---|---|---|",
        *(_matrix_row(row) for row in rows),
        "",
    ]
    return "\n".join(lines)


def _matrix_row(row: Disposition) -> str:
    """Fila de la matriz por archivo."""
    destination = f"`{row.destination}`" if row.destination else "—"
    return (
        f"| `{row.path}` | {row.kind} | {row.responsibility} | {row.state} "
        f"| `{row.disposition}` | {destination} | {row.justification} "
        f"| {row.relations} | {row.evidence} | {row.result} |"
    )


def main() -> int:
    """Punto de entrada."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("--predecessor", type=Path, required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--successor", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, required=True)
    options = parser.parse_args()
    rows = dispositions(options.predecessor, options.commit, options.successor)
    options.output.parent.mkdir(parents=True, exist_ok=True)
    options.output.write_text(
        render(options.commit, rows, options.predecessor), encoding="utf-8"
    )
    missing = [row.path for row in rows if row.result == "falta"]
    for path in missing:
        print(f"missing destination: {path}", file=sys.stderr)
    print(f"{len(rows)} files classified; {len(missing)} without destination")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
