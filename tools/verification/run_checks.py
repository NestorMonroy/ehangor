"""Ejecuta las siete verificaciones del proyecto, en orden y con stop-on-error.

Cada verificación (gate) ejecuta uno o más verificadores; cada uno conserva su
salida completa y su código de salida. Si uno falla, no se ejecuta nada más y
el script termina con ese código, para corregir la causa antes de seguir (sin
commits, merges ni publicaciones).

Uso, desde la raíz del repositorio (Linux o Windows):

    uv run python -m tools.verification.run_checks                 # las siete
    uv run python -m tools.verification.run_checks -- -m windows   # para pytest
    uv run python -m tools.verification.run_checks --record evidencia.json

Con --record, escribe además un registro JSON de la ejecución: mecanismo y
orden, commit y rama examinados, si el árbol de trabajo estaba limpio, fecha
UTC, plataforma, versión de Python y de las herramientas, SHA-256 de uv.lock,
la población de pytest (expresión de marcadores en vigor y conteos passed,
failed, skipped y deselected por población, de tests/populations.py), y por
cada verificación ejecutada las órdenes de sus verificadores con su código de
salida y su duración, con las verificaciones que no se ejecutaron. El
registro se escribe también si una verificación falla, y no cambia el código
de salida.
"""

import hashlib
import json
import platform
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from tools.documentation.layout import DOCUMENTATION_ROOT

TESTS_GATE = "tests"
MECHANISM = "tools/verification/run_checks.py"
RECORD_FORMAT = 2
DOCS_COMMAND = [
    "sphinx-build",
    "-E",
    "-W",
    "--keep-going",
    "-q",
    "-b",
    "html",
    DOCUMENTATION_ROOT.as_posix(),
    "doc/_build/html",
]
REQUIREMENTS_COMMAND = [
    sys.executable,
    "-m",
    "tools.requirements.check_requirements_model",
]
COMPLIANCE_COMMAND = [sys.executable, "-m", "tools.governance.check_compliance"]
WORKSPACE_COMMAND = [
    sys.executable,
    "-m",
    "tools.governance.check_agent_workspace",
    "--git",
]
LINKS_COMMAND = [sys.executable, "-m", "tools.documentation.check_links"]
DISPOSITION_COMMAND = [
    sys.executable,
    "-m",
    "tools.documentation.document_disposition",
    "--data",
    f"{DOCUMENTATION_ROOT.as_posix()}/engineering/document-disposition.csv",
    "--check-output",
    f"{DOCUMENTATION_ROOT.as_posix()}/engineering/document-disposition.rst",
]
REPORT_IDENTITY_COMMAND = [
    sys.executable,
    "-m",
    "tools.documentation.check_report_identity",
    "--root",
    DOCUMENTATION_ROOT.as_posix(),
]
DIAGRAMS_COMMAND = [
    sys.executable,
    "-m",
    "tools.documentation.diagrams.check_diagrams",
    "--root",
    DOCUMENTATION_ROOT.as_posix(),
]
# Cada gate es una condición de control con uno o más verificadores, que se
# ejecutan en orden con stop-on-error. El gate «requirements» agrupa la
# consistencia documental del modelo de requisitos y la de la matriz de
# cumplimiento: son verificadores distintos (responsabilidades distintas) que
# antes estaban en un solo script, y el gate sigue fallando ante los mismos
# defectos. Desde la 1.4.3 incluye también los manifiestos e identidades del
# espacio de trabajo de agentes (.agents/workspace), otra responsabilidad de
# gobierno del desarrollo con su propio verificador.
CHECKS: tuple[tuple[str, tuple[list[str], ...]], ...] = (
    ("format", (["ruff", "format", "--check", "."],)),
    ("lint", (["ruff", "check", "."],)),
    ("types", (["mypy"],)),
    ("architecture", (["lint-imports"],)),
    ("requirements", (REQUIREMENTS_COMMAND, COMPLIANCE_COMMAND, WORKSPACE_COMMAND)),
    # Enlaces, anclas y etiquetas de los documentos y de README.md (separado del
    # verificador de requisitos en la 1.2.1); una fila de disposición por
    # documento (sin --output: solo verifica); ningún informe identificado por
    # versión o fecha; cada fuente PlantUML con su salida prerenderizada
    # verificable (check_diagrams); después, construcción completa (-E: sin el entorno
    # guardado, para que un aviso de un documento sin cambios no desaparezca) y
    # todo aviso es un error (-W).
    (
        "docs",
        (
            LINKS_COMMAND,
            DISPOSITION_COMMAND,
            REPORT_IDENTITY_COMMAND,
            DIAGRAMS_COMMAND,
            DOCS_COMMAND,
        ),
    ),
    (TESTS_GATE, (["pytest"],)),
)


TOOLS = ("ruff", "mypy", "import-linter", "sphinx", "furo", "pytest")


