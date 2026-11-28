"""Renderizado de fuentes PlantUML a SVG sellados (DN-08).

Las pruebas que generan de verdad necesitan Java, el JAR fijado en
`managed_jar()` (o `PLANTUML_JAR`) y Graphviz; si falta alguno se omiten con
el motivo. El JAR se obtiene con
`uv run python -m tools.documentation.diagrams.acquire_plantuml`. Las
pruebas de un `dot` que falla usan un guion de shell y se omiten en Windows.
"""

import contextlib
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tools.documentation.diagrams.plantuml import (
    PLANTUML,
    diagram_problems,
    inspect_svg,
    managed_jar,
    sha256_of,
)

ROOT = Path(__file__).resolve().parents[4]
FIXTURES = Path(__file__).parent / "fixtures"
JAR = managed_jar()
MISSING = [
    reason
    for reason, absent in (
        ("java is not on PATH", shutil.which("java") is None),
        ("Graphviz dot is not on PATH", shutil.which("dot") is None),
        (f"the pinned PlantUML JAR is not at {JAR}", not JAR.is_file()),
    )
    if absent
]
needs_plantuml = pytest.mark.skipif(bool(MISSING), reason="; ".join(MISSING))
needs_posix_shell = pytest.mark.skipif(
    sys.platform == "win32", reason="the failing dot is a POSIX shell script"
)
FAILING_DOT = """#!/bin/sh
if [ "$1" = "-V" ]; then echo "dot - graphviz version 2.43.0 (0)" >&2; exit 0; fi
cat >/dev/null
exit 1
"""


def run(*options: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "tools.documentation.diagrams.render_diagrams",
            *options,
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def documentation(tmp_path: Path, *, with_svg: bool = False) -> Path:
    root = tmp_path / "doc"
    root.mkdir()
    shutil.copyfile(FIXTURES / "valid" / "job-queue.puml", root / "job-queue.puml")
    if with_svg:
        shutil.copyfile(FIXTURES / "valid" / "job-queue.svg", root / "job-queue.svg")
    return root


def failing_dot(tmp_path: Path) -> Path:
    dot = tmp_path / "bin" / "dot"
    dot.parent.mkdir()
    dot.write_text(FAILING_DOT)
    dot.chmod(0o755)
    return dot


@needs_plantuml
def test_render_produces_a_valid_stamped_svg(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    result = run("--root", str(root))
    assert result.returncode == 0, result.stderr
    assert diagram_problems(root / "job-queue.puml") == []
    stamp = inspect_svg((root / "job-queue.svg").read_bytes()).stamp
    assert stamp is not None
    assert stamp["jar-sha256"] == PLANTUML.sha256


@needs_plantuml
def test_render_is_deterministic_in_the_same_environment(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    assert run("--root", str(root)).returncode == 0
    first = (root / "job-queue.svg").read_bytes()
    assert run("--root", str(root), "--force").returncode == 0
    assert (root / "job-queue.svg").read_bytes() == first


@needs_plantuml
def test_up_to_date_svg_is_not_rendered_again(tmp_path: Path) -> None:
    root = documentation(tmp_path, with_svg=True)
    before = (root / "job-queue.svg").stat().st_mtime_ns
    result = run("--root", str(root), "--jar", str(tmp_path / "absent.jar"))
    assert result.returncode == 0
    assert "up to date" in result.stdout
    assert (root / "job-queue.svg").stat().st_mtime_ns == before


@needs_plantuml
def test_syntax_error_leaves_no_svg(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    (root / "job-queue.puml").write_text(
        "@startuml\nclass A\nA -->> ??? B {\n@enduml\n"
    )
    result = run("--root", str(root))
    assert result.returncode == 1
    assert "PlantUML exited with" in result.stderr
    assert not (root / "job-queue.svg").exists()


@needs_plantuml
@needs_posix_shell
def test_graphviz_crash_is_rejected_and_keeps_the_previous_svg(
    tmp_path: Path,
) -> None:
    root = documentation(tmp_path, with_svg=True)
    previous = (root / "job-queue.svg").read_bytes()
    dot = failing_dot(tmp_path)
    result = run("--root", str(root), "--force", "--dot", str(dot))
    assert result.returncode == 1
    assert (root / "job-queue.svg").read_bytes() == previous


@needs_plantuml
@needs_posix_shell
def test_error_image_is_rejected_even_if_plantuml_exits_with_zero(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # PlantUML 1.2022.12 sin Graphviz escribe la imagen de error con código 0;
    # aquí se anula el código de salida para comprobar la segunda defensa.
    from tools.documentation.diagrams import render_diagrams

    def exit_code_ignored(*arguments: object, **options: object) -> None:
        with contextlib.suppress(render_diagrams.InvalidError):
            original(*arguments, **options)  # type: ignore[arg-type]

    original = render_diagrams.run_plantuml
    monkeypatch.setattr(render_diagrams, "run_plantuml", exit_code_ignored)
    root = documentation(tmp_path)
    tools = render_diagrams.toolchain(JAR, str(failing_dot(tmp_path)), True)
    with pytest.raises(render_diagrams.InvalidError, match="error image"):
        render_diagrams.render([root / "job-queue.puml"], tools)
    assert not (root / "job-queue.svg").exists()


@needs_plantuml
def test_graphviz_that_cannot_run_is_reported(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    result = run("--root", str(root), "--dot", str(tmp_path / "absent-dot"))
    assert result.returncode == 2
    assert "Graphviz dot cannot run" in result.stderr
    assert not (root / "job-queue.svg").exists()


def test_missing_jar_is_reported_before_rendering(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    result = run("--root", str(root), "--jar", str(tmp_path / "absent.jar"))
    assert result.returncode == 2
    assert "acquire_plantuml" in result.stderr


def test_jar_that_is_not_the_pinned_one_is_refused(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    other = tmp_path / "other.jar"
    other.write_bytes(b"PK\x03\x04 not plantuml")
    if shutil.which("java") is None:
        pytest.skip("java is not on PATH")
    result = run("--root", str(root), "--jar", str(other))
    assert result.returncode == 1
    assert f"is not PlantUML {PLANTUML.version}" in result.stderr
    assert sha256_of(other) in result.stderr


def test_source_outside_the_contract_is_refused_without_java(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    (root / "job-queue.puml").write_text("@startuml named\nclass A\n@enduml\n")
    result = run("--root", str(root), "--jar", str(tmp_path / "absent.jar"))
    assert result.returncode == 1
    assert "must not name" in result.stderr


def test_root_without_sources_has_nothing_to_render(tmp_path: Path) -> None:
    result = run("--root", str(tmp_path))
    assert result.returncode == 0
    assert "up to date" in result.stdout
