"""Inventario de consumidores de rutas documentales (agente `inventory`).

Uso, desde la raíz del repositorio:

    python3 -I /tmp/ev130/inventory-tools/path_dependencies.py SALIDA.json

Combina una lista revisada a mano de consumidores de código y configuración
(CURATED) con la clasificación por reglas de cada línea de los documentos de
`docs/source/` que cita `docs/source` o `docs/build` en el texto.
"""

import json
import re
import subprocess
import sys
from collections import Counter
from datetime import UTC, datetime

PATTERN = r"docs/source|docs/build|\"docs\" */ *\"source\""
TO_DOC = "Sustituir `docs/source/` por `doc/`"

# (archivo, líneas, forma, clase, qué hace, cambio para doc/, estado del cambio)
CURATED = [
    ("tools/documentation/layout.py", "15", "literal", "configuration",
     "`DOCUMENTATION_ROOT = Path(\"docs/source\")`: raíz única de verificadores, gates y pruebas",
     "`Path(\"doc\")`; actualizar el docstring (líneas 1 a 11)", "required"),
    ("tools/documentation/layout.py", "17", "constructed", "configuration",
     "`THIRD_PARTY_MATERIAL` relativo a la raíz", "Ninguno", "none"),
    ("tools/verification/run_checks.py", "50", "constructed", "build-automation",
     "`DOCS_COMMAND` usa `DOCUMENTATION_ROOT` como origen", "Ninguno (sigue la constante)", "none"),
    ("tools/verification/run_checks.py", "51", "literal", "build-automation",
     "Salida de Sphinx `docs/build/html`", "`doc/_build/html` (1.3.0 §50 y §74)", "required"),
    ("tools/verification/run_checks.py", "65", "constructed", "build-automation",
     "CSV de disposición `{DOCUMENTATION_ROOT}/engineering/document-disposition.csv`",
     "Ninguno en el traslado; cambia si cambia el nombre o la ubicación del CSV", "none"),
    ("tools/verification/run_checks.py", "72", "constructed", "build-automation",
     "`check_report_identity --root DOCUMENTATION_ROOT`",
     "Ninguno aquí; ver la exclusión de `_build/**` en `check_report_identity.py`", "none"),
    ("tools/documentation/check_report_identity.py", "74, 106", "glob", "tool",
     "`rglob(\"*\")` sobre la raíz con sufijos narrativos `.md .rst .txt .html`; `DEFAULT_EXCLUDE` solo excluye terceros",
     "Añadir `\"_build/**\"` a `DEFAULT_EXCLUDE`: con `doc/_build/` dentro de la raíz la población pasa de 179 a 420 documentos (HTML construido) sin fallar (comprobado)", "required"),
    ("tools/documentation/check_report_identity.py", "30", "literal", "tool",
     "Ejemplo de uso en el docstring con `--root docs/source`", TO_DOC, "recommended"),
    ("tools/documentation/check_toctree.py", "4, 28", "literal", "tool",
     "Docstring con `docs/source`; `--root` obligatorio (sin valor por omisión)",
     "Docstring; las órdenes documentadas pasan `--root doc`", "recommended"),
    ("tools/documentation/check_toctree.py", "286", "glob", "tool",
     "`rglob(\"*\")` con sufijos `.md` y `.rst`", "Ninguno: con `_build/` dentro, 237 documentos (comprobado)", "none"),
    ("tools/documentation/check_links.py", "28, 113, 143", "constructed", "tool",
     "Raíz por `DOCUMENTATION_ROOT`; examina además `README.md` (no `third_party/**/*.md`)",
     "Ninguno; docstring", "recommended"),
    ("tools/documentation/document_disposition.py", "16-17, 289", "constructed", "tool",
     "Raíz por la constante; población con `git ls-files --exclude-standard`; dependencias = archivos que citan la ruta completa `{root}/{ruta}`",
     "Ninguno en el código; depende de que `.gitignore` excluya `doc/_build/` (sin ello, 520 problemas: comprobado); docstring", "recommended"),
    ("tools/documentation/document_disposition.py", "107", "constructed", "tool",
     "Resuelve `:doc:` absolutos buscando `conf.py` en los padres", "Ninguno", "none"),
    ("tools/documentation/source_documents.py", "66, 76", "glob", "tool",
     "`glob`/`rglob` por sufijo `.md`/`.rst` desde la raíz", "Ninguno", "none"),
    ("tools/documentation/anchors.py", "5", "literal", "tool",
     "Docstring cita `docs/source/conf.py`", TO_DOC, "recommended"),
    ("tools/documentation/rst_reader.py", "6", "literal", "tool",
     "Docstring cita `docs/source/standards/rst-representation.md`", TO_DOC + " (y `.rst` tras convertir)", "recommended"),
    ("tools/requirements/requirements_sources.py", "74-88", "constructed", "tool",
     "15 constantes relativas a la raíz (`requirements/use-cases`, `project-management/risk-list`, ...)",
     "Ninguno en el traslado", "none"),
    ("tools/requirements/requirements_sources.py", "191", "constructed", "tool",
     "Nombre mostrado `{raíz}/{stem}.md`", "Ninguno en el traslado; sufijo en la conversión", "none"),
    ("tools/requirements/requirements_sources.py", "40, 175, 215, 601, 746", "constructed", "tool",
     "Raíz por la constante; `README.md` y la raíz deben existir", "Ninguno; docstring de la línea 40", "recommended"),
    ("tools/requirements/check_requirements_model.py", "4, 459", "constructed", "tool",
     "Valor por omisión de `--documentation-root`", "Ninguno; docstring", "recommended"),
    ("tools/governance/check_compliance.py", "93, 408", "constructed", "tool",
     "`COMPLIANCE = Path(\"project-management/compliance-matrix\")` relativo; raíz por la constante", "Ninguno", "none"),
    ("tools/research/reference_inventory.py", "14-15", "literal", "tool",
     "Ejemplo de uso con salida en `docs/source/knowledge-base/research/`", TO_DOC, "recommended"),
    ("tools/research/reference_inventory.py", "162", "literal", "tool",
     "`--root source` es la raíz del repositorio de referencia (kaupamex), no la de ehangor", "Ninguno", "none"),
    ("tools/research/predecessor_disposition.py", "8, 39-55, 220", "literal", "tool",
     "Correspondencia histórica del predecesor (`doc/...` → `docs/source/...`) y lectura del árbol sucesor",
     "**No cambiar** (evidencia histórica). Para volver a ejecutarlo tras el traslado, `--successor` debe apuntar a un checkout de un commit anterior (p. ej. `9f2b0e9`)", "none"),
    ("tools/experiments/*.py", "—", "constructed", "tool",
     "Escriben solo en `--output`/`--json` (argumento)", "Ninguno", "none"),
    ("tools/repository/git_hooks.py", "43", "constructed", "hook",
     "`parents[2] / .githooks`: no es ruta documental", "Ninguno", "none"),
    (".githooks/commit-msg, .githooks/pre-push", "—", "none", "hook",
     "Sin rutas documentales", "Ninguno", "none"),
    ("docs/source/conf.py", "24-33", "constructed", "configuration",
     "Raíz del repositorio = carpeta más cercana con `pyproject.toml` (sin profundidad fija)", "Ninguno (comprobado en el traslado simulado)", "none"),
    ("docs/source/conf.py", "25", "literal", "configuration",
     "Comentario «docs/source hoy, doc en la reorganización prevista»", "Actualizar el comentario", "recommended"),
    ("docs/source/conf.py", "48", "literal", "configuration",
     "`exclude_patterns = [\"**/*.json\"]`",
     "Añadir `\"_build\"` (convención de Sphinx con la salida dentro de la raíz). No demostrado necesario: dos construcciones con la salida en `docs/source/_build/` terminaron con 0", "recommended"),
    ("docs/source/conf.py", "34, 37", "constructed", "configuration",
     "`THIRD_PARTY_MATERIAL` como subcadena de la ubicación del aviso; `myst_heading_slug_func` por módulo", "Ninguno", "none"),
    ("pyproject.toml", "52-53", "literal", "configuration",
     "Ruff `extend-exclude = [\"docs/build\", \"docs/source/**/*.md\", \"third_party\"]` y su comentario",
     "`[\"doc/_build\", \"doc/**/*.md\", \"third_party\"]`; comentario. No comprobado necesario (Ruff respeta `.gitignore` por omisión)", "recommended"),
    (".gitignore", "25-26", "literal", "configuration",
     "`/docs/build/`", "`/doc/_build/` (sin ello `document_disposition` cuenta la salida: 520 problemas)", "required"),
    ("README.md", "5, 24, 42, 46, 49, 54-62", "relative-link", "readme",
     "13 enlaces a `docs/source/...` (índice general, 9 índices de área, sucesión, ADR-0038, caso de desarrollo) y la orden de construcción",
     TO_DOC + "; orden `uv run sphinx-build -W --keep-going -b html doc doc/_build/html`; tras convertir, `.md` → `.rst` (las anclas de GitHub dejan de valer)", "required"),
    ("third_party/ffmpeg/SOURCE.md", "3", "relative-link", "repository-doc",
     "Enlaces `../../docs/source/architecture/decisions/adr-0018-…` y `adr-0038-…`",
     "`../../doc/architecture/decisions/…`. `check_links` no examina este archivo: el enlace roto no lo detecta ningún gate", "required"),
    ("scripts/windows/validation_campaign.ps1", "2", "literal", "script",
     "Comentario con la ruta del documento de la campaña", TO_DOC, "recommended"),
    ("docs/source/quality/experiments/t33-process-tree-termination.md", "3", "relative-link", "link-outside-root",
     "`../../../../tools/experiments/process_tree_termination.py` (sale de la raíz; se publica como descarga)",
     "Un nivel menos: `../../../tools/experiments/process_tree_termination.py` (comprobado: `check_links` lo da roto tras el traslado)", "required"),
    ("tests/tools/documentation/test_layout.py", "11-17", "constructed", "test",
     "Exige `conf.py` e `index.md` bajo la constante", "Ninguno en el traslado; `index.rst` al convertir", "none"),
    ("tests/documentation/test_documentation_build.py", "4, 31, 60", "constructed", "test",
     "Copia el `conf.py` real; parametriza `[DOCUMENTATION_ROOT, Path(\"doc\")]`",
     "Ninguno obligatorio; con la constante en `doc` los dos parámetros coinciden (sustituir uno por `Path(\"docs/source\")` conserva la prueba de dos raíces); docstring", "recommended"),
    ("tests/documentation/test_documentation_build.py", "65, 205, 208, 212", "literal", "test",
     "Espera la salida en `docs/build/html`", "`doc/_build/html`, junto con `run_checks.py:51`", "required"),
    ("tests/tools/requirements/test_check_requirements_model.py", "157, 167, 223, 332, 429, 540, 754, 788", "literal", "test",
     "Fixtures en `tmp/docs/source/...` (46 apariciones) con el verificador llamado sin `--documentation-root` (valor por omisión)",
     "Pasar `--documentation-root docs/source` en esas 8 llamadas (o construir los fixtures con `DOCUMENTATION_ROOT`). Sin cambio: 60 errores (comprobado)", "required"),
    ("tests/tools/requirements/test_markdown_rst_equivalence.py", "297", "literal", "test",
     "Lee la documentación real en `ROOT / \"docs/source/requirements/use-cases\"`",
     "`ROOT / DOCUMENTATION_ROOT / \"requirements/use-cases\"` (y `uc-*.md` → ambos sufijos al convertir). Sin cambio: 1 fallo", "required"),
    ("tests/tools/requirements/test_markdown_rst_equivalence.py", "3, 36, 169, 195, 267", "literal", "test",
     "Fixture `fixtures/markdown/` con raíz explícita `docs/source`", "Ninguno (raíz explícita)", "none"),
    ("tests/tools/documentation/test_document_disposition.py", "21-24, 139-146", "literal", "test",
     "Fixtures en `docs/source/` con la raíz por omisión; la prueba de otra raíz usa `doc`",
     "Fixtures en `doc/`; la prueba «otra raíz» pasa a `docs/source` (`--root docs/source`). Sin cambio: 7 fallos", "required"),
    ("tests/tools/documentation/test_check_links.py", "23, 39-40, 82-85, 103, 167", "literal", "test",
     "Fixtures con raíz explícita `docs/source` y parametrización con `doc`", "Ninguno (raíz explícita)", "none"),
    ("tests/tools/documentation/test_check_report_identity.py", "82-154", "constructed", "test",
     "`tmp_path / \"docs\" / \"source\"` con `--root` explícito", "Ninguno", "none"),
    ("tests/tools/documentation/test_check_toctree.py", "34", "constructed", "test",
     "`tmp_path / \"docs\" / \"source\"` con `--root` explícito", "Ninguno", "none"),
    ("tests/tools/governance/test_check_compliance.py", "4, 80, 311, 702", "literal", "test",
     "Parametrizada con `docs/source` y `doc`; la línea 702 usa la raíz real por omisión", "Ninguno", "none"),
    ("tests/tools/requirements/test_rst_negative_cases.py", "21", "literal", "test",
     "Fixture Markdown con raíz explícita", "Ninguno", "none"),
    ("tests/tools/requirements/fixtures/markdown/README.md", "3", "relative-link", "test",
     "Fixture con enlace a `docs/source/...` (raíz del fixture)", "Ninguno", "none"),
    ("tests/tools/verification/test_run_checks.py", "144-155", "constructed", "test",
     "Comprueba las órdenes del gate `docs` por identidad", "Ninguno", "none"),
    ("ehangor/**", "—", "none", "product",
     "Sin dependencia de la ubicación documental (`settings_loader.py:27` usa `parents[2]` para la configuración, no para documentos)", "Ninguno", "none"),
]

