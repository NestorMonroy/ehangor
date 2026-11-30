"""Línea base e inventario de la documentación (agente `inventory`).

Uso, desde la raíz del repositorio y con el entorno del proyecto:

    uv run python -I /tmp/ev130/inventory-tools/documentation_baseline.py \
        --output SALIDA.json --build /tmp/build-baseline

Ejecuta las órdenes de la línea base (códigos y salida reales), mide el árbol
documental y clasifica cada archivo. Las clasificaciones de autoridad se
reutilizan de `engineering/document-disposition.csv` (columna `authority`).
"""

import argparse
import csv
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path.cwd()))

from tools.documentation.source_documents import read_document  # noqa: E402

ROOT = "docs/source"
COMMANDS = [
    ("requirements_model", [sys.executable, "-m", "tools.requirements.check_requirements_model"]),
    ("compliance", [sys.executable, "-m", "tools.governance.check_compliance"]),
    ("links", [sys.executable, "-m", "tools.documentation.check_links"]),
    ("toctree", [sys.executable, "-m", "tools.documentation.check_toctree", "--root", ROOT]),
    ("disposition", [sys.executable, "-m", "tools.documentation.document_disposition",
                     "--data", f"{ROOT}/engineering/document-disposition.csv"]),
    ("report_identity", [sys.executable, "-m", "tools.documentation.check_report_identity"]),
]
MARKER = re.compile(r"^<!-- ([a-z0-9-]+):start -->", re.MULTILINE)
MERMAID = re.compile(r"^```mermaid", re.MULTILINE)
MERMAID_TYPE = re.compile(r"^```mermaid[^\n]*\n(?:---\n.*?\n---\n)?\s*([A-Za-z0-9-]+)", re.MULTILINE | re.DOTALL)
HISTORICAL = {"Registro histórico"}


def run(command: list[str]) -> dict:
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    lines = [l for l in (result.stdout + result.stderr).splitlines() if "UV_NATIVE_TLS" not in l]
    return {"command": " ".join(PurePosixPath(c).name if c == sys.executable else c for c in command),
            "exit_code": result.returncode, "output_tail": lines[-6:]}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--build", required=True)
    arguments = parser.parse_args()
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", ROOT], capture_output=True, text=True, check=True).stdout
    versioned = subprocess.run(["git", "ls-files", ROOT], capture_output=True, text=True, check=True).stdout.split()
    untracked = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "docs"], capture_output=True, text=True, check=True).stdout.split()
    ignored = subprocess.run(["git", "ls-files", "--others", "--ignored", "--exclude-standard", "--directory", "docs"], capture_output=True, text=True, check=True).stdout.split()
    on_disk = sorted(str(p) for p in Path("docs").rglob("*") if p.is_file())

    checks = {name: run(command) for name, command in COMMANDS}
    checks["sphinx_build"] = run(["sphinx-build", "-E", "-W", "--keep-going", "-q", "-b", "html", ROOT, arguments.build])

    authority = {}
    with open(f"{ROOT}/engineering/document-disposition.csv", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            authority[row["path"]] = row["authority"]

    linked_files: set[str] = set()
    external_links = 0
    files = []
    for full in versioned:
        relative = full.removeprefix(f"{ROOT}/")
        suffix = PurePosixPath(full).suffix
        entry = {"path": relative, "suffix": suffix, "directory": str(PurePosixPath(relative).parent),
                 "area": relative.split("/", 1)[0] if "/" in relative else "(root)",
                 "authority": authority.get(relative, "")}
        if suffix in (".md", ".rst"):
            text = Path(full).read_text("utf-8")
            structure = read_document(Path(full))
            entry["generated_views"] = MARKER.findall(text)
            entry["mermaid_blocks"] = len(MERMAID.findall(text))
            entry["mermaid_types"] = MERMAID_TYPE.findall(text)
            for reference in structure.references:
                if reference.kind == "external":
                    external_links += 1
                elif reference.kind == "path":
                    target = reference.target.split("#", 1)[0]
                    if target:
                        resolved = (Path(full).parent / target).resolve()
                        try:
                            linked_files.add(resolved.relative_to(Path.cwd().resolve()).as_posix())
                        except ValueError:
                            pass
        files.append(entry)

    classes: dict[str, list[str]] = defaultdict(list)
    for entry in files:
        path, suffix, auth = entry["path"], entry["suffix"], entry["authority"]
        if path == "conf.py":
            classes["configuration"].append(path)
        elif auth == "Material de terceros":
            classes["third-party-reference"].append(path)
        elif suffix in (".json", ".csv"):
            classes["structured-data"].append(path)
        elif auth in HISTORICAL:
            classes["historical"].append(path)
        elif auth == "Índice":
            classes["navigation-index"].append(path)
        elif path.startswith("standards/templates/") and path != "standards/templates/index.md":
            classes["methodological-template"].append(path)
        elif auth == "Evidencia":
            classes["evidence"].append(path)
        else:
            classes["canonical"].append(path)
        if entry.get("generated_views"):
            classes["contains-generated-view"].append(path)
        if entry.get("mermaid_blocks"):
            classes["contains-diagram-source"].append(path)
        if path.startswith("quality/experiments/"):
            classes["evidence-location"].append(path)
        if suffix not in (".md", ".rst", ".py") and f"{ROOT}/{path}" not in linked_files:
            classes["non-document-not-linked"].append(path)

    by_dir = Counter(e["directory"] for e in files)
    by_area_suffix: dict[str, Counter] = defaultdict(Counter)
    for e in files:
        by_area_suffix[e["area"]][e["suffix"]] += 1
    record = {
        "configuration": {"commit": commit, "root": ROOT, "documentation_tree_clean": dirty == "",
                          "date": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")},
        "tree": {
            "versioned_files": len(versioned),
            "untracked_not_ignored": untracked,
            "ignored_under_docs": ignored,
            "files_on_disk_under_docs": len(on_disk),
            "docs_build_present": Path("docs/build").exists(),
            "by_suffix": dict(sorted(Counter(e["suffix"] for e in files).items())),
            "by_area_and_suffix": {a: dict(sorted(c.items())) for a, c in sorted(by_area_suffix.items())},
            "by_directory": dict(sorted(by_dir.items())),
            "directories": len(by_dir),
            "images_or_static": [e["path"] for e in files if e["suffix"] in (".png", ".svg", ".jpg", ".gif", ".puml", ".css", ".js", ".html")],
            "templates_dir_present": Path(f"{ROOT}/_templates").exists(),
            "static_dir_present": Path(f"{ROOT}/_static").exists(),
        },
        "inventory": {
            "classes": {k: {"count": len(v), "files": sorted(v)} for k, v in sorted(classes.items())},
            "authority_counts": dict(sorted(Counter(e["authority"] for e in files).items())),
            "generated_views": {e["path"]: e["generated_views"] for e in files if e.get("generated_views")},
            "generated_view_count": sum(len(e.get("generated_views", [])) for e in files),
            "mermaid_blocks": sum(e.get("mermaid_blocks", 0) for e in files),
            "mermaid_documents": {e["path"]: e["mermaid_types"] for e in files if e.get("mermaid_blocks")},
            "external_links": external_links,
        },
        "checks": checks,
    }
    arguments.output.write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", "utf-8")
    print(json.dumps({k: record[k] for k in ("configuration",)}, indent=1))
    print({k: (v["count"]) for k, v in record["inventory"]["classes"].items()})
    print({k: v["exit_code"] for k, v in checks.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
