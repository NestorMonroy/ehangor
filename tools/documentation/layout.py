"""Raíz documental que examinan los verificadores propios.

Es la única constante que fija dónde está la documentación: los verificadores
(`tools/requirements/check_requirements_model.py`,
`tools/governance/check_compliance.py`,
`tools/documentation/document_disposition.py`) la usan como valor por defecto
de su opción `--documentation-root`, y `tools/verification/run_checks.py` la
usa para construir con Sphinx. Las rutas de los artefactos canónicos se
expresan relativas a ella: adoptar `doc/` (instrucción 1.3.0, §50 y §70)
fue cambiar este valor, no las rutas de cada verificador.
"""

from pathlib import Path

DOCUMENTATION_ROOT = Path("doc")
# Material de terceros, fuera de la raíz documental desde la 1.4.0 (ADR-0040):
# se conserva tal como se entregó y la documentación lo enlaza con :download:.
REFERENCE_MATERIAL = Path("reference-material")
