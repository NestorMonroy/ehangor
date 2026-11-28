"""La raíz documental es una sola constante y existe en el repositorio (§91).

El material de terceros está fuera de ella desde la 1.4.0 (ADR-0040).
"""

from pathlib import Path

from tools.documentation.layout import DOCUMENTATION_ROOT, REFERENCE_MATERIAL

ROOT = Path(__file__).resolve().parents[3]


def test_the_documentation_root_holds_the_sphinx_configuration() -> None:
    assert (ROOT / DOCUMENTATION_ROOT / "conf.py").is_file()
    assert (ROOT / DOCUMENTATION_ROOT / "index.rst").is_file()


def test_reference_material_is_outside_the_documentation_root() -> None:
    assert not REFERENCE_MATERIAL.is_absolute()
    assert (ROOT / REFERENCE_MATERIAL).is_dir()
    assert not REFERENCE_MATERIAL.is_relative_to(DOCUMENTATION_ROOT)