SIMULATION = {
    "setup": "git clone de 9f2b0e9 en una carpeta desechable; git mv docs/source doc; DOCUMENTATION_ROOT = Path(\"doc\"); sin commit",
    "before_changes": {
        "check_links": "1: 14 rotos (13 de README.md y el enlace de t33 que sale de la raíz)",
        "check_requirements_model": "0", "check_toctree --root doc": "0 (237 documentos)",
        "document_disposition --data doc/engineering/document-disposition.csv": "0 (254 filas)",
        "check_report_identity": "0 (179)", "check_compliance": "0",
        "pytest tests": "8 failed, 60 errors, 948 passed: test_check_requirements_model.py (60 errores), test_document_disposition.py (7), test_markdown_rst_equivalence.py (1)",
    },
    "changes_applied": [".gitignore", "README.md", "doc/conf.py (exclude_patterns _build)",
        "doc/quality/experiments/t33-process-tree-termination.md", "pyproject.toml",
        "tests/documentation/test_documentation_build.py", "tests/tools/documentation/test_document_disposition.py",
        "tests/tools/requirements/test_check_requirements_model.py", "tests/tools/requirements/test_markdown_rst_equivalence.py",
        "third_party/ffmpeg/SOURCE.md", "tools/documentation/check_report_identity.py",
        "tools/documentation/layout.py", "tools/verification/run_checks.py"],
    "after_changes": "run_checks --record: 7 gates PASSED (tests: 1016 passed, 2 skipped, 15 deselected); doc/_build/html creado dentro de la raíz",
    "discriminant": "Con doc/_build presente, check_report_identity da 179 documentos con _build/** excluido y 420 sin la exclusión (código 0 en ambos casos: regresión silenciosa)",
    "build_inside_root": "sphinx-build -E -W con salida en docs/source/_build/html dos veces seguidas: código 0 ambas, sin exclude_patterns de _build",
}

