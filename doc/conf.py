"""Configuración de Sphinx para la documentación de ehangor.

La documentación es solo reStructuredText desde la instrucción 1.4.0 (§125 a
§131): no hay documentos Markdown en la raíz documental y MyST no forma parte
de la construcción. El material de terceros está fuera de ella, en
reference-material/ (ADR-0040), y se publica como archivos originales con el
rol :download:; sus avisos ya no se apartan de -W. Los fixtures de las
pruebas se construyen con esta misma configuración.

Los diagramas son PlantUML prerenderizado (SVG versionado junto a su fuente,
DN-08) citado con figure: no hay extensión de diagramas. Mermaid se retiró en
la instrucción 1.4.0 (§139): una directiva mermaid hace fallar la construcción.
"""

project = "ehangor"
author = "Nestor Monroy"
copyright = "2026, Nestor Monroy"
language = "es"
root_doc = "index"
source_suffix = {".rst": "restructuredtext"}
exclude_patterns = ["_build", "**/*.json"]

extensions: list[str] = []

html_theme = "furo"
html_title = "ehangor"
html_show_sphinx = False
html_copy_source = False
html_theme_options = {"navigation_with_keys": True}
