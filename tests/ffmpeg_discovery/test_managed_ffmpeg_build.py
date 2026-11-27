"""Build de ffmpeg gestionada: manifiesto versionado, binarios fuera (ADR-0038).

Sucede a tests/vendor/test_vendored_ffmpeg.py del predecesor: las mismas
comprobaciones de contenido, licencia y procedencia se hacen ahora sobre el
manifiesto, y las de los binarios sobre la build obtenida.
"""

import subprocess
from pathlib import Path

import pytest

from ehangor.command_line.composition_root import (
    MANIFEST_FILE_NAME,
    managed_ffmpeg_directory,
)
from ehangor.configuration import project_root
from ehangor.ffmpeg_discovery import FfmpegSource
from ehangor.ffmpeg_discovery.checksum_cache import ChecksumCache
from ehangor.ffmpeg_discovery.file_system_ffmpeg_locator import (
    MANAGED_BUILD_NAME,
    FileSystemFfmpegLocator,
)
from ehangor.ffmpeg_discovery.managed_build import (
    recorded_checksums,
    verify_managed_build,
)
from scripts.acquire_ffmpeg import acquire, read_manifest, verify_build

BUILD_VERSION = "n9.0.2-39-g7adfbe40dc"
MANIFEST = managed_ffmpeg_directory() / MANIFEST_FILE_NAME
BUILD_DIRECTORY = managed_ffmpeg_directory() / MANAGED_BUILD_NAME
EXPECTED_BINARIES = {
    "ffmpeg.exe",
    "ffprobe.exe",
    "avcodec-63.dll",
    "avdevice-63.dll",
    "avfilter-12.dll",
    "avformat-63.dll",
    "avutil-61.dll",
    "swresample-7.dll",
    "swscale-10.dll",
}
ZIP_SHA256 = "e907b01fa4783913151237e37df2a10fa97d99a1598a021bf59d4ae62ffed4c0"
LICENSE_SHA256 = "da7eabb7bafdf7d3ae5e9f223aa5bdc1eece45ac569dc21b3b037520b4464768"


def test_manifest_records_ffmpeg_ffprobe_and_their_libraries_without_ffplay() -> None:
    assert set(recorded_checksums(MANIFEST)) == EXPECTED_BINARIES


def test_manifest_records_the_dated_url_the_checksums_and_the_source_code() -> None:
    manifest = read_manifest(MANIFEST)
    source = MANIFEST.read_text(encoding="utf-8")

    assert "/releases/download/autobuild-2026-10-31-12-59/" in manifest.url
    assert "latest" not in manifest.url
    assert manifest.archive_sha256 == ZIP_SHA256
    assert manifest.license_sha256 == LICENSE_SHA256
    assert "https://github.com/FFmpeg/FFmpeg/tree/7adfbe40dc" in source
    assert "GNU LGPL" in source


def test_locator_pins_the_build_of_the_manifest() -> None:
    assert read_manifest(MANIFEST).build_name == MANAGED_BUILD_NAME
    assert MANAGED_BUILD_NAME.startswith(BUILD_VERSION)


def test_obtained_build_is_ignored_and_the_manifest_is_versioned() -> None:
    def ignored(path: Path) -> bool:
        completed_process = subprocess.run(
            ["git", "check-ignore", "--quiet", str(path)],
            cwd=project_root(),
            check=False,
        )
        return completed_process.returncode == 0

    assert ignored(BUILD_DIRECTORY / "bin" / "ffmpeg.exe")
    assert ignored(BUILD_DIRECTORY / "LICENSE.txt")
    assert not ignored(MANIFEST)


@pytest.mark.network
def test_dated_url_still_gives_the_build_of_the_manifest(tmp_path: Path) -> None:
    manifest = read_manifest(MANIFEST)
    build_directory = tmp_path / MANAGED_BUILD_NAME

    acquire(manifest, build_directory, archive=None)

    verify_build(build_directory, manifest)
    verify_managed_build(
        build_directory,
        recorded_checksums(MANIFEST),
        ChecksumCache(tmp_path / "checksums.json"),
    )


@pytest.mark.windows
@pytest.mark.parametrize("program_name", ["ffmpeg.exe", "ffprobe.exe"])
def test_managed_program_starts_and_reports_its_version(program_name: str) -> None:
    completed_process = subprocess.run(
        [str(BUILD_DIRECTORY / "bin" / program_name), "-version"],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )

    assert completed_process.returncode == 0, completed_process.stderr
    program = program_name.removesuffix(".exe")
    assert completed_process.stdout.startswith(f"{program} version {BUILD_VERSION}")


@pytest.mark.windows
def test_locator_uses_the_managed_build_when_nothing_is_configured(
    tmp_path: Path,
) -> None:
    installation = FileSystemFfmpegLocator(
        configured_path=None,
        managed_build_directory=BUILD_DIRECTORY,
        manifest_file=MANIFEST,
        verification_cache_file=tmp_path / "ffmpeg-verification.json",
    ).locate()

    assert installation.source is FfmpegSource.MANAGED
    assert installation.ffmpeg_version.startswith(f"ffmpeg version {BUILD_VERSION}")


requires_obtained_build = pytest.mark.skipif(
    not BUILD_DIRECTORY.is_dir(),
    reason="the managed build was not obtained (scripts.acquire_ffmpeg)",
)


@requires_obtained_build
def test_obtained_build_has_exactly_the_files_of_the_manifest() -> None:
    verify_build(BUILD_DIRECTORY, read_manifest(MANIFEST))


@requires_obtained_build
def test_obtained_license_is_the_lgpl_of_the_build() -> None:
    license_text = (BUILD_DIRECTORY / "LICENSE.txt").read_text(encoding="utf-8")

    assert "GNU LESSER GENERAL PUBLIC LICENSE" in license_text
    assert "Version 3" in license_text
