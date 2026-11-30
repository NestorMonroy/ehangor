"""Comprueba los artefactos conservados que declaran SHA-256 en su manifiesto.

Reutiliza `check_artifact` de
`.agents/workspace/recovery-inventory/scripts/verify_preserved.py` y omite los
artefactos sin `sha256` y los manifiestos cuyo campo `artifacts` no es una
lista, que hacen terminar con error al guion completo en `37adc62`
(hallazgo I-1 de `findings/progress.md`). Uso, desde la raíz del repositorio
(``python3 -I`` con la ruta de este archivo, en
`.agents/workspace/obligations-reconciliation/scripts/`).

Imprime los problemas y un resumen; sale con 1 si hay alguno.
"""

import importlib.util
import json
import sys
from collections.abc import Callable
from pathlib import Path

VERIFIER = Path(".agents/workspace/recovery-inventory/scripts/verify_preserved.py")
WORKSPACE = Path(".agents/workspace")


def load_check_artifact() -> Callable[[Path, dict[str, object]], list[str]]:
    """Carga `check_artifact` del verificador conservado sin modificarlo."""
    spec = importlib.util.spec_from_file_location("verify_preserved", VERIFIER)
    if spec is None or spec.loader is None:
        raise SystemExit(f"{VERIFIER}: no se puede cargar")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.check_artifact


def main() -> int:
    """Comprueba los artefactos con SHA-256 y devuelve el código de salida."""
    check_artifact = load_check_artifact()
    checked = skipped = 0
    problems: list[str] = []
    for manifest in sorted(WORKSPACE.glob("*/manifest.json")):
        artifacts = json.loads(manifest.read_text(encoding="utf-8")).get(
            "artifacts", []
        )
        if not isinstance(artifacts, list):
            skipped += 1
            continue
        for artifact in artifacts:
            if not isinstance(artifact, dict) or "sha256" not in artifact:
                skipped += 1
                continue
            checked += 1
            problems += check_artifact(manifest.parent, artifact)
    for problem in problems:
        print(problem)
    print(f"checked={checked} skipped={skipped} problems={len(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
