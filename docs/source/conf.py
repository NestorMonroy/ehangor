"""Configuración de Sphinx para la documentación de ehangor.

Los documentos son Markdown (MyST). Las anclas de los encabezados se generan
con la misma función que usa tools/requirements/check_requirements_model.py, la de
GitHub, para que un enlace válido en el repositorio también lo sea en el sitio.
Los enlaces rotos del material de terceros (knowledge-base/references/) se
informan sin hacer fallar la construcción, con la misma regla que ese
verificador: ese material no se modifica.
"""

import logging
import re
import sys
from pathlib import Path

from sphinx.application import Sphinx
from sphinx.util import logging as sphinx_logging

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))


THIRD_PARTY_DIRECTORY = "knowledge-base/references/"
# Un bloque ```mermaid se dibuja con la directiva mermaid. La línea en blanco
# evita que MyST tome la cabecera --- de Mermaid (su configuración de tema) por
# opciones de la directiva: Mermaid la recibe tal cual, como en GitHub.
MERMAID_FENCE = re.compile(r"^```mermaid[ \t]*\n", re.MULTILINE)

project = "ehangor"
author = "Nestor Monroy"
copyright = "2026, Nestor Monroy"
language = "es"
root_doc = "index"
source_suffix = {".md": "markdown"}
exclude_patterns = ["**/*.json"]

extensions = ["myst_parser", "sphinxcontrib.mermaid"]

myst_heading_anchors = 6
myst_heading_slug_func = "tools.requirements.check_requirements_model.github_anchor"
myst_enable_extensions = ["colon_fence"]
# Versión fija de mermaid.js que el navegador carga para dibujar los diagramas.
mermaid_version = "11.4.1"

html_theme = "furo"
html_title = "ehangor"
html_show_sphinx = False
html_copy_source = False
html_theme_options = {"navigation_with_keys": True}


class ThirdPartyWarningFilter(logging.Filter):
    """Aparta los avisos de documentos de terceros y los cuenta."""

    def __init__(self) -> None:
        """Empieza sin avisos apartados."""
        super().__init__()
        self.count = 0

    def filter(self, record: logging.LogRecord) -> bool:
        """False para un aviso cuya ubicación está en el material de terceros.

        Se ejecuta antes que los filtros de Sphinx, así que el aviso tampoco se
        cuenta para -W; la ubicación aún no está traducida a texto.
        """
        location = _location_text(getattr(record, "location", None))
        if record.levelno == logging.WARNING and THIRD_PARTY_DIRECTORY in location:
            self.count += 1
            return False
        return True


def _location_text(location: object) -> str:
    """Documento o archivo de una ubicación de Sphinx sin traducir."""
    if isinstance(location, tuple):
        return str(location[0])
    source = getattr(location, "source", None)
    if source:
        return str(source)
    return str(location or "")


THIRD_PARTY_WARNINGS = ThirdPartyWarningFilter()


def _report_third_party_warnings(_app: Sphinx, exception: Exception | None) -> None:
    """Informa al final cuántos avisos de terceros se apartaron."""
    if exception is None:
        sphinx_logging.getLogger(__name__).info(
            "third-party warnings (not modified, not failing): %d",
            THIRD_PARTY_WARNINGS.count,
        )


def _mermaid_fences_as_directives(
    _app: Sphinx, _docname: str, source: list[str]
) -> None:
    """Convierte cada bloque ```mermaid en la directiva {mermaid}."""
    source[0] = MERMAID_FENCE.sub("```{mermaid}\n\n", source[0])


def setup(app: Sphinx) -> None:
    """Instala el filtro de avisos de terceros y la conversión de Mermaid."""
    for handler in logging.getLogger("sphinx").handlers:
        # Primero: antes de que Sphinx cuente el aviso.
        handler.filters.insert(0, THIRD_PARTY_WARNINGS)
    app.connect("source-read", _mermaid_fences_as_directives)
    app.connect("build-finished", _report_third_party_warnings)
