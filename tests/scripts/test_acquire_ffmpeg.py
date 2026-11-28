"""scripts/acquire_ffmpeg.py con un zip y un manifiesto ficticios (ADR-0038).

El manifiesto ficticio queda en <tmp>/third_party/ffmpeg, como el versionado,
y la build se instala aparte, en <tmp>/third_party/installed (ADR-0039).
"""

import hashlib
import zipfile
from collections.abc import Mapping
from pathlib import Path

import pytest

from ehangor.configuration import project_root
from ehangor.ffmpeg_discovery.file_system_ffmpeg_locator import MANAGED_BUILD_NAME
from scripts.acquire_ffmpeg import EXIT_MISMATCH, EXIT_UNREADABLE, main

ARCHIVE_ROOT = "ffmpeg-test-build"
BIN_FILES = {
    "ffmpeg.exe": b"MZ fake ffmpeg",
    "ffprobe.exe": b"MZ fake ffprobe",
    "avcodec-63.dll": b"MZ fake library",
}
LICENSE = b"GNU LESSER GENERAL PUBLIC LICENSE\nVersion 3\n"
# Archivos del zip que el manifiesto no registra y no se deben extraer.
EXTRA_FILES = {"bin/ffplay.exe": b"MZ fake ffplay", "doc/ffmpeg.html": b"<html>"}


def sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def write_archive(path: Path, bin_files: Mapping[str, bytes] = BIN_FILES) -> Path:
    with zipfile.ZipFile(path, "w") as archive:
        for name, content in bin_files.items():
            archive.writestr(f"{ARCHIVE_ROOT}/bin/{name}", content)
        for name, content in EXTRA_FILES.items():
            archive.writestr(f"{ARCHIVE_ROOT}/{name}", content)
        archive.writestr(f"{ARCHIVE_ROOT}/LICENSE.txt", LICENSE)
    return path


def write_manifest(
    directory: Path,
    archive: Path,
    *,
    build_name: str = MANAGED_BUILD_NAME,
    recorded_bin_files: Mapping[str, bytes] = BIN_FILES,
    omit_row: str | None = None,
) -> None:
    rows = {
        "Nombre de la build": f"`{build_name}`",
        "URL": "http://127.0.0.1:9/never-used.zip",
        "SHA-256 del zip": f"`{sha256(archive.read_bytes())}`",
        "Carpeta raíz del zip": f"`{ARCHIVE_ROOT}`",
        "SHA-256 de LICENSE.txt": f"`{sha256(LICENSE)}`",
    }
    data = "\n".join(
        f"| {label} | {value} |" for label, value in rows.items() if label != omit_row
    )
    checksums = "\n".join(
        f"| `{name}` | `{sha256(content)}` |"
        for name, content in recorded_bin_files.items()
    )
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "SOURCE.md").write_text(
        f"# Manifiesto\n\n| Dato | Valor |\n|---|---|\n{data}\n\n"
        f"| Archivo de `bin/` | SHA-256 |\n|---|---|\n{checksums}\n",
        encoding="utf-8",
    )


@pytest.fixture
def archive(tmp_path: Path) -> Path:
    return write_archive(tmp_path / "build.zip")


@pytest.fixture
def directory(tmp_path: Path, archive: Path) -> Path:
    managed = tmp_path / "third_party" / "ffmpeg"
    write_manifest(managed, archive)
    return managed


def installation(directory: Path) -> Path:
    """Carpeta de instalación de las pruebas, aparte del manifiesto."""
    return directory.parent / "installed"


def installed_build(directory: Path) -> Path:
    return installation(directory) / MANAGED_BUILD_NAME


def run(directory: Path, archive: Path) -> int:
    return main(
        [
            "--manifest",
            str(directory / "SOURCE.md"),
            "--directory",
            str(installation(directory)),
            "--archive",
            str(archive),
        ]
    )