def git_output(*arguments: str) -> str | None:
    """Salida de una orden de git en el directorio actual, o None si falla."""
    try:
        result = subprocess.run(
            ["git", *arguments], capture_output=True, text=True, check=False
        )
    except OSError:
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def tool_versions() -> dict[str, str | None]:
    """Versión instalada de cada herramienta de verificación, o None."""
    from importlib import metadata

    versions: dict[str, str | None] = {}
    for tool in TOOLS:
        try:
            versions[tool] = metadata.version(tool)
        except metadata.PackageNotFoundError:
            versions[tool] = None
    return versions


@dataclass
class GateResult:
    """Órdenes ejecutadas de un gate con su código de salida y su duración."""

    name: str
    runs: list[tuple[list[str], int, float]] = field(default_factory=list)

    @property
    def exit_code(self) -> int:
        """Código de la primera orden que falló, o 0."""
        return next((code for _, code, _ in self.runs if code != 0), 0)

    @property
    def seconds(self) -> float:
        """Duración total de las órdenes ejecutadas."""
        return sum(seconds for _, _, seconds in self.runs)


def population_summary(path: Path) -> dict[str, Any] | None:
    """Conteos por población que escribió pytest, o None si no los escribió."""
    try:
        summary: dict[str, Any] = json.loads(path.read_text("utf-8"))
    except (OSError, ValueError):
        return None
    return summary


def write_record(
    path: str,
    results: list[GateResult],
    exit_code: int,
    tests: dict[str, Any] | None = None,
) -> None:
    """Escribe el registro JSON de una ejecución de las verificaciones."""
    status = git_output("status", "--porcelain")
    lock = Path("uv.lock")
    record = {
        "record_format": RECORD_FORMAT,
        "mechanism": MECHANISM,
        "command": sys.argv,
        "commit": git_output("rev-parse", "HEAD"),
        # None con HEAD separado (detached): no hay rama que registrar.
        "branch": git_output("symbolic-ref", "--short", "HEAD"),
        "worktree_clean": None if status is None else status == "",
        "date_utc": datetime.now(UTC).isoformat(timespec="seconds"),
        "platform": platform.platform(),
        "python": platform.python_version(),
        "tools": tool_versions(),
        "uv_lock_sha256": (
            hashlib.sha256(lock.read_bytes()).hexdigest() if lock.is_file() else None
        ),
        "checks": [
            {
                "name": result.name,
                "commands": [
                    {
                        "command": command,
                        "exit_code": code,
                        "seconds": round(seconds, 1),
                    }
                    for command, code, seconds in result.runs
                ],
                "exit_code": result.exit_code,
                "seconds": round(result.seconds, 1),
            }
            for result in results
        ],
        "not_run": [name for name, _ in CHECKS[len(results) :]],
        # Población, exclusiones (expresión de marcadores) y resultados de
        # pytest por población; None si la verificación de pruebas no se ejecutó.
        "tests": tests,
        "exit_code": exit_code,
    }
    Path(path).write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n", "utf-8"
    )


def run_gate(name: str, commands: tuple[list[str], ...]) -> GateResult:
    """Ejecuta las órdenes de un gate en orden y se detiene en la que falle."""
    result = GateResult(name)
    for command in commands:
        print(f"\n=== {name}: {' '.join(command)}", flush=True)
        started = time.monotonic()
        code = subprocess.run(command, check=False).returncode
        result.runs.append((command, code, time.monotonic() - started))
        if code != 0:
            break
    return result


def main() -> int:
    """Ejecuta las verificaciones y devuelve el código de la primera que falle."""
    own = sys.argv[1 : sys.argv.index("--")] if "--" in sys.argv else sys.argv[1:]
    record = own[own.index("--record") + 1] if "--record" in own[:-1] else None
    pytest_arguments = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    results: list[GateResult] = []
    with tempfile.TemporaryDirectory() as temporary:
        summary_path = Path(temporary) / "populations.json"
        # Con «=»: una ruta suelta que ya existe la tomaría pytest por una ruta
        # de pruebas al elegir su directorio raíz, antes de conocer la opción.
        recorded = [f"--population-summary={summary_path}"] if record else []
        for name, commands in CHECKS:
            if name == TESTS_GATE:
                commands = tuple(
                    [*command, *recorded, *pytest_arguments] for command in commands
                )
            results.append(run_gate(name, commands))
            if results[-1].exit_code != 0:
                break
        tests = population_summary(summary_path) if record else None
    print("\n=== summary")
    for result in results:
        code = result.exit_code
        verdict = "PASSED" if code == 0 else f"FAILED (exit code {code})"
        print(f"{result.name:<13} {verdict:<26} {result.seconds:6.1f} s")
    skipped = [name for name, _ in CHECKS[len(results) :]]
    if skipped:
        print(f"not run (stop-on-error): {', '.join(skipped)}")
    exit_code = next((r.exit_code for r in results if r.exit_code != 0), 0)
    if record:
        write_record(record, results, exit_code, tests)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
