# Traslado de la documentación a doc/ y conversión de Markdown a RST

Actividad `documentation-root-migration` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar los guiones propios de inventario, conversión por lotes y controles de anulación, el esquema de etiquetas, el encargo común y los informes de auditoría de la reorganización documental.

## Autoridades de destino

- `doc/engineering/documentation-strategy.rst`
- `doc/engineering/document-disposition.rst`
- `doc/standards/rst-representation.rst`

## Evidencia publicada

- `doc/quality/experiments/path-dependencies.json`
- `doc/quality/experiments/internal-links.json`
- `doc/quality/experiments/rst-label-map.csv`
- `doc/quality/experiments/documentation-baseline.json`
- `doc/quality/experiments/documentation-move-checks.json`

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/path_dependencies.py` | script | `c26d7b5f7d14…` | sin hash registrado |
| `scripts/anchor_labels.py` | script | `f8ab288abd39…` | sin hash registrado |
| `scripts/documentation_baseline.py` | script | `2aefd4530159…` | sin hash registrado |
| `scripts/convert_lot.sh` | script | `b78b2ec8dac6…` | sin hash registrado |
| `scripts/lot_commit.sh` | script | `9ac8d140ac9a…` | sin hash registrado |
| `scripts/sync_disposition.py` | script | `124bec625601…` | sin hash registrado |
| `scripts/precorrect2.py` | script | `c465a31bcdb4…` | sin hash registrado |
| `scripts/nullify.py` | script | `b511b0d43e5d…` | sin hash registrado |
| `scripts/nullify2.py` | script | `f67750f91485…` | sin hash registrado |
| `configuration/label-scheme.md` | configuration | `765cd38e4a9a…` | sin hash registrado |
| `assignments/common-context.md` | assignment | `8ffd53069b84…` | sin hash registrado |
| `assignments/audit-brief.md` | assignment | `e631f842108f…` | sin hash registrado |
| `findings/audit-lots-a-b-c.md` | finding | `7da08a6c505a…` | sin hash registrado |
| `findings/audit-lot-f.md` | finding | `4f4c3083adb1…` | sin hash registrado |
| `findings/integral-audit.md` | finding | `7324457ec42b…` | sin hash registrado |
| `findings/integral-audit-reverification.md` | finding | `753a0fec05a1…` | sin hash registrado |

Los nombres de los guiones se conservan tal como se usaron (identidad por nombre y
SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `python3 -I scripts/path_dependencies.py <salida>.json` desde un árbol en 9f2b0e9 regenera path-dependencies.json igual salvo el campo date (comprobado en esta recuperación).
- `python scripts/anchor_labels.py --root docs/source --json <j> --csv <c>` desde un árbol en 355e60d con el entorno del proyecto regenera rst-label-map.csv byte a byte y el summary y collisions de internal-links.json (comprobado).
- documentation_baseline.py ejecuta los gates y una construcción: no se reprodujo.

## Verificación de la recuperación

- Ningún medio de la 1.3.0 tiene SHA-256 registrado en la evidencia publicada; la identidad se apoya en la regeneración.
- path_dependencies.py en un árbol de 9f2b0e9 regenera path-dependencies.json igual salvo date.
- anchor_labels.py en un árbol de 355e60d regenera rst-label-map.csv byte a byte (481e1d73…) y el summary y collisions de internal-links.json; la salida completa no es igual a internal-links-full.json (diferido).
- documentation_baseline.py no se reprodujo (ejecuta gates y una construcción).

## Limitaciones

- Los guiones contienen rutas de /tmp/ev130 y /tmp/ehangor.
- Los resultados brutos de comparación por lotes y el inventario completo de enlaces (1,1 MB) quedan diferidos con su SHA-256 en el inventario de recuperación.

## No conservado (con disposición)

- `/tmp/ev130/rst-label-map.csv` — INTEGRATED: Idéntico byte a byte a la evidencia publicada
- `/tmp/ev130/move-checks.json` — INTEGRATED: Igual a la evidencia publicada salvo el campo description añadido
- `/tmp/ev130/internal-links-full.json` — SUPERSEDED (antes DEFERRED): Regenerado en la segunda pasada con scripts/anchor_labels.py desde 355e60d: summary, collisions y labels iguales; 2695/2706 enlaces iguales; los 11 restantes difieren solo en «resolved» de enlaces de terceros que salen de la raíz (depende de la ruta del clon). No se versiona; SHA-256 registrado
- `/tmp/ev130/accepted.json` — SUPERSEDED (antes DEFERRED): Igual a rst-conversion-accepted-differences.json salvo «description», que la evidencia publicada reescribió
- `/tmp/ev130/full-compare.json` — SUPERSEDED (antes DEFERRED): Todas sus claves son iguales a rst-conversion-comparison.json, que añade description, source_commit, converter_commit, exit_code y verdict
- `/tmp/ev130/lots` — PRESERVED_AS_EVIDENCE (antes DEFERRED): Conservado en results/lots/ (18 archivos); E y F citados por audit-lot-f.md
- `/tmp/ev130/rsttools-pilot-accepted.json, rsttools-pilot-evidence.json` — PRESERVED_AS_EVIDENCE (antes DEFERRED): Conservados en results/rsttools-pilot/; verification-model.rst cita el registro como «fuera del repositorio»
- `/tmp/ev130/fix` — SUPERSEDED (antes DEFERRED): before/, old/ y new/ son blobs de la historia salvo conv.log y document-disposition.rst (idénticos en old y new, regenerables); fix.diff: 16/16 líneas añadidas presentes en la historia
- `/tmp/ev130 (*-checks.json, *-checks.log, make.log, *.out, README.*.md, diagrams-gate-proposal.diff, rsttools/nullify.log)` — DISCARDED (antes DEFERRED): Salidas de gates descartadas salvo qa130-checks.json, reqa130-checks.json/.log y rsttools/nullify.log (conservados en results/); README.*.md son blobs de la historia; diagrams-gate-proposal.diff integrado (su línea está en la historia)

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.

## Segunda pasada de recuperación

Medios y resultados de las auditorías de lotes A-C, D-E e integral, del piloto de rsttools, del QA de la 1.3.0, de las comparaciones por lote y de la simulación de inventario; generador de la matriz inicial de disposición (1.2.0).

Procedencia: `/tmp/audit-abc-scripts`, `/tmp/audit-abc-work`, `/tmp/audit-de`, `/tmp/auditf`, `/tmp/ev130`, `/tmp/inv130`, `/tmp/pilot130`, `/tmp/qa130`, `/tmp/qa130s`, `/tmp/ev111`.

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `scripts/audit-lots-a-b-c/ids.py` | script | `3f2f9d65626d…` | `audit-abc-scripts/ids.py` |
| `scripts/audit-lots-a-b-c/excerpt.py` | script | `60f90576f9cd…` | `audit-abc-scripts/excerpt.py` |
| `results/audit-lots-a-b-c/nested_code.out.json` | result | `fb03101bd5ad…` | `audit-abc-scripts/nested_code.out.json` |
| `scripts/audit-lots-a-b-c/html_compare.py` | script | `74089a406ac9…` | `audit-abc-scripts/html_compare.py` |
| `scripts/audit-lots-a-b-c/nested_code.py` | script | `c0555aa72f5c…` | `audit-abc-scripts/nested_code.py` |
| `scripts/audit-lots-a-b-c/structure_compare.py` | script | `7b4dfd8881b5…` | `audit-abc-scripts/structure_compare.py` |
| `scripts/audit-lots-a-b-c/compliance_compare.py` | script | `6b130e8f136c…` | `audit-abc-scripts/compliance_compare.py` |
| `results/audit-lots-a-b-c/html-B.json` | result | `dba5560d3ef6…` | `audit-abc-work/html-B.json` |
| `results/audit-lots-a-b-c/ref-A.txt` | result | `068ec6b4be6b…` | `audit-abc-work/ref-A.txt` |
| `results/audit-lots-a-b-c/html-C.json` | result | `4487e6200f1c…` | `audit-abc-work/html-C.json` |
| `results/audit-lots-a-b-c/nested-C.json` | result | `fb03101bd5ad…` | `audit-abc-work/nested-C.json` |
| `results/audit-lots-a-b-c/pop-C.txt` | result | `cc4848de6ff2…` | `audit-abc-work/pop-C.txt` |
| `results/audit-lots-a-b-c/ref-A.json` | result | `dae6e2845c40…` | `audit-abc-work/ref-A.json` |
| `results/audit-lots-a-b-c/ref-B.txt` | result | `7c67482c81cd…` | `audit-abc-work/ref-B.txt` |
| `results/audit-lots-a-b-c/nested-A.json` | result | `d9d1c16e8dfa…` | `audit-abc-work/nested-A.json` |
| `results/audit-lots-a-b-c/pop-B.txt` | result | `4489a813d0aa…` | `audit-abc-work/pop-B.txt` |
| `results/audit-lots-a-b-c/pop-A.txt` | result | `ef89add01397…` | `audit-abc-work/pop-A.txt` |
| `results/audit-lots-a-b-c/nested-B.json` | result | `64a17dd18f8e…` | `audit-abc-work/nested-B.json` |
| `results/audit-lots-a-b-c/links-diff.txt` | result | `9395dd26ffcd…` | `audit-abc-work/links-diff.txt` |
| `results/audit-lots-a-b-c/html-A.json` | result | `9e2787e8bdf9…` | `audit-abc-work/html-A.json` |
| `results/audit-lots-a-b-c/ref-C.txt` | result | `899afee538ba…` | `audit-abc-work/ref-C.txt` |
| `results/audit-lots-a-b-c/ref-C.json` | result | `a3b384f9aaa9…` | `audit-abc-work/ref-C.json` |
| `results/audit-lots-a-b-c/ref-B.json` | result | `7df475ca6cca…` | `audit-abc-work/ref-B.json` |
| `results/audit-lots-a-b-c/shots/wvc-new.png` | result | `844094b782bd…` | `audit-abc-work/shots/wvc-new.png` |
| `results/audit-lots-a-b-c/shots/fi-old.png` | result | `c14dbef49d47…` | `audit-abc-work/shots/fi-old.png` |
| `results/audit-lots-a-b-c/shots/wvc-old.png` | result | `12a48b25faa7…` | `audit-abc-work/shots/wvc-old.png` |
| `results/audit-lots-a-b-c/shots/git-new.png` | result | `5713c7201fd9…` | `audit-abc-work/shots/git-new.png` |
| `results/audit-lots-a-b-c/shots/git-old.png` | result | `7380f83c22e4…` | `audit-abc-work/shots/git-old.png` |
| `results/audit-lots-a-b-c/shots/e3-new.png` | result | `6436e1ffdc4a…` | `audit-abc-work/shots/e3-new.png` |
| `results/audit-lots-a-b-c/shots/cm-new.png` | result | `d9d49428f2aa…` | `audit-abc-work/shots/cm-new.png` |
| `results/audit-lots-a-b-c/shots/cm-old.png` | result | `d9d49428f2aa…` | `audit-abc-work/shots/cm-old.png` |
| `results/audit-lots-a-b-c/shots/fi-new.png` | result | `41f07f2b23c7…` | `audit-abc-work/shots/fi-new.png` |
| `results/audit-lots-a-b-c/shots/e3-old.png` | result | `6436e1ffdc4a…` | `audit-abc-work/shots/e3-old.png` |
| `results/audit-lots-d-e/pop.txt` | result | `0fc42626d57b…` | `audit-de/pop.txt` |
| `results/audit-lots-d-e/pop-raw.txt` | result | `f87cb818e90f…` | `audit-de/pop-raw.txt` |
| `results/audit-lots-d-e/architecture_decisions_adr-0032-reusable-engine-and-platform-capabilities.html.json` | result | `435cbe374eae…` | `audit-de/out/architecture_decisions_adr-0032-reusable-engine-and-platform-capabilities.html.json` |
| `results/audit-lots-d-e/architecture_decisions_adr-0024-verification-by-tdd-and-review-focus.html.json` | result | `fbdae203a5f0…` | `audit-de/out/architecture_decisions_adr-0024-verification-by-tdd-and-review-focus.html.json` |
| `results/audit-lots-d-e/architecture_decisions_adr-0035-derived-results-and-stage-composition.html.json` | result | `8de0894c874c…` | `audit-de/out/architecture_decisions_adr-0035-derived-results-and-stage-composition.html.json` |
| `results/audit-lots-d-e/.html.json` | result | `38d6c4b6d81f…` | `audit-de/out/.html.json` |
| `results/audit-lots-d-e/architecture_decisions_adr-0036-commercial-entitlement-boundary.html.json` | result | `3e3a0b0ffa34…` | `audit-de/out/architecture_decisions_adr-0036-commercial-entitlement-boundary.html.json` |
| `results/audit-lots-d-e/business_index.html.json` | result | `792d1685b681…` | `audit-de/out/business_index.html.json` |
| `results/audit-lots-d-e/engineering_validation-use-case-model.html.json` | result | `65a413d15afd…` | `audit-de/out/engineering_validation-use-case-model.html.json` |
| `results/audit-lots-d-e/architecture_decisions_adr-0022-hybrid-approach-and-task-decomposition.html.json` | result | `99ca24648676…` | `audit-de/out/architecture_decisions_adr-0022-hybrid-approach-and-task-decomposition.html.json` |
| `results/audit-lots-d-e/architecture_decisions_adr-0023-roles-and-scope-boxed-iterations.html.json` | result | `631f6f13a8a6…` | `audit-de/out/architecture_decisions_adr-0023-roles-and-scope-boxed-iterations.html.json` |
| `scripts/audit-lots-d-e/htmlcmp.py` | script | `46012beb7769…` | `audit-de/tools/htmlcmp.py` |
| `results/integral-audit/snap-before.json` | result | `5d8808f30e86…` | `auditf/snap-before.json` |
| `results/integral-audit/docs.txt` | result | `6c8b7aa746b0…` | `auditf/docs.txt` |
| `results/integral-audit/catalogs.json` | result | `54b5d2531b97…` | `auditf/catalogs.json` |
| `results/integral-audit/dt.json` | result | `52cf783d3f92…` | `auditf/dt.json` |
| `results/integral-audit/html.json` | result | `6d93a408755a…` | `auditf/html.json` |
| `results/integral-audit/cc.json` | result | `6106133b1eff…` | `auditf/cc.json` |
| `results/integral-audit/neg-cat.json` | result | `237e7aa8d2ef…` | `auditf/neg-cat.json` |
| `configuration/integral-audit-negative-control/doc/requirements/supplementary-specification.md` | configuration | `478a75213940…` | `auditf/neg/doc/requirements/supplementary-specification.md` |
| `configuration/integral-audit-negative-control/doc/requirements/business-rules.md` | configuration | `32552200eb99…` | `auditf/neg/doc/requirements/business-rules.md` |
| `configuration/integral-audit-negative-control/doc/requirements/use-cases/uc-05-cancel-job.md` | configuration | `766cf3d81e46…` | `auditf/neg/doc/requirements/use-cases/uc-05-cancel-job.md` |
| `scripts/integral-audit/compare_html.py` | script | `65d989d4e870…` | `auditf/scripts/compare_html.py` |
| `scripts/integral-audit/compare_doctrees.py` | script | `11ff863f663e…` | `auditf/scripts/compare_doctrees.py` |
| `scripts/integral-audit/compare_f.py` | script | `74ecac009376…` | `auditf/scripts/compare_f.py` |
| `scripts/integral-audit/catalogs.py` | script | `df38e1f4c85e…` | `auditf/scripts/catalogs.py` |
| `scripts/integral-audit/classify_html.py` | script | `d5af177ecd16…` | `auditf/scripts/classify_html.py` |
| `scripts/build_disposition_csv.py` | script | `2527072cc566…` | `ev111/build_disposition_csv.py` |
| `results/inventory-simulation/sim-record.json` | result | `e2d752f66b18…` | `inv130/sim-record.json` |
| `results/inventory-simulation/sim-pytest.txt` | result | `5f7e47951741…` | `inv130/sim-pytest.txt` |
| `results/inventory-simulation/sim-gates.out` | result | `77bfa72b20ac…` | `inv130/sim-gates.out` |
| `results/inventory-simulation/sim.out` | result | `344e39ef55e9…` | `inv130/sim.out` |
| `results/rsttools-pilot/build.log` | result | `4e6f34c6d244…` | `pilot130/build.log` |
| `results/rsttools-pilot/batch-compare.log` | result | `265c630d686e…` | `pilot130/batch-compare.log` |
| `results/rsttools-pilot/convert.log` | result | `f88036624aaf…` | `pilot130/convert.log` |
| `results/rsttools-pilot/requirements.log` | result | `7ab2738d4eaa…` | `pilot130/requirements.log` |
| `results/rsttools-pilot/req-base.json` | result | `73ae1410126c…` | `pilot130/req-base.json` |
| `results/rsttools-pilot/orig.log` | result | `2a8aad2e832c…` | `pilot130/orig.log` |
| `results/rsttools-pilot/compare.json` | result | `96da031453cd…` | `pilot130/compare.json` |
| `results/rsttools-pilot/nullify.log` | result | `00ce199312e6…` | `pilot130/nullify.log` |
| `results/rsttools-pilot/links.log` | result | `ff8dcb778f38…` | `pilot130/links.log` |
| `results/rsttools-pilot/batch-build.log` | result | `13f523fcb677…` | `pilot130/batch-build.log` |
| `results/rsttools-pilot/compliance.log` | result | `d5e483f158e1…` | `pilot130/compliance.log` |
| `results/rsttools-pilot/compare.log` | result | `363ec3b2dc3a…` | `pilot130/compare.log` |
| `results/rsttools-pilot/toctree.log` | result | `cedda3568e67…` | `pilot130/toctree.log` |
| `results/rsttools-pilot/precorrect.log` | result | `39ef92b3bba1…` | `pilot130/precorrect.log` |
| `scripts/rsttools-pilot/precorrect.py` | script | `10b1f186f89e…` | `pilot130/scripts/precorrect.py` |
| `scripts/rsttools-pilot/run.sh` | script | `4b1e7afb3a6d…` | `pilot130/scripts/run.sh` |
| `scripts/rsttools-pilot/diag.py` | script | `a9601a7f36ac…` | `pilot130/scripts/diag.py` |
| `scripts/rsttools-pilot/nullify.py` | script | `4b6f2e96e1f7…` | `pilot130/scripts/nullify.py` |
| `scripts/rsttools-pilot/diag2.py` | script | `f115cd145660…` | `pilot130/scripts/diag2.py` |
| `results/qa-1-3-0/htmlD.txt` | result | `e6b07a6ff860…` | `qa130/htmlD.txt` |
| `results/qa-1-3-0/sat.txt` | result | `662a2f5f5ab7…` | `qa130/sat.txt` |
| `results/qa-1-3-0/lotE.json` | result | `c628f3df4d15…` | `qa130/lotE.json` |
| `results/qa-1-3-0/repro-compare.log` | result | `d0fcabd68cce…` | `qa130/repro-compare.log` |
| `results/qa-1-3-0/converted-md.txt` | result | `671ff93a80cf…` | `qa130/converted-md.txt` |
| `results/qa-1-3-0/repro-convert.log` | result | `4a55523d93b7…` | `qa130/repro-convert.log` |
| `results/qa-1-3-0/repro-compare.json` | result | `9f800b97760c…` | `qa130/repro-compare.json` |
| `results/qa-1-3-0/lotE.log` | result | `41df24b01aed…` | `qa130/lotE.log` |
| `results/qa-1-3-0/cmp-1d129ac-head.log` | result | `ef9ef6e67955…` | `qa130/cmp-1d129ac-head.log` |
| `results/qa-1-3-0/job-queue.puml` | result | `528feed65e95…` | `qa130/diag/job-queue.puml` |
| `scripts/qa-1-3-0/ucsplit.py` | script | `b5dcedcc5ef3…` | `qa130s/ucsplit.py` |
| `scripts/qa-1-3-0/htmlcmp.py` | script | `c5f0233c5fbd…` | `qa130s/htmlcmp.py` |
| `scripts/qa-1-3-0/fragcmp.py` | script | `9080f95e4b60…` | `qa130s/fragcmp.py` |
| `scripts/qa-1-3-0/tagcmp.py` | script | `c8858b914467…` | `qa130s/tagcmp.py` |
| `results/qa130-checks.json` | result | `335c0942f8c6…` | `ev130/qa130-checks.json` |
| `results/rsttools-pilot/rsttools-pilot-evidence.json` | result | `e14d2a3dea32…` | `ev130/rsttools-pilot-evidence.json` |
| `results/reqa130-checks.log` | result | `32673a62a547…` | `ev130/reqa130-checks.log` |
| `results/rsttools-pilot/rsttools-pilot-accepted.json` | result | `a83263e210c5…` | `ev130/rsttools-pilot-accepted.json` |
| `results/reqa130-checks.json` | result | `5b5b3ec53e3c…` | `ev130/reqa130-checks.json` |
| `results/lots/B-compare.log` | result | `a899f6f98cfe…` | `ev130/lots/B-compare.log` |
| `results/lots/D-convert.log` | result | `2f044b225f86…` | `ev130/lots/D-convert.log` |
| `results/lots/F-convert.log` | result | `31c42794267d…` | `ev130/lots/F-convert.log` |
| `results/lots/C-compare.json` | result | `b8ed7443cdca…` | `ev130/lots/C-compare.json` |
| `results/lots/B-convert.log` | result | `0226b8c3862e…` | `ev130/lots/B-convert.log` |
| `results/lots/D-compare.log` | result | `004474379224…` | `ev130/lots/D-compare.log` |
| `results/lots/E-compare.json` | result | `a9b4447fc04f…` | `ev130/lots/E-compare.json` |
| `results/lots/E-compare.log` | result | `1d0345befa3c…` | `ev130/lots/E-compare.log` |
| `results/lots/A-convert.log` | result | `da08c56068da…` | `ev130/lots/A-convert.log` |
| `results/lots/D-compare.json` | result | `db49d680998d…` | `ev130/lots/D-compare.json` |
| `results/lots/A-compare.log` | result | `bfda4d3936e6…` | `ev130/lots/A-compare.log` |
| `results/lots/F-compare.json` | result | `6106133b1eff…` | `ev130/lots/F-compare.json` |
| `results/lots/A-compare.json` | result | `8638bd5ce1c5…` | `ev130/lots/A-compare.json` |
| `results/lots/C-convert.log` | result | `18f0c220a76b…` | `ev130/lots/C-convert.log` |
| `results/lots/C-compare.log` | result | `3c941717cf10…` | `ev130/lots/C-compare.log` |
| `results/lots/E-convert.log` | result | `a2a26c4ddec7…` | `ev130/lots/E-convert.log` |
| `results/lots/F-compare.log` | result | `55de8c64766b…` | `ev130/lots/F-compare.log` |
| `results/lots/B-compare.json` | result | `06d92de72936…` | `ev130/lots/B-compare.json` |

Reproducción:

- scripts/rsttools-pilot/run.sh WORKTREE reproduce el piloto fuera del repositorio (rutas fijas /tmp/pilot130 y /tmp/ev130).
- scripts/integral-audit/compare_f.py y compare_doctrees.py regeneran cmp.json y neg.json (no conservados, SHA-256 en el inventario) desde los commits citados por integral-audit.md.

Disposición del resto de esos directorios: `recovery-inventory/inventory.tsv`.