def test_build_is_installed_with_only_the_manifest_files(
    directory: Path, archive: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    exit_code = run(directory, archive)

    build = installed_build(directory)
    assert exit_code == 0
    assert "installed" in capsys.readouterr().out
    installed = {
        path.relative_to(build).as_posix()
        for path in build.rglob("*")
        if path.is_file()
    }
    assert installed == {f"bin/{name}" for name in BIN_FILES} | {"LICENSE.txt"}
    assert (build / "bin" / "ffmpeg.exe").read_bytes() == BIN_FILES["ffmpeg.exe"]


def test_second_run_verifies_and_does_not_reinstall(
    directory: Path, archive: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    run(directory, archive)
    capsys.readouterr()
    archive.unlink()

    exit_code = run(directory, archive)

    assert exit_code == 0
    assert "already present and verified" in capsys.readouterr().out


def test_archive_with_another_checksum_is_rejected_and_nothing_is_installed(
    directory: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    other = write_archive(
        tmp_path / "other.zip", {**BIN_FILES, "ffmpeg.exe": b"MZ other ffmpeg"}
    )

    exit_code = run(directory, other)

    assert exit_code == EXIT_MISMATCH
    assert "does not match the SHA-256" in capsys.readouterr().err
    assert not installed_build(directory).exists()


def test_file_that_differs_from_the_manifest_is_rejected(
    tmp_path: Path, archive: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    managed = tmp_path / "managed"
    write_manifest(
        managed,
        archive,
        recorded_bin_files={**BIN_FILES, "avcodec-63.dll": b"MZ expected library"},
    )

    exit_code = run(managed, archive)

    assert exit_code == EXIT_MISMATCH
    assert "bin/avcodec-63.dll does not match" in capsys.readouterr().err
    assert not installed_build(managed).exists()


def test_file_of_the_manifest_missing_from_the_archive_is_rejected(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    incomplete = write_archive(
        tmp_path / "incomplete.zip",
        {name: content for name, content in BIN_FILES.items() if name != "ffprobe.exe"},
    )
    managed = tmp_path / "managed"
    write_manifest(managed, incomplete)

    exit_code = run(managed, incomplete)

    assert exit_code == EXIT_MISMATCH
    assert "bin/ffprobe.exe is not in incomplete.zip" in capsys.readouterr().err


def test_damaged_installed_build_is_replaced(directory: Path, archive: Path) -> None:
    run(directory, archive)
    library = installed_build(directory) / "bin" / "avcodec-63.dll"
    library.write_bytes(b"MZ damaged")

    exit_code = run(directory, archive)

    assert exit_code == 0
    assert library.read_bytes() == BIN_FILES["avcodec-63.dll"]


def test_installed_build_with_a_file_outside_the_manifest_is_replaced(
    directory: Path, archive: Path
) -> None:
    run(directory, archive)
    stray = installed_build(directory) / "bin" / "ffplay.exe"
    stray.write_bytes(b"MZ stray")

    exit_code = run(directory, archive)

    assert exit_code == 0
    assert not stray.exists()


def test_incomplete_manifest_is_reported(
    tmp_path: Path, archive: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    managed = tmp_path / "managed"
    write_manifest(managed, archive, omit_row="SHA-256 del zip")

    exit_code = run(managed, archive)

    assert exit_code == EXIT_UNREADABLE
    assert "'SHA-256 del zip'" in capsys.readouterr().err


def test_manifest_of_another_build_is_reported(
    tmp_path: Path, archive: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    managed = tmp_path / "managed"
    write_manifest(managed, archive, build_name="n0.0-other-build")

    exit_code = run(managed, archive)

    assert exit_code == EXIT_UNREADABLE
    assert MANAGED_BUILD_NAME in capsys.readouterr().err


def test_missing_manifest_is_reported(
    tmp_path: Path, archive: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    exit_code = run(tmp_path / "empty", archive)

    assert exit_code == EXIT_UNREADABLE
    assert "SOURCE.md" in capsys.readouterr().err


def test_file_that_is_not_a_zip_is_reported(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    not_a_zip = tmp_path / "build.zip"
    not_a_zip.write_bytes(b"not a zip")
    managed = tmp_path / "managed"
    write_manifest(managed, not_a_zip)

    exit_code = run(managed, not_a_zip)

    assert exit_code == EXIT_UNREADABLE
    assert capsys.readouterr().err.startswith("error:")


def test_url_that_does_not_answer_is_reported_without_leaving_a_build(
    directory: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # El manifiesto ficticio apunta a 127.0.0.1:9, donde nada escucha.
    exit_code = main(
        [
            "--manifest",
            str(directory / "SOURCE.md"),
            "--directory",
            str(installation(directory)),
        ]
    )

    assert exit_code == EXIT_UNREADABLE
    assert capsys.readouterr().err.startswith("error:")
    assert not installed_build(directory).exists()


def test_second_run_from_another_link_to_the_same_folder_does_not_reinstall(
    directory: Path, archive: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    run(directory, archive)
    capsys.readouterr()
    link = tmp_path / "link-to-installed"
    link.symlink_to(installation(directory), target_is_directory=True)

    exit_code = main(
        ["--manifest", str(directory / "SOURCE.md"), "--directory", str(link)]
    )

    assert exit_code == 0
    assert "already present and verified" in capsys.readouterr().out


def test_folder_inside_the_repository_is_rejected_before_writing(
    directory: Path, archive: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    inside = project_root() / "third_party" / "ffmpeg-location-test"

    exit_code = main(
        [
            "--manifest",
            str(directory / "SOURCE.md"),
            "--directory",
            str(inside),
            "--archive",
            str(archive),
        ]
    )

    assert exit_code == EXIT_UNREADABLE
    assert "inside the repository" in capsys.readouterr().err
    assert not inside.exists()


def test_link_that_resolves_into_the_repository_is_rejected(
    directory: Path, archive: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    link = tmp_path / "looks-outside"
    link.symlink_to(project_root(), target_is_directory=True)

    exit_code = main(
        [
            "--manifest",
            str(directory / "SOURCE.md"),
            "--directory",
            str(link / "ffmpeg-location-test"),
            "--archive",
            str(archive),
        ]
    )

    assert exit_code == EXIT_UNREADABLE
    assert "inside the repository" in capsys.readouterr().err
    assert not (project_root() / "ffmpeg-location-test").exists()


def test_build_in_the_previous_location_is_reported_and_kept(
    directory: Path, archive: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    previous = directory / MANAGED_BUILD_NAME / "bin" / "ffmpeg.exe"
    previous.parent.mkdir(parents=True)
    previous.write_bytes(BIN_FILES["ffmpeg.exe"])

    exit_code = run(directory, archive)

    assert exit_code == 0
    assert "previous location" in capsys.readouterr().err
    assert previous.exists()
    assert (installed_build(directory) / "bin" / "ffmpeg.exe").exists()


def test_no_notice_without_a_build_in_the_previous_location(
    directory: Path, archive: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    exit_code = run(directory, archive)

    assert exit_code == 0
    assert capsys.readouterr().err == ""
