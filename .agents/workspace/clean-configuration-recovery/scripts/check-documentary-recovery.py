"""Comprueba la recuperabilidad documental de un clon limpio de ehangor.

Desde la raíz de un clon (argumento 1) comprueba, sin modificar nada:

1. Enlaces Markdown relativos de ``README.md`` y de ``.agents/**/*.md``: el
   destino existe (se ignoran URL absolutas, anclas puras, código en línea y
   bloques delimitados). Los enlaces rotos dentro de copias conservadas por
   contenido (``snapshot/``, control negativo) se cuentan aparte.
2. Rutas entre comillas invertidas que empiezan por ``doc/``, ``.agents/``,
   ``tools/``, ``scripts/`` o ``third_party/`` en ``README.md``,
   ``.agents/README.md`` y ``.agents/context/*.md``: existen en el clon
   (se ignoran las que contienen ``<``, ``*`` o ``…``).
3. Índice del workspace: cada carpeta de ``.agents/workspace/`` figura en
   ``.agents/workspace/README.md`` y cada fila del índice tiene carpeta.
4. Menciones de ``/tmp/`` por archivo en ``.agents/`` y ``doc/``.
5. Si ``README.md`` y ``doc/index.rst`` nombran ``.agents``.
6. Para cada actividad, si alguna de sus autoridades de destino (rutas
   ``doc/…`` de ``target_authorities``) nombra ``.agents/workspace/<actividad>``.

Escribe un JSON en la salida estándar. Uso::

    python3 -I check-documentary-recovery.py <raíz-del-clon> > out.json
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
BACKTICK_PATH = re.compile(r"`((?:doc|\.agents|tools|scripts|third_party)/[^`\s]*)`")
TMP = re.compile(r"/tmp/")
FENCE = re.compile(r"```.*?```", re.S)
INLINE_CODE = re.compile(r"``.+?``|`[^`\n]+`")
# Copias conservadas por contenido (coordinación de agentes, §19.4): sus
# enlaces rotos son parte del medio conservado, no defectos de navegación.
PRESERVED_COPY_MARKERS = ("/snapshot/", "/integral-audit-negative-control/")


def md_links(root: Path) -> dict[str, object]:
    """Comprueba los enlaces Markdown relativos del README y de ``.agents/``."""
    files = [root / "README.md", *sorted((root / ".agents").rglob("*.md"))]
    broken: list[dict[str, str]] = []
    checked = 0
    for f in files:
        text = INLINE_CODE.sub("", FENCE.sub("", f.read_text(encoding="utf-8")))
        for target in MD_LINK.findall(text):
            if re.match(r"^[a-z]+://", target) or target.startswith(("#", "mailto:")):
                continue
            path = target.split("#", 1)[0]
            if not path:
                continue
            checked += 1
            if not (f.parent / path).exists():
                rel = str(f.relative_to(root))
                kind = (
                    "preserved_copy"
                    if any(m in "/" + rel for m in PRESERVED_COPY_MARKERS)
                    else "operational"
                )
                broken.append({"file": rel, "target": target, "kind": kind})
    operational = [b for b in broken if b["kind"] == "operational"]
    return {
        "files": len(files),
        "links_checked": checked,
        "broken_total": len(broken),
        "broken_in_preserved_copies": len(broken) - len(operational),
        "broken_operational": operational,
    }


def backtick_paths(root: Path) -> dict[str, object]:
    """Comprueba que existen las rutas citadas en los puntos de entrada."""
    files = [
        root / "README.md",
        root / ".agents/README.md",
        *sorted((root / ".agents/context").glob("*.md")),
    ]
    missing: list[dict[str, str]] = []
    checked = 0
    for f in files:
        for raw in BACKTICK_PATH.findall(f.read_text(encoding="utf-8")):
            if any(ch in raw for ch in "<*…{"):
                continue
            path = raw.rstrip(".,;:)")
            checked += 1
            if not (root / path).exists():
                missing.append({"file": str(f.relative_to(root)), "path": path})
    return {"files": len(files), "paths_checked": checked, "missing": missing}


def workspace_index(root: Path) -> dict[str, object]:
    """Contrasta las carpetas del workspace con su índice."""
    ws = root / ".agents/workspace"
    dirs = sorted(p.name for p in ws.iterdir() if p.is_dir())
    index_text = (ws / "README.md").read_text(encoding="utf-8")
    listed = sorted(set(re.findall(r"\[`([a-z0-9-]+)/`\]", index_text)))
    without_manifest = [d for d in dirs if not (ws / d / "manifest.json").exists()]
    without_readme = [d for d in dirs if not (ws / d / "README.md").exists()]
    return {
        "directories": len(dirs),
        "index_rows": len(listed),
        "not_in_index": [d for d in dirs if d not in listed],
        "index_without_directory": [d for d in listed if d not in dirs],
        "without_manifest": without_manifest,
        "without_readme": without_readme,
    }


def tmp_mentions(root: Path) -> dict[str, object]:
    """Cuenta las menciones de ``/tmp/`` por archivo."""
    per_file: dict[str, int] = {}
    for base in (".agents", "doc"):
        for f in sorted((root / base).rglob("*")):
            if (
                "_build" in f.parts
                or not f.is_file()
                or f.suffix
                not in {
                    ".md",
                    ".json",
                    ".tsv",
                    ".rst",
                    ".csv",
                    ".py",
                    ".sh",
                    ".txt",
                }
            ):
                continue
            try:
                n = len(TMP.findall(f.read_text(encoding="utf-8")))
            except UnicodeDecodeError:
                continue
            if n:
                per_file[str(f.relative_to(root))] = n
    totals = {
        "agents_files": sum(1 for k in per_file if k.startswith(".agents/")),
        "agents_mentions": sum(
            v for k, v in per_file.items() if k.startswith(".agents/")
        ),
        "doc_files": sum(1 for k in per_file if k.startswith("doc/")),
        "doc_mentions": sum(v for k, v in per_file.items() if k.startswith("doc/")),
    }
    return {"totals": totals, "per_file": per_file}


def authority_backreferences(root: Path) -> dict[str, object]:
    """Indica qué actividades nombra alguna de sus autoridades de destino."""
    ws = root / ".agents/workspace"
    result: dict[str, object] = {}
    for manifest in sorted(ws.glob("*/manifest.json")):
        activity = manifest.parent.name
        data = json.loads(manifest.read_text(encoding="utf-8"))
        targets = [
            t
            for t in data.get("target_authorities", [])
            if isinstance(t, str) and t.startswith("doc/")
        ]
        files = [root / t for t in targets if (root / t).is_file()]
        needle = f".agents/workspace/{activity}"
        result[activity] = {
            "kind": data.get("kind"),
            "doc_targets": len(targets),
            "named_by_a_target": any(
                needle in f.read_text(encoding="utf-8") for f in files
            ),
        }
    named = sum(1 for v in result.values() if v["named_by_a_target"])  # type: ignore[index]
    return {"activities": len(result), "named_by_a_target": named, "detail": result}


def entry_points(root: Path) -> dict[str, bool]:
    """Indica si los puntos de entrada nombran ``.agents``."""
    readme = (root / "README.md").read_text(encoding="utf-8")
    index = (root / "doc/index.rst").read_text(encoding="utf-8")
    return {
        "README.md_mentions_.agents": ".agents" in readme,
        "doc/index.rst_mentions_.agents": ".agents" in index,
    }


def main() -> int:
    """Escribe el informe JSON del clon indicado."""
    root = Path(sys.argv[1]).resolve()
    report = {
        "root": "<clone>",
        "entry_points": entry_points(root),
        "markdown_links": md_links(root),
        "backtick_paths": backtick_paths(root),
        "workspace_index": workspace_index(root),
        "tmp_mentions": tmp_mentions(root),
        "authority_backreferences": authority_backreferences(root),
    }
    json.dump(report, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
