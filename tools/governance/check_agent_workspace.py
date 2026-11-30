"""Manifiestos e identidad de las carpetas del Persistent Agent Workspace.

Comprueba **todas** las carpetas de `.agents/workspace/` contra el contrato del
manifiesto de la coordinación de agentes
(`doc/project-management/agent-coordination.rst`, §19.5) y el vocabulario de
disposiciones del §19.8 (instrucción ehangor 1.4.3, §29 y §201). Por carpeta:

- existen `README.md` y `manifest.json`, y el manifiesto es un objeto JSON;
- los ocho campos obligatorios están presentes y no vacíos; `activity` es el
  nombre de la carpeta; `limitations` es una lista no vacía;
- `reproduction` es una lista de rutas, relativas a la carpeta, que existen;
  vacía solo si la carpeta no tiene `scripts/` ni `configuration/`;
- `integration` es un objeto con `state` del vocabulario y, si el estado es
  `INTEGRATED`, `commit`;
- `disposition` global, la de cada artefacto y la de `not_preserved` están en
  el vocabulario de ocho estados; una entrada de `not_preserved` sin
  disposición que remite a otro registro (`{"see": ruta}`) exige que esa ruta
  exista en el repositorio;
- cada entrada de `artifacts` tiene `path`, `disposition` e identidad: o
  `sha256`, que debe coincidir con el archivo (ruta relativa a la carpeta o,
  si no existe ahí, al repositorio), o `sha256_at_integration` con
  `integrated_in`; sin ninguna de las dos, solo `NOT_RECOVERED`. `artifacts` es
  la única clave de archivos: una clave `outputs` es un error;
- los archivos de la carpeta no declarados en `artifacts` (salvo `README.md`,
  `manifest.json` y `assignment.md`) se informan, sin hacer fallar.

Con `--git`, además: el commit de `integration` existe y cada
`sha256_at_integration` coincide con `git show <integrated_in>:<path>`. Con
`--baseline REV`, cada carpeta y cada ruta de `artifacts` que el manifiesto
tenía en `REV` deben seguir existiendo (una retirada del §19.7 actualiza la
referencia). Sin `--baseline`, la pérdida de una carpeta entera con su
manifiesto no es detectable: no hay población esperada contra la que comparar.

Uso, desde la raíz del repositorio:

    uv run python -m tools.governance.check_agent_workspace --git

Salidas: 0 si todas las carpetas cumplen; 1 si alguna no (se lista cada
problema con su carpeta); 2 (sin veredicto) si la raíz no existe, no contiene
ninguna carpeta o una orden de Git necesaria no puede ejecutarse.
"""

import argparse
import hashlib
import json
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

PASS, FAIL, REFUSED = 0, 1, 2
WORKSPACE = Path(".agents/workspace")
REQUIRED = (
    "activity",
    "objective",
    "provenance",
    "reproduction",
    "limitations",
    "target_authorities",
    "integration",
    "disposition",
)
DISPOSITIONS = frozenset(
    {
        "INTEGRATED",
        "PRESERVED_AS_EVIDENCE",
        "PENDING_INTEGRATION",
        "DEFERRED",
        "SUPERSEDED",
        "DISCARDED",
        "UNVERIFIABLE",
        "NOT_RECOVERED",
    }
)
# Archivos de la carpeta que el manifiesto no declara como artefactos (§19.1).
STRUCTURAL = frozenset({"README.md", "manifest.json", "assignment.md"})
MEDIA_DIRECTORIES = ("scripts", "configuration")


class GitUnavailableError(RuntimeError):
    """Una orden de Git necesaria para la comprobación no pudo ejecutarse."""


@dataclass
class Report:
    """Problemas y archivos no declarados de una carpeta."""

    folder: str
    problems: list[str] = field(default_factory=list)
    undeclared: list[str] = field(default_factory=list)
    artifacts: int = 0


