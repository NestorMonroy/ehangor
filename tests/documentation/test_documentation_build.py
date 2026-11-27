"""La verificación `docs` detecta los errores de la documentación (§52 y §53).

Cada prueba construye una documentación mínima en una carpeta temporal con la
configuración real (`docs/source/conf.py`) y el mismo comando que ejecuta
`tools/verification/run_checks.py`, y comprueba su código de salida.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from tools.documentation.layout import DOCUMENTATION_ROOT
from tools.verification import run_checks

ROOT = Path(__file__).resolve().parents[2]

pytestmark = pytest.mark.skipif(
    shutil.which("sphinx-build") is None, reason="needs sphinx-build"
)


def build(
    tmp_path: Path, documents: dict[str, str], documentation: Path = DOCUMENTATION_ROOT
) -> subprocess.CompletedProcess[str]:
    """Construye una documentación con los documentos dados y la configuración real."""
    source = tmp_path / documentation
    source.mkdir(parents=True)
    shutil.copy(ROOT / DOCUMENTATION_ROOT / "conf.py", source / "conf.py")
    command = [
        documentation.as_posix() if part == DOCUMENTATION_ROOT.as_posix() else part
        for part in run_checks.DOCS_COMMAND
    ]
    for name, text in documents.items():
        path = source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    environment = os.environ | {"PYTHONPATH": str(ROOT)}
    return subprocess.run(
        command,
        cwd=tmp_path,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
        timeout=300,
    )


INDEX = "# Inicio\n\n[Otra](other.md#sección-uno)\n\n```{toctree}\nother\n```\n"
OTHER = "# Otra\n\n## Sección uno\n\nTexto.\n"


def test_a_coherent_documentation_builds() -> None:
    assert "docs" in dict(run_checks.CHECKS)


@pytest.mark.parametrize("documentation", [DOCUMENTATION_ROOT, Path("doc")])
def test_a_valid_link_and_anchor_build(tmp_path: Path, documentation: Path) -> None:
    result = build(tmp_path, {"index.md": INDEX, "other.md": OTHER}, documentation)

    assert result.returncode == 0, result.stdout + result.stderr
    assert (tmp_path / "docs/build/html/other.html").is_file()


def test_the_build_command_uses_the_single_documentation_root() -> None:
    assert DOCUMENTATION_ROOT.as_posix() in run_checks.DOCS_COMMAND


def test_a_missing_document_in_a_toctree_fails(tmp_path: Path) -> None:
    index = INDEX.replace("other\n```", "other\nmissing\n```")

    result = build(tmp_path, {"index.md": index, "other.md": OTHER})

    assert result.returncode != 0
    assert "nonexisting document" in result.stderr


def test_a_broken_anchor_fails(tmp_path: Path) -> None:
    index = INDEX.replace("#sección-uno", "#sección-dos")

    result = build(tmp_path, {"index.md": index, "other.md": OTHER})

    assert result.returncode != 0
    assert "sección-dos" in result.stderr


def test_a_document_outside_every_toctree_fails(tmp_path: Path) -> None:
    result = build(
        tmp_path, {"index.md": INDEX, "other.md": OTHER, "orphan.md": "# Huérfano\n"}
    )

    assert result.returncode != 0
    assert "isn't included in any toctree" in result.stderr


def test_a_broken_link_in_third_party_material_does_not_fail(tmp_path: Path) -> None:
    index = INDEX.replace("other\n```", "other\nknowledge-base/references/guide\n```")
    guide = "# Guía\n\n[Falta](missing.md)\n"

    result = build(
        tmp_path,
        {
            "index.md": index,
            "other.md": OTHER,
            "knowledge-base/references/guide.md": guide,
        },
    )

    assert result.returncode == 0, result.stdout + result.stderr


def test_a_broken_link_in_own_material_fails(tmp_path: Path) -> None:
    index = INDEX.replace("[Otra](other.md#sección-uno)", "[Falta](missing.md)")

    result = build(tmp_path, {"index.md": index, "other.md": OTHER})

    assert result.returncode != 0
    assert "missing.md" in result.stderr


def test_a_mermaid_fence_with_its_configuration_header_builds(tmp_path: Path) -> None:
    diagram = (
        "# Diagrama\n\n```mermaid\n---\nconfig:\n  theme: base\n---\n"
        "flowchart LR\n    A --> B\n```\n"
    )
    index = INDEX.replace("other\n```", "other\ndiagram\n```")

    result = build(
        tmp_path, {"index.md": index, "other.md": OTHER, "diagram.md": diagram}
    )

    assert result.returncode == 0, result.stdout + result.stderr
