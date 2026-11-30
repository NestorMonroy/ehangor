"""Crea o amplía manifest.json y README.md de las actividades con artefactos de la segunda pasada."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])
preserved = json.load(open(sys.argv[2], encoding="utf-8"))
BASE = {"base_branch": "process/agent-development-reconciliation", "base_commit": "698bae0",
        "branch": "ws/knowledge-recovery-second-pass", "worktree": "/tmp/w143-recovery2"}
RECOVERED_BY = "knowledge-recovery, segunda pasada (RUN-1.4.3, instrucción 1.4.3 §14-§21, §31)"
DATE = "2026-11-30"

NEW = {
    "windows-validation-campaign": {
        "kind": "evidence",
        "title": "Campaña de validación en Windows del predecesor (T42 y T33)",
        "objective": "Conservar la evidencia bruta de tres ejecuciones en Windows del Responsable (registros, códigos de salida, entorno, estado de las colas y reclamaciones) cuyo resultado está resumido en las autoridades y que no puede repetirse sin el Responsable.",
        "provenance": {"instruction": "previa a 1.0.0 (predecesor queued-media-downloader; campaña T42/T33)", "execution": "ejecuciones en Windows del Responsable del 2026-11-25", "sources": [
            "/mnt/user-data/uploads/qmd-validation-251126215215.7z y qmd-validation-251126215710.7z (SHA-256 2d9f24b3b73eccf68f0254b14a3852a81e0087d4850a00cb36d9675919bfedfd, idénticos) extraídos en /tmp/val2 y /tmp/val3",
            "/mnt/user-data/uploads/qmd-t42.7z (SHA-256 2a39a09d9da8f463709647e6f930ab0bfed7885453f9cec92accc57509656532) extraído en /tmp/t42-evidence",
            "/mnt/user-data/uploads/qmd-evidence-ddffe96.7z (SHA-256 ed44805969e475474a1d64fa9eeaaf6de72f675c62051ffa9a17853c384c38a8) extraído en /tmp/ev-ddffe96"]},
        "target_authorities": ["doc/project-management/t42-results.rst", "doc/quality/experiments/t33-process-tree-termination.rst"],
        "evidence": ["doc/quality/experiments/t33-windows-results-f3e041a.json", "doc/quality/experiments/t33-windows-results-candidate-1.json"],
        "reproduction": ["No reproducible sin una nueva ejecución del Responsable en Windows: la carpeta conserva lo que esas ejecuciones registraron.",
                          "Los JSON t33 de cada ejecución son idénticos (blob Git) a la evidencia publicada y no se duplican aquí."],
        "limitations": ["Los medios descargados (Me at the zoo, .webm y .opus) son contenido de terceros y no se conservan; su SHA-256 está en recovery-inventory/inventory.tsv.",
                         "El directorio state/ de cada cola se renombra a queue-state/ porque .gitignore ignora state/ sin ancla; la ruta original figura en el manifiesto.",
                         "Los archivos -wal y -shm vacíos o versionados no se copian (blob idéntico en la historia).",
                         "t42-candidate-1/evidence/step3-run-checks.log contiene en una ruta el nombre de la cuenta local de Windows, que ya figura en los dos JSON t33 publicados."],
    },
    "engineering-mechanism-verification": {
        "kind": "research-means",
        "title": "Verificación de mecanismos de ingeniería (1.1.0 a 1.2.1)",
        "objective": "Conservar los controles de anulación, el diferencial del verificador de requisitos, las poblaciones de pruebas y los resultados discriminantes de las instrucciones 1.1.0 a 1.2.1 que no están en el repositorio.",
        "provenance": {"instruction": "1.1.0; 1.2.0; 1.2.1", "execution": "RUN-1.1.0; RUN-1.2.0; RUN-1.2.1", "sources": ["/tmp/ev110", "/tmp/ev111", "/tmp/et", "/tmp/ev121/engineering", "/tmp/eng121-scratch"]},
        "target_authorities": ["doc/quality/verification-model.rst", "doc/engineering/mechanism-inventory.rst", "doc/project-management/execution-register.rst"],
        "evidence": [],
        "reproduction": ["scripts/nullify.py y scripts/nullify2.py anulan cada control, ejecutan su suite y restauran; ROOT fijo /tmp/wt121-engineering (rama de ingeniería de la 1.2.1); results/nullify*.json son su salida.",
                          "scripts/dump_old.py y dump_new.py vuelcan la extracción del verificador en 267451a y en la rama; results/old.json y new.json son su salida.",
                          "results/instruction-1-1-0/ y instruction-1-2-0/ son salidas de consola de anulaciones y recuentos; la orden exacta no se registró."],
        "limitations": ["Los guiones tienen rutas absolutas de /tmp y no registran el commit exacto de ejecución.", "Las salidas de gates intermedias se descartaron (precedente de la primera pasada)."],
    },
    "work-product-model-measurement": {
        "kind": "research-means",
        "title": "Medición del modelo de productos de trabajo",
        "objective": "Conservar los guiones de medición de estados reales y pasos de los catálogos de ehangor usados para el modelo de productos de trabajo (1.1.1/1.2.0).",
        "provenance": {"instruction": "1.1.1; 1.2.0", "execution": "RUN-1.2.0", "sources": ["/tmp/ev111-wp"]},
        "target_authorities": ["doc/knowledge-base/methodology/work-product-model.rst"],
        "evidence": [],
        "reproduction": ["python3 -I scripts/measure.py <raíz-del-repositorio> sobre un árbol con docs/source (anterior a la migración a doc/)."],
        "limitations": ["El resultado de la medición se integró en la autoridad (wpm-final.md es un blob de la historia); la salida de consola no se conservó."],
    },
    "kaupamex-docs-inventory": {
        "kind": "research-means",
        "title": "Inspección por archivo de kaupamex-docs",
        "objective": "Conservar el medio de inspección por archivo (digest.py) y sus resúmenes, base del inventario de kaupamex-docs.",
        "provenance": {"instruction": "1.2.0", "execution": "RUN-1.2.0", "sources": ["/tmp/ev111"]},
        "target_authorities": ["doc/knowledge-base/research/kaupamex-inventory.rst", "doc/knowledge-base/research/kaupamex-inventory.csv"],
        "evidence": [],
        "reproduction": ["python3 -I scripts/digest.py <clon-de-kaupamex-docs> 8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f <pathspec> <salida> imprime el TSV de resumen (results/*.tsv)."],
        "limitations": ["Los extractos por archivo (digests/) no se conservan: son contenido de terceros regenerable con digest.py.", "El pathspec exacto de cada resumen no se registró."],
    },
    "reference-apk-static-analysis": {
        "kind": "research-means",
        "title": "Análisis estático de APK de referencia e historial de documentos borrados",
        "objective": "Conservar los medios y resultados del análisis estático de los APK de GreenTuber y Aptoide y del historial de rutas borradas de las referencias, citados en el análisis de requisitos.",
        "provenance": {"instruction": "predecesor y 1.0.0 (análisis de requisitos)", "execution": "2026-11-26", "sources": ["/tmp/qmd-research"]},
        "target_authorities": ["doc/requirements/requirements-analysis.rst", "doc/knowledge-base/research/reference-inventory.rst"],
        "evidence": [],
        "references": [{"kind": "input", "name": "GreenTuber-example.7z del Responsable (SHA-256 0ef7b81941ad10926c4e063d02af3178f81ea8a4d7cd60a6d18b01997c2b5dae): greentuber.apk f72b9f1b…, GreenTuber v0.2.0.3 Mod.apk 07c43a78…, GreenTuber v0.2.0.4 (Premium).apk f5670fc2… (registrados en results/*/source.json)"}],
        "dependencies": ["androguard 4.1.3 (entorno .venv de /tmp/qmd-research, no versionado)"],
        "reproduction": ["scripts/apk_inventory.py APK SALIDA regenera manifest, assets, xml, dex y strings; scripts/apk_diff.py DIR_A DIR_B SALIDA.json regenera gt-diff.json; scripts/removed_paths.py REPO SALIDA.json regenera results/removed-documents/."],
        "limitations": ["dex.json, strings.json y xml.json (extracción bruta de binarios de terceros) no se conservan; regenerarlos requiere los APK del archivo del Responsable."],
    },
    "predecessor-analysis-space": {
        "kind": "findings",
        "title": "Espacio de análisis del predecesor (yt-dlp-gui-clone)",
        "objective": "Conservar lo propio del espacio de análisis del predecesor que no está en ningún repositorio: README, instantánea de diseño y ADR, guiones de medición, borradores y sondas textuales.",
        "provenance": {"instruction": "previa a 1.0.0 (análisis del predecesor)", "execution": "2026-11-21 a 2026-11-25", "sources": ["/tmp/yt-dlp-gui-clone"]},
        "target_authorities": ["doc/project-management/succession/provenance-baseline.rst", "doc/knowledge-base/research/reference-inventory.rst", "doc/requirements/supplementary-specification.rst"],
        "evidence": [],
        "reproduction": ["snapshot/scripts/measure_footprint.py (citado por supplementary-specification.rst y ADR-0008) mide RSS y tiempo de carga de yt-dlp; requiere un entorno con yt-dlp 2026.10.26."],
        "limitations": ["Instantánea congelada: su README remite al predecesor como documentación vigente; los enlaces a /tmp no resuelven.",
                         "Los ADR y documentos idénticos a blobs del predecesor publicado no se copian (inventario).",
                         "Clones, entornos, node_modules, binarios de FFmpeg y medios de las sondas no se conservan."],
    },
}

SECOND = {
    "independent-audit": ("Auditorías de la 1.2.1 (auditoría inicial, QA final y dos reauditorías), sus registros de run_checks citados y las entradas del control de anulación de remolques.", ["/tmp/ev121", "/tmp/reqa2-tools"]),
    "compliance-reconciliation": ("Medios de la reconciliación de obligaciones de la 1.2.0 a la 1.3.0 (recuento, comparación, identificadores, consultas y controles de anulación) y estados por obligación de dos commits.", ["/tmp/obl", "/tmp/obl130", "/tmp/ev121-obl", "/tmp/ev121-obl2", "/tmp/ev111"]),
    "documentation-root-migration": ("Medios y resultados de las auditorías de lotes A-C, D-E e integral, del piloto de rsttools, del QA de la 1.3.0, de las comparaciones por lote y de la simulación de inventario; generador de la matriz inicial de disposición (1.2.0).", ["/tmp/audit-abc-scripts", "/tmp/audit-abc-work", "/tmp/audit-de", "/tmp/auditf", "/tmp/ev130", "/tmp/inv130", "/tmp/pilot130", "/tmp/qa130", "/tmp/qa130s", "/tmp/ev111"]),
    "documentation-format-migration": ("Medios y resultados de la investigación de literales técnicos (1.4.0), de la migración a PlantUML y entradas de los controles del gate de diagramas (1.2.1 y 1.3.0).", ["/tmp/md140", "/tmp/plantuml-work", "/tmp/puml130-exp", "/tmp/puml121-standards"]),
    "domain-and-requirements-analysis": ("Medio y línea base citados por business-agent.md y diferencia de vista citada por domain-agent-differential-run.md.", ["/tmp/biz-work", "/tmp/w142work"]),
    "multilingual-muxing": ("Generador del JSON de evidencia (mux.py): con results/extended-run/experiment.log, scripts/run.sh y scripts/embed_subs_pp.py regenera multilingual-muxing-experiment.json salvo la redacción posterior de stability_note.", ["/tmp/corr-scripts/gen"]),
    "transcript-full-text-search": ("Generador del JSON de evidencia (fts.py): con scripts/fts_segments.py, results/fts-result.json y results/fts-evidence.json regenera transcript-full-text-search.json byte a byte.", ["/tmp/corr-scripts/gen"]),
}
REPRO = {
    "multilingual-muxing": ["python3 -I scripts/mux.py results/extended-run/experiment.log scripts/run.sh scripts/embed_subs_pp.py > out.json; difiere de la evidencia publicada solo en experiment.stability_note (Ejecutado en la segunda pasada)."],
    "transcript-full-text-search": ["python3 -I scripts/fts.py scripts/fts_segments.py results/fts-result.json results/fts-evidence.json > out.json; igual byte a byte a doc/quality/experiments/transcript-full-text-search.json (Ejecutado en la segunda pasada)."],
    "documentation-root-migration": ["scripts/rsttools-pilot/run.sh WORKTREE reproduce el piloto fuera del repositorio (rutas fijas /tmp/pilot130 y /tmp/ev130).",
                                     "scripts/integral-audit/compare_f.py y compare_doctrees.py regeneran cmp.json y neg.json (no conservados, SHA-256 en el inventario) desde los commits citados por integral-audit.md."],
}


def artifacts_for(act):
    items = []
    for a in preserved.get(act, []):
        items.append({"path": a["path"], "role": a["role"], "origin": ", ".join(a["origin"]), "sha256": a["sha256"],
                      "size_bytes": a["size_bytes"], "registered_in": [], "verification": "NO_REGISTERED_HASH",
                      "disposition": a["disposition"], "recovered_by": "second-pass"})
    return items


def table(items):
    lines = ["| Ruta | Papel | SHA-256 | Origen |", "|---|---|---|---|"]
    for a in items:
        lines.append(f"| `{a['path']}` | {a['role']} | `{a['sha256'][:12]}…` | `{a['origin'].split(', ')[0].removeprefix('/tmp/')}` |")
    return "\n".join(lines)


for act, meta in NEW.items():
    folder = root / act
    items = artifacts_for(act)
    manifest = {
        "activity": act, "kind": meta["kind"], "title": meta["title"], "objective": meta["objective"],
        "git": {"recovery": BASE},
        "scope": {"write_scope": [f".agents/workspace/{act}/**"]},
        "provenance": {**meta["provenance"], "recovered_by": RECOVERED_BY, "recovered_on": DATE},
        "references": meta.get("references", []), "dependencies": meta.get("dependencies", []),
        "experimental_conditions": None, "artifacts": items,
        "not_preserved": [{"see": ".agents/workspace/recovery-inventory/inventory.tsv", "note": "Disposición archivo por archivo agregada por directorio de origen y regla"}],
        "evidence": meta["evidence"], "target_authorities": meta["target_authorities"],
        "integration": {"state": "PENDING_INTEGRATION", "branch": BASE["branch"], "commit": None,
                        "note": "Contenido conservado como evidencia operativa; la autoridad canónica es target_authorities."},
        "reproduction": meta["reproduction"], "limitations": meta["limitations"],
        "disposition": "PRESERVED_AS_EVIDENCE",
    }
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    readme = [f"# {meta['title']}", "",
              f"Actividad `{act}` del Persistent Agent Workspace. Contenido operativo recuperado",
              "de directorios temporales en la segunda pasada de recuperación; **no es una",
              "autoridad**. La evidencia canónica y el conocimiento consolidado están en las",
              "autoridades de destino.", "", "## Objetivo", "", meta["objective"], "",
              "## Autoridades de destino", ""] + [f"- `{t}`" for t in meta["target_authorities"]] + [
              "", "## Evidencia publicada", ""] + ([f"- `{e}`" for e in meta["evidence"]] or ["- (ninguna)"]) + [
              "", "## Procedencia", ""] + [f"- {s}" for s in meta["provenance"]["sources"]] + [
              "", "## Artefactos conservados", "", table(items), "",
              "Los nombres de origen se conservan (identidad por nombre y SHA-256), aunque no",
              "sigan *kebab-case*.", "", "## Cómo reproducir", ""] + [f"- {r}" for r in meta["reproduction"]] + [
              "", "## Limitaciones", ""] + [f"- {x}" for x in meta["limitations"]] + [
              "", "## No conservado (con disposición)", "",
              "- Disposición archivo por archivo, agregada por directorio de origen y regla:",
              "  `recovery-inventory/inventory.tsv` (filas de los directorios de procedencia).", "",
              "Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.", ""]
    (folder / "README.md").write_text("\n".join(readme), encoding="utf-8")

for act, (summary, sources) in SECOND.items():
    folder = root / act
    items = artifacts_for(act)
    mpath = folder / "manifest.json"
    manifest = json.loads(mpath.read_text(encoding="utf-8"))
    known = {a["path"] for a in manifest.get("artifacts", [])}
    clash = [a["path"] for a in items if a["path"] in known]
    if clash:
        sys.exit(f"{act}: rutas ya registradas {clash}")
    manifest["artifacts"].extend(items)
    manifest.setdefault("git", {})["second_pass"] = BASE
    manifest["provenance"]["second_pass"] = {"recovered_by": RECOVERED_BY, "recovered_on": DATE, "sources": sources, "summary": summary}
    if act in REPRO:
        manifest.setdefault("reproduction", []).extend(REPRO[act])
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    readme = (folder / "README.md").read_text(encoding="utf-8").rstrip("\n")
    add = ["", "", "## Segunda pasada de recuperación", "", summary, "",
           "Procedencia: " + ", ".join(f"`{s}`" for s in sources) + ".", "", table(items), ""]
    if act in REPRO:
        add += ["Reproducción:", ""] + [f"- {r}" for r in REPRO[act]] + [""]
    add += ["Disposición del resto de esos directorios: `recovery-inventory/inventory.tsv`.", ""]
    (folder / "README.md").write_text(readme + "\n".join(add), encoding="utf-8")
print("ok")