@dataclass(frozen=True)
class Options:
    """Contexto de la comprobación."""

    repository: Path
    git: bool


def sha256_of(data: bytes) -> str:
    """SHA-256 hexadecimal de un contenido."""
    return hashlib.sha256(data).hexdigest()


def git_bytes(repository: Path, *arguments: str) -> bytes | None:
    """Salida de una orden de Git, o None si termina con error."""
    try:
        result = subprocess.run(
            ["git", "-C", str(repository), *arguments],
            capture_output=True,
            check=False,
        )
    except OSError as error:
        raise GitUnavailableError(str(error)) from error
    return result.stdout if result.returncode == 0 else None


def is_empty(value: Any) -> bool:
    """Valor ausente o vacío (cadena, lista u objeto)."""
    return value is None or value == "" or value == [] or value == {}


def check_required(folder: str, manifest: dict[str, Any], report: Report) -> None:
    """Campos obligatorios presentes, no vacíos y con identidad de carpeta."""
    for name in REQUIRED:
        if name not in manifest:
            report.problems.append(f"missing field '{name}'")
        elif name != "reproduction" and is_empty(manifest[name]):
            report.problems.append(f"empty field '{name}'")
    if "activity" in manifest and manifest["activity"] != folder:
        report.problems.append(
            f"activity '{manifest['activity']}' differs from folder name"
        )
    limitations = manifest.get("limitations")
    if limitations is not None and not (
        isinstance(limitations, list)
        and all(isinstance(item, str) and item for item in limitations)
    ):
        report.problems.append("limitations is not a list of non-empty strings")
    if "outputs" in manifest:
        report.problems.append("key 'outputs' outside §19.5: use 'artifacts'")


def check_reproduction(
    directory: Path, manifest: dict[str, Any], report: Report
) -> None:
    """Rutas de reproducción existentes; vacía solo sin medios propios."""
    reproduction = manifest.get("reproduction")
    if reproduction is None:
        return
    if not isinstance(reproduction, list) or not all(
        isinstance(item, str) for item in reproduction
    ):
        report.problems.append("reproduction is not a list of paths")
        return
    for path in reproduction:
        if not (directory / path).is_file():
            report.problems.append(f"reproduction path not found: {path}")
    has_media = any(
        (directory / name).is_dir() and any((directory / name).rglob("*"))
        for name in MEDIA_DIRECTORIES
    )
    if not reproduction and has_media:
        report.problems.append(
            "reproduction is empty but the folder has scripts/ or configuration/"
        )


def check_dispositions(manifest: dict[str, Any], report: Report) -> None:
    """Disposición global y estado de integración."""
    disposition = manifest.get("disposition")
    if disposition is not None and disposition not in DISPOSITIONS:
        report.problems.append(f"unknown disposition '{disposition}'")
    integration = manifest.get("integration")
    if integration is None:
        return
    if not isinstance(integration, dict):
        report.problems.append("integration is not an object {state, commit}")
        return
    state = integration.get("state")
    if state not in DISPOSITIONS:
        report.problems.append(f"unknown integration state '{state}'")
    if state == "INTEGRATED" and not integration.get("commit"):
        report.problems.append("integration INTEGRATED without commit")


def is_reference(entry: Any) -> bool:
    """Entrada de `not_preserved` que remite a otro registro (`see`)."""
    return isinstance(entry, dict) and "see" in entry and "disposition" not in entry


def check_not_preserved(
    manifest: dict[str, Any], repository: Path, report: Report
) -> None:
    """Disposición de lo no conservado, o remisión a un archivo existente."""
    for entry in manifest.get("not_preserved", []) or []:
        if is_reference(entry):
            if not (repository / str(entry["see"])).is_file():
                report.problems.append(
                    f"not_preserved reference not found: {entry['see']}"
                )
            continue
        value = entry.get("disposition") if isinstance(entry, dict) else None
        if value not in DISPOSITIONS:
            report.problems.append(f"unknown not_preserved disposition '{value}'")


