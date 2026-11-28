"""Comprobación de la build de ffmpeg gestionada (ADR-0018, ADR-0038, ADR-0039).

El repositorio guarda el manifiesto de la build (third_party/ffmpeg/SOURCE.md)
con el SHA-256 de cada archivo; los binarios se obtienen con
scripts/acquire_ffmpeg.py, se instalan fuera del repositorio, en los datos del
usuario, y nunca se versionan.
"""

import re
from pathlib import Path

from ehangor.ffmpeg_discovery.checksum_cache import ChecksumCache
from ehangor.ffmpeg_discovery.ffmpeg_locator import FfmpegUnavailableError

# Fila de la tabla de archivos de bin/ del manifiesto: | `avcodec-63.dll` | `<sha256>` |
CHECKSUM_ROW = re.compile(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|$", re.MULTILINE)
RESTORE_HINT = (
    "Run 'uv run python -m scripts.acquire_ffmpeg' in the project folder, or set "
    "ffmpeg_path to your own ffmpeg."
)


def recorded_checksums(manifest_file: Path) -> dict[str, str]:
    """SHA-256 de cada archivo de bin/ según el manifiesto; vacío si no existe."""
    if not manifest_file.is_file():
        return {}
    manifest_text = manifest_file.read_text(encoding="utf-8")
    return dict(CHECKSUM_ROW.findall(manifest_text))


def verify_managed_build(
    build_directory: Path,
    expected_checksums: dict[str, str],
    checksum_cache: ChecksumCache,
) -> None:
    """Comprueba que cada archivo del manifiesto existe y no cambió.

    Raises:
        FfmpegUnavailableError: Con el primer archivo que falta o que no
            coincide con su SHA-256.
    """
    bin_directory = build_directory / "bin"
    for file_name, expected_sha256 in sorted(expected_checksums.items()):
        _verify_file(bin_directory / file_name, expected_sha256, checksum_cache)


def _verify_file(
    path: Path, expected_sha256: str, checksum_cache: ChecksumCache
) -> None:
    """Falla con un mensaje que nombra el archivo y cómo restaurarlo."""
    if not path.is_file():
        message = f"{path.name} is missing from {path.parent}. {RESTORE_HINT}"
        raise FfmpegUnavailableError(message)
    if checksum_cache.sha256_of(path) != expected_sha256:
        message = (
            f"{path.name} in {path.parent} does not match its SHA-256 in the "
            f"ffmpeg manifest: the file is damaged or was replaced. {RESTORE_HINT}"
        )
        raise FfmpegUnavailableError(message)