HISTORICAL_FILES = (
    "docs/source/project-management/execution-register.md",
    "docs/source/project-management/compliance-matrix.md",
    "docs/source/project-management/succession/",
    "docs/source/knowledge-base/research/thyrox-analysis.md",
    "docs/source/quality/experiments/",
)
GENERATED_FILES = ("docs/source/engineering/document-disposition.md",)
HISTORICAL_LINE = re.compile(
    r"git (show|diff|ls-tree|ls-files)[^|]*\b[0-9a-f]{7,40}\b|\b[0-9a-f]{7}\b.*docs/source|2026-11-2\d|antes `doc/`"
)
COMMAND_LINE = re.compile(r"\b(grep|awk|find|uv run|sphinx-build|python -m)\b")


# Revisión línea a línea de las clasificaciones por reglas (9f2b0e9).
OVERRIDES = {
    ("engineering/development-case.md", 162): "current-statement",
    ("quality/verification-model.md", 58): "current-statement",
    ("engineering/mechanism-inventory.md", 159): "historical-text",
    ("engineering/mechanism-inventory.md", 161): "historical-text",
    ("engineering/mechanism-inventory.md", 314): "historical-text",
    ("engineering/mechanism-inventory.md", 315): "historical-text",
    ("engineering/mechanism-inventory.md", 317): "historical-text",
    ("knowledge-base/methodology/work-product-model.md", 176): "historical-text",
    ("knowledge-base/methodology/external-research.md", 166): "historical-text",
    ("knowledge-base/research/sphinx-analysis.md", 93): "historical-text",
    ("requirements/traceability.md", 159): "historical-text",
    ("quality/verification-model.md", 314): "historical-text",
}
CHANGES = {
    "historical-text": ("**No reescribir**: describe una configuración, medición o hallazgo anterior", "none"),
    "current-statement": (TO_DOC + " donde describe la ubicación vigente", "recommended"),
}


