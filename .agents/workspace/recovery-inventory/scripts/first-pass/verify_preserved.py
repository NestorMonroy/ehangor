"""Verifica la identidad de los artefactos preservados en el Persistent Agent Workspace.

Para cada ``.agents/workspace/<actividad>/manifest.json`` recalcula el SHA-256 de
cada artefacto y lo compara con el del manifiesto; para los que declaran
``registered_in`` con una evidencia de ``doc/quality/experiments/``, comprueba
además que ese SHA-256 sigue registrado en ella. Termina con código 1 si algo
no coincide.

Uso, desde la raíz del repositorio::

    python3 -I .agents/workspace/recovery-inventory/scripts/verify_preserved.py
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

WORKSPACE = Path(".agents/workspace")
EVIDENCE_PREFIX = "doc/quality/experiments/"


def sha256(path: Path) -> str:
    """Devuelve el SHA-256 hexadecimal del contenido de ``path``."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def registered_hashes(evidence: Path) -> set[str]:
    """Devuelve las cadenas de 64 hexadecimales presentes en un JSON de evidencia."""
    found: set[str] = set()
    pending: list[object] = [json.loads(evidence.read_text(encoding="utf-8"))]
    while pending:
        item = pending.pop()
        if isinstance(item, dict):
            pending.extend(item.values())
        elif isinstance(item, list):
            pending.extend(item)
        elif isinstance(item, str) and len(item) == 64:
            found.add(item)
    return found


def check_artifact(activity: Path, artifact: dict[str, object]) -> list[str]:
    """Devuelve los problemas de un artefacto del manifiesto (lista vacía si ninguno)."""
    path = activity / str(artifact["path"])
    if not path.is_file():
        return [f"{path}: no existe"]
    actual = sha256(path)
    problems = []
    if actual != artifact["sha256"]:
        problems.append(f"{path}: SHA-256 {actual} distinto del manifiesto")
    for source in artifact.get("registered_in", []):  # type: ignore[union-attr]
        evidence = Path(str(source).split("#", 1)[0])
        if str(evidence).startswith(EVIDENCE_PREFIX) and actual not in registered_hashes(
            evidence
        ):
            problems.append(f"{path}: SHA-256 ya no registrado en {evidence}")
    return problems


def main() -> int:
    """Verifica todos los manifiestos y devuelve el código de salida."""
    manifests = sorted(WORKSPACE.glob("*/manifest.json"))
    checked = 0
    problems: list[str] = []
    for manifest_path in manifests:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for artifact in manifest.get("artifacts", []):
            checked += 1
            problems.extend(check_artifact(manifest_path.parent, artifact))
    for problem in problems:
        print(problem)
    print(f"manifests={len(manifests)} artifacts={checked} problems={len(problems)}")
    return 1 if problems or not manifests else 0


if __name__ == "__main__":
    sys.exit(main())
