# Hallazgos de la auditoría inicial de la ejecución 1.2.0 (instrucción 1.2.1, §20 a §25 y §40)

- **Agente:** audit (QA de auditoría inicial). Worktree `/tmp/wt121-audit`, rama `ws/audit` en `267451a` (= `2a7e964` + `agent-coordination.md` y su entrada en `project-management/index.md`). Venv `/tmp/venv121-audit`.
- **Fecha:** 2026-11-28 (UTC).
- **Alcance:** solo lectura del repositorio; ningún commit; ningún archivo del repositorio modificado (`git status --short` vacío al terminar). Los guiones de comparación se ejecutaron desde `/tmp/audit121-scratch/` (fuera del repositorio) y se retiraron al terminar.
- **Convención:** **[H]** hecho comprobado con la orden indicada; **[D]** declaración de un documento o mensaje de commit no comprobada por mí; **[I]** hipótesis o inferencia, marcada como tal.

## 0. Método

1. Grafo: `git log --graph --format='%h %p | %s' 2409ffe..2a7e964` (57 commits). Base común de los cinco frentes: `git merge-base <p1> <p2>` = `cf43cf5` para los cinco merges de frentes; `2a8922c` para `df5ca96`.
2. Conflictos reales: `git show --remerge-diff <merge>` (Git 2.43). Muestra los conflictos que Git habría producido **y** cualquier edición manual hecha en el merge aunque no hubiera conflicto.
3. Pérdida de contenido de cada frente: guion propio que, por archivo de `git diff -M cf43cf5 <tip>`, toma las líneas no vacías **añadidas** por el frente y comprueba si siguen literalmente en `2a7e964` (multiconjunto). Cada línea ausente se inspeccionó a mano y se clasificó (traslado de ruta, enlace reapuntado, sustitución por una versión más completa o pérdida real).
4. Pérdida en cada merge (lado receptor y lado del frente): mismo método a tres bandas para los archivos que cambiaron en ambos padres: líneas añadidas por `p1` y por `p2` respecto de la base que no están en el resultado, y líneas borradas por un lado que reaparecen.
5. Matriz de cumplimiento: comparación fila a fila por identificador (`47e9ac5` frente a `2a7e964`), normalizando solo `engineering/configuration-management` → `standards/configuration-management` y `scripts/` → `tools/`.
6. Cifras del §40: recuento independiente con Python sobre las tablas de las autoridades y sobre los JSON; apartados contados en los textos de las instrucciones de `/mnt/user-data/uploads/` (`^## N.`: 97, 81, 102, 138).

## 1. Resultado por frente (§21, §22, §24, §25)

### 1.1 `ws/standards` (tip `42e7e73`, merge `01fd9c9`, padres `629fb16` `42e7e73`)

| Aspecto | Hallazgo |
|---|---|
| Responsabilidad | [D] Mensaje de `01fd9c9`: autoridad normativa, estándares de Git, RST, requisitos, investigación, verificación y mecanismos; estrategia documental ampliada |
| Commits | `deb77d4` (traslado `engineering/configuration-management.md` → `standards/`), `4ee3082` (reparación de enlaces), `822e959`, `9241738`, `dcf6964`, `ddd9b1b`, `a7201dd`, `b1599f8`, `42e7e73` |
| Cambios | [H] `git diff --stat cf43cf5 42e7e73`: 25 archivos, +977/−160. Nuevos: `standards/index.md` y 7 estándares; `standards/templates/index.md` (esbozo de 4 líneas) |
| Mecanismos | Ninguno ejecutable. Documentos normativos con condiciones clasificadas por verificación |
| Pruebas | Ninguna propia (documental) |
| Evidencia | Recuento del catálogo: [H] 91 condiciones, 23 automáticas, 24 candidatas, 48 revisión, 8 experimental, 5 aprobación, 4 externa; filas y columnas suman (tabla de `standards/index.md`) |
| Limitaciones / pendientes | [D] 7 estándares «propuestos», 0 aprobados (aprobación del Responsable); lector RST pendiente |
| Conflictos | `01fd9c9`: [H] `--remerge-diff` vacío: sin conflictos ni ediciones manuales |
| Resultado integrado / diferencias con `2a7e964` | [H] De 777 líneas añadidas, 37 no están literalmente en `2a7e964`. Todas explicadas: 8 filas I111-51…59 de la matriz (sustituidas por las filas de `ws/obligations` con los mismos enlaces a `standards/`); 1 fila de `work-product-model.md` (fusionada con el «Campo 17» del frente de productos); 3 líneas del esbozo de `templates/index.md` (sustituido por el índice completo; la frase «preparación de `doc/standards/templates/`» sigue en `standards/index.md:107`); 25 líneas con rutas `scripts/…` reescritas a `tools/…` en el merge `2a8922c` (incluye cambios normativos de redacción en `engineering-mechanisms.md`, p. ej. EM6, EM7, EM9, comprobados con `--remerge-diff`). [H] `git grep 'engineering/configuration-management' 2a7e964 -- docs`: 0 coincidencias |
| Clasificación §25 | **Preservado** (con ediciones normativas hechas dentro del merge `2a8922c`, ver M5) |