def resolve(directory: Path, repository: Path, path: str) -> Path | None:
    """Archivo de un artefacto: relativo a la carpeta o al repositorio."""
    for base in (directory, repository):
        candidate = base / path
        if candidate.is_file():
            return candidate
    return None


def check_artifact(
    directory: Path, entry: Any, options: Options, report: Report
) -> str | None:
    """Comprueba una entrada de `artifacts` y devuelve su ruta."""
    if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
        report.problems.append("artifact entry without 'path'")
        return None
    path = str(entry["path"])
    disposition = entry.get("disposition")
    if disposition not in DISPOSITIONS:
        report.problems.append(f"{path}: unknown disposition '{disposition}'")
    check_identity(directory, entry, options, report)
    return path


def check_identity(
    directory: Path, entry: dict[str, Any], options: Options, report: Report
) -> None:
    """Identidad de un artefacto: `sha256` actual o el de su integración."""
    path = entry["path"]
    if "sha256" in entry:
        found = resolve(directory, options.repository, path)
        if found is None:
            report.problems.append(f"{path}: declared artifact not found")
        elif sha256_of(found.read_bytes()) != entry["sha256"]:
            report.problems.append(f"{path}: sha256 differs from manifest")
    elif "sha256_at_integration" in entry and entry.get("integrated_in"):
        if options.git:
            check_integrated_hash(entry, options, report)
    elif entry.get("disposition") != "NOT_RECOVERED":
        report.problems.append(f"{path}: no sha256 and not NOT_RECOVERED")


def check_integrated_hash(
    entry: dict[str, Any], options: Options, report: Report
) -> None:
    """`sha256_at_integration` igual al del contenido en `integrated_in`."""
    revision = f"{entry['integrated_in']}:{entry['path']}"
    content = git_bytes(options.repository, "show", revision)
    if content is None:
        report.problems.append(f"{entry['path']}: not found at {revision}")
    elif sha256_of(content) != entry["sha256_at_integration"]:
        report.problems.append(
            f"{entry['path']}: sha256_at_integration differs at {revision}"
        )


def check_artifacts(
    directory: Path, manifest: dict[str, Any], options: Options, report: Report
) -> None:
    """Entradas de `artifacts` y archivos de la carpeta no declarados."""
    artifacts = manifest.get("artifacts", [])
    if not isinstance(artifacts, list):
        report.problems.append("artifacts is not a list")
        return
    declared: set[str] = set()
    for entry in artifacts:
        path = check_artifact(directory, entry, options, report)
        if path is not None and path in declared:
            report.problems.append(f"{path}: declared twice")
        if path is not None:
            declared.add(path)
    report.artifacts = len(artifacts)
    for file in sorted(p for p in directory.rglob("*") if p.is_file()):
        relative = file.relative_to(directory).as_posix()
        if relative not in STRUCTURAL and relative not in declared:
            report.undeclared.append(relative)


