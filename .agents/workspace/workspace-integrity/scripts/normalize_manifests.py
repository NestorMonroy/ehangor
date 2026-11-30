"""Normaliza los manifiestos de `.agents/workspace/` al §19.5 (workspace-integrity).

Uso, desde la raíz del repositorio: `python3 -I <este guion> .`

Reglas (hallazgos de `workspace-integrity`):

- `integration` pasa a objeto `{state, commit, branch, note}`. Actividades de
  la 1.4.3: `INTEGRATED` con el commit *first-parent* que las integró.
  Carpetas conservadas de ejecuciones anteriores: `PRESERVED_AS_EVIDENCE` con
  el commit *first-parent* que introdujo la copia (sus README: «no es una
  autoridad»). El texto anterior, si era una cadena, queda en `note`.
- `reproduction` pasa a lista de rutas existentes, relativas a la carpeta: los
  archivos de `scripts/` y `configuration/` y los guiones citados en el texto
  anterior bajo otra carpeta `scripts/`. El texto anterior se conserva literal
  en `recovery`, que pasa a lista.
- `limitations` pasa a lista; si estaba vacía o ausente, se copian las viñetas
  de la sección «Limitaciones» del README; si no la hay, se registra que la
  actividad no declaró limitaciones. Si `reproduction` queda vacía, se declara.
- `outputs` se migra a `artifacts`; los archivos no declarados se añaden con su
  SHA-256; las entradas sin `disposition` reciben la de la carpeta.

Las entradas añadidas por este guion llevan el prefijo `[workspace-integrity]`.
"""

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

MARK = "[workspace-integrity] "
STRUCTURAL = {"README.md", "manifest.json", "assignment.md"}
# (estado, commit, rama, nota) por actividad de la 1.4.3, comprobado con
# `git log --first-parent -- <carpeta>`, `git cat-file -e <c>^1:<carpeta>` y el
# segundo padre de cada fusión.
RUN_143 = {
    "agent-roles-and-skills": ("387782a", "ws/agent-roles-and-skills", None),
    "architecture-revalidation": ("3d1a272", "ws/architecture-revalidation", None),
    "cross-authority-reconciliation": (
        "37adc62",
        "ws/cross-authority-reconciliation",
        None,
    ),
    "stakeholder-reconciliation": ("7368367", "ws/stakeholder-reconciliation", None),
    "thyrox-evaluation": ("b59875f", "ws/thyrox-evaluation", None),
    "semantic-document-identity": ("2d0082b", "ws/semantic-document-identity", None),
    "domain-and-requirements-independence": (
        "065758e",
        "ws/domain-and-requirements-independence",
        None,
    ),
    "methodological-reconciliation": (
        "698bae0",
        "ws/methodological-reconciliation",
        None,
    ),
    "recovery-inventory": (
        "351a05d",
        "ws/knowledge-recovery",
        "Segunda pasada integrada en 4c7d65c (ws/knowledge-recovery-second-pass)",
    ),
    "integration-consistency": (
        "8a9befc",
        None,
        "Actividad del coordinador sin rama; b59875f introdujo antes solo "
        "scripts/check_integration_line.sh por error (INC1). El TSV de la "
        "línea de la 1.4.3 se añade al cerrar (README)",
    ),
}
SECOND_PASS = "4c7d65c"
FIRST_PASS = "351a05d"
SECOND_PASS_FOLDERS = {
    "engineering-mechanism-verification",
    "kaupamex-docs-inventory",
    "predecessor-analysis-space",
    "reference-apk-static-analysis",
    "windows-validation-campaign",
    "work-product-model-measurement",
}
AUDITS_143 = (
    "Auditoría de 97b50c5 (RUN-1.4.3), integrada en 8dd4824; disposición de "
    "sus hallazgos pendiente (§200)"
)
TOKEN = re.compile(r"[\w./-]+\.\w+")
# Hashes de `outputs` que `c250cf2` dejó desactualizados al cambiar el archivo
# (aplicación de propuestas de la segunda pasada) sin tocar su entrada:
# (carpeta, ruta) -> (hash registrado, hash del blob en c250cf2).
STALE = {
    ("recovery-inventory", "inventory.tsv"): (
        "9366fef22be28267f4ae1b848a9bdb4e841f3ff3520a621e8d3639392684c922",
        "aa6e729bd15dcafb6e90565f7c42cfb91e4cba78b6db674552c26db0ce3f4bfb",
    ),
    ("recovery-inventory", "findings/knowledge-recovery-second-pass.md"): (
        "3e0c7f93dcd6623423fd7be24164fcd79cc4f8c70e5ece9eeaa86064da3af6f2",
        "d2c2633214953c461b2768b69d631eef3b00d2b949c17b51016064de031479c3",
    ),
}