### 1.2 `ws/references` (tip `9e8f82d`, merge `2dc31b7`, padres `01fd9c9` `9e8f82d`)

| Aspecto | Hallazgo |
|---|---|
| Responsabilidad | [D] Thyrox como referencia (no proveedor), proceso de incorporación de conocimiento, matriz de aplicabilidad y exclusiones reconciliadas, detector propio de `toctree` |
| Commits | `2bbb041`, `0764648`, `ebd219a`, `6b79c8d`, `b3ca72e`, `9e8f82d` |
| Cambios | [H] 10 archivos, +1346/−392; nuevo `tools/documentation/check_toctree.py` y `tests/tools/documentation/test_check_toctree.py` |
| Mecanismos | `check_toctree.py` (MyST y RST; raíz por argumento) |
| Pruebas | [H] 23 pruebas recogidas en `test_check_toctree.py`; pasan (ver §5) |
| Evidencia | [H] Thyrox §13: 17 mecanismos evaluados; `check_toctree` en `2a7e964`/`267451a`: «0 broken entries, 0 orphans; 238 reachable of 238», código 0 |
| Limitaciones / pendientes | [D] `applicability-matrix.md:148`: «no conectado a `run_checks.py`» (no es gate) |
| Conflictos | `2dc31b7`: [H] `--remerge-diff` vacío. Cuatro archivos tocados también por `ws/standards` (`framework-integration`, `applicability-matrix`, `kaupamex-analysis`, `thyrox-analysis`): 0 líneas perdidas de ningún lado |
| Resultado integrado / diferencias con `2a7e964` | [H] De 1178 líneas añadidas, 1 no literal: ruta `scripts/experiments/reference_inventory.py` → `tools/research/…` en `kaupamex-inventory.md` (merge `2a8922c`). **Pérdida semántica de integración:** el mecanismo `check_toctree.py` **no figura** en el inventario de mecanismos (autoridad de `ws/engineering-tools`): [H] `grep -c check_toctree docs/source/engineering/mechanism-inventory.md` = 0; el inventario dice 28 mecanismos y su §1 declara que la población son «todos los archivos versionados que se ejecutan» |
| Clasificación §25 | Contenido del frente **preservado**; su mecanismo en el inventario **perdido** (inconsistencia entre autoridades, ver C3) |

### 1.3 `ws/obligations` (tip `47e9ac5`, merge `7dcd249`, padres `2dc31b7` `47e9ac5`)

| Aspecto | Hallazgo |
|---|---|
| Responsabilidad | [D] Matriz por obligación individual en lugar de apartado (1.0.0, 1.1.0, 1.1.1) |
| Commits | `391c0eb`, `9682de8`, `47e9ac5` |
| Cambios | [H] 1 archivo (`compliance-matrix.md`), +407/−308 |
| Mecanismos / pruebas | Ninguno propio; el verificador seguía en `check_requirements_model.py` en esa base |
| Evidencia | §5.1 de la matriz (recuento) |
| Conflictos | `7dcd249`: [H] conflicto de contenido en la tabla de obligaciones (bloque completo `2dc31b7` frente a `47e9ac5`). Resolución: versión del frente + 11 enlaces reapuntados a `standards/configuration-management.md` (I100-51, I110-70, I111-51…55, I111-57…59, I111-87) |
| §24, lado receptor | [H] Lo único que el receptor había añadido a ese archivo desde `cf43cf5` eran los 8 enlaces de `ws/standards` en I111-51…59; están en el resultado (aplicados sobre las filas nuevas). Nada más perdido |
| Diferencias con `2a7e964` | [H] Ningún identificador perdido; ningún **estado** de fila del frente cambió hasta `2a7e964`. Diferencias: anotaciones «reiterada en 1.2.0, §n» en 31 filas (procedencia añadida por la ronda de obligaciones de la 1.2.0), rutas `tools/`, tabla de ámbitos y totales recalculados (406). **Degradación de evidencia:** dos filas citan rutas trasladadas por `ws/engineering-tools` y no actualizadas: I100-79 cita `tests/test_git_hooks.py` (hoy `tests/tools/repository/test_git_hooks.py`) e I100-09 cita `scripts/experiments/predecessor_disposition.py` (hoy `tools/research/…`). [H] comprobación de existencia de cada ruta `tests/…`/`tools/…`/`scripts/…` citada en la matriz |
| Clasificación §25 | **Parcialmente correcto** (contenido preservado; 2 punteros de evidencia rotos) |

