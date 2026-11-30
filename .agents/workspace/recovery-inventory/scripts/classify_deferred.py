"""Clasifica, archivo por archivo, los directorios diferidos de /tmp.

Entrada: el escaneo de ``scan_deferred.py`` (una fila por archivo con SHA-256,
identificador de blob Git y presencia en la historia de ehangor y del
predecesor) y la contención por líneas de ``contained.tsv``. Cada archivo
recibe la disposición de la primera regla que lo cubre; un archivo sin regla
es un error (salida 1). Escribe ``classified.tsv`` (una fila por archivo).

Uso: python3 -I classify_deferred.py SCAN.tsv CONTAINED.tsv BLOB_ORIGIN.tsv HEAD_BLOBS.tsv OUT.tsv
"""

# Guion de la segunda pasada de recuperación (c093e1a), conservado tal como
# se ejecutó: sus entradas de /tmp ya no existen y no puede reejecutarse.
# workspace-integrity solo lo formateó con AST idéntico; corregir estas
# reglas cambiaría el AST (§19.6 de la coordinación de agentes).
# ruff: noqa: B007, E501, E741, SIM115

import csv
import re
import sys

scan_path, contained_path, origin_path, head_path, out_path = sys.argv[1:6]

ORIGIN = {}
for line in open(origin_path, encoding="utf-8"):
    blob, commit, path = line.rstrip("\n").split("\t", 2)
    ORIGIN[blob] = (commit, path)
HEAD = {}
for line in open(head_path, encoding="utf-8"):
    blob, path = line.rstrip("\n").split("\t", 1)
    HEAD.setdefault(blob, path)
CONTAINED = {}
for row in csv.reader(open(contained_path, encoding="utf-8"), delimiter="\t"):
    CONTAINED[row[0]] = (int(row[1]), int(row[2]), int(row[3]))

P = "PRESERVED_AS_EVIDENCE"
I = "INTEGRATED"
S = "SUPERSEDED"
D = "DISCARDED"
PI = "PENDING_INTEGRATION"
WS = ".agents/workspace/"

GATES = "Salida de gates o de consola de una ejecución intermedia; sin valor de reproducción (precedente de la primera pasada: salidas de gates descartadas)"
BUILD = "Construcción reconstruible (Sphinx, HTML, doctrees, estáticos, renders o capturas) desde la fuente versionada"
VENV = "Entorno virtual, caché o metadatos de herramientas (§21: no se versionan)"
COMMONRULES = "Contexto común de agentes de una instrucción anterior, sustituido por el contexto persistente .agents/context/common.md (precedente de la primera pasada)"
MSG = "Borrador de mensaje de commit; el commit con ese asunto existe en la historia"
EDIT = "Guion de edición de uso único cuyo texto está en la historia de la autoridad (contención de literales)"
COPY = "Copia o estado intermedio de un documento del repositorio; su contenido está en la historia (contención de líneas)"
PROBE = "Archivo de prueba trivial creado para comprobar una herramienta; sin valor de reproducción propio"

