"""Relaciona rutas de origen en /tmp con artefactos conservados.

Lee cada ``manifest.json`` de ``.agents/workspace/``, toma los artefactos
cuyo ``origin`` empieza por ``/tmp`` y comprueba que el archivo conservado
existe y que su SHA-256 coincide con el registrado. Imprime una línea TSV
por artefacto (origen, ruta conservada, ``OK`` o ``MISMATCH``) y termina con
1 si algún artefacto no coincide.

Uso: ``python3 -I origin-map.py <raíz del repositorio>``.
"""

import hashlib
import json
import pathlib
import sys


def main(repository: pathlib.Path) -> int:
    """Imprime la correspondencia y devuelve 1 si algún SHA-256 difiere."""
    workspace = repository / ".agents" / "workspace"
    mismatches = 0
    for manifest_path in sorted(workspace.glob("*/manifest.json")):
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for artifact in manifest.get("artifacts") or []:
            if not isinstance(artifact, dict):
                continue
            origin = artifact.get("origin") or ""
            if not origin.startswith("/tmp"):
                continue
            preserved = manifest_path.parent / artifact["path"]
            matches = preserved.is_file() and hashlib.sha256(
                preserved.read_bytes()
            ).hexdigest() == artifact.get("sha256")
            mismatches += 0 if matches else 1
            relative = preserved.relative_to(repository)
            print(f"{origin}\t{relative}\t{'OK' if matches else 'MISMATCH'}")
    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main(pathlib.Path(sys.argv[1])))
