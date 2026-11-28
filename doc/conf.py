"""Configuración de Sphinx para la documentación de ehangor.

La documentación es solo reStructuredText desde la instrucción 1.4.0 (§125 a
§131): no hay documentos Markdown en la raíz documental y MyST no forma parte
de la construcción. El material de terceros está fuera de ella, en
reference-material/ (ADR-0040), y se publica como archivos originales con el
rol :download:; sus avisos ya no se apartan de -W. Los fixtures de las
pruebas se construyen con esta misma configuración.
"""

import re

from sphinx.application import Sphinx

# Un bloque ```mermaid se dibuja con la directiva mermaid. La línea en blanco
# evita que MyST tome la cabecera --- de Mermaid (su configuración de tema) por
# opciones de la directiva: Mermaid la recibe tal cual, como en GitHub.
MERMAID_FENCE = re.compile(r"^```mermaid[ \t]*\n", re.MULTILINE)

project = "ehangor"
author = "Nestor Monroy"
copyright = "2026, Nestor Monroy"
language = "es"
root_doc = "index"
source_suffix = {".rst": "restructuredtext"}
exclude_patterns = ["_build", "**/*.json"]

extensions = ["sphinxcontrib.mermaid"]

# Versión fija de mermaid.js que el navegador carga para dibujar los diagramas.
mermaid_version = "11.4.1"

html_theme = "furo"
html_title = "ehangor"
html_show_sphinx = False
html_copy_source = False
html_theme_options = {"navigation_with_keys": True}


def _mermaid_fences_as_directives(
    _app: Sphinx, _docname: str, source: list[str]
) -> None:
    """Convierte cada bloque ```mermaid en la directiva {mermaid}."""
    source[0] = MERMAID_FENCE.sub("```{mermaid}\n\n", source[0])


def setup(app: Sphinx) -> None:
    """Instala la conversión de Mermaid."""
    app.connect("source-read", _mermaid_fences_as_directives)
