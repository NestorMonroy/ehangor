"""Raíz documental que examinan los verificadores propios.

Es la única constante que fija dónde está la documentación: los verificadores
(`tools/requirements/check_requirements_model.py`,
`tools/governance/check_compliance.py`,
`tools/documentation/document_disposition.py`) la usan como valor por defecto
de su opción `--documentation-root`, y `tools/verification/run_checks.py` la
usa para construir con Sphinx. Las rutas de los artefactos canónicos se
expresan relativas a ella, de modo que adoptar `doc/` (instrucción 1.2.0,
§87 y §91) es cambiar este valor, no las rutas de cada verificador.
"""

from pathlib import Path

DOCUMENTATION_ROOT = Path("docs/source")
# Material de terceros dentro de la raíz documental: se informa, no se modifica.
THIRD_PARTY_MATERIAL = Path("knowledge-base/references")