# (dir, regex de ruta relativa, disposición, destino, justificación)
# Destino de PRESERVED: ruta dentro de .agents/workspace/ («{name}» = nombre del archivo).
RULES = [
    # --- 1.1.0 (ev110) ---
    (
        "ev110",
        r"^aar-classes/",
        D,
        "-",
        "Clases compiladas de terceros extraídas del AAR de LibVLC (identidad del AAR en el inventario de referencias)",
    ),
    (
        "ev110",
        r"^(annulment2?|empty-root|empty-uc|dup|quantities|thyrox-population|thyrox-priority-locations|thyrox-tests|jbmr1|ffmpeg-state|t)\.(txt|out)$",
        P,
        "engineering-mechanism-verification/results/instruction-1-1-0/{name}",
        "Resultado discriminante de la 1.1.0 (anulaciones, poblaciones, recuentos, búsquedas) no versionado",
    ),
    (
        "ev110",
        r"^(merge-\d|repo-state|docs-tree)\.txt$",
        S,
        "historia Git",
        "Salida de git o listado del árbol; reconstruible con git desde los commits de la 1.1.0",
    ),
    ("ev110", r".", D, "-", GATES),
    # --- 1.1.1/1.2.0 (ev111, ev111-wp) ---
    (
        "ev111",
        r"^closure-1-(1-1|2-0)-.*\.json$",
        S,
        "doc/quality/experiments/{name}",
        "Mismo contenido JSON que la evidencia publicada (normalizado; difiere solo el formato)",
    ),
    ("ev111", r"^common-rules\.md$", S, ".agents/context/common.md", COMMONRULES),
    (
        "ev111",
        r"^digest\.py$",
        P,
        "kaupamex-docs-inventory/scripts/{name}",
        "Medio propio de la inspección por archivo de kaupamex-docs (1.2.0)",
    ),
    (
        "ev111",
        r"^build_disposition_csv\.py$",
        P,
        "documentation-root-migration/scripts/{name}",
        "Generador de la matriz inicial de disposición documental desde el árbol (1.2.0)",
    ),
    (
        "ev111",
        r"^(base-summary|norm-summary)\.tsv$",
        P,
        "kaupamex-docs-inventory/results/{name}",
        "Resumen por archivo producido por digest.py sobre kaupamex-docs; base del inventario",
    ),
    (
        "ev111",
        r"^headings\.txt$",
        P,
        "compliance-reconciliation/configuration/instruction-headings-1-0-0-to-1-1-1.txt",
        "Entrada de build_obligations.py: apartados de las instrucciones 1.0.0 a 1.1.1",
    ),
    (
        "ev111",
        r"^digests/",
        D,
        "-",
        "Extractos por archivo de kaupamex-docs (contenido de terceros) regenerables con digest.py desde su commit",
    ),
    (
        "ev111",
        r"^kaupamex-(inventory\.csv|table\.md)$",
        S,
        "doc/knowledge-base/research/kaupamex-inventory.csv",
        "Versión inicial del inventario; las 279 rutas están en la autoridad, que las revisó después (116 filas idénticas)",
    ),
    (
        "ev111",
        r"^(build_obligations|build_kaupamex_csv|rows111)\.py$|^rows1\d\d\.md$",
        I,
        "doc/project-management/compliance-matrix.rst; doc/knowledge-base/research/kaupamex-inventory.csv",
        "Generador de filas de uso único; sus filas están en la autoridad (rows100/110/111.md: 97/97, 81/81, 102/102 líneas en la historia)",
    ),
    (
        "ev111",
        r"\.bak$",
        S,
        "historia Git",
        "Copia de respaldo de un archivo del repositorio en un estado intermedio",
    ),
    (
        "ev111",
        r"^(state|fixes|quantities|t-comp|annul-comp)\.txt$",
        P,
        "engineering-mechanism-verification/results/instruction-1-2-0/{name}",
        "Resultado de anulación o recuento de la 1.2.0 no versionado",
    ),
    ("ev111", r".", D, "-", GATES),
    (
        "ev111-wp",
        r"^(measure|steps)\.py$",
        P,
        "work-product-model-measurement/scripts/{name}",
        "Medio propio de la medición de estados reales del modelo de productos de trabajo (1.1.1/1.2.0)",
    ),
    ("ev111-wp", r".", D, "-", GATES),
    # --- 1.2.1 (ev121*) ---
    (
        "ev121",
        r"^audit-findings\.md$",
        P,
        "independent-audit/findings/audit-initial-267451a.md",
        "Hallazgos de la auditoría inicial de la 1.2.1; 0/144 líneas en la historia",
    ),
    (
        "ev121",
        r"^qa-findings\.md$",
        P,
        "independent-audit/findings/qa-final-982765d.md",
        "Hallazgos del QA final de la 1.2.1 (QA-01 a QA-20); el registro solo los resume",
    ),
    (
        "ev121",
        r"^reqa-findings\.md$",
        P,
        "independent-audit/findings/reaudit-fd96e7e.md",
        "Hallazgos de la reauditoría (RQA-01 a RQA-08)",
    ),
    (
        "ev121",
        r"^reqa2-findings\.md$",
        P,
        "independent-audit/findings/reaudit-second-0b4fdbf.md",
        "Hallazgos de la segunda reauditoría",
    ),
    (
        "ev121",
        r"^(qa-checks|qa-checks-formatfix|reqa-checks|reqa2-checks)\.json$",
        P,
        "independent-audit/results/{name}",
        "Registro de run_checks citado por los hallazgos como evidencia del bloqueo o del diagnóstico",
    ),
    ("ev121", r"^common-rules\.md$", S, ".agents/context/common.md", COMMONRULES),
    (
        "ev121",
        r"^engineering/(nullify2?\.py|nullify2?\.json|dump_(old|new)\.py|old\.json|new\.json|pop-final\.json)$",
        P,
        "engineering-mechanism-verification/{sub}/{name}",
        "Controles de anulación y diferencial del verificador de requisitos de la 1.2.1 (medios y resultados)",
    ),
    (
        "ev121",
        r"^(eng-baseline-pop|evidence-commit-checks)\.json$|^engineering/run-checks\.(json|log)$",
        D,
        "-",
        GATES,
    ),
    # --- ev121-obl / ev121-obl2 / ev121-analysis-scripts ---
    (
        "ev121-obl",
        r"^annul\.sh$",
        P,
        "compliance-reconciliation/scripts/annul-phase1.sh",
        "Control de anulación del verificador de cumplimiento (1.2.1, fase 1)",
    ),
    (
        "ev121-obl",
        r"^edit_(51|rows|sections)\.py$",
        I,
        "doc/project-management/compliance-matrix.rst",
        EDIT + " (7/7, 24/25, 122/122)",
    ),
    (
        "ev121-obl",
        r"^(2a7e964|dd9523d)\.txt$",
        P,
        "compliance-reconciliation/results/states-{name}",
        "Estados por obligación en los commits 2a7e964 y dd9523d (base de la comparación de la fase 1)",
    ),
    (
        "ev121-obl",
        r"^realcopy/",
        S,
        "historia de doc/project-management/compliance-matrix.rst",
        COPY,
    ),
    ("ev121-obl", r".", D, "-", GATES),
    (
        "ev121-obl2",
        r"^annul\.sh$",
        P,
        "compliance-reconciliation/scripts/annul-phase2.sh",
        "Control de anulación del verificador de cumplimiento (1.2.1, fase 2)",
    ),
    (
        "ev121-obl2",
        r"^(apply|rows121|text)\.py$",
        I,
        "doc/project-management/compliance-matrix.rst",
        EDIT + " (42/42, 312/314, 53/53)",
    ),
    ("ev121-obl2", r"^msg\.txt$", S, "historia Git", MSG),
    ("ev121-obl2", r".", D, "-", GATES),
    (
        "ev121-analysis-scripts",
        r"\.py$",
        I,
        "doc/knowledge-base/methodology/work-product-model.rst",
        EDIT + " (30/30, 28/28, 8/8)",
    ),
    # --- closure* ---
    (
        "closure",
        r".",
        D,
        "-",
        GATES
        + "; los registros de cierre están publicados en doc/quality/experiments/closure-1-3-0-*.json",
    ),
    (
        "closure140",
        r".",
        D,
        "-",
        GATES
        + "; registros publicados en doc/quality/experiments/closure-1-4-0-*.json",
    ),
    (
        "closure141",
        r".",
        D,
        "-",
        "Registro de una adquisición (242 bytes) sin valor de reproducción; registros publicados en closure-1-4-1-*.json",
    ),
    # --- obligaciones (obl, obl130) ---
    (
        "obl",
        r"^(measure|compare|identifiers|build)\.py$",
        P,
        "compliance-reconciliation/scripts/{name}",
        "Medio propio de la reconciliación de apartados y obligaciones (1.2.0)",
    ),
    (
        "obl",
        r"^data1\d\d\.py$",
        I,
        "doc/project-management/compliance-matrix.rst",
        EDIT + " (257/259, 174/175, 199/200, 221/223)",
    ),
    ("obl", r"^msg\d\.txt$", S, "historia Git", MSG),
    (
        "obl",
        r"^cmd\.txt$",
        P,
        "compliance-reconciliation/scripts/count-obligations-command.txt",
        "Orden de recuento de obligaciones usada en la reconciliación",
    ),
    ("obl", r"^(a|b)/", S, "historia Git", COPY),
    ("obl", r".", D, "-", GATES),
    (
        "obl130",
        r"^rows130\.py$",
        I,
        "doc/project-management/compliance-matrix.rst",
        "Ya registrado en la primera pasada (162/162 identificadores I130)",
    ),
    (
        "obl130",
        r"^apply(2)?(_c2)?\.py$",
        I,
        "doc/project-management/compliance-matrix.rst",
        EDIT + " (28/29, 46/47, 14/15, 7/8)",
    ),
    (
        "obl130",
        r"^(kw2?|open|scopes|crit|dump)\.py$|^null/run\.py$",
        P,
        "compliance-reconciliation/scripts/{name}",
        "Consulta o control de anulación sobre la matriz (1.3.0)",
    ),
    (
        "obl130",
        r"^compliance_noncompliance\.py$",
        S,
        "tools/governance/compliance_noncompliance.py",
        "Borrador del verificador de incumplimientos, versionado después en tools/",
    ),
    (
        "obl130",
        r"^(real|orig)/|\.rst(\.[ab])?$",
        S,
        "historia de doc/project-management/compliance-matrix.rst",
        COPY,
    ),
    ("obl130", r".", D, "-", GATES),
    # --- correcciones 1.4.2 ---
    (
        "corr-scripts",
        r"^gen/fts\.py$",
        P,
        "transcript-full-text-search/scripts/fts.py",
        "Generador de transcript-full-text-search.json; regenera la evidencia publicada byte a byte (Ejecutado)",
    ),
    (
        "corr-scripts",
        r"^gen/mux\.py$",
        P,
        "multilingual-muxing/scripts/mux.py",
        "Generador de multilingual-muxing-experiment.json; regenera la evidencia salvo la redacción posterior de stability_note (Ejecutado)",
    ),
    (
        "corr-scripts",
        r"^(e_\w+|rep)\.py$|^(tech-all|tech-now)\.patch$|^s12\.txt$|^csv-rows\.csv$",
        I,
        "doc/knowledge-base/research/; doc/engineering/document-disposition.csv",
        "Correcciones de uso único de la 1.4.2 presentes en la historia (patch: 26/26 líneas añadidas; csv-rows: 2/2 filas)",
    ),
    ("corr-scripts", r".", D, "-", GATES),
    # --- auditorías de la 1.3.0 ---
    (
        "audit-abc-scripts",
        r"\.py$",
        P,
        "documentation-root-migration/scripts/audit-lots-a-b-c/{name}",
        "Medio de la auditoría de los lotes A-C, citado por audit-lots-a-b-c.md",
    ),
    (
        "audit-abc-scripts",
        r"\.json$",
        P,
        "documentation-root-migration/results/audit-lots-a-b-c/{name}",
        "Resultado de nested_code.py citado por la auditoría",
    ),
    (
        "audit-abc-work",
        r"^(nested|html|ref)-[ABC]\.json$|^(pop|ref)-[ABC]\.txt$|^links-diff\.txt$",
        P,
        "documentation-root-migration/results/audit-lots-a-b-c/{name}",
        "Resultado de la auditoría de los lotes A-C (citado: nested-*, shots/)",
    ),
    (
        "audit-abc-work",
        r"^shots/",
        P,
        "documentation-root-migration/results/audit-lots-a-b-c/shots/{name}",
        "Capturas citadas por audit-lots-a-b-c.md como evidencia visual",
    ),
    ("audit-abc-work", r".", D, "-", GATES),
    (
        "audit-de",
        r"^tools/htmlcmp\.py$",
        P,
        "documentation-root-migration/scripts/audit-lots-d-e/htmlcmp.py",
        "Medio de la auditoría de los lotes D-E (comparación del HTML antes/después)",
    ),
    (
        "audit-de",
        r"^out/|^pop(-raw)?\.txt$",
        P,
        "documentation-root-migration/results/audit-lots-d-e/{name}",
        "Resultado de la auditoría de los lotes D-E",
    ),
    ("audit-de", r"^html-", D, "-", BUILD + " (006b9ac, dec0081)"),
    ("audit-de", r".", D, "-", GATES),
    (
        "auditf",
        r"^scripts/",
        P,
        "documentation-root-migration/scripts/integral-audit/{name}",
        "Medio de la auditoría integral (lote F), citado por integral-audit.md",
    ),
    (
        "auditf",
        r"^(catalogs|cc|neg-cat|html|dt)\.json$|^docs\.txt$|^snap-before\.json$",
        P,
        "documentation-root-migration/results/integral-audit/{name}",
        "Entrada (docs.txt) o resultado de la auditoría integral",
    ),
    (
        "auditf",
        r"^snap-after\.json$",
        S,
        "documentation-root-migration/results/integral-audit/snap-before.json",
        "Idéntico byte a byte a snap-before.json (mismo SHA-256)",
    ),
    (
        "auditf",
        r"^(cmp|neg)\.json$",
        S,
        "regenerable con scripts/integral-audit/compare_f.py",
        "Resultado completo (3,7 MB) regenerable desde los commits citados con el guion conservado; se registra su SHA-256",
    ),
    (
        "auditf",
        r"^neg/doc/",
        P,
        "documentation-root-migration/configuration/integral-audit-negative-control/{rel}",
        "Archivos alterados del control negativo de la auditoría integral (el resto del árbol es versionado)",
    ),
    ("auditf", r"^shots/", D, "-", BUILD + "; capturas no citadas por los hallazgos"),
    ("auditf", r"^build-before/", D, "-", BUILD),
    ("auditf", r".", D, "-", GATES),
    # --- documentación 1.3.0 (ev130, inv130, pilot130, qa130, qa130s) ---
    (
        "ev130",
        r"^internal-links-full\.json$",
        S,
        "doc/quality/experiments/internal-links.json; documentation-root-migration/scripts/anchor_labels.py",
        "Regenerado con anchor_labels.py desde 355e60d: summary, collisions y labels iguales; 2695/2706 enlaces iguales y 11 difieren solo en «resolved» de enlaces de terceros que salen de la raíz (depende de la ruta del clon). Igual byte a byte que inv130/det.json y final-links.json",
    ),
    (
        "ev130",
        r"^(full-compare|accepted)\.json$",
        S,
        "doc/quality/experiments/rst-conversion-comparison.json; rst-conversion-accepted-differences.json",
        "Todas las claves comunes iguales a la evidencia publicada, que añadió descripción y commits",
    ),
    (
        "ev130",
        r"^rsttools-pilot-(accepted|evidence)\.json$",
        P,
        "documentation-root-migration/results/rsttools-pilot/{name}",
        "Registro estructurado del piloto de rsttools citado por verification-model.rst como «fuera del repositorio»",
    ),
    (
        "ev130",
        r"^rsttools/(precorrect\.py|run\.sh)$",
        P,
        "documentation-root-migration/scripts/rsttools-pilot/{name}",
        "Medio del piloto de conversión (mechanism-inventory, §15.5)",
    ),
    (
        "ev130",
        r"^rsttools/nullify\.log$",
        P,
        "documentation-root-migration/results/rsttools-pilot/nullify.log",
        "Resultado de los controles de anulación del piloto",
    ),
    (
        "ev130",
        r"^lots/",
        P,
        "documentation-root-migration/results/lots/{name}",
        "Comparación y conversión por lote A-F (E y F citados por audit-lot-f.md)",
    ),
    (
        "ev130",
        r"^(qa130-checks|reqa130-checks)\.json$|^reqa130-checks\.log$",
        P,
        "documentation-root-migration/results/{name}",
        "Registro citado por los hallazgos de QA de la 1.3.0",
    ),
    (
        "ev130",
        r"^diagrams-gate-proposal\.diff$",
        I,
        "historia Git",
        "La única línea añadida está en la historia",
    ),
    (
        "ev130",
        r"^fix/fix\.diff$",
        S,
        "historia Git",
        "Efecto de la corrección del convertidor: 16/16 líneas añadidas presentes en la historia",
    ),
    (
        "ev130",
        r"^fix/(old|new)/(conv\.log|doc/engineering/document-disposition\.rst)$",
        S,
        "doc/engineering/document-disposition.rst",
        "Vista generada y registro de conversión idénticos en old/ y new/; regenerables",
    ),
    (
        "ev130",
        r"^fix/",
        S,
        "historia Git",
        "Árbol de comparación de la corrección (before/old/new); sus archivos son versionados o cachés",
    ),
    ("ev130", r".", D, "-", GATES),
    (
        "inv130",
        r"^(det|final-links)\.json$",
        S,
        "doc/quality/experiments/internal-links.json",
        "Igual byte a byte que ev130/internal-links-full.json (regenerable, ver esa fila)",
    ),
    (
        "inv130",
        r"^neg\.json$",
        S,
        "documentation-root-migration/scripts/anchor_labels.py",
        "Igual byte a byte a la regeneración con anchor_labels.py desde 355e60d (Ejecutado)",
    ),
    (
        "inv130",
        r"^(anchors\.(json|csv)|internal-links\.json|stash/internal-links\.json|stash/rst-label-map\.csv)$",
        S,
        "doc/quality/experiments/internal-links.json; rst-label-map.csv",
        "Versión anterior del inventario de enlaces y etiquetas, sustituida por la publicada",
    ),
    (
        "inv130",
        r"^sim-(record\.json|pytest\.txt|gates\.out)$|^sim\.out$",
        P,
        "documentation-root-migration/results/inventory-simulation/{name}",
        "Simulación de los gates en 9f2b0e9 (con fallos) del agente de inventario; el registro de ejecuciones la menciona sin el registro",
    ),
    ("inv130", r".", D, "-", GATES),
    (
        "pilot130",
        r"^scripts/(nullify|diag2?|precorrect)\.py$|^scripts/run\.sh$",
        P,
        "documentation-root-migration/scripts/rsttools-pilot/{name}",
        "Medio del piloto de conversión fuera del repositorio (mechanism-inventory, §15.5)",
    ),
    (
        "pilot130",
        r"^(compare\.json|req-base\.json|(convert|nullify|orig|precorrect|links|requirements|compliance|toctree|compare|batch-compare|batch-build|build)\.log)$",
        P,
        "documentation-root-migration/results/rsttools-pilot/{name}",
        "Resultado del piloto de conversión",
    ),
    (
        "pilot130",
        r"^req-now\.json$",
        S,
        "documentation-root-migration/results/rsttools-pilot/req-base.json",
        "Mismo contenido JSON que req-base.json",
    ),
    (
        "pilot130",
        r"^(repo|batch|chk)/",
        D,
        "-",
        "Árbol de conversión intermedio del piloto, reconstruible con run.sh desde 951c7cf",
    ),
    ("pilot130", r".", D, "-", GATES),
    (
        "qa130",
        r"^(sat|htmlD|converted-md)\.txt$|^(repro-compare|lotE)\.json$|^(repro-compare|cmp-1d129ac-head|lotE|repro-convert)\.log$|^diag/job-queue\.puml$",
        P,
        "documentation-root-migration/results/qa-1-3-0/{name}",
        "Resultado del QA de la 1.3.0 (satisfacción por obligación, reproducción de la comparación, controles)",
    ),
    (
        "qa130",
        r"^(matrix-rows|lotD)\.json$|^(lotD|repro-vs-head)\.log$",
        S,
        "regenerable",
        "Salida voluminosa (0,3-1,8 MB) de las herramientas versionadas sobre commits citados; se registra su SHA-256",
    ),
    ("qa130", r"^msg\.txt$", S, "historia Git", MSG),
    (
        "qa130s",
        r"\.py$",
        P,
        "documentation-root-migration/scripts/qa-1-3-0/{name}",
        "Medio de comparación del QA de la 1.3.0 (HTML, fragmentos, etiquetas)",
    ),
    # --- formato 1.4.0 (md140), PlantUML ---
    (
        "md140",
        r"^(locate_nested|nested_literals|typo_scan|sq_diff|reference_table|rewrite_links)\.py$",
        P,
        "documentation-format-migration/scripts/{name}",
        "Medio de la investigación de literales técnicos (1.4.0); la evidencia publicada no lo conserva",
    ),
    (
        "md140",
        r"^(nested|items)\.json$|^tl-before(-src)?\.json$|^typo\.txt$|^compare-(pure|note|final)\.json$|^accept\.json$",
        P,
        "documentation-format-migration/results/{name}",
        "Población, resultado intermedio o comparación de la conversión de predecessor-inventory (1.4.0)",
    ),
    (
        "md140",
        r"^tl\.json$",
        S,
        "doc/quality/experiments/technical-literals.json#after",
        "Igual al bloque «after» publicado",
    ),
    (
        "md140",
        r"^recovered\.json$",
        S,
        "doc/quality/experiments/technical-literals.json#recovered",
        "Lista de trabajo sustituida por «recovered» y «not_recovered» publicados",
    ),
    (
        "md140",
        r"^(check|rst-representation\.full)\.rst$|^std\.patch$|^rows\.txt$",
        S,
        "doc/standards/rst-representation.rst; doc/knowledge-base/references/index.rst",
        COPY + " (std.patch: 13/13 líneas añadidas)",
    ),
    ("md140", r"^html", D, "-", BUILD),
    (
        "plantuml-work",
        r"^(compare|dump|deps|replace)\.py$|^blocks\.txt$",
        P,
        "documentation-format-migration/scripts/plantuml/{name}",
        "Medio de la migración Mermaid a PlantUML (1.4.0), citado por plantuml-agent.md",
    ),
    (
        "plantuml-work",
        r"^(t|lr)/.*\.puml$",
        P,
        "documentation-format-migration/configuration/plantuml/{rel}",
        "Fuente de prueba del renderizado (orientación LR, prueba mínima)",
    ),
    ("plantuml-work", r".", D, "-", BUILD),
    (
        "plantuml-cmp",
        r".",
        D,
        "-",
        "Listado unzip -l de los JAR de PlantUML (GitHub y Maven Central); reconstruible desde los JAR de terceros",
    ),
    (
        "plantuml-dl-gh",
        r".",
        D,
        "-",
        "JAR de terceros y página de error de descarga; identidad (SHA-256) registrada en este inventario",
    ),
    (
        "plantuml-dl-mvn",
        r".",
        D,
        "-",
        "JAR de terceros y sus sumas de Maven Central; el SHA-256 del JAR está fijado en tools/documentation/diagrams/plantuml.py",
    ),
    (
        "puml130-exp",
        r"(^|/)(model|bad|v\d|p\d|first-name)\.puml$|^fakedot/dot$|^st\.txt$",
        P,
        "documentation-format-migration/configuration/plantuml-gate-controls/{rel}",
        "Entradas de los controles negativos del gate de diagramas (sin dot, dot falso, diagrama inválido) de la 1.3.0",
    ),
    ("puml130-exp", r".", D, "-", BUILD),
    (
        "puml121-standards",
        r"^(fixture-[ab](-bad|-nojava)?)/(conf\.py|index\.md)$|^model\.puml$|^nodot/[^/]*\.(puml|py|md)$",
        P,
        "documentation-format-migration/configuration/plantuml-1-2-1-fixtures/{rel}",
        "Fixtures de la evaluación de sphinxcontrib-plantuml de la 1.2.1 (falso verde sin Graphviz)",
    ),
    (
        "puml121-standards",
        r"^(dl|npm|venv|jar)/",
        D,
        "-",
        "Paquetes de terceros descargados (sphinxcontrib-plantuml, node-plantuml) o entorno",
    ),
    ("puml121-standards", r".", D, "-", BUILD),
    (
        "mmd-check",
        r".",
        S,
        "doc/ (diagramas PlantUML)",
        "Fuentes Mermaid y renders retirados al migrar a PlantUML; las fuentes .mmd tienen sus líneas en la historia",
    ),
    # --- validación en Windows del predecesor ---
    ("ev-ddffe96", r"/downloads/", D, "-", "Medio descargado de terceros"),
    (
        "ev-ddffe96",
        r".",
        P,
        "windows-validation-campaign/runs/20261125-222227-ddffe96cb470/{rel2}",
        "Evidencia de la ejecución en Windows del Responsable (qmd-evidence-ddffe96.7z), resumida en t42-results.rst; irrepetible sin el Responsable",
    ),
    (
        "val2",
        r"/downloads/",
        D,
        "-",
        "Medio descargado de terceros (Me at the zoo); se registra su SHA-256",
    ),
    (
        "val2",
        r".",
        P,
        "windows-validation-campaign/runs/20261125-214035-f3e041a1dafe/{rel2}",
        "Evidencia de la ejecución en Windows (qmd-validation-*.7z) cuyo resultado t33 está publicado",
    ),
    (
        "val3",
        r".",
        S,
        "windows-validation-campaign/runs/20261125-214035-f3e041a1dafe/",
        "Misma ejecución que val2 (los dos .7z de origen tienen el mismo SHA-256); difiere solo en que no tiene los -wal/-shm vacíos",
    ),
    ("t42-evidence", r"/downloads/", D, "-", "Medio descargado de terceros"),
    (
        "t42-evidence",
        r".",
        P,
        "windows-validation-campaign/runs/t42-candidate-1/{rel3}",
        "Evidencia de la ejecución en Windows de t42-candidate-1 (qmd-t42.7z), resumida en t42-results.rst",
    ),
    # --- predecesor ---
    (
        "qmd-research",
        r"\.py$",
        P,
        "reference-apk-static-analysis/scripts/{name}",
        "Medio del análisis estático de APK y del historial de documentos borrados de referencias (citado en requirements-analysis.rst)",
    ),
    (
        "qmd-research",
        r"^history/",
        P,
        "reference-apk-static-analysis/results/removed-documents/{name}",
        "Resultado de removed_paths.py por referencia",
    ),
    (
        "qmd-research",
        r"^out/[^/]+/(dex|strings|xml)\.json$",
        D,
        "-",
        "Extracción bruta de binarios de terceros (APK), regenerable con apk_inventory.py desde el APK; se registra su SHA-256",
    ),
    (
        "qmd-research",
        r"^out/",
        P,
        "reference-apk-static-analysis/results/{rel}",
        "Resultado del análisis estático (manifiesto, recursos, preferencias, diferencias entre versiones)",
    ),
    (
        "qmd-render",
        r"\.(md|mmd|json)$|^(candidates_260|discovery_data|section15|uc_270|flows|refactor|variants|plan_funcs)\.py$",
        I,
        "repositorio del predecesor (queued-media-downloader)",
        "Borrador o generador cuyo contenido está en la historia del predecesor o de ehangor (contención de literales: candidates_260 232/233, discovery_data 272/272, section15 222/222, uc_270 314/316)",
    ),
    (
        "qmd-render",
        r"^msg\d?\.txt$",
        S,
        "historia del predecesor",
        "Borrador de mensaje de commit del predecesor",
    ),
    ("qmd-render", r"\.png$|^p3/log\.txt$", D, "-", BUILD),
    ("qmd-render", r".", D, "-", GATES),
    (
        "qmd-scripts",
        r"\.(md|py)$",
        I,
        "repositorio del predecesor (queued-media-downloader)",
        "Borrador o guion de edición cuyo contenido está en la historia del predecesor (edit_ucs 97/99, integrate_analysis 77/78)",
    ),
    ("qmd-scripts", r"^msg\d?\.txt$", S, "historia del predecesor", MSG),
    (
        "qmd-dist",
        r".",
        D,
        "-",
        "Rueda construida del predecesor, reconstruible desde su repositorio publicado",
    ),
    ("qmd-fixture", r".", D, "-", PROBE),
    (
        "yt-dlp-gui-clone",
        r"^(README\.md|doc/.*|scripts/.*)$",
        P,
        "predecessor-analysis-space/snapshot/{rel}",
        "Espacio de análisis del predecesor (instantánea de diseño y ADR, guiones de medición); measure_footprint.py está citado por supplementary-specification.rst y ADR-0008",
    ),
    (
        "yt-dlp-gui-clone",
        r"^sandbox/(part1_sections_1_3|e1_work_section)\.md$",
        P,
        "predecessor-analysis-space/snapshot/{rel}",
        "Borrador de secciones del análisis del predecesor",
    ),
    (
        "yt-dlp-gui-clone",
        r"^sandbox/(import-linter-check|flat-layout-check|src-as-package-check|pytest-marker-check)/[^/]*(\.toml|\.py|\.lock)$|^sandbox/(import-linter-check|flat-layout-check|src-as-package-check)/(queued_media_downloader|src)/.*\.py$",
        P,
        "predecessor-analysis-space/snapshot/{rel}",
        "Prueba de diseño del predecesor (contratos de importación, disposición plana, marcadores de pytest)",
    ),
    (
        "yt-dlp-gui-clone",
        r"^sandbox/(t17-dash-probe/(served/sample\.mpd|state/logs/.*)|t23-webm-probe/sample\.mpd|t27-probe/served/.*\.(html|xml)|ffmpeg-vendor-t04/(checksums|expected)\.sha256)$",
        P,
        "predecessor-analysis-space/snapshot/{rel}",
        "Entrada o resultado textual de una sonda del predecesor (T04, T17, T23, T27)",
    ),
    (
        "yt-dlp-gui-clone",
        r"^sandbox/mermaid-check/ucm\.mmd$",
        S,
        "historia del predecesor",
        "Fuente Mermaid retirada; 10/10 líneas en la historia",
    ),
    (
        "yt-dlp-gui-clone",
        r"^sandbox/commit-messages/",
        S,
        "historia del predecesor",
        "Borradores de mensajes de commit del predecesor (36/41 asuntos en su historia; los otros 5 no se localizan y no tienen valor de reproducción)",
    ),
    (
        "yt-dlp-gui-clone",
        r"^reference/",
        S,
        "reference-material/ (versionado en ehangor)",
        "Material de terceros aportado por el Responsable; versionado en el repositorio",
    ),
    (
        "yt-dlp-gui-clone",
        r"^upstream/",
        D,
        "-",
        "Clones y distribuciones de terceros (inventario de referencias)",
    ),
    (
        "yt-dlp-gui-clone",
        r"^sandbox/(venv-|mermaid-check/node_modules|import-linter-check/\.venv|flat-layout-check/\.venv|ffmpeg-release-9\.0|ffmpeg-build-check|ffmpeg-vendor-t04/)",
        D,
        "-",
        "Entorno, paquetes o binarios de terceros (FFmpeg: SHA-256 e907b01f… registrado en reference-inventory.rst)",
    ),
    (
        "yt-dlp-gui-clone",
        r".",
        D,
        "-",
        "Medio sintético o binario de una sonda, salida construida o archivo vacío; reconstruible y sin valor de reproducción propio",
    ),
    # --- análisis de negocio y dominio 1.4.x ---
    (
        "biz-work",
        r"^(rel\.py|rel-before\.txt|rel-now\.txt)$",
        P,
        "domain-and-requirements-analysis/{sub2}/{name}",
        "Medio y línea base citados por business-agent.md",
    ),
    (
        "biz-work",
        r"^addrows\.py$",
        I,
        "doc/engineering/document-disposition.csv",
        EDIT + " (5/5)",
    ),
    ("biz-work", r"\.png$", D, "-", BUILD),
    ("biz-work", r".", D, "-", GATES),
    (
        "w142work",
        r"^disposition-view\.diff$",
        P,
        "domain-and-requirements-analysis/results/disposition-view.diff",
        "Diferencia de la vista citada por domain-agent-differential-run.md",
    ),
    (
        "w142work",
        r"^(dm-q|edit2)\.py$|^dm-.*\.rst$",
        I,
        "doc/analysis/domain-model.rst",
        EDIT + " (106/107, 20/22; dm-*.rst 114/116, 117/117, 15/16)",
    ),
    (
        "w142work",
        r"^fixul\.py$",
        D,
        "-",
        "Corrección tipográfica puntual de subrayados RST",
    ),
    ("w142work", r"^html", D, "-", BUILD),
    ("w142work", r".", D, "-", GATES),
    # --- herramientas de ingeniería (1.1.x-1.2.1) ---
    (
        "et",
        r"^(docpaths|moved_compliance_tests)\.py$",
        P,
        "engineering-mechanism-verification/scripts/{name}",
        "Medio de la verificación de las herramientas de ingeniería de la 1.2.0 (rutas de documentos, pruebas trasladadas)",
    ),
    (
        "et",
        r"^(annul-hookspath|clean-clone-hooks|obl|baseline-per-file|baseline-crm)\.txt$|^pop(-full)?\.json$",
        P,
        "engineering-mechanism-verification/results/engineering-tools-1-2-0/{name}",
        "Medio o resultado de la verificación de las herramientas de ingeniería (anulación de hooksPath, población de pruebas, rutas de documentos)",
    ),
    (
        "et",
        r"^baseline-(all-)?ids\.txt$",
        S,
        "regenerable con pytest --collect-only",
        "Lista de identificadores de pruebas de un commit versionado; reconstruible",
    ),
    ("et", r"^clone-venv/", D, "-", VENV),
    (
        "et",
        r"^(env\.sh|gitenv|msg\.txt)$",
        D,
        "-",
        "Variables de entorno o identidad Git ya documentadas en common.md; mensaje de un commit vacío de prueba",
    ),
    ("et", r".", D, "-", GATES),
    (
        "eng121-scratch",
        r"^(nullify2?\.py|nullify2?\.json|dump_(old|new)\.py|old\.json|new\.json|pop-final\.json|run-checks\.(json|log))$",
        S,
        "engineering-mechanism-verification/ (copia de ev121/engineering)",
        "Idéntico byte a byte a ev121/engineering",
    ),
    (
        "eng121-scratch",
        r"^(inv1|inv2|vm)\.py$",
        I,
        "doc/engineering/mechanism-inventory.rst; doc/quality/verification-model.rst",
        EDIT + " (38/39, 71/73, 100/102)",
    ),
    (
        "eng121-scratch",
        r"^show\.py$",
        P,
        "engineering-mechanism-verification/scripts/show_rst_negative_cases.py",
        "Muestra los casos negativos RST de las pruebas (diagnóstico de la 1.2.1)",
    ),
    ("eng121-scratch", r"^(d1|ri)[-_.].*$|^r/", S, "historia Git", COPY),
    ("eng121-scratch", r"^b/", D, "-", BUILD),
    ("eng121-scratch", r".", D, "-", GATES),
    (
        "scratch121-standards",
        r"^(qa_index2?|cm)\.py$|^g14\.md$",
        I,
        "doc/standards/index.rst; doc/standards/configuration-management.rst",
        EDIT + " (cm 23/28, g14 60/61)",
    ),
    (
        "scratch121-standards",
        r"^(cand|current|files|deleted)\.txt$",
        S,
        "historia Git",
        "Listados de archivos del repositorio en un commit; reconstruibles con git",
    ),
    ("scratch121-standards", r"^msg\.txt$", D, "-", PROBE),
    ("scratch121-standards", r".", D, "-", GATES),
    (
        "scratch-standards",
        r"^count\.py$|^other25\.txt$",
        D,
        "-",
        "Recuento puntual de filas y listado de archivos reconstruibles",
    ),
    (
        "scratch-standards",
        r".",
        D,
        "-",
        PROBE + " (repositorio y sitios Sphinx mínimos de prueba)",
    ),
    ("rsttools-scratch", r"^(uc01\.rst|i2-now\.md)$", S, "historia Git", COPY),
    (
        "rsttools-scratch",
        r".",
        D,
        "-",
        PROBE + " (proyecto Sphinx mixto Markdown/RST de prueba)",
    ),
    # --- pequeños ---
    (
        "refs-work",
        r".",
        I,
        "doc/knowledge-base/research/kaupamex-inventory.csv",
        EDIT + " (13/14)",
    ),
    (
        "reqa-msgs",
        r".",
        S,
        "historia Git",
        "Mensajes de commits extraídos con git log para validarlos; reconstruibles desde los commits",
    ),
    (
        "reqa2-tools",
        r"^probe2?$",
        P,
        "independent-audit/configuration/{name}",
        "Entrada del control de anulación de remolques (RQA-02)",
    ),
    ("reqa2-tools", r"^msg$", S, "historia Git", MSG),
    (
        "hidden141",
        r".",
        D,
        "-",
        "SHA de HEAD de cuatro clones de referencia (41 bytes); registrados en el inventario de referencias",
    ),
    (
        "hidden142",
        r".",
        D,
        "-",
        "SHA de HEAD de cuatro clones de referencia (41 bytes); registrados en el inventario de referencias",
    ),
    (
        "lvs-aar",
        r".",
        D,
        "-",
        "AAR de terceros y su extracción; identidad (SHA-256 fb48473d…) registrada en reference-inventory.rst",
    ),
    (
        "ffdl",
        r".",
        D,
        "-",
        "Build de FFmpeg de terceros; SHA-256 e907b01f… registrado en reference-inventory.rst",
    ),
    ("dltest", r".", D, "-", PROBE + " (sitio Sphinx mínimo con :download:)"),
    ("sq", r".", D, "-", PROBE + " (sitio Sphinx mínimo)"),
    ("dt", r".", D, "-", PROBE + " (sitio Sphinx mínimo)"),
    ("t12probe", r".", D, "-", "Medio sintético de una sonda local; reconstruible"),
    (
        "thyrox-eval-scratch",
        r"^(census|conform)\.py$|^verify_copy\.sh$",
        PI,
        "recovery-inventory/transfer/thyrox-evaluation/scripts/{name}",
        "Medio citado por thyrox-evaluation/findings (fuera del write_scope); se conserva para que la coordinación lo traslade",
    ),
    (
        "thyrox-eval-scratch",
        r"^(cited|tids|runs|links|out)\.txt$",
        PI,
        "recovery-inventory/transfer/thyrox-evaluation/results/{name}",
        "Resultado pequeño del censo de Thyrox (fuera del write_scope)",
    ),
    (
        "thyrox-eval-scratch",
        r"^(wb-.*|tree|copy)\.tsv$|^claims\.jsonl$",
        S,
        "regenerable desde /tmp/thyrox (git ls-tree, git show)",
        "Listado o datos de un repositorio de referencia, regenerables con las órdenes de thyrox-evaluation/findings",
    ),
    (
        "thyrox-eval-scratch",
        r"^(pcr|html)/",
        D,
        "-",
        "Copia de un repositorio de referencia o construcción",
    ),
    (
        "thyrox-eval-scratch",
        r"^(disposition-view2?\.diff|disp\.rst)$",
        S,
        "doc/engineering/document-disposition.rst",
        "Vista generada o su diferencia; thyrox-evaluation/findings/proposals.md la reproduce",
    ),
    ("thyrox-eval-scratch", r".", D, "-", GATES),
    # --- terceros ---
    (
        "VidBee-d483045",
        r".",
        D,
        "-",
        "Copia de terceros (VidBee d483045), registrada en reference-inventory.rst",
    ),
    (
        "gt-ref",
        r".",
        D,
        "-",
        "Clones de terceros (NewPipe, NewPipeExtractor), registrados en reference-inventory.rst",
    ),
    (
        "ref-history",
        r".",
        D,
        "-",
        "Documentos borrados de repositorios de terceros, recuperables con git show en las revisiones registradas en reference-inventory.rst",
    ),
    (
        "ref-new",
        r".",
        D,
        "-",
        "Clones de terceros registrados en reference-inventory.rst",
    ),
    (
        "ytdlp-new",
        r".",
        D,
        "-",
        "Distribución de fuentes de yt-dlp 2026.11.23 (SHA-256 del .tar.gz registrado en reference-inventory.rst)",
    ),
    (
        "thyrox-dev",
        r".",
        D,
        "-",
        "Copia sin Git de src/ y tests/ de Thyrox, registrada en reference-inventory.rst",
    ),
    (
        "thyrox-pcr",
        r".",
        D,
        "-",
        "Copia sin Git de src/ y tests/ de Thyrox, registrada en reference-inventory.rst",
    ),
    # --- copias completas del repositorio ---
    ("md-base", r".", D, "-", VENV),
    ("md2-base", r".", D, "-", VENV),
    ("auditf-before", r".", D, "-", VENV),
    ("icltest", r".", D, "-", VENV),
    ("merge121-standards", r".", D, "-", VENV),
]
COMPILED = [(d, re.compile(rx), disp, dest, why) for d, rx, disp, dest, why in RULES]


