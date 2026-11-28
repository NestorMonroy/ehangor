"""Comparación estructural antes y después de convertir (compare_conversion.py).

La comparación debe dar equivalencia para una conversión sin pérdida, informar
cada diferencia de contenido, de estructura o de referencia (código 1) y
rehusar lo que no sabe interpretar (código 2), sin omitirlo en silencio
(1.3.0, §67, §68, §85 y §86).
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

MODULE = "tools.documentation.compare_conversion"
FIXTURES = Path(__file__).resolve().parents[1] / "requirements/fixtures"
SOURCE = """# Inicio

- **Estado:** revisado.

Ver [la sección](guide.md#detalles) y [la guía](guide.md).

```{toctree}
guide
```

## Pasos

1. Primero.
2. Segundo.

| Id | Texto |
|---|---|
| A-1 | Uno |

```python
print(1)
```
"""
GUIDE = "# Guía\n\n## Detalles\n\nTexto.\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def run(module: str, *arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", module, *arguments],
        capture_output=True,
        text=True,
        check=False,
        timeout=180,
    )


def compare(before: Path, after: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    return run(MODULE, "--root", str(before), "--compare-root", str(after), *extra)


@pytest.fixture
def roots(tmp_path: Path) -> tuple[Path, Path]:
    before = tmp_path / "before"
    write(before / "README.md", "# R\n")
    write(before / "docs/source/index.md", SOURCE)
    write(before / "docs/source/guide.md", GUIDE)
    after = tmp_path / "after"
    shutil.copytree(before, after)
    result = run("tools.documentation.convert_markdown", "--root", str(after))
    assert result.returncode == 0, result.stdout
    return before, after


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text("utf-8")
    assert old in text, (old, text)
    path.write_text(text.replace(old, new), "utf-8")


def test_a_lossless_conversion_is_equivalent(roots: tuple[Path, Path]) -> None:
    result = compare(*roots)

    assert result.returncode == 0, result.stdout
    assert "comparison: EQUIVALENT" in result.stdout
    assert "formats: {'.md->.rst': 2}" in result.stdout


def test_the_same_root_is_equivalent_to_itself(roots: tuple[Path, Path]) -> None:
    assert compare(roots[0], roots[0]).returncode == 0


@pytest.mark.parametrize(
    ("old", "new", "difference"),
    [
        ("2. Segundo.", "2. Otro.", "readers/lists"),
        ("2. Segundo.", "3. Segundo.", "readers/lists"),
        (":Estado: revisado.", ":Estado: aprobado.", "readers/fields"),
        ("   * - A-1\n     - Uno", "   * - A-2\n     - Uno", "readers/tables"),
        ("print(1)", "print(2)", "blocks replace"),
        ("   guide", "   other", "blocks replace"),
        (":doc:`la guía </guide>`", "la guía", "readers/references"),
        ("Pasos\n-----", "Pasos cambiados\n---------------", "readers/headings"),
    ],
)
def test_each_difference_is_reported(
    roots: tuple[Path, Path], old: str, new: str, difference: str
) -> None:
    edit(roots[1] / "docs/source/index.rst", old, new)

    result = compare(*roots)

    assert result.returncode == 1, result.stdout
    assert difference in result.stdout


def test_a_missing_document_is_a_difference(roots: tuple[Path, Path]) -> None:
    (roots[1] / "docs/source/guide.rst").unlink()
    edit(roots[1] / "docs/source/index.rst", ":ref:`la sección <guide-detalles>`", "x")
    edit(roots[1] / "docs/source/index.rst", ":doc:`la guía </guide>`", "y")

    result = compare(*roots)

    assert result.returncode == 1
    assert "guide: missing in the second root" in result.stdout


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        (
            "Pasos\n-----",
            "Pasos\n-----\n\n.. note:: Nota.",
            "docutils node note not compared",
        ),
        ("Pasos\n-----", "Pasos\n----", "Title underline too short"),
        ("<guide-detalles>", "<nope>", "undefined label nope"),
        ("Pasos\n-----", "Pasos\n-----\n\nTérmino\n   Definición.", "not compared"),
    ],
)
def test_what_cannot_be_interpreted_is_refused(
    roots: tuple[Path, Path], old: str, new: str, message: str
) -> None:
    edit(roots[1] / "docs/source/index.rst", old, new)

    result = compare(*roots)

    assert result.returncode == 2, result.stdout
    assert message in result.stdout
    assert "comparison: REFUSED (no verdict emitted)" in result.stdout


def test_an_accepted_difference_is_reported_apart_and_a_stale_one_fails(
    roots: tuple[Path, Path], tmp_path: Path
) -> None:
    edit(roots[1] / "docs/source/index.rst", ":Estado: revisado.", ":Estado: otro.")
    first = compare(*roots)
    found = [line for line in first.stdout.splitlines() if line.startswith("index:")]
    assert len(found) == 2  # el campo, en los lectores y en los bloques
    accept = tmp_path / "accept.json"
    accept.write_text(
        json.dumps(
            {"accepted": [{"difference": d, "reason": "prueba"} for d in found]}
        ),
        "utf-8",
    )
    evidence = tmp_path / "evidence.json"

    accepted = compare(*roots, "--accept", str(accept), "--json", str(evidence))
    edit(roots[1] / "docs/source/index.rst", ":Estado: otro.", ":Estado: revisado.")
    stale = compare(*roots, "--accept", str(accept))

    assert accepted.returncode == 0, accepted.stdout
    assert json.loads(evidence.read_text("utf-8"))["accepted"][0]["reason"] == "prueba"
    assert stale.returncode == 1
    assert "accepted difference not found" in stale.stdout


def test_the_requirements_fixture_is_equivalent_after_conversion(
    tmp_path: Path,
) -> None:
    after = tmp_path / "after"
    shutil.copytree(FIXTURES / "markdown", after)
    assert (
        run("tools.documentation.convert_markdown", "--root", str(after)).returncode
        == 0
    )
    evidence = tmp_path / "evidence.json"

    result = compare(FIXTURES / "markdown", after, "--json", str(evidence))

    assert result.returncode == 0, result.stdout
    data = json.loads(evidence.read_text("utf-8"))
    assert data["requirements_population"]["UC"] == 3
    assert data["formats"] == {".md->.rst": 17}


def test_a_step_changed_in_the_converted_fixture_is_a_requirements_difference(
    tmp_path: Path,
) -> None:
    after = tmp_path / "after"
    shutil.copytree(FIXTURES / "markdown", after)
    assert (
        run("tools.documentation.convert_markdown", "--root", str(after)).returncode
        == 0
    )
    spec = next((after / "docs/source/requirements/use-cases").glob("uc-01-*.rst"))
    edit(spec, "``[estado: defecto]``", "``[estado: parcial]``")

    result = compare(FIXTURES / "markdown", after)

    assert result.returncode == 1
    assert "requirements/use_cases[0]/flows[3][1]" in result.stdout
