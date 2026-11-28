"""Control de frescura de diagramas PlantUML sin Java (DN-08).

Cada prueba crea una raíz documental en una carpeta temporal y ejecuta el
control como lo ejecutaría la verificación `docs`, con su código de salida.
Ninguna necesita Java: la ruta de búsqueda del proceso se vacía para probarlo.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
FIXTURES = Path(__file__).parent / "fixtures"


def run(root: Path, *, path: str | None = None) -> subprocess.CompletedProcess[str]:
    environment = (
        None
        if path is None
        else {"PATH": path, "SYSTEMROOT": os.environ.get("SYSTEMROOT", "")}
    )
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "tools.documentation.diagrams.check_diagrams",
            "--root",
            str(root),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        env=environment,
    )


def documentation(tmp_path: Path) -> Path:
    root = tmp_path / "doc"
    shutil.copytree(FIXTURES / "valid", root / "models")
    (root / "index.rst").write_text("Índice\n======\n", "utf-8")
    return root


def test_fresh_diagram_passes_without_java_on_the_path(tmp_path: Path) -> None:
    result = run(documentation(tmp_path), path="")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "1 PlantUML source(s), 0 file(s) with problems" in result.stdout


def test_root_without_plantuml_sources_passes_and_says_so(tmp_path: Path) -> None:
    root = tmp_path / "doc"
    root.mkdir()
    (root / "index.rst").write_text("Índice\n======\n", "utf-8")
    result = run(root)
    assert result.returncode == 0
    assert "0 PlantUML source(s)" in result.stdout


def test_missing_root_gives_no_verdict(tmp_path: Path) -> None:
    result = run(tmp_path / "absent")
    assert result.returncode == 2
    assert "is not a folder" in result.stderr


def test_missing_svg_fails(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    (root / "models" / "job-queue.svg").unlink()
    result = run(root)
    assert result.returncode == 1
    assert "models/job-queue.puml: job-queue.svg is missing" in result.stdout


def test_stale_svg_fails(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    source = root / "models" / "job-queue.puml"
    source.write_text(source.read_text("utf-8").replace("class Queue", "class Line"))
    result = run(root)
    assert result.returncode == 1
    assert "stale SVG" in result.stdout


def test_error_image_in_place_of_the_svg_fails(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    shutil.copyfile(
        FIXTURES / "error-images" / "graphviz-crash.svg",
        root / "models" / "job-queue.svg",
    )
    result = run(root)
    assert result.returncode == 1
    assert "PlantUML error image: 'An error has occurred'" in result.stdout


def test_orphan_plantuml_svg_fails(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    shutil.copyfile(root / "models" / "job-queue.svg", root / "models" / "old.svg")
    result = run(root)
    assert result.returncode == 1
    assert "models/old.svg: PlantUML SVG without its .puml source" in result.stdout


def test_build_output_copies_are_not_examined(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    images = root / "_build" / "html" / "_images"
    images.mkdir(parents=True)
    shutil.copyfile(root / "models" / "job-queue.svg", images / "job-queue.svg")
    assert run(root).returncode == 0


def test_svg_that_is_not_plantuml_is_ignored(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    (root / "logo.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
    assert run(root).returncode == 0


def test_every_problem_is_listed_and_output_is_deterministic(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    shutil.copytree(root / "models", root / "more")
    (root / "models" / "job-queue.svg").unlink()
    (root / "more" / "job-queue.svg").write_text("not xml")
    first, second = run(root), run(root)
    assert first.returncode == second.returncode == 1
    assert first.stdout == second.stdout
    assert "models/job-queue.puml" in first.stdout
    assert "more/job-queue.puml" in first.stdout
    assert "2 file(s) with problems" in first.stdout


def test_control_does_not_change_any_file(tmp_path: Path) -> None:
    root = documentation(tmp_path)
    before = {path: path.read_bytes() for path in root.rglob("*") if path.is_file()}
    run(root)
    after = {path: path.read_bytes() for path in root.rglob("*") if path.is_file()}
    assert after == before