def check_folder(directory: Path, options: Options) -> Report:
    """Comprueba una carpeta de actividad."""
    report = Report(directory.name)
    if not (directory / "README.md").is_file():
        report.problems.append("README.md not found")
    manifest_path = directory / "manifest.json"
    if not manifest_path.is_file():
        report.problems.append("manifest.json not found")
        return report
    try:
        manifest = json.loads(manifest_path.read_text("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        report.problems.append(f"manifest.json is not valid JSON: {error}")
        return report
    if not isinstance(manifest, dict):
        report.problems.append("manifest.json is not a JSON object")
        return report
    check_required(directory.name, manifest, report)
    check_reproduction(directory, manifest, report)
    check_dispositions(manifest, report)
    check_not_preserved(manifest, options.repository, report)
    check_artifacts(directory, manifest, options, report)
    commit = manifest.get("integration", {})
    if options.git and isinstance(commit, dict) and commit.get("commit"):
        name = f"{commit['commit']}^{{commit}}"
        if git_bytes(options.repository, "rev-parse", "--verify", "-q", name) is None:
            report.problems.append(f"integration commit not found: {commit['commit']}")
    return report


def baseline_problems(root: Path, repository: Path, revision: str) -> list[str]:
    """Carpetas y artefactos de la referencia que ya no existen."""
    prefix = root.resolve().relative_to(repository.resolve()).as_posix()
    listing = git_bytes(
        repository, "ls-tree", "-d", "--name-only", f"{revision}:{prefix}"
    )
    if listing is None:
        raise GitUnavailableError(f"cannot list {prefix} at {revision}")
    problems = []
    for folder in listing.decode("utf-8").splitlines():
        current = root / folder / "manifest.json"
        if not (root / folder).is_dir():
            problems.append(f"{folder}: folder present at {revision} is missing")
            continue
        old = git_bytes(
            repository, "show", f"{revision}:{prefix}/{folder}/manifest.json"
        )
        if old is None or not current.is_file():
            continue
        problems += missing_entries(folder, old, current, revision)
    return problems


def missing_entries(folder: str, old: bytes, current: Path, revision: str) -> list[str]:
    """Rutas de `artifacts` de la referencia ausentes del manifiesto actual."""
    try:
        before = json.loads(old.decode("utf-8"))
        after = json.loads(current.read_text("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return []
    paths_before = artifact_paths(before)
    paths_after = artifact_paths(after)
    return [
        f"{folder}: artifact {path} declared at {revision} is no longer declared"
        for path in sorted(paths_before - paths_after)
    ]


def artifact_paths(manifest: Any) -> set[str]:
    """Rutas de `artifacts` (y de la antigua clave `outputs`) de un manifiesto."""
    if not isinstance(manifest, dict):
        return set()
    paths = set()
    for key in ("artifacts", "outputs"):
        for entry in manifest.get(key, []) or []:
            if isinstance(entry, dict) and isinstance(entry.get("path"), str):
                paths.add(entry["path"])
    return paths


def print_reports(reports: list[Report]) -> int:
    """Escribe el resultado por carpeta y devuelve el número de problemas."""
    total = 0
    for report in reports:
        for problem in report.problems:
            print(f"{report.folder}: {problem}")
        for path in report.undeclared:
            print(f"{report.folder}: undeclared file {path}")
        total += len(report.problems)
    return total


def main(arguments: list[str] | None = None) -> int:
    """Comprueba el espacio de trabajo y devuelve 0, 1 o 2."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--repository", type=Path, default=Path("."))
    parser.add_argument("--root", type=Path, default=None)
    parser.add_argument("--git", action="store_true")
    parser.add_argument("--baseline", default=None)
    options = parser.parse_args(arguments)
    root = options.root or options.repository / WORKSPACE
    folders = sorted(p for p in root.iterdir() if p.is_dir()) if root.is_dir() else []
    if not folders:
        print(f"REFUSED: no activity folders under {root}")
        return REFUSED
    context = Options(options.repository, options.git or bool(options.baseline))
    try:
        reports = [check_folder(folder, context) for folder in folders]
        extra = (
            baseline_problems(root, options.repository, options.baseline)
            if options.baseline
            else []
        )
    except GitUnavailableError as error:
        print(f"REFUSED: git unavailable: {error}")
        return REFUSED
    problems = print_reports(reports) + len(extra)
    for line in extra:
        print(line)
    undeclared = sum(len(report.undeclared) for report in reports)
    artifacts = sum(report.artifacts for report in reports)
    print(
        f"agent workspace: {len(folders)} folders; {artifacts} artifacts; "
        f"{problems} problems; {undeclared} undeclared files"
    )
    return FAIL if problems else PASS


if __name__ == "__main__":
    sys.exit(main())
