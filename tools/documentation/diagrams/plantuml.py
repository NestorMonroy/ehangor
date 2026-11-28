"""Versión fijada de PlantUML y verificación de un SVG frente a su fuente.

Este módulo no ejecuta Java: lo usan el control de frescura
(`check_diagrams.py`), que corre en las verificaciones sin Java, y el
renderizador (`render_diagrams.py`), que valida cada SVG antes de dejarlo
junto a su fuente.

Contrato de un diagrama: un archivo `<nombre>.puml` con un solo bloque
`@startuml` (sin nombre) y sin `!include`, y junto a él `<nombre>.svg`
generado por el renderizador. Un SVG es válido y está al día solo si:

1. existe y es XML cuyo elemento raíz es `<svg>`;
2. no contiene ninguna marca de imagen de error de PlantUML (la generación
   puede terminar con código 0 y escribir una imagen de error);
3. lleva la fuente incrustada por PlantUML (`<?plantuml-src …?>`), y esa
   fuente, decodificada sin Java, coincide con el cuerpo del `.puml`;
4. lleva la versión de PlantUML (`<?plantuml …?>`) fijada aquí;
5. lleva el sello del renderizador (`<?ehangor-diagram …?>`) con el SHA-256
   de la fuente (con saltos de línea LF), la versión y el SHA-256 del JAR
   fijados y la versión de Graphviz usada (o `none` solo si la fuente pide
   `!pragma layout smetana`).

El sello existe porque el SVG de PlantUML no dice con qué JAR ni con qué
Graphviz se generó: con la versión fijada y sin Graphviz, PlantUML termina con
código 0 y produce otra disposición sin ninguna marca (comprobado el
2026-11-28 con 1.2026.10).

Procedencia: la idea de identificar el resultado por fuente, estilos y
configuración, y la comprobación de imágenes de error, proceden de
`kaupamex-docs` (`8fa9ef9`): `scripts/prerender_plantuml.py`, líneas 56-75
(`_normalize_block`, `_diagram_hash`) y 237-251 (detección de error), y
`source/plantuml_cached.py`, líneas 78-86. Aquí el resultado queda junto a la
fuente con su sello, en lugar de un caché por *hash*, y la detección examina
todo el texto del SVG: la de origen solo miraba los primeros 300 caracteres y
dejó pasar tres imágenes «An error has occured!» que siguen versionadas en
`source/_static/_generated_diagrams/` (`11e0c347de3dd3b6.svg`,
`1f2b26a5b1b02329.svg`, `92e87113ee2cb998.svg`).
"""

import hashlib
import os
import re
import zlib
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree


@dataclass(frozen=True, slots=True)
class PlantUmlRelease:
    """Versión fijada de PlantUML y cómo obtenerla y verificarla."""

    version: str
    url: str
    sha256: str
    signing_key: str


# Maven Central publica el JAR con su .sha256 y su firma .asc. Comprobado el
# 2026-11-28: el SHA-256 del JAR descargado coincide con el publicado, y la
# firma es válida con la clave «PlantUML JAR Signing Key» de huella
# C08C18EE1706DB378BD993C8019586D44BD80213. Distribución GPL (artefacto
# `plantuml`); el JAR no se versiona ni se distribuye.
PLANTUML = PlantUmlRelease(
    version="1.2026.10",
    url=(
        "https://repo1.maven.org/maven2/net/sourceforge/plantuml/plantuml/"
        "1.2026.10/plantuml-1.2026.10.jar"
    ),
    sha256="71972b58fe9208a78bbed614c806042b8404ca5f24022581d986bd9a1cc9463e",
    signing_key="C08C18EE1706DB378BD993C8019586D44BD80213",
)
JAR_ENVIRONMENT_VARIABLE = "PLANTUML_JAR"
STAMP_TARGET = "ehangor-diagram"
STAMP_FORMAT = "1"
NO_GRAPHVIZ = "none"
SOURCE_SUFFIX = ".puml"
SVG_SUFFIX = ".svg"
SVG_TAG = "{http://www.w3.org/2000/svg}svg"
# Textos de las imágenes de error de PlantUML (fallo de Graphviz, error de
# sintaxis, diagrama vacío); «occured» es la grafía de versiones antiguas.
ERROR_MARKERS = (
    "An error has occurred",
    "An error has occured",
    "Syntax Error?",
    "Cannot find Graphviz",
    "Dot Executable:",
    "Dot executable does not exist",
    "Welcome to PlantUML!",
)
_ENCODING_ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
_START = re.compile(r"^\s*@startuml\b(.*)$")
_END = re.compile(r"^\s*@enduml\b")
_INCLUDE = re.compile(r"^\s*!include", re.IGNORECASE)
_SMETANA = re.compile(r"^\s*!pragma\s+layout\s+smetana\s*$", re.IGNORECASE)
_STAMP_FIELD = re.compile(r'([a-z0-9-]+)="([^"]*)"')


