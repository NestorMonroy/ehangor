"""Renderiza las fuentes PlantUML a SVG versionados junto a ellas (DN-08).

Uso, desde la raíz del repositorio (requiere Java, el JAR fijado y Graphviz):

    uv run python -m tools.documentation.diagrams.acquire_plantuml
    uv run python -m tools.documentation.diagrams.render_diagrams [--force] [FUENTE ...]

Sin fuentes, toma todos los `.puml` de la raíz documental; sin --force, solo
los que el control de frescura (`check_diagrams.py`) da por ausentes, no
válidos o desactualizados. Genera todos en una sola invocación de PlantUML en
una carpeta temporal, sella cada SVG (SHA-256 de la fuente, versión y SHA-256
del JAR, versión de Graphviz) y lo valida con las mismas reglas que el
control antes de dejarlo junto a su fuente. Si Java termina con un código
distinto de 0 o un SVG no es válido (imagen de error, fuente distinta, versión
distinta), no se deja ningún SVG y los existentes no cambian.

Procedencia: adaptado de `kaupamex-docs` (`8fa9ef9`),
`scripts/prerender_plantuml.py`: una sola invocación de Java para todas las
fuentes en una carpeta temporal (hallazgo H-201-04, líneas 167-207), con
cada archivo como argumento (H-501-01, líneas 209-218), tiempo máximo de 5
minutos y los fallos de arranque de Java (líneas 219-234). Cambios: el
código de salida de Java invalida el lote (el origen solo lo imprimía); la
validación usa `plantuml.svg_problems`; el JAR se verifica por SHA-256 y
Graphviz se comprueba antes de generar, porque sin él PlantUML 1.2026.10
termina con 0 y cambia la disposición sin dejar marca.

Códigos de salida: 0 todos los SVG pedidos están generados y válidos (o ya lo
estaban); 1 una fuente o un SVG no son válidos, o el JAR no es el fijado; 2
falta Java, el JAR o Graphviz, o no se puede leer o escribir.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from tools.documentation.diagrams.plantuml import (
    NO_GRAPHVIZ,
    PLANTUML,
    SOURCE_SUFFIX,
    SVG_SUFFIX,
    Source,
    add_stamp,
    diagram_problems,
    managed_jar,
    read_source,
    sha256_of,
    stamp_text,
    svg_problems,
)
from tools.documentation.layout import DOCUMENTATION_ROOT

PASS, INVALID, UNAVAILABLE = 0, 1, 2
RENDER_TIMEOUT_SECONDS = 300
_GRAPHVIZ_VERSION = re.compile(r"graphviz version (\S+)")


class UnavailableError(Exception):
    """Falta una dependencia del renderizado (Java, JAR o Graphviz)."""


class InvalidError(Exception):
    """El JAR, una fuente o un resultado no son válidos."""


@dataclass(frozen=True, slots=True)
class Toolchain:
    """Dependencias comprobadas con las que se renderiza."""

    java: str
    jar: Path
    jar_sha256: str
    dot: str | None
    graphviz: str


def graphviz_version(dot: str) -> str:
    """Versión de Graphviz que informa `dot -V`.

    Raises:
        UnavailableError: Si dot no se ejecuta o no informa su versión.
    """
    try:
        result = subprocess.run(
            [dot, "-V"], capture_output=True, text=True, check=False, timeout=30
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        message = f"Graphviz dot cannot run: {error}"
        raise UnavailableError(message) from error
    match = _GRAPHVIZ_VERSION.search(result.stderr + result.stdout)
    if result.returncode != 0 or match is None:
        message = f"{dot} -V did not report a Graphviz version"
        raise UnavailableError(message)
    return match.group(1)


def toolchain(jar: Path, dot: str | None, needs_graphviz: bool) -> Toolchain:
    """Comprueba Java, el JAR fijado y, si hace falta, Graphviz.

    Raises:
        UnavailableError: Si falta una dependencia.
        InvalidError: Si el JAR no es el fijado.
    """
    java = shutil.which("java")
    if java is None:
        message = "java is not on PATH"
        raise UnavailableError(message)
    if not jar.is_file():
        message = (
            f"{jar} does not exist; run "
            "uv run python -m tools.documentation.diagrams.acquire_plantuml"
        )
        raise UnavailableError(message)
    jar_sha256 = sha256_of(jar)
    if jar_sha256 != PLANTUML.sha256:
        message = f"{jar} is not PlantUML {PLANTUML.version} (SHA-256 {jar_sha256})"
        raise InvalidError(message)
    version = NO_GRAPHVIZ
    if needs_graphviz:
        if dot is None:
            message = "Graphviz dot is not on PATH and a source needs it"
            raise UnavailableError(message)
        version = graphviz_version(dot)
    return Toolchain(java, jar, jar_sha256, dot, version)


def run_plantuml(tools: Toolchain, inputs: list[Path], output: Path) -> None:
    """Una sola invocación de PlantUML para todas las fuentes.

    Raises:
        InvalidError: Si PlantUML termina con un código distinto de 0.
        UnavailableError: Si Java no arranca o supera el tiempo máximo.
    """
    environment = dict(os.environ)
    if tools.dot is not None:
        environment["GRAPHVIZ_DOT"] = tools.dot
    command = [
        tools.java,
        "-jar",
        str(tools.jar),
        "-charset",
        "UTF-8",
        "-tsvg",
        "-o",
        str(output),
        *map(str, inputs),
    ]
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
            env=environment,
            timeout=RENDER_TIMEOUT_SECONDS,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        message = f"PlantUML did not finish: {error}"
        raise UnavailableError(message) from error
    if result.returncode != 0:
        detail = result.stderr.strip().splitlines()[-1:] or ["no message"]
        message = f"PlantUML exited with {result.returncode}: {detail[0]}"
        raise InvalidError(message)


def render(sources: list[Path], tools: Toolchain) -> dict[Path, bytes]:
    """SVG sellados y validados por fuente; no escribe junto a las fuentes.

    Raises:
        InvalidError: Si PlantUML falla o algún SVG no es válido.
        UnavailableError: Si Java no termina.
    """
    read = {path: read_source(path) for path in sources}
    with tempfile.TemporaryDirectory(prefix="ehangor-plantuml-") as temporary:
        work = Path(temporary)
        inputs = []
        for index, path in enumerate(sources):
            copy = work / "in" / f"d{index}{SOURCE_SUFFIX}"
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, copy)
            inputs.append(copy)
        output = work / "out"
        output.mkdir()
        run_plantuml(tools, inputs, output)
        results: dict[Path, bytes] = {}
        failures: list[str] = []
        for index, path in enumerate(sources):
            svg_path = output / f"d{index}{SVG_SUFFIX}"
            if not svg_path.is_file():
                failures.append(f"{path}: PlantUML wrote no SVG")
                continue
            stamped = _stamped(read[path], svg_path.read_bytes(), tools)
            problems = svg_problems(read[path], stamped)
            failures += [f"{path}: {problem}" for problem in problems]
            results[path] = stamped
    if failures:
        raise InvalidError("\n".join(failures))
    return results


def _stamped(source: Source, svg: bytes, tools: Toolchain) -> bytes:
    graphviz = NO_GRAPHVIZ if source.smetana else tools.graphviz
    return add_stamp(svg, stamp_text(source.sha256, tools.jar_sha256, graphviz))


def write_beside(results: dict[Path, bytes]) -> None:
    """Escribe cada SVG junto a su fuente, de forma atómica."""
    for source, svg in results.items():
        target = source.with_suffix(SVG_SUFFIX)
        staged = target.with_name(f".{target.name}.tmp")
        staged.write_bytes(svg)
        staged.replace(target)


def selected_sources(root: Path, given: list[Path], force: bool) -> list[Path]:
    """Fuentes que hay que generar."""
    sources = given or sorted(root.rglob(f"*{SOURCE_SUFFIX}"))
    return [path for path in sources if force or diagram_problems(path)]


def _run(options: argparse.Namespace) -> str:
    sources = selected_sources(options.root, options.sources, options.force)
    if not sources:
        return "every PlantUML SVG is present, valid and up to date"
    parsed = {path: read_source(path) for path in sources}
    structure = [
        f"{path}: {problem}"
        for path, source in parsed.items()
        for problem in source.structure_problems
    ]
    if structure:
        raise InvalidError("\n".join(structure))
    needs_graphviz = any(not source.smetana for source in parsed.values())
    tools = toolchain(options.jar, options.dot, needs_graphviz)
    write_beside(render(sources, tools))
    return f"{len(sources)} SVG(s) rendered with PlantUML {PLANTUML.version}"


def main(arguments: Sequence[str] | None = None) -> int:
    """Punto de entrada; devuelve el código de salida."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("sources", nargs="*", type=Path)
    parser.add_argument("--root", type=Path, default=DOCUMENTATION_ROOT)
    parser.add_argument("--jar", type=Path, default=None)
    parser.add_argument("--dot", default=shutil.which("dot"))
    parser.add_argument("--force", action="store_true")
    options = parser.parse_args(arguments)
    options.jar = options.jar or managed_jar()
    try:
        print(_run(options))
    except InvalidError as error:
        print(f"error: {error}", file=sys.stderr)
        return INVALID
    except UnavailableError as error:
        print(f"error: {error}", file=sys.stderr)
        return UNAVAILABLE
    except (OSError, UnicodeDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return UNAVAILABLE
    return PASS


if __name__ == "__main__":
    sys.exit(main())
