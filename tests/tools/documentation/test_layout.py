"""La raíz documental es una sola constante y existe en el repositorio (§91)."""

from pathlib import Path

from tools.documentation.layout import DOCUMENTATION_ROOT, THIRD_PARTY_MATERIAL

ROOT = Path(__file__).resolve().parents[3]


def test_the_documentation_root_holds_the_sphinx_configuration() -> None:
    assert (ROOT / DOCUMENTATION_ROOT / "conf.py").is_file()
    assert (ROOT / DOCUMENTATION_ROOT / "index.rst").is_file()


def test_third_party_material_is_inside_the_documentation_root() -> None:
    assert not THIRD_PARTY_MATERIAL.is_absolute()
    assert (ROOT / DOCUMENTATION_ROOT / THIRD_PARTY_MATERIAL).is_dir()