### 1.4 `ws/work-products` (tip `cd09422`, merge `d3faf1f`, padres `7dcd249` `cd09422`)

| Aspecto | Hallazgo |
|---|---|
| Responsabilidad | [D] Contratos individuales por familia, aplicación a artefactos reales, relaciones y niveles corregidos, derivación de FR ampliada, plantillas metodológicas |
| Commits | `0ff8ffa`, `d092ae6`, `8dfe4a8`, `1b202d9`, `e5f456f`, `cd09422` |
| Cambios | [H] 12 archivos, +2183/−98 (`work-product-model.md` +1358 líneas, 7 plantillas e índice) |
| Mecanismos / pruebas | Ninguno ejecutable; verificación de plantillas por «medición documentada» |
| Conflictos | `d3faf1f`: [H] conflicto en la tabla «Campo / Dónde se fija» de `work-product-model.md` y add/add en `standards/templates/index.md`. Resolución: versión del frente; enlace de «Condiciones de cambio» y dos enlaces más reapuntados a `standards/`; retirado el `toctree` oculto final (la navegación queda en `standards/index.md:119`, comprobado) |
| §24, lado receptor | [H] Líneas del receptor no presentes: la fila «Condiciones de cambio» sin «Campo 17» (fusionada con la del frente, mismo enlace) y el esbozo de `templates/index.md` (sustituido por un índice que contiene su contenido semántico). Sin pérdidas |
| Diferencias con `2a7e964` | [H] 11 líneas no literales, todas por enlaces reapuntados, rutas `tools/` o el `toctree` retirado |
| **Inconsistencia interna originada en el frente** | [H] Comprobado en cada commit del frente desde `d092ae6` hasta `2a7e964`, sin cambios en la integración: (a) §21, filas de la métrica: 36 tipos «Sí» en «Cualificado con ejemplos», pero la fila **Total** dice **35**; los tipos con contrato elaborado y no cualificado son 4 (Objetivo de negocio, Interesado, Actor, Condición de fallo), no 5; (b) §20: la tabla tiene **58** artefactos (Conforme 29, Parcial 10, Mezcla 7, Incorrecto 5, Pendiente 4, Ambiguo 3), pero el recuento dice «57 artefactos… parcial 9» |
| Pendientes | [D] 3 tipos sin contrato (Requisito de stakeholder, Registros de gestión, Obligación); plantilla de FR sin verificar |
| Clasificación §25 | Integración **preservada**; resultado del frente **inconsistente** (cifras de §20 y §21) |

### 1.5 `ws/engineering-tools` (tip `3deaf98`, merge `2a8922c`, padres `5eb609f` `3deaf98`)

| Aspecto | Hallazgo |
|---|---|
| Responsabilidad | [D] Organización `tools/`, verificador de cumplimiento separado, hooks en `.githooks/` con `core.hooksPath`, raíz documental configurable, poblaciones de pruebas |
| Commits | 17 (`55ddd4a` … `3deaf98`) |
| Cambios | [H] 100 archivos, +2514/−855; 14 mecanismos trasladados + 8 módulos de pruebas (coincide con inventario §7) |
| Mecanismos | `tools/verification/run_checks.py`, `tools/governance/check_compliance.py`, `tools/documentation/{layout,anchors,generated_sections}.py`, `tests/populations.py`, `.githooks/` |
| Pruebas | [H] En `267451a`: 210 pruebas de `tests/tools` y `tests/test_populations.py` pasan (ver §5) |
| Conflictos | `2a8922c`: [H] conflictos en `development-case.md`, `document-disposition.md`, `kaupamex-inventory.md`, `compliance-matrix.md`. Resoluciones por bloque: se combinan la ruta nueva del frente y el contenido del receptor (enlace al estándar de ramas §7 en `development-case`; enlace a `standards/` en `document-disposition`; «Repetida en la 1.2.0…» en `kaupamex-inventory`; «ocho columnas… No comprueba que una fila sea…» en la matriz, afirmación correcta: `COLUMNS = 8` en `check_compliance.py:52`). [H] Lado receptor y lado del frente: 0 líneas perdidas en esos cuatro archivos fuera de las sustituidas por la combinación |
| Ediciones dentro del merge sin conflicto («evil merge») | [H] `--remerge-diff`: rutas `scripts/` → `tools/` en `work-product-model.md` y en 7 estándares (con cambios de redacción normativa en `engineering-mechanisms.md`), y **cambio de comportamiento** de `check_compliance.py` (acepta los apartados de la tabla de correspondencia, `correspondence()`), con una prueba nueva. Control de anulación reproducido por mí fuera del árbol: con `correspondence()` anulada, la prueba nueva falla (2 de 2 parametrizaciones) y la matriz real da 60 problemas (= 33 + 27 apartados de la tabla). El control **no está registrado** en `verification-model.md` §11.6 |
| Diferencias con `2a7e964` | [H] 9 líneas no literales: 7 del propio cambio de `check_compliance.py` en el merge, 2 de `verification-model.md` actualizadas después. Cifras del frente que quedaron **obsoletas** en autoridades vigentes: `verification-model.md` §11.1 «73 y 45» pruebas (hoy 73 y 47) y §11.2 fila `pytest` «777 recogidas: 760 satisfactorias, 2 omitidas, 15» (cierre: 802 / 787 / 0 / 15); ambas introducidas en `cf07423` (`git log -S`) |
| Clasificación §25 | **Parcialmente correcto**: mecanismos preservados y funcionando; inventario sin `check_toctree.py` (C3); control de anulación del merge sin registrar (C6); cifras obsoletas (C5) |

