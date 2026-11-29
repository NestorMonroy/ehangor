"""Lectura de documentos: población, resolución de artefactos y lectura RST.

Separa tres responsabilidades que los verificadores mezclaban al leer
documentos con expresiones regulares (instrucción 1.2.1, §64):

- **Resolución:** un artefacto canónico se nombra sin extensión
  (`requirements/business-rules`) y se encuentra en la raíz documental con el
  sufijo `.rst`. Si solo existe con otro sufijo (`.md` incluido), la
  resolución rehúsa: no hay otro formato canónico.
- **Población:** los documentos `.rst` de un directorio.
- **Lectura e interpretación:** `rst_reader.py`. La lectura se guarda por ruta,
  tamaño y fecha de modificación, de modo que un documento reescrito con
  `--write` se vuelve a leer.

La raíz documental es solo reStructuredText desde la 1.4.0 (§125 a §131;
ADR-0040). La lectura de Markdown de los documentos se retiró en la 1.4.0
(§130; recuperable con Git): `README.md`, fuera de la raíz, lo lee
`readme_reader.py` solo para `check_links.py`.
"""

from functools import lru_cache
from pathlib import Path

from tools.documentation.document_structure import (
    DocumentStructure,
    InterpretationError,
)

SUFFIXES = {".rst": "rst"}


class UnresolvedSourceError(Exception):
    """Un artefacto canónico no se puede resolver a un único documento legible."""


def resolve(root: Path, stem: Path) -> Path | None:
    """Ruta del documento RST de un artefacto, o None si no existe.

    Rehúsa si el artefacto existe solo con otro sufijo: un `.md` no es un
    formato canónico desde la 1.4.0.
    """
    folder = root / stem.parent
    path = folder / f"{stem.name}.rst"
    if path.is_file():
        return path
    others = sorted(folder.glob(f"{stem.name}.*")) if folder.is_dir() else []
    if others:
        raise UnresolvedSourceError(
            f"{stem.as_posix()}: unrecognized format ({others[0].name})"
        )
    return None


def population(folder: Path, pattern: str = "*") -> list[Path]:
    """Documentos RST de un directorio, ordenados."""
    if not folder.is_dir():
        return []
    return sorted(
        path
        for suffix in SUFFIXES
        for path in folder.glob(f"{pattern}{suffix}")
        if path.is_file()
    )


def all_documents(folder: Path) -> list[Path]:
    """Documentos RST de un árbol, ordenados."""
    return sorted(
        path
        for suffix in SUFFIXES
        for path in folder.rglob(f"*{suffix}")
        if path.is_file()
    )


def read_document(path: Path) -> DocumentStructure:
    """Estructura de un documento RST."""
    status = path.stat()
    return _read(path.resolve(), status.st_size, status.st_mtime_ns)


@lru_cache(maxsize=1024)
def _read(path: Path, _size: int, _modified: int) -> DocumentStructure:
    """Lectura guardada por ruta, tamaño y fecha de modificación."""
    format = SUFFIXES.get(path.suffix)
    if format is None:
        raise InterpretationError(f"{path}: unrecognized format")
    from tools.documentation.rst_reader import read_rst

    return read_rst(path.read_text("utf-8"), path)
