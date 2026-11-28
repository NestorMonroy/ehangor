"""Obtiene y verifica el JAR fijado de PlantUML, fuera del repositorio (DN-08).

Uso, desde la raíz del repositorio:

    uv run python -m tools.documentation.diagrams.acquire_plantuml [--from-file JAR]

Descarga el JAR de la URL fijada en `plantuml.py` (Maven Central) o copia el
indicado con --from-file, comprueba su SHA-256 contra el fijado y lo deja en
`managed_jar()` (`PLANTUML_JAR` o el caché del usuario). Si ya está y
coincide, no descarga nada; un JAR que no coincide nunca ocupa esa ruta. El
repositorio no versiona el JAR, como no versiona la build de ffmpeg
(ADR-0038); el patrón procede de `scripts/acquire_ffmpeg.py`.

Códigos de salida: 0 el JAR está listo; 1 el JAR obtenido no coincide con el
SHA-256 fijado; 2 no se puede descargar, leer o escribir.
"""

import argparse
import shutil
import sys
import tempfile
import urllib.request
from collections.abc import Sequence
from pathlib import Path

from tools.documentation.diagrams.plantuml import PLANTUML, managed_jar, sha256_of

DOWNLOAD_TIMEOUT_SECONDS = 120
EXIT_MISMATCH = 1
EXIT_UNREADABLE = 2


class VerificationError(Exception):
    """El JAR no coincide con el SHA-256 fijado."""


def download(url: str, target: Path) -> None:
    """Descarga url en target.

    Raises:
        OSError: Si la descarga falla.
    """
    with (
        urllib.request.urlopen(url, timeout=DOWNLOAD_TIMEOUT_SECONDS) as response,
        target.open("wb") as file,
    ):
        shutil.copyfileobj(response, file, 1024 * 1024)


def install(candidate: Path, target: Path, expected_sha256: str) -> None:
    """Coloca candidate en target solo si su SHA-256 es el esperado.

    Raises:
        VerificationError: Si no coincide; target no cambia.
    """
    if sha256_of(candidate) != expected_sha256:
        message = f"{candidate} does not match the pinned SHA-256 {expected_sha256}"
        raise VerificationError(message)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as staging:
        staged = Path(staging) / target.name
        shutil.copyfile(candidate, staged)
        staged.replace(target)


def acquire(target: Path, from_file: Path | None, url: str, expected: str) -> str:
    """Deja el JAR verificado en target y devuelve qué se hizo.

    Raises:
        VerificationError: Si el JAR obtenido no coincide.
        OSError: Si la descarga o la escritura fallan.
    """
    if target.is_file() and sha256_of(target) == expected:
        return f"{target} is already present and verified"
    if from_file is not None:
        install(from_file, target, expected)
        return f"{target} installed from {from_file} and verified"
    with tempfile.TemporaryDirectory() as download_directory:
        downloaded = Path(download_directory) / "plantuml.jar"
        download(url, downloaded)
        install(downloaded, target, expected)
    return f"{target} downloaded from {url} and verified"


def main(arguments: Sequence[str] | None = None) -> int:
    """Punto de entrada; devuelve el código de salida."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("--from-file", type=Path, help="use this JAR, not the URL")
    parser.add_argument("--target", type=Path, default=None, help="where to leave it")
    options = parser.parse_args(arguments)
    target = options.target or managed_jar()
    try:
        result = acquire(target, options.from_file, PLANTUML.url, PLANTUML.sha256)
    except VerificationError as error:
        print(f"error: {error}", file=sys.stderr)
        return EXIT_MISMATCH
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        return EXIT_UNREADABLE
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