### 1.6 Ronda de obligaciones de la 1.2.0 (tip `bfb907b`, merge `df5ca96`, padres `fb1ae03` `bfb907b`)

| Aspecto | Hallazgo |
|---|---|
| Cambios | [H] `9920a04`, `bfb907b`: solo `compliance-matrix.md` (+214/−57) desde `2a8922c` |
| Conflictos | [H] Ninguno; `fb1ae03`/`2bf4934` no tocan la matriz |
| Rama | [I] El nombre de la rama no consta en la historia; el registro de ramas solo dice «el de obligaciones de la 1.2.0» |
| Clasificación §25 | **Preservado**; procedencia de rama **no verificable** |

## 2. Merges y conflictos del §23 (padre1 / padre2 / resultado)

| Merge | Archivo | Padre 1 (receptor) | Padre 2 (frente) | Resultado | Clasificación |
|---|---|---|---|---|---|
| `7dcd249` | `compliance-matrix.md` | Tabla por apartados con 8 enlaces a `standards/` de `ws/standards` | Tabla por obligación (287 filas), enlaces a `engineering/` | Tabla del frente + 11 enlaces reapuntados | Correcto |
| `d3faf1f` | `work-product-model.md` | Tabla «Dónde se fija» antigua con enlace a `standards/` | Tabla por número de campo, enlaces a `engineering/` y `toctree` oculto | Versión del frente con 3 enlaces reapuntados, sin `toctree` oculto | Correcto |
| `d3faf1f` | `standards/templates/index.md` | Esbozo de 4 líneas (`ws/standards`) | Índice completo con `toctree` de 7 plantillas | Índice del frente; navegación desde `standards/index.md` | Correcto |
| `2a8922c` | `development-case.md` | Prohibiciones con enlace al estándar §7; ruta `scripts/run_checks.py` | Ruta `tools/…`; prohibición antigua («reescritura de `main`») | Ruta del frente + prohibición del receptor | Correcto |
| `2a8922c` | `document-disposition.md` | «Estado» con enlace a `standards/`; ruta `scripts/experiments/…` | «Estado» con enlace antiguo; ruta `tools/documentation/…` | «Estado» del receptor + ruta del frente | Correcto |
| `2a8922c` | `kaupamex-inventory.md` | Ruta antigua + «Repetida en la 1.2.0…» | Ruta nueva sin esa frase | Ruta nueva + frase | Correcto |
| `2a8922c` | `compliance-matrix.md` | «Verificación» con «ocho columnas» y límite; §81 con ruta antigua | «Verificación» abreviada con ruta nueva | Ruta nueva + texto completo; §81 con «(antes en …)» | Correcto |
| `2a8922c` | `tools/governance/check_compliance.py` (sin conflicto) | — | Verificador sin tabla de correspondencia | Cambio de comportamiento hecho en el merge | Correcto en comportamiento; trazabilidad deficiente (C6) |

Orden de reproducción: `git show --remerge-diff --format= <merge> -- <archivo>`; pérdida a tres bandas con el guion del §0.4 (salida: `p1-added-missing` y `p2-added-missing` explicados uno por uno arriba; `removed-but-back = 0` en todos).

