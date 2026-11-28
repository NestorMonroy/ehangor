"""Obtiene y verifica la build de ffmpeg del manifiesto (ADR-0038, ADR-0039).

Uso, desde la carpeta del proyecto:

    uv run python -m scripts.acquire_ffmpeg [--archive ZIP]

Lee el manifiesto versionado third_party/ffmpeg/SOURCE.md, descarga el zip de
su URL fechada (o usa el indicado con --archive), comprueba el SHA-256 del
zip, extrae solo bin/ (sin los archivos que el manifiesto no registra, como
ffplay.exe) y LICENSE.txt, y comprueba el SHA-256 de cada archivo antes de
dejar la build en <datos del usuario>/ehangor/ffmpeg/<build>/, fuera del
repositorio (Windows: %LOCALAPPDATA%; otros sistemas: $XDG_DATA_HOME o
~/.local/share). Si la build ya está y coincide, no descarga nada. El zip
descargado vive en una carpeta temporal del sistema y se borra al terminar;
la extracción se prepara en una carpeta temporal junto a la build.

Nunca instala dentro del repositorio: la carpeta de destino se compara ya
resuelta (enlaces simbólicos incluidos) con la del proyecto.

Códigos de salida: 0 la build está lista; 1 algo no coincide con el
manifiesto; 2 el manifiesto o el zip no se pueden leer o descargar, o la
carpeta de destino está dentro del repositorio.
"""

import argparse
import hashlib
import re
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from ehangor.command_line.composition_root import (
    ffmpeg_manifest_file,
    managed_ffmpeg_directory,
)
from ehangor.configuration import project_root
from ehangor.ffmpeg_discovery.file_system_ffmpeg_locator import MANAGED_BUILD_NAME
from ehangor.ffmpeg_discovery.managed_build import recorded_checksums

LICENSE_FILE_NAME = "LICENSE.txt"
DOWNLOAD_TIMEOUT_SECONDS = 120
READ_CHUNK_BYTES = 1024 * 1024
EXIT_MISMATCH = 1
EXIT_UNREADABLE = 2


class ManifestError(Exception):
    """El manifiesto no tiene un dato obligatorio."""


class VerificationError(Exception):
    """Un archivo no coincide con el manifiesto."""


class LocationError(Exception):
    """La carpeta de destino está dentro del repositorio."""


@dataclass(frozen=True, slots=True)
class BuildManifest:
    """Lo que el manifiesto dice de la build y de cómo obtenerla."""

    build_name: str
    url: str
    archive_sha256: str
    archive_root: str
    license_sha256: str
    bin_checksums: dict[str, str]


def _table_value(manifest_text: str, label: str) -> str:
    """Valor de la fila `| label | valor |`, sin las comillas invertidas."""
    row = re.search(rf"^\| {re.escape(label)} \| (.+?) \|$", manifest_text, re.M)
    if row is None:
        message = f"the ffmpeg manifest has no '{label}' row"
        raise ManifestError(message)
    return row.group(1).strip().strip("`")


def read_manifest(manifest_file: Path) -> BuildManifest:
    """Lee el manifiesto.

    Raises:
        ManifestError: Si falta un dato obligatorio o la tabla de bin/.
        OSError: Si el archivo no se puede leer.
    """
    manifest_text = manifest_file.read_text(encoding="utf-8")
    bin_checksums = recorded_checksums(manifest_file)
    if not bin_checksums:
        message = f"{manifest_file} has no table of bin/ checksums"
        raise ManifestError(message)
    return BuildManifest(
        build_name=_table_value(manifest_text, "Nombre de la build"),
        url=_table_value(manifest_text, "URL"),
        archive_sha256=_table_value(manifest_text, "SHA-256 del zip"),
        archive_root=_table_value(manifest_text, "Carpeta raíz del zip"),
        license_sha256=_table_value(manifest_text, "SHA-256 de LICENSE.txt"),
        bin_checksums=bin_checksums,
    )