def target(dest, rel):
    """Expande los marcadores del destino para un archivo de ruta relativa ``rel``."""
    parts = rel.split("/")
    name = parts[-1]
    sub = "scripts" if name.endswith(".py") else "results"
    sub2 = "scripts" if name.endswith(".py") else "results"
    rel2 = "/".join(parts[2:]) if len(parts) > 2 else rel
    rel3 = "/".join(parts[2:]) if len(parts) > 2 else rel
    if rel.startswith("neg/"):
        rel = rel[len("neg/") :]
    if rel.startswith("qmd-validation/runs/"):
        rel2 = "/".join(parts[3:])
    elif rel.startswith("20261125-"):
        rel2 = "/".join(parts[1:])
    if rel.startswith("qmd-t42/t42-candidate-1/"):
        rel3 = "/".join(parts[2:])
    if rel.startswith("out/"):
        rel = rel[len("out/") :]
    for prefix in ("fixture", "t/", "lr/"):
        pass
    rel2 = rel2.replace("/state/", "/queue-state/")
    rel3 = rel3.replace("/state/", "/queue-state/")
    rel = rel.replace("/state/", "/queue-state/")
    return dest.format(name=name, rel=rel, rel2=rel2, rel3=rel3, sub=sub, sub2=sub2)


out = csv.writer(
    open(out_path, "w", encoding="utf-8", newline=""),
    delimiter="\t",
    lineterminator="\n",
)
out.writerow(
    [
        "dir",
        "path",
        "size",
        "sha256",
        "disposition",
        "destination",
        "justification",
        "evidence",
    ]
)
unclassified = 0
for row in csv.DictReader(open(scan_path, encoding="utf-8"), delimiter="\t"):
    d, path = row["dir"], row["path"]
    rel = path[len("/tmp/" + d + "/") :]
    if row["in_ehangor"] == "SKIPDIR":
        out.writerow([d, path, "-", "-", D, "-", VENV, "Inspeccionado (nombre)"])
        continue
    if row["in_ehangor"] == "1":
        commit, opath = ORIGIN.get(row["blob"], ("?", "?"))
        if row["blob"] in HEAD:
            out.writerow(
                [
                    d,
                    path,
                    row["size"],
                    row["sha256"],
                    I,
                    HEAD[row["blob"]],
                    "Blob idéntico presente en el árbol actual",
                    f"Ejecutado (blob {row['blob'][:12]})",
                ]
            )
        else:
            out.writerow(
                [
                    d,
                    path,
                    row["size"],
                    row["sha256"],
                    S,
                    f"{opath}@{commit}",
                    "Blob idéntico versionado en la historia; sustituido después",
                    f"Ejecutado (blob {row['blob'][:12]}, commit {commit})",
                ]
            )
        continue
    if row["in_qmd"] == "1":
        out.writerow(
            [
                d,
                path,
                row["size"],
                row["sha256"],
                I,
                "repositorio del predecesor (queued-media-downloader)",
                "Blob idéntico en la historia del predecesor publicado",
                f"Ejecutado (blob {row['blob'][:12]})",
            ]
        )
        continue
    for rd, rx, disp, dest, why in COMPILED:
        if rd == d and rx.search(rel):
            c = CONTAINED.get(path)
            ev = "Inspeccionado"
            if c and c[0]:
                ev = f"Inspeccionado; líneas en la historia {c[1]}/{c[0]} (predecesor {c[2]}/{c[0]})"
            dst = target(dest, rel) if disp in (P, PI) else dest
            out.writerow([d, path, row["size"], row["sha256"], disp, dst, why, ev])
            break
    else:
        unclassified += 1
        print("UNCLASSIFIED", path)
sys.exit(1 if unclassified else 0)