## 3. Consistencia del informe `report-1-2-0.md` con las autoridades (§40)

Configuración del informe: [D] «escrito el 2026-11-27 sobre `develop` = `dd9523d`»; añadido en `2a7e964`. Autoridad vigente comparada: `2a7e964` (idéntica a `267451a` en todos estos archivos).

| Cifra del informe | Fuente / autoridad | Fecha / configuración | Población | Valor en la autoridad | Diferencia | Corrección propuesta |
|---|---|---|---|---|---|---|
| Obligaciones 406; 357 `SATISFIED`; 49 (27 `PARTIAL`, 1 `PENDING`, 1 `DEFERRED`, 17 `NOT_VERIFIED`, 3 `NONCOMPLIANT`) | Matriz §4 y §5.1 | `2a7e964` | Filas I1xx | [H] 406; 357/27/1/1/17/3; `check_compliance`: OK | Ninguna | — (derivable: citar la orden del §5.1 en lugar de repetir) |
| 418 apartados (97, 81, 102, 138) | Textos de las instrucciones; matriz §5.1 | `2a7e964` | Encabezados `## N.` | [H] 97, 81, 102, 138; 358 + 33 + 27 = 418; subdivididos 9/5/3/3 | Ninguna | — |
| (matriz §5.1, «Lectura») «Las 17 obligaciones `PENDING` de la 1.2.0 dependen del cierre…» | Matriz §5.1 | `2a7e964` | I120 | [H] tabla de estados del mismo §5.1: 1.2.0 `PENDING` = 0 | Frase obsoleta tras `2a7e964` | Reescribir: las 17 se resolvieron al cerrar (16 `SATISFIED`, 1 `PARTIAL`: I120-128) |
| Ramas 11 (4 iniciales, `develop`, trabajo, 5 auxiliares); 4 remotas pendientes | Registro de ramas | `2a7e964`; `git ls-remote` 2026-11-28 | Ramas | [H] 4 remotas temporales siguen (`analysis/…` = `2a7e964`, `analyze-…`, `close-…`, `instruction-1-1-0`) | Ninguna en la cifra; el registro no da el SHA final de las 5 `ws/*` ni de la rama de trabajo, omite el merge `2dc31b7` y no identifica la rama de la ronda `bfb907b` | Ver C8 |
| Productos de trabajo 43; 35 con ejemplos; 8 pendientes | Modelo §21 | `2a7e964` | Tipos | [H] filas: 36 «Sí»; fila Total: 35 | Inconsistencia interna de la autoridad (±1) | Ver C1 |
| Contratos 40; 35 cualificados; «5 (3 tipos sin contrato)» | Modelo §21; matriz I120-68 («cinco no cualificados») | `2a7e964` | Contratos | [H] 40 elaborados; 4 con campos desconocidos (§11.1, §12.1, §12.4, §14.9) | 5 frente a 4 | Ver C1 |
| Q39: cuatro tipos con campos desconocidos | Modelo | `2a7e964` | Contratos | [H] 4 | Coincide con las filas, contradice «5» y «35» | Ver C1 |
| Relaciones 12 | Relaciones §6 | `2a7e964` | Relaciones de la instrucción | [H] §6 dice «las doce relaciones de la instrucción»; el catálogo §1 tiene 11 (`refines` sin instancias, §5) | Unidad no explícita | Decir «12 de la instrucción (11 en el catálogo)» |
| Normas 7 / 91; 23 automáticas | `standards/index.md` | `2a7e964` | Condiciones | [H] 91; 23 automáticas + 24 candidatas (mixtas cuentan en cada clase) | Ninguna. La referencia histórica del §18 de la 1.2.1 («23 automatizables») no distingue candidatas | Usar «automáticas» y «automáticas candidatas» por separado |
| Plantillas 16 / 7 / 6; 1 sin verificar | Modelo §21 y §23.2 | `2a7e964` | Plantillas | [H] 16 candidatas; 7 elaboradas; 6 verificadas; FR sin verificar | Ninguna | — |
| Mecanismos propios 28 (+ 6 módulos) | Inventario de mecanismos §1 y §3 | `2a7e964` | Ejecutables versionados | [H] 28 filas en el inventario; falta `tools/documentation/check_toctree.py` | Población incompleta: 29 | Ver C3 |
| Mecanismos de Thyrox 17 | Thyrox §13 | `2a7e964` | Mecanismos | [H] 17 | Ninguna | — |
| Responsabilidades mezcladas 11; «1 separada» | Inventario §6 y §7 | `2a7e964` | Hallazgos | [H] 11 filas; §7: «Separados: 1 verificador (V3) y 2 módulos de apoyo» | «1 separada» omite las 2 extracciones | Alinear con el inventario |
| Mecanismos trasladados 14 / 8 | Inventario §7 | `2a7e964` | Mecanismos / módulos de pruebas | [H] 14 / 8 | Ninguna | — |
| Dependencias de rutas 14 (Q54 «las 14 de la estrategia, §14») | Estrategia documental §14 | `2a7e964` | Orígenes | [H] la tabla del §14 tiene 15 filas (igual en `2409ffe`); ningún texto de la autoridad dice 14 | 14 frente a 15; cifra no derivable | Ver C9 |
| Documentos 249; 3 `DEFER` | Matriz de disposición | `dd9523d`: 249; `2a7e964`: 252 | Archivos de `docs/source` | [H] CSV: 249 (229 MOVE) en `dd9523d`; 252 (232 MOVE, 16 UPDATE, 3 DEFER, 1 RENAME) en `2a7e964` | Correcta para `dd9523d`; la autoridad publicada dice 252 | No repetir: remitir a la matriz. Además la estrategia §14 dice «de 232 a 249» (obsoleto, ver C9) |
| Evidencias 2 | `quality/experiments/closure-1-2-0-*.json` | `dd9523d` | Registros | [H] 2 | Ninguna | — |
| Hallazgos 37 y 4 solicitudes | `requirements/traceability.md` | `2a7e964` | Filas H/S | [H] 37 H, 4 S | Ninguna | — |
| Pruebas: producto 546 (544), herramientas 18, documentación 49, gobernanza 68, otras 106 (85 + 21); total 787 (785), 0 fallos, 0 (2) omitidas, 15 deseleccionadas (10 windows, 5 network); 802 recogidas | `closure-1-2-0-checks.json`, `closure-1-2-0-clean-clone.json` | `dd9523d`, 2026-11-27 23:46 y 23:56 UTC | Poblaciones de `tests/populations.py` | [H] idénticas | Ninguna | — (derivable de los JSON) |
| 691 satisfactorias / 706 recogidas en la 1.1.1 | `verification-model.md:159`, inventario §10 | `b8ee8f7` / `cf43cf5` | Pruebas | [H] `closure-1-1-1-checks.json` (formato 1) **no** tiene totales de pruebas | No verificable desde evidencia estructurada | Marcar la cifra como declaración narrativa |
| (fuera del informe) `verification-model.md` §11.1 «73 y 45»; §11.2 «777/760/2/15» | Recuento de pruebas | `2a7e964` | Pruebas de verificadores / pytest | [H] 73 y 47; 802/787/0/15 | Obsoletas desde `cf07423` | Ver C5 |