def classify(path: str, line: str, number: int = 0) -> tuple[str, str, str]:
    override = OVERRIDES.get((path.removeprefix("docs/source/"), number))
    if override:
        return (override, *CHANGES[override])
    if path.startswith(GENERATED_FILES):
        return "generated", "Se regenera con `document_disposition --output`", "none"
    if HISTORICAL_LINE.search(line) and "git show" in line:
        return "historical-text", "**No reescribir**: configuración anterior (`git show <sha>:…`)", "none"
    if path.startswith(HISTORICAL_FILES):
        return "historical-text", "**No reescribir**: registro o evidencia de una configuración anterior", "none"
    if HISTORICAL_LINE.search(line):
        return "historical-text", "**No reescribir**: medición fechada o con commit", "none"
    if COMMAND_LINE.search(line):
        return "documented-command", TO_DOC + " en la orden (y el sufijo/forma al convertir)", "required"
    return "current-statement", TO_DOC + " donde describe la ubicación vigente", "recommended"


def main() -> int:
    output = sys.argv[1]
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    grep = subprocess.run(
        ["git", "grep", "-n", "-I", "-E", PATTERN, "--", "docs/source"],
        capture_output=True, text=True, check=False,
    )
    documents = []
    for raw in grep.stdout.splitlines():
        path, number, text = raw.split(":", 2)
        cls, change, status = classify(path, text, int(number))
        documents.append({
            "file": path, "line": int(number), "form": "literal", "class": cls,
            "text": text.strip()[:240], "change": change, "status": status,
        })
    historical: dict[str, list[int]] = {}
    kept = []
    for d in documents:
        if d["class"] == "historical-text":
            historical.setdefault(d["file"], []).append(d["line"])
        else:
            kept.append(d)
    grouped = [
        {"file": f, "lines": lines, "form": "literal", "class": "historical-text",
         "change": "**No reescribir**: configuración, medición, registro o evidencia anterior",
         "status": "none"}
        for f, lines in sorted(historical.items())
    ]
    curated = [
        dict(zip(("file", "lines", "form", "class", "what", "change", "status"), row))
        for row in CURATED
    ]
    summary = {
        "curated_consumers": len(curated),
        "curated_by_class": dict(sorted(Counter(c["class"] for c in curated).items())),
        "curated_by_form": dict(sorted(Counter(c["form"] for c in curated).items())),
        "curated_by_status": dict(sorted(Counter(c["status"] for c in curated).items())),
        "document_lines": len(documents),
        "document_files": len({d["file"] for d in documents}),
        "document_lines_by_class": dict(sorted(Counter(d["class"] for d in documents).items())),
        "document_files_by_class": {
            k: len({d["file"] for d in documents if d["class"] == k})
            for k in sorted({d["class"] for d in documents})
        },
    }
    record = {
        "commit": commit,
        "date": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commands": [
            "git grep -n -I -E '" + PATTERN + "' -- docs/source",
            "git grep -n -I -E 'docs/|DOCUMENTATION_ROOT|THIRD_PARTY_MATERIAL|docs/build|_build|parents\\[' -- ':!docs/source'",
            "git grep -n -I -E '\"(analysis|architecture|business|engineering|knowledge-base|product|project-management|quality|requirements|standards)(/|\")|rglob|glob\\(|conf\\.py' -- tools scripts .githooks",
        ],
        "method": "Consumidores de código y configuración revisados a mano (curated); líneas de documentos clasificadas por reglas (documents). Validado con un traslado simulado en un clon desechable (ver simulation).",
        "summary": summary,
        "curated": curated,
        "documents": kept + grouped,
        "simulation": SIMULATION,
    }
    with open(output, "w", encoding="utf-8") as handle:
        json.dump(record, handle, ensure_ascii=False, indent=1)
        handle.write("\n")
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