def managed_jar() -> Path:
    """Ruta del JAR fijado: `PLANTUML_JAR` o el caché del usuario.

    Fuera del árbol del repositorio, como la build de ffmpeg (ADR-0038):
    `$XDG_CACHE_HOME/ehangor-tools/plantuml/<versión>/plantuml-<versión>.jar`
    (por omisión, `~/.cache`).
    """
    configured = os.environ.get(JAR_ENVIRONMENT_VARIABLE)
    if configured:
        return Path(configured)
    cache = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache")
    version = PLANTUML.version
    return cache / "ehangor-tools" / "plantuml" / version / f"plantuml-{version}.jar"


def sha256_of(path: Path) -> str:
    """SHA-256 de un archivo, leído por bloques."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        while chunk := file.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def decode_plantuml_text(encoded: str) -> str:
    """Decodifica la codificación de texto de PlantUML (deflate y base 64 propia).

    Raises:
        ValueError: Si el texto no está en esa codificación.
    """
    data = bytearray()
    for start in range(0, len(encoded), 4):
        group = encoded[start : start + 4]
        try:
            values = [_ENCODING_ALPHABET.index(char) for char in group]
        except ValueError as error:
            message = "not PlantUML text encoding"
            raise ValueError(message) from error
        values += [0] * (4 - len(values))
        number = (values[0] << 18) | (values[1] << 12) | (values[2] << 6) | values[3]
        data += bytes(((number >> 16) & 255, (number >> 8) & 255, number & 255))
    decompressor = zlib.decompressobj(-15)
    try:
        text = decompressor.decompress(bytes(data)).decode("utf-8")
    except (zlib.error, UnicodeDecodeError) as error:
        message = "not PlantUML text encoding"
        raise ValueError(message) from error
    if not decompressor.eof:
        message = "not PlantUML text encoding (incomplete deflate stream)"
        raise ValueError(message)
    return text


def _without_blank_edges(lines: list[str]) -> list[str]:
    start, end = 0, len(lines)
    while start < end and not lines[start].strip():
        start += 1
    while end > start and not lines[end - 1].strip():
        end -= 1
    return lines[start:end]


def comparable_text(text: str) -> str:
    """Texto con saltos de línea LF y sin líneas en blanco al principio ni al final.

    PlantUML incrusta el cuerpo del diagrama sin las líneas en blanco iniciales;
    la comparación no distingue esas líneas (el sello cubre los bytes exactos).
    """
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    return "\n".join(_without_blank_edges(lines))


@dataclass(frozen=True, slots=True)
class Source:
    """Lo que el contrato necesita de una fuente `.puml`."""

    sha256: str
    body: str
    structure_problems: tuple[str, ...]
    smetana: bool


def read_source(path: Path) -> Source:
    """Lee una fuente y comprueba su estructura.

    Raises:
        OSError: Si no se puede leer.
        UnicodeDecodeError: Si no es UTF-8.
    """
    raw = path.read_bytes()
    lines = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    starts = [index for index, line in enumerate(lines) if _START.match(line)]
    ends = [index for index, line in enumerate(lines) if _END.match(line)]
    problems: list[str] = []
    if len(starts) != 1 or len(ends) != 1 or ends[0] < starts[0]:
        problems.append("the source must have exactly one @startuml ... @enduml")
        body_lines: list[str] = []
    else:
        start_match = _START.match(lines[starts[0]])
        if start_match is not None and start_match.group(1).strip():
            problems.append("@startuml must not name the diagram")
        body_lines = lines[starts[0] + 1 : ends[0]]
    if any(_INCLUDE.match(line) for line in lines):
        problems.append("!include is not supported (its content is not stamped)")
    return Source(
        # Con saltos de línea LF: una copia con CRLF (core.autocrlf en Windows)
        # es la misma fuente.
        sha256=hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest(),
        body="\n".join(body_lines),
        structure_problems=tuple(problems),
        smetana=any(_SMETANA.match(line) for line in body_lines),
    )


@dataclass(frozen=True, slots=True)
class SvgFacts:
    """Lo que un SVG dice de sí mismo."""

    is_svg: bool
    plantuml_versions: tuple[str, ...] = ()
    embedded_sources: tuple[str, ...] = ()
    stamp: dict[str, str] | None = None
    error_markers: tuple[str, ...] = ()
    parse_error: str | None = None


def _visible_texts(root: ElementTree.Element) -> list[str]:
    """Textos del documento, sin los de comentarios ni instrucciones."""
    texts: list[str] = []
    for element in root.iter():
        tag: object = element.tag
        if isinstance(tag, str) and element.text:
            texts.append(element.text)
        if element.tail:
            texts.append(element.tail)
    return texts


def inspect_svg(content: bytes) -> SvgFacts:
    """Examina un SVG sin Java: formato, instrucciones de PlantUML, sello y errores."""
    parser = ElementTree.XMLParser(
        target=ElementTree.TreeBuilder(insert_pis=True, insert_comments=True)
    )
    try:
        parser.feed(content)
        root = parser.close()
    except ElementTree.ParseError as error:
        return SvgFacts(is_svg=False, parse_error=str(error))
    versions: list[str] = []
    sources: list[str] = []
    stamps: list[dict[str, str]] = []
    for element in root.iter():
        if element.tag is not ElementTree.ProcessingInstruction:  # type: ignore[comparison-overlap]
            continue
        target, _, data = (element.text or "").partition(" ")
        if target == "plantuml":
            versions.append(data.strip())
        elif target == "plantuml-src":
            sources.append(data.strip())
        elif target == STAMP_TARGET:
            stamps.append(dict(_STAMP_FIELD.findall(data)))
    joined = "\n".join(_visible_texts(root))
    return SvgFacts(
        is_svg=root.tag == SVG_TAG,
        plantuml_versions=tuple(versions),
        embedded_sources=tuple(sources),
        stamp=stamps[0] if len(stamps) == 1 else None,
        error_markers=tuple(marker for marker in ERROR_MARKERS if marker in joined),
    )


def stamp_text(source_sha256: str, jar_sha256: str, graphviz: str) -> str:
    """Instrucción de procesamiento con la que el renderizador sella un SVG."""
    fields = {
        "format": STAMP_FORMAT,
        "source-sha256": source_sha256,
        "plantuml": PLANTUML.version,
        "jar-sha256": jar_sha256,
        "graphviz": graphviz,
    }
    data = " ".join(f'{name}="{value}"' for name, value in fields.items())
    return f"<?{STAMP_TARGET} {data}?>"


def add_stamp(svg: bytes, stamp: str) -> bytes:
    """Inserta el sello antes del cierre `</svg>`.

    Raises:
        ValueError: Si el SVG no termina con `</svg>`.
    """
    closing = b"</svg>"
    position = svg.rstrip().rfind(closing)
    if position < 0:
        message = "the SVG has no closing </svg>"
        raise ValueError(message)
    return svg[:position] + stamp.encode("utf-8") + svg[position:]


def _correspondence_problems(source: Source, facts: SvgFacts) -> list[str]:
    if len(facts.embedded_sources) != 1:
        return ["the SVG has no single embedded PlantUML source (<?plantuml-src?>)"]
    try:
        embedded = decode_plantuml_text(facts.embedded_sources[0])
    except ValueError:
        return ["the embedded PlantUML source cannot be decoded"]
    if comparable_text(embedded) != comparable_text(source.body):
        return ["the source embedded in the SVG differs from the .puml (stale SVG)"]
    return []


def _stamp_problems(source: Source, facts: SvgFacts) -> list[str]:
    stamp = facts.stamp
    if stamp is None:
        return [f"the SVG has no single <?{STAMP_TARGET}?> stamp"]
    problems: list[str] = []
    expected = {
        "format": STAMP_FORMAT,
        "source-sha256": source.sha256,
        "plantuml": PLANTUML.version,
        "jar-sha256": PLANTUML.sha256,
    }
    for name, value in expected.items():
        if stamp.get(name) != value:
            problems.append(f"stamp {name} is {stamp.get(name)!r}, expected {value!r}")
    graphviz = stamp.get("graphviz", "")
    if not graphviz or (graphviz == NO_GRAPHVIZ and not source.smetana):
        problems.append(
            "the SVG was laid out without Graphviz and the source does not ask "
            "for !pragma layout smetana"
        )
    return problems


def svg_problems(source: Source, svg: bytes) -> list[str]:
    """Problemas de un SVG frente a su fuente; vacía si es válido y está al día."""
    facts = inspect_svg(svg)
    if not facts.is_svg:
        return [f"the file is not an SVG document ({facts.parse_error or 'root'})"]
    problems = [f"PlantUML error image: {marker!r}" for marker in facts.error_markers]
    if facts.plantuml_versions != (PLANTUML.version,):
        problems.append(
            f"PlantUML version {facts.plantuml_versions!r}, expected {PLANTUML.version}"
        )
    problems += _correspondence_problems(source, facts)
    problems += _stamp_problems(source, facts)
    return problems


def diagram_problems(source_path: Path) -> list[str]:
    """Problemas de una fuente `.puml` y de su SVG hermano."""
    try:
        source = read_source(source_path)
    except (OSError, UnicodeDecodeError) as error:
        return [f"the source cannot be read: {error}"]
    problems = list(source.structure_problems)
    svg_path = source_path.with_suffix(SVG_SUFFIX)
    if not svg_path.is_file():
        return [*problems, f"{svg_path.name} is missing"]
    return problems + svg_problems(source, svg_path.read_bytes())


def plantuml_svgs_without_source(svg_paths: Iterable[Path]) -> list[Path]:
    """SVG generados por PlantUML que no tienen una fuente `.puml` hermana."""
    orphans: list[Path] = []
    for svg_path in svg_paths:
        if svg_path.with_suffix(SOURCE_SUFFIX).is_file():
            continue
        try:
            facts = inspect_svg(svg_path.read_bytes())
        except OSError:
            continue
        if facts.plantuml_versions or facts.embedded_sources:
            orphans.append(svg_path)
    return orphans