## 4. `dd9523d` (examinado) frente a `2a7e964` (publicado) (§112)

[H] `git diff --stat dd9523d 2a7e964`: 9 archivos, +1065/−46, **solo documentación y evidencia**: `compliance-matrix.md` (18 estados `PENDING` → 16 `SATISFIED` + 1 `PARTIAL` + I120-138a; tabla de ámbitos regenerada; totales del §5.1), `repository-branches.md`, `requirements/traceability.md` (S-04), `succession/index.md` (toctree), `succession/report-1-2-0.md` (nuevo), `document-disposition.{csv,md}` (+3 filas), los dos JSON (nuevos). Ningún `.py`, `pyproject.toml` ni `uv.lock`.

| Gate | ¿Afectado por el diff? | Motivo |
|---|---|---|
| format, lint, types, architecture | No | Sin código |
| requirements | **Sí** | Matriz (filas, vista generada por `check_compliance --write`) y enlaces de documentos nuevos (`check_requirements_model` examina enlaces) |
| docs | **Sí** | Documento nuevo, `toctree` de `succession/`, enlaces a JSON |
| tests | **Sí, en parte** | `tests/documentation/` construye la documentación |

**Conclusión:** los cambios posteriores **sí requerían** repetir `requirements`, `docs` y las pruebas de documentación. [H] No existe registro durable de ninguna verificación sobre `2a7e964`. [I] El hook `pre-push` ejecuta las siete verificaciones antes de publicar si estaba activo; no deja rastro, así que es **no verificable**. Reproducción mía sobre `267451a` (superconjunto de `2a7e964` con un documento más): `check_requirements_model` OK (código 0), `check_compliance` OK (406), `sphinx-build -E -W --keep-going` código 0, `pytest tests/documentation` 10/10. Esto no sustituye un registro sobre el SHA exacto. Además, las filas I120-123 e I120-126 marcadas `SATISFIED` en `2a7e964` citan evidencia de `dd9523d`, no del commit que las cambia.