def refresh_stale(directory: Path, entry: dict[str, Any]) -> str | None:
    """Actualiza un hash de la tabla STALE si el archivo es el de c250cf2."""
    known = STALE.get((directory.name, entry["path"]))
    if known is None or entry.get("sha256") != known[0]:
        return None
    if sha256(directory / entry["path"]) != known[1]:
        return None
    entry["sha256"] = known[1]
    entry["note"] = (
        f"sha256 actualizado por workspace-integrity: c250cf2 cambió el "
        f"archivo sin actualizar el manifiesto (antes {known[0]})"
    )
    return f"sha256 actualizado (c250cf2): {entry['path']}"


def sha256(path: Path) -> str:
    """SHA-256 de un archivo."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def as_list(value: Any) -> list[Any]:
    """Cadena a lista de un elemento; None a lista vacía."""
    if value is None or value == "":
        return []
    return value if isinstance(value, list) else [value]


def readme_limitations(directory: Path) -> list[str]:
    """Viñetas de la sección «Limitaciones» del README, unidas por viñeta."""
    lines = (directory / "README.md").read_text("utf-8").splitlines()
    items: list[str] = []
    inside = False
    for line in lines:
        if line.startswith("## "):
            inside = line.strip() == "## Limitaciones"
            continue
        if not inside:
            continue
        if line.startswith("- "):
            items.append(line[2:].strip())
        elif line.startswith("  ") and items and line.strip():
            items[-1] += " " + line.strip()
        elif line.strip() and not items:
            items.append(line.strip())
        elif line.strip() and items and not line.startswith("- "):
            items[-1] += " " + line.strip()
    return items


def files_of(directory: Path) -> list[str]:
    """Archivos de la carpeta, relativos a ella."""
    return sorted(
        p.relative_to(directory).as_posix() for p in directory.rglob("*") if p.is_file()
    )


def reproduction_paths(directory: Path, prose: list[Any]) -> list[str]:
    """Medios propios existentes y guiones citados en el texto anterior."""
    files = files_of(directory)
    media = {f for f in files if f.split("/")[0] in ("scripts", "configuration")}
    for line in prose:
        for token in TOKEN.findall(str(line)):
            matches = [f for f in files if f == token or f.endswith("/" + token)]
            if len(matches) == 1 and "scripts/" in matches[0]:
                media.add(matches[0])
    return sorted(media)


def integration_for(name: str, old: Any) -> dict[str, Any]:
    """Objeto de integración según la tabla de decisiones."""
    if isinstance(old, dict) and old.get("commit") and old.get("state"):
        return old
    note = old.get("note") if isinstance(old, dict) else old
    if name in RUN_143:
        commit, branch, extra = RUN_143[name]
        state = "INTEGRATED"
    else:
        commit = SECOND_PASS if name in SECOND_PASS_FOLDERS else FIRST_PASS
        branch = (
            "ws/knowledge-recovery-second-pass"
            if name in SECOND_PASS_FOLDERS
            else "ws/knowledge-recovery"
        )
        extra = (
            "Copia conservada de una ejecución anterior; el conocimiento está "
            "en target_authorities"
        )
        state = "PRESERVED_AS_EVIDENCE"
    notes = [n for n in (note, extra) if n]
    result: dict[str, Any] = {"state": state, "commit": commit, "branch": branch}
    if notes:
        result["note"] = "; ".join(notes)
    return result


def kind_of(path: str) -> str:
    """Clase de un archivo añadido a `artifacts`."""
    if path.startswith("findings/"):
        return "finding"
    if path.startswith("scripts/"):
        return "script"
    return "result"


def normalize_artifacts(
    directory: Path, manifest: dict[str, Any], folder_disposition: str
) -> list[str]:
    """Migra `outputs`, añade no declarados y completa disposiciones."""
    changes = []
    artifacts = manifest.setdefault("artifacts", [])
    for entry in manifest.pop("outputs", []):
        entry.setdefault("kind", kind_of(entry["path"]))
        entry.setdefault("disposition", folder_disposition)
        artifacts.append(entry)
        changes.append(f"outputs→artifacts: {entry['path']}")
        refreshed = refresh_stale(directory, entry)
        if refreshed:
            changes.append(refreshed)
    for entry in artifacts:
        if "disposition" not in entry:
            entry["disposition"] = folder_disposition
            changes.append(f"disposition añadida: {entry['path']}")
    declared = {entry["path"] for entry in artifacts}
    for path in files_of(directory):
        if path in STRUCTURAL or path in declared:
            continue
        entry = {
            "path": path,
            "sha256": sha256(directory / path),
            "kind": kind_of(path),
            "disposition": folder_disposition,
        }
        if path.startswith("findings/audit-") and path.endswith("-97b50c5.md"):
            entry["disposition"] = "PENDING_INTEGRATION"
            entry["authority"] = "doc/project-management/execution-register.rst"
            entry["note"] = AUDITS_143
        artifacts.append(entry)
        changes.append(f"declarado: {path}")
    return changes


def normalize(directory: Path) -> list[str]:
    """Normaliza un manifiesto y devuelve la lista de cambios."""
    path = directory / "manifest.json"
    manifest = json.loads(path.read_text("utf-8"))
    name = directory.name
    if name == "workspace-integrity":
        return []
    changes = []
    old_integration = manifest.get("integration")
    manifest["integration"] = integration_for(name, old_integration)
    if manifest["integration"] != old_integration:
        changes.append(f"integration: {manifest['integration']['state']}")
    if manifest.get("disposition") == "PENDING_INTEGRATION" and name in RUN_143:
        manifest["disposition"] = "PRESERVED_AS_EVIDENCE"
        changes.append("disposition: PRESERVED_AS_EVIDENCE")
    changes += normalize_reproduction(directory, manifest)
    changes += normalize_limitations(directory, manifest)
    changes += normalize_artifacts(directory, manifest, manifest["disposition"])
    path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", "utf-8")
    return changes


def normalize_reproduction(directory: Path, manifest: dict[str, Any]) -> list[str]:
    """Rutas en `reproduction`; el texto anterior pasa a `recovery`."""
    old_reproduction = manifest.get("reproduction")
    prose = as_list(old_reproduction)
    paths = reproduction_paths(directory, prose)
    if all(isinstance(p, str) and (directory / p).is_file() for p in prose):
        paths = sorted(set(paths) | set(prose))
        prose = []
    manifest["reproduction"] = paths
    recovery = as_list(manifest.get("recovery")) + prose
    if recovery:
        manifest["recovery"] = recovery
    if paths != old_reproduction:
        return [f"reproduction: {len(paths)} rutas"]
    return []


def normalize_limitations(directory: Path, manifest: dict[str, Any]) -> list[str]:
    """Lista no vacía de limitaciones, con la ausencia de medios declarada."""
    changes = []
    limitations = as_list(manifest.get("limitations"))
    if not limitations:
        limitations = [
            item for item in readme_limitations(directory) if item != "(ninguno)"
        ]
        changes.append(f"limitations desde README: {len(limitations)}")
    if not limitations:
        limitations = [
            MARK + "La actividad no declaró limitaciones (lista vacía o ausente "
            "en el manifiesto; README sin sección o con «(ninguno)»); no se "
            "reconstruyen"
        ]
        changes.append("limitations: no declaradas")
    empty = not manifest["reproduction"]
    if empty and not any("reproduc" in item.lower() for item in limitations):
        limitations.append(
            MARK + "Sin medios de reproducción propios en la carpeta (sin "
            "scripts/ ni configuration/): reproduction vacía (§19.5)"
        )
        changes.append("limitations: reproduction vacía declarada")
    manifest["limitations"] = limitations
    return changes


def main() -> int:
    """Normaliza todas las carpetas e imprime los cambios."""
    root = Path(sys.argv[1]) / ".agents" / "workspace"
    for directory in sorted(p for p in root.iterdir() if p.is_dir()):
        for change in normalize(directory):
            print(f"{directory.name}: {change}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
