"""Lectura de documentos: población, resolución de artefactos y formato.

Separa tres responsabilidades que los verificadores mezclaban al leer
Markdown con expresiones regulares (instrucción 1.2.1, §64):

- **Resolución:** un artefacto canónico se nombra sin extensión
  (`requirements/business-rules`) y se encuentra en la raíz documental con el
  sufijo de un formato reconocido. Si existe en los dos formatos, o solo con un
  sufijo no reconocido, la resolución rehúsa: durante la transición no puede
  haber dos documentos canónicos para un artefacto (§74).
- **Población:** los documentos de un directorio con un sufijo reconocido.
- **Lectura e interpretación:** el sufijo decide el lector (`.md`, Markdown;
  `.rst`, reStructuredText). La lectura se guarda por ruta, tamaño y fecha de
  modificación, de modo que un documento reescrito con `--write` se vuelve a
  leer.

La raíz documental está entera en RST desde la 1.4.0 y MyST está retirado
(ADR-0040): `check_links` (gate `docs`) rechaza cualquier `.md` dentro de ella,
así que la lectura de Markdown no se ejerce sobre la documentación real. Se
conserva aquí porque los verificadores del modelo de requisitos y de
cumplimiento la admiten en sus pruebas (fixtures `markdown/`, prueba de
equivalencia); su retirada es una propuesta para su responsable.
"""

from functools import lru_cache
from pathlib import Path

from tools.documentation.document_structure import (
    DocumentStructure,
    InterpretationError,
)
from tools.documentation.markdown_reader import read_markdown

SUFFIXES = {".md": "markdown", ".rst": "rst"}


class UnresolvedSourceError(Exception):
    """Un artefacto canónico no se puede resolver a un único documento legible."""


def resolve(root: Path, stem: Path) -> Path | None:
    """Ruta del documento de un artefacto, o None si no existe en ningún formato."""
    folder = root / stem.parent
    found = [folder / f"{stem.name}{suffix}" for suffix in SUFFIXES]
    found = [path for path in found if path.is_file()]
    if len(found) > 1:
        names = ", ".join(path.name for path in found)
        raise UnresolvedSourceError(
            f"{stem.as_posix()}: in more than one format ({names})"
        )
    if found:
        return found[0]
    others = sorted(folder.glob(f"{stem.name}.*")) if folder.is_dir() else []
    if others:
        raise UnresolvedSourceError(
            f"{stem.as_posix()}: unrecognized format ({others[0].name})"
        )
    return None


def population(folder: Path, pattern: str = "*") -> list[Path]:
    """Documentos de un directorio con un sufijo reconocido, ordenados."""
    if not folder.is_dir():
        return []
    return sorted(
        path
        for suffix in SUFFIXES
        for path in folder.glob(f"{pattern}{suffix}")
        if path.is_file()
    )


def all_documents(folder: Path) -> list[Path]:
    """Documentos de un árbol con un sufijo reconocido, ordenados."""
    return sorted(
        path
        for suffix in SUFFIXES
        for path in folder.rglob(f"*{suffix}")
        if path.is_file()
    )


def read_document(path: Path) -> DocumentStructure:
    """Estructura de un documento según su formato."""
    status = path.stat()
    return _read(path.resolve(), status.st_size, status.st_mtime_ns)


@lru_cache(maxsize=1024)
def _read(path: Path, _size: int, _modified: int) -> DocumentStructure:
    """Lectura guardada por ruta, tamaño y fecha de modificación."""
    format = SUFFIXES.get(path.suffix)
    if format is None:
        raise InterpretationError(f"{path}: unrecognized format")
    text = path.read_text("utf-8")
    if format == "rst":
        from tools.documentation.rst_reader import read_rst

        return read_rst(text, path)
    return read_markdown(text, path)
