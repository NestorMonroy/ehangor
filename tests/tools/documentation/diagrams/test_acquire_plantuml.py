"""Obtención y verificación del JAR fijado de PlantUML (DN-08).

Las pruebas usan un JAR de mentira y un SHA-256 calculado al momento; la
única que descarga el JAR real de la URL fijada lleva el marcador `network`.
"""

import hashlib
import subprocess
import sys
from pathlib import Path

import pytest

from tools.documentation.diagrams.acquire_plantuml import (
    VerificationError,
    acquire,
)
from tools.documentation.diagrams.plantuml import PLANTUML, sha256_of

ROOT = Path(__file__).resolve().parents[4]
CONTENT = b"PK\x03\x04 a jar"
EXPECTED = hashlib.sha256(CONTENT).hexdigest()


def candidate(tmp_path: Path, content: bytes = CONTENT) -> Path:
    path = tmp_path / "candidate.jar"
    path.write_bytes(content)
    return path


def test_matching_file_is_installed(tmp_path: Path) -> None:
    target = tmp_path / "cache" / "plantuml.jar"
    result = acquire(target, candidate(tmp_path), "unused://", EXPECTED)
    assert "installed" in result
    assert target.read_bytes() == CONTENT


def test_second_run_verifies_and_does_not_install_again(tmp_path: Path) -> None:
    target = tmp_path / "cache" / "plantuml.jar"
    acquire(target, candidate(tmp_path), "unused://", EXPECTED)
    before = target.stat().st_mtime_ns
    result = acquire(target, None, "unused://", EXPECTED)
    assert "already present and verified" in result
    assert target.stat().st_mtime_ns == before


def test_file_with_another_checksum_is_refused_and_nothing_is_left(
    tmp_path: Path,
) -> None:
    target = tmp_path / "cache" / "plantuml.jar"
    with pytest.raises(VerificationError):
        acquire(target, candidate(tmp_path, b"other"), "unused://", EXPECTED)
    assert not target.exists()


def test_damaged_installed_jar_is_replaced(tmp_path: Path) -> None:
    target = tmp_path / "cache" / "plantuml.jar"
    target.parent.mkdir()
    target.write_bytes(b"damaged")
    acquire(target, candidate(tmp_path), "unused://", EXPECTED)
    assert sha256_of(target) == EXPECTED


def run(*options: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "tools.documentation.diagrams.acquire_plantuml",
            *options,
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_command_refuses_a_jar_that_is_not_the_pinned_one(tmp_path: Path) -> None:
    target = tmp_path / "plantuml.jar"
    result = run("--from-file", str(candidate(tmp_path)), "--target", str(target))
    assert result.returncode == 1
    assert PLANTUML.sha256 in result.stderr
    assert not target.exists()


def test_command_reports_an_unreadable_file(tmp_path: Path) -> None:
    result = run(
        "--from-file", str(tmp_path / "absent.jar"), "--target", str(tmp_path / "j")
    )
    assert result.returncode == 2


@pytest.mark.network
def test_pinned_url_gives_the_pinned_jar(tmp_path: Path) -> None:
    target = tmp_path / "plantuml.jar"
    result = run("--target", str(target))
    assert result.returncode == 0, result.stderr
    assert sha256_of(target) == PLANTUML.sha256