## 5. Mecanismos del §19 (comprobación acotada sobre `267451a`)

| Mecanismo | Orden | Resultado |
|---|---|---|
| Separación requisitos / cumplimiento | `uv run python -m tools.requirements.check_requirements_model`; `uv run python -m tools.governance.check_compliance` | 0 («requirements model: OK», 0 enlaces rotos, 11 de terceros); 0 («obligations: 406; compliance matrix: OK») |
| Detector de `toctree` | `uv run python -m tools.documentation.check_toctree --root docs/source` | 0; 238 de 238 alcanzables. Presente, **no** en el inventario de mecanismos ni en los gates |
| Raíz documental, poblaciones, registro, separación de herramientas | `uv run pytest -q -p no:cacheprovider tests/tools tests/test_populations.py --population-summary=…` | 210 passed, 0 failed (verificadores 80, gobernanza 68, documentación 39, herramientas 6, infraestructura 17) |
| Construcción documental | `uv run sphinx-build -E -W --keep-going -q -b html docs/source /tmp/build121-audit`; `pytest tests/documentation` | 0; 10 passed |
| Hooks versionados | `git config core.hooksPath` = `.githooks`; `uv run python -m tools.repository.git_hooks check` | «hooks activated», 0 |
| Matriz de disposición | `uv run python -m tools.documentation.document_disposition --data … --output …` | **1**: «missing row: project-management/agent-coordination.md; population 253; rows 252». Causa: el commit de coordinación `267451a` añadió un documento sin fila. En `2a7e964`: población 252 = filas 252 [H, `git ls-tree`] |
| Producto | `grep -rlE '^\s*(from\|import)\s+(scripts\|tools)\b' ehangor` | 0 archivos |

No ejecuté las siete verificaciones completas (fuera de mi encargo).

## 6. Clasificación por obligación asignada (1.2.1)

| Obligación | Estado | Evidencia |
|---|---|---|
| §20 Auditoría inicial | SATISFIED (este documento) | §1 a §5 |
| §21 Frentes reconstruidos con Git | SATISFIED | §1; tips y merges identificados sin worktrees; rama de `bfb907b` no identificable por nombre |
| §22 Auditoría por frente | SATISFIED | Tablas §1.1 a §1.6 |
| §23 Conflictos de los seis archivos | SATISFIED | §2, con `--remerge-diff` y comparación a tres bandas |
| §24 Preservación de significado | PARTIAL: hallazgos identificados, **sin corregir** (no autorizado a editar) | Pérdidas: `check_toctree` fuera del inventario; 2 punteros de evidencia en la matriz; nada perdido por `--ours`/`--theirs` |
| §25 Clasificación individual | SATISFIED | Filas «Clasificación §25» y §2 |
| §40 Consistencia de resultados | PARTIAL: diferencias identificadas, corrección pendiente de los responsables | §3 |

## 7. Correcciones concretas