def sha256_of(path: Path) -> str:
    """SHA-256 de un archivo, leído por bloques."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        while chunk := file.read(READ_CHUNK_BYTES):
            digest.update(chunk)
    return digest.hexdigest()


def _expected_files(manifest: BuildManifest) -> dict[str, str]:
    """SHA-256 esperado por ruta relativa dentro de la build."""
    expected = {f"bin/{name}": sha for name, sha in manifest.bin_checksums.items()}
    expected[LICENSE_FILE_NAME] = manifest.license_sha256
    return expected


def verify_build(build_directory: Path, manifest: BuildManifest) -> None:
    """Comprueba que la build tiene exactamente los archivos del manifiesto.

    Raises:
        VerificationError: Con el primer archivo que falta, sobra o no coincide.
    """
    expected = _expected_files(manifest)
    present = {
        path.relative_to(build_directory).as_posix()
        for path in build_directory.rglob("*")
        if path.is_file()
    }
    unexpected = sorted(present - expected.keys())
    if unexpected:
        message = f"{build_directory} has files outside the manifest: {unexpected}"
        raise VerificationError(message)
    for relative_path, expected_sha256 in sorted(expected.items()):
        path = build_directory / relative_path
        if not path.is_file():
            message = f"{relative_path} is missing from {build_directory}"
            raise VerificationError(message)
        if sha256_of(path) != expected_sha256:
            message = f"{relative_path} does not match its SHA-256 in the manifest"
            raise VerificationError(message)


def download(url: str, target: Path) -> None:
    """Descarga url en target.

    Raises:
        OSError: Si la descarga falla.
    """
    with (
        urllib.request.urlopen(url, timeout=DOWNLOAD_TIMEOUT_SECONDS) as response,
        target.open("wb") as file,
    ):
        shutil.copyfileobj(response, file, READ_CHUNK_BYTES)


def extract_build(archive: Path, manifest: BuildManifest, target: Path) -> None:
    """Extrae del zip los archivos del manifiesto, y solo esos, en target.

    Raises:
        VerificationError: Si el zip no contiene un archivo del manifiesto.
        zipfile.BadZipFile: Si el archivo no es un zip.
    """
    with zipfile.ZipFile(archive) as build_archive:
        names = set(build_archive.namelist())
        for relative_path in sorted(_expected_files(manifest)):
            member = f"{manifest.archive_root}/{relative_path}"
            if member not in names:
                message = f"{member} is not in {archive.name}"
                raise VerificationError(message)
            destination = target / relative_path
            destination.parent.mkdir(parents=True, exist_ok=True)
            with build_archive.open(member) as source, destination.open("wb") as file:
                shutil.copyfileobj(source, file, READ_CHUNK_BYTES)


def install_build(
    manifest: BuildManifest, archive: Path, build_directory: Path
) -> None:
    """Verifica el zip, extrae la build a un lado y la coloca ya verificada.

    Una build a medio extraer o que no coincide nunca ocupa build_directory.

    Raises:
        VerificationError: Si el zip o un archivo no coinciden con el manifiesto.
    """
    if sha256_of(archive) != manifest.archive_sha256:
        message = f"{archive.name} does not match the SHA-256 of the manifest"
        raise VerificationError(message)
    build_directory.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=build_directory.parent) as staging:
        staged_build = Path(staging) / manifest.build_name
        extract_build(archive, manifest, staged_build)
        verify_build(staged_build, manifest)
        if build_directory.exists():
            shutil.rmtree(build_directory)
        staged_build.rename(build_directory)


def acquire(
    manifest: BuildManifest, build_directory: Path, archive: Path | None
) -> str:
    """Deja la build lista y devuelve qué se hizo.

    Raises:
        VerificationError: Si el zip o un archivo no coinciden con el manifiesto.
        OSError: Si la descarga o la escritura fallan.
    """
    if build_directory.is_dir():
        try:
            verify_build(build_directory, manifest)
        except VerificationError:
            pass
        else:
            return f"{build_directory} is already present and verified"
    if archive is not None:
        install_build(manifest, archive, build_directory)
        return f"{build_directory} installed from {archive}"
    with tempfile.TemporaryDirectory() as download_directory:
        downloaded = Path(download_directory) / "build.zip"
        download(manifest.url, downloaded)
        install_build(manifest, downloaded, build_directory)
    return f"{build_directory} downloaded from {manifest.url} and verified"


def ensure_outside_repository(directory: Path, repository: Path) -> None:
    """Rechaza una carpeta de destino que, ya resuelta, cae en el repositorio.

    Raises:
        LocationError: Si directory, con sus enlaces simbólicos resueltos, es
            el repositorio o está dentro de él.
    """
    resolved = directory.resolve()
    if resolved.is_relative_to(repository.resolve()):
        message = (
            f"{directory} resolves to {resolved}, inside the repository "
            f"{repository}: the managed ffmpeg build must stay outside it"
        )
        raise LocationError(message)


def legacy_build_notice(manifest_file: Path, build_directory: Path) -> str | None:
    """Aviso si queda una build en la ubicación anterior, junto al manifiesto.

    Esa carpeta ya no se usa (ADR-0039); no se borra sin que el usuario lo
    decida. Solo se mira al adquirir: el localizador nunca la busca.
    """
    legacy_build = manifest_file.parent / build_directory.name
    if not legacy_build.exists() or legacy_build.resolve() == build_directory.resolve():
        return None
    return (
        f"notice: {legacy_build} is a build in the previous location; ehangor "
        "no longer uses it and it can be deleted"
    )


def _acquire_from_options(options: argparse.Namespace) -> str:
    """Lee el manifiesto, comprueba el destino y deja la build lista.

    Raises:
        ManifestError: Si el manifiesto no describe la build que ehangor busca.
        LocationError: Si el destino está dentro del repositorio.
        VerificationError: Si el zip o un archivo no coinciden.
        OSError: Si la lectura, la descarga o la escritura fallan.
    """
    manifest = read_manifest(options.manifest)
    if manifest.build_name != MANAGED_BUILD_NAME:
        message = (
            f"the manifest describes {manifest.build_name}, but ehangor "
            f"looks for {MANAGED_BUILD_NAME}"
        )
        raise ManifestError(message)
    ensure_outside_repository(options.directory, project_root())
    build_directory = options.directory / manifest.build_name
    result = acquire(manifest, build_directory, options.archive)
    notice = legacy_build_notice(options.manifest, build_directory)
    if notice is not None:
        print(notice, file=sys.stderr)
    return result


def main(arguments: Sequence[str] | None = None) -> int:
    """Punto de entrada; devuelve el código de salida."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("--archive", type=Path, help="use this zip, not the URL")
    parser.add_argument(
        "--manifest",
        type=Path,
        default=ffmpeg_manifest_file(),
        help="versioned manifest (SOURCE.md) of the build",
    )
    parser.add_argument(
        "--directory",
        type=Path,
        default=managed_ffmpeg_directory(),
        help="folder outside the repository where the build is installed",
    )
    options = parser.parse_args(arguments)
    try:
        result = _acquire_from_options(options)
    except VerificationError as verification_error:
        print(f"error: {verification_error}", file=sys.stderr)
        return EXIT_MISMATCH
    except (ManifestError, LocationError, OSError, zipfile.BadZipFile) as read_error:
        print(f"error: {read_error}", file=sys.stderr)
        return EXIT_UNREADABLE
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
