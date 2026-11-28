"""Ubicación de la build gestionada de ffmpeg y de su manifiesto (ADR-0039)."""

import subprocess
import sys
from pathlib import Path

import pytest

from ehangor.command_line.composition_root import (
    ffmpeg_manifest_file,
    managed_ffmpeg_directory,
    user_data_directory,
)
from ehangor.configuration import project_root

HOME = Path("/home/someone")


def test_linux_uses_xdg_data_home_when_it_is_absolute() -> None:
    data = user_data_directory({"XDG_DATA_HOME": "/data/someone"}, "linux", HOME)

    assert data == Path("/data/someone")


def test_linux_without_xdg_data_home_uses_local_share() -> None:
    assert user_data_directory({}, "linux", HOME) == HOME / ".local" / "share"


def test_relative_xdg_data_home_is_ignored() -> None:
    data = user_data_directory({"XDG_DATA_HOME": "relative/data"}, "linux", HOME)

    assert data == HOME / ".local" / "share"


def test_windows_uses_local_app_data() -> None:
    local_app_data = r"C:\Users\someone\AppData\Local"

    data = user_data_directory(
        {"LOCALAPPDATA": local_app_data, "XDG_DATA_HOME": "/ignored"}, "win32", HOME
    )

    assert data == Path(local_app_data)


def test_windows_without_local_app_data_uses_the_profile_folder() -> None:
    assert user_data_directory({}, "win32", HOME) == HOME / "AppData" / "Local"


def test_managed_directory_follows_the_user_data_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))

    expected_root = tmp_path / ("local" if sys.platform == "win32" else "data")
    assert managed_ffmpeg_directory() == expected_root / "ehangor" / "ffmpeg"


def test_default_managed_directory_resolves_outside_the_repository() -> None:
    resolved = managed_ffmpeg_directory().resolve()

    assert not resolved.is_relative_to(project_root().resolve())


def test_manifest_stays_versioned_in_the_repository() -> None:
    manifest = ffmpeg_manifest_file()
    tracked = subprocess.run(
        ["git", "ls-files", "--error-unmatch", str(manifest)],
        cwd=project_root(),
        capture_output=True,
        check=False,
    )

    assert manifest == project_root() / "third_party" / "ffmpeg" / "SOURCE.md"
    assert tracked.returncode == 0, tracked.stderr