| # | Archivo | Problema | Evidencia | Corrección propuesta | Responsabilidad |
|---|---|---|---|---|---|
| C1 | `knowledge-base/methodology/work-product-model.md` (§20 y §21) | Fila Total «35» frente a 36 «Sí» en las filas; recuento del §20 «57… parcial 9» frente a 58 filas con 10 parciales | Recuento Python de las tablas, igual desde `d092ae6` | Recontar y decidir qué es correcto: o 36 cualificados (si las filas son correctas), o marcar «No» en la fila que no lo esté. Corregir el recuento del §20 (58; parcial 10) o retirar la fila sobrante | Análisis |
| C2 | `project-management/compliance-matrix.md` I120-68 y `succession/report-1-2-0.md` (§1, Q38, §4) | «35 cualificados» y «cinco no cualificados» frente a 4 contratos incompletos | §11.1, §12.1, §12.4, §14.9 del modelo («Contrato incompleto») | Tras C1, alinear con la autoridad o remitir a ella sin repetir la cifra | Obligaciones / Registros |
| C3 | `engineering/mechanism-inventory.md` (§1, §3, §4, §7) | `tools/documentation/check_toctree.py` (y su módulo de pruebas) no figura; la población dice 28 | `grep -c check_toctree` = 0; el archivo existe desde `2bbb041` (merge `2dc31b7`) | Añadir el mecanismo (Verifier documental, U, no gate) con su contrato; población 29; revisar la cifra del informe (Q22 y §1) | Ingeniería (pérdida de integración: coordinación) |
| C4 | `project-management/compliance-matrix.md` I100-79 e I100-09 | Evidencia con rutas trasladadas: `tests/test_git_hooks.py`, `scripts/experiments/predecessor_disposition.py` | Comprobación de existencia de cada ruta citada | `tests/tools/repository/test_git_hooks.py`; `tools/research/predecessor_disposition.py` (o «generado entonces por `scripts/experiments/…`, hoy `tools/research/…`») | Obligaciones |
| C5 | `quality/verification-model.md` §11.1 y §11.2 | «73 y 45» (hoy 73 y 47); fila `pytest` «777 recogidas: 760 satisfactorias, 2 omitidas» (cierre: 802 / 787 / 0 / 15) | `pytest --collect-only`; JSON de cierre; `git log -S` → `cf07423` | Actualizar o remitir al registro JSON en lugar de copiar la cifra | Ingeniería |
| C6 | `quality/verification-model.md` §11.6 | El cambio de `check_compliance.py` hecho en el merge `2a8922c` (tabla de correspondencia) declara un control de anulación que no está registrado; el cambio de comportamiento solo consta en un merge | `--remerge-diff 2a8922c`; anulación reproducida: 2/2 fallan, 60 problemas en la matriz real | Añadir la fila del control (anulación de `correspondence()`, consecuencia, restaurado). Regla para la 1.2.1: no cambiar comportamiento dentro de un merge | Ingeniería / Coordinación |
| C7 | `project-management/compliance-matrix.md` §5.1 («Lectura») | Frase obsoleta «Las 17 obligaciones `PENDING` de la 1.2.0…» | Tabla del mismo §5.1: `PENDING` de 1.2.0 = 0 | Sustituir por el resultado del cierre (16 `SATISFIED` y 1 `PARTIAL`, I120-128) o retirarla | Obligaciones |
| C8 | `project-management/repository-branches.md` §3 | Sin SHA final de las 5 `ws/*` ni de la rama de trabajo («ver `develop`»); omite el merge `2dc31b7`; la rama de la ronda `bfb907b` no tiene nombre | Grafo de §0.1 | Una fila por rama con tip y merge: `ws/standards` `42e7e73`→`01fd9c9`; `ws/references` `9e8f82d`→`2dc31b7`; `ws/obligations` `47e9ac5`→`7dcd249`; `ws/work-products` `cd09422`→`d3faf1f`; `ws/engineering-tools` `3deaf98`→`2a8922c`; ronda 1.2.0 `bfb907b`→`df5ca96` (nombre de rama: no verificable); rama de trabajo = `2a7e964` | Registros |
| C9 | `engineering/documentation-strategy.md` §14 y `succession/report-1-2-0.md` (§1, Q54) | El informe dice 14 dependencias de rutas; la tabla tiene 15 filas. La estrategia dice «de 232 a 249» elementos; en `2a7e964` son 252 | Recuento de la tabla; CSV de disposición | Corregir en la estrategia el recuento (o remitir a la matriz); en el informe, 15 o retirar la cifra según se decida en §38 | Normativa / Registros |
| C10 | `engineering/document-disposition.csv` y `.md` | Falta la fila de `project-management/agent-coordination.md` (commit `267451a`); `document_disposition` termina con 1 en todas las ramas de agentes | Salida del §5 | Añadir la fila y regenerar el `.md` en la rama de coordinación (no gate: el fallo no lo detectan las siete verificaciones) | Coordinación |
| C11 | Política de verificación (§112, §113) y matriz I120-123/I120-126 | `2a7e964` cambió entradas de los gates `requirements` y `docs` sin registro de verificación propio; las filas que pasaron a `SATISFIED` citan evidencia de `dd9523d` | §4 | En la política de la 1.2.1 distinguir commit examinado y commit de evidencia y exigir `requirements` + `docs` sobre el SHA publicado cuando el diff toque documentos; anotar en I120-123/126 que la evidencia es de `dd9523d` | Ingeniería / Registros |
| C12 | `succession/report-1-2-0.md` (§1 «1 separada») | Omite las 2 extracciones de módulos (anclas, secciones generadas) | Inventario §7 | Alinear o retirar (lo decide §38) | Registros |
| C13 | `project-management/succession/predecessor-inventory.md` (cabecera) | «Generado por `scripts/experiments/predecessor_disposition.py`»: el generador vigente escribe `tools/research/…` (`predecessor_disposition.py:345`) | `grep` | Registro histórico: dejarlo con una nota o regenerarlo si la referencia del predecesor está disponible (regenerarlo no se pudo comprobar aquí) | Registros |

**Fuera de mi encargo, pero condiciona el trabajo pendiente:** `I120-05a` sigue `NONCOMPLIANT` («desviación autorizada»), lo que la 1.2.1 §9 manda corregir (responsabilidad: obligaciones).
