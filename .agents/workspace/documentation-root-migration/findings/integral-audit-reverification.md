# REQA130 — Verificación independiente de las correcciones de la auditoría integral (1.3.0, §27, §130)

Configuración examinada: `ac02892` (worktree desprendido `/tmp/wt130-reqa`, venv `/tmp/venv130-reqa`);
para la tarea adicional, `b7f4dd6` (HEAD de `/tmp/ehangor`, solo cambia `continuity-plan.rst` respecto de
`ac02892`). Solo lectura: ningún commit; cada anulación se restauró con `git checkout` y `git status --short`
quedó vacío tras cada una. [H] = hecho comprobado (orden y resultado), [D] = declaración de un artefacto no
reproducida, [I] = hipótesis o juicio.

## 1. Resultado por hallazgo

| Id | Estado | Evidencia |
|---|---|---|
| QA130-01 | **Parcial** (corregido en lo pedido; introduce RQA130-01) | [H] `da0e9e2`: §16 del estándar RST con R1, R2, R3, R6, R8, R14, R15 actualizados; tabla «Definición» sin «Pendiente». [H] `rst_standard.py` comprueba exactamente R1 (forma de encabezados), R2 (posición de campos, sin `.. meta::`), R3 (etiqueta antes del título), R6 (solo `list-table` en secciones generadas) y R15 (rejillas), invocado por `check_links.py:174` en el gate `docs`: coincide con lo que dice el §16 (AI parcial en R2, R3, R6). Inyección de una rejilla y `.. meta::` en `development-case.rst` → `check_links` rc=1 («R15 grid table», «R2 '.. meta::'»); restaurado. [H] Evidencias del §16 reproducidas: 178 `.rst` propios, 0 problemas; 22 Mermaid en 10 documentos; 0 `glossary`; 0 `include` de documentos propios. [H] Totales de `doc/standards/index.rst` §5: cada fila coincide con el «Recuento» de su estándar (los siete) y las columnas suman 107 / 30 / 4 / 20 / 64 / 7 / 5 / 4. Defecto: la clase de R6 (RQA130-01). |
| QA130-02 | **Resuelto** (con RQA130-03) | [H] Gate limpio: `document_disposition --check-output`: 263/263, 0 problemas, rc=0. Celda de la vista cambiada (línea 100, 7→999): `--check-output` rc=1 «view out of date»; `run_gate('docs', …)` se detiene en esa orden con rc=1 (antes de Sphinx); restaurado rc=0. Anulación de la comparación (`!= updated_text(...)` → `False`): `test_a_stale_view_fails_the_check` falla (1 failed, 19 passed) = control registrado en `9b3d467` («1 de 20»); restaurado 20 passed. Pero retirar `--check-output` de `DISPOSITION_COMMAND` no hace fallar ninguna prueba (RQA130-03). |
| QA130-03 | **Resuelto** (con RQA130-04) | [H] Matriz real sin el bloque `compliance-noncompliance` (marcas incluidas): `check_compliance` rc=1, «I100-33 / I111-89b / I121-30 is NONCOMPLIANT without a noncompliance record». Anulación (reponer `if not records: return []`): misma matriz → «compliance matrix: OK»; pruebas de gobernanza 2 failed (`test_removing_the_whole_noncompliance_table_fails[docs/source]` y `[doc]`), 175 passed = fila R31 «2 de 177». Restaurado: 177 passed; matriz real OK. Las pruebas existentes que ponían `NONCOMPLIANT` añaden su registro: no se debilitó ninguna aserción. |
| QA130-04 | **Resuelto** | [H] Docstring de `doc/conf.py`: RST propio desde la 1.3.0; MyST solo para `knowledge-base/references/` y el inventario del predecesor. 59 `.md` en `doc/`. |
| QA130-05 | **Resuelto** | [H] La descripción de `rst-conversion-comparison.json` declara las 178 filas `CONVERT` y la exclusión de `predecessor-inventory.md` con `--paths` (alternativa admitida por la propuesta). No da la orden literal de conversión: reproducible a partir de la matriz de disposición. |
| QA130-06 | **No corregido, justificado** | [H] Registro de ejecuciones §9: «no se cambia… no impide el objetivo (§131)». Coherente con la propuesta («mejora conveniente, sin bloqueo»). El registro lo clasifica «Mejora opcional»; QA lo dio como «Inconsistencia de referencia, baja» (RQA130-07). |
| QA130-07 | **No corregido, justificado** | [H] §9: «Ninguna: la conversión de modelos UML no es obligatoria (§92)»; `check_diagrams`: 0 fuentes. |
| QA130-08 | **Resuelto** (I130-66, 106, 107, 128) | Ver §2. No figura en la tabla del registro §9 (RQA130-07). |

## 2. Filas de la matriz cambiadas en `ac02892`

| Fila | Cambio | Veredicto | Evidencia |
|---|---|---|---|
| I130-66 | PARTIAL→SATISFIED | Sostenida | [H] Inventario de mecanismos §12.6 (línea 1482): 17 tipos con clase, mecanismo y lote. |
| I130-106 | PARTIAL→SATISFIED | Sostenida | [H] §5.3: 4 registros (I100-33, I111-89b, I120-05a, I121-30) con las 12 columnas; R31 comprobado arriba. |
| I130-107 | PENDING→SATISFIED | Sostenida | [H] I121-06a/b (líneas 3963, 3971) e I121-31a/b (4171, 4179) divididos; decisión sobre I111-90 en la línea 4634; integración `22761a6`. |
| I130-128 | PARTIAL→SATISFIED | Sostenida | [H] Registro: lotes A–C y F con hallazgos; D y E «cubiertos por la auditoría integral (§9): sin pérdidas», coherente con QA130 §3. |
| I130-129 | PENDING→SATISFIED | Sostenida, con matiz | [H] §9 del registro asienta la auditoría. QA130 proponía `PARTIAL` hasta corregir y reverificar; la coordinación lleva la reverificación a I130-130. [I] Aceptable: el §129 pide la auditoría, el §130 el ciclo de corrección. |
| I130-130 | Sigue PENDING, evidencia nueva | Correcta | [H] Pendiente: «nueva verificación de las correcciones por un agente independiente» = este informe. Puede pasar a `SATISFIED` cuando se asiente, salvo lo que la coordinación decida sobre los hallazgos nuevos. |

Agregados recalculados (§5.1, §5.2) [H]: `check_compliance --write` sin cambios en el gate (requirements: OK, 689 obligaciones).

## 3. Hallazgos nuevos

| Id | Clase (§28) | Severidad | Archivo / línea | Evidencia | Corrección propuesta |
|---|---|---|---|---|---|
| RQA130-01 | Inconsistencia de referencia (clases del estándar) | Baja | `doc/standards/rst-representation.rst` §16, fila R6 de «Verificación» y párrafo «Recuento» (línea ~489); `doc/standards/index.rst` §5 (fila RST, totales, leyenda «AC = automática candidata») | [H] La columna de clase de R6 dice «Automática integrada (parcial) + equivalencia al convertir», sin revisión; el «Recuento» la cuenta en revisión semántica («R2, R6 y R14 añaden revisión semántica»). El mismo mecanismo (`compare_conversion`) cuenta como «automática al convertir» (AC) en R14, y el inventario §15.2 da a R6 «comparación estructural (D9) para los catálogos». Contando por la columna: AC 4 (R6, R10, R12, R14), RS 9. Además la normativa llama AC a «automática candidata» y el estándar a «automática al convertir o candidata». | Elegir una: (a) R6 en AI + AC: estándar AC 4, RS 9; normativa fila RST 15/10/0/4/9, totales AC 21, RS 63; o (b) añadir a la clase de R6 la revisión que se aplique, con su método. En los dos casos, alinear la leyenda de AC de la normativa. |
| RQA130-02 | Inconsistencia de referencia | Informativa | `rst-representation.rst` §16, fila R8 | [H] El método cita `check_diagrams` «(gate `docs`)» —integrado: `run_checks.py` `DIAGRAMS_COMMAND`— pero la clase es solo «Revisión semántica» y R8 no cuenta en AI. [I] Con 0 fuentes PlantUML puede ser deliberado. | Declarar la parte automática para PlantUML (AI parcial) o decir por qué no cuenta. |
| RQA130-03 | Defecto estructural (control evitable) | Baja | `tests/tools/verification/test_run_checks.py:144-161` | [H] Quitar `--check-output …` de `DISPOSITION_COMMAND`: `pytest tests/tools/verification` 8 passed. La prueba del gate solo afirma `"--output" not in DISPOSITION_COMMAND`. El control de `9b3d467` («Vista… fresca en el gate `docs`») anula la comparación de la función, no la conexión con el gate. | Afirmar `"--check-output" in run_checks.DISPOSITION_COMMAND` (y su ruta) en `test_the_docs_gate_checks_links_disposition_and_reports_before_building`. |
| RQA130-04 | Inconsistencia de referencia | Baja | `doc/project-management/compliance-matrix.rst:7688` | [H] El párrafo tras la tabla de controles termina «Límite: la tabla es opcional…; una matriz sin las marcas `compliance-noncompliance` no se comprueba (la matriz de `d1e0363` pasa por eso)». Desde `817d0cf` (R31) ya no es así con obligaciones `NONCOMPLIANT` (comprobado arriba). | Reescribir el límite: la tabla solo es opcional sin obligaciones `NONCOMPLIANT` (R31, `817d0cf`). |
| RQA130-05 | Evidencia insuficiente (estado desfasado) | Baja | Matriz, I130-87, I130-104, I130-105; después de este informe, I130-27, I130-28, I130-89, I130-127, I130-136 | [H] I130-87 está `PARTIAL` por tres menciones `.md` (`validation_campaign.ps1:2`, `document_disposition.py:18`, `rst_reader.py:6`) que ya dicen `.rst` en `ac02892` (corregidas por `44ae128`); `git grep` de `doc/….md` en `tools scripts ehangor` sin coincidencias propias. I130-104 y 105 esperan «integración de `ws/obligations`… y su contraste en la auditoría integral»: integrada en `22761a6`, y la auditoría está asentada (§9). I130-27 y 89 esperan la auditoría D/E (hecha) y la reverificación (este informe); 28 y 127, asentar los hallazgos con su clase (§9 lo hace para QA130). | Actualizar estado, evidencia y pendiente de esas filas. I130-136 depende de 87 y de la publicación. |
| RQA130-06 | Evidencia insuficiente | Baja | Matriz, I130-07b | [H] La evidencia dice «omitir los hooks no deja rastro en Git», pero el registro de ejecuciones, RUN-1.3.0, «Incidencias» (1), asienta que el agente `inventory` hizo un commit con `--no-verify` en un clon desechable fuera del repositorio, lo descartó y repitió sin commit. La fila no lo cita. [I] Su clasificación (sigue `NOT_VERIFIED` con la incidencia, o un incumplimiento sin efecto en ninguna rama) es decisión de la coordinación. | Citar la incidencia en la evidencia de I130-07b y decidir el veredicto de forma explícita. |
| RQA130-07 | Inconsistencia de referencia | Informativa | `doc/project-management/execution-register.rst` §9 | [H] Las clases difieren del informe QA130: QA130-02 «Inconsistencia de referencia» → §9 «Defecto estructural»; QA130-03 «Defecto estructural (control evitable)» → «Brecha de verificación» (clase que el §28 no usa en QA130); QA130-06 «Inconsistencia de referencia, baja» → «Mejora opcional». QA130-08 no figura. | Copiar la clase del informe, o anotar la reclasificación y su motivo; añadir QA130-08 → `ac02892`. |
| RQA130-08 | Evidencia insuficiente (determinación) | Baja | `continuity-plan.rst` §12.3 (en `b7f4dd6`) | Ver §5. | Ver §5. |

Observaciones sin hallazgo [H]: (1) en `doc/standards/index.rst` §10, la fila «R1, R2, R3, R6, R10…, R14, R15» sigue diciendo «No todavía: 0 documentos `.rst` propios»; el apartado declara que conserva mediciones históricas sobre `267451a`, así que no es una contradicción vigente, aunque una nota que remita al §16 evitaría la duda. (2) La tabla de decisiones autorizadas de §11 dice «R8 en su dirección; el mecanismo sigue en DN-08», y la ficha DN-08 está «Resuelta técnicamente en la 1.3.0»: es un texto desfasado menor.

## 4. Verificaciones

| Orden | Resultado |
|---|---|
| `uv run python -m tools.verification.run_checks --record /tmp/ev130/reqa130-checks.json` (árbol limpio) | [H] rc=0; format, lint, types, architecture, requirements, docs, tests PASSED; registro `commit` `ac02892…`, `worktree_clean` true, `exit_code` 0. Pruebas: 1203 (1185 passed, 2 skipped por la build de FFmpeg no obtenida, 16 deselected); producto 561, verificadores 135, gobernanza 206 (+2 por R31), documentación 258 (+1 por `--check-output`), herramientas 19, infraestructura 24. Log: `/tmp/ev130/reqa130-checks.log` |
| Gate `docs`, detalle | [H] links 0 rotos (11 de terceros); disposición `--check-output` 263/263, 0 problemas; 0 informes por versión; 0 fuentes PlantUML; Sphinx `-E -W` OK |
| Mensajes `0e2f2e1..ac02892` con `tools/repository/check_commit_message.py` | [H] 6/6 rc=0 (`da0e9e2`, `817d0cf`, `22f9bc2`, `ea16e43`, `9b3d467`, `ac02892`); también `b7f4dd6` rc=0. Control negativo: «Added things.» → rc=1. Identidad 6/6: autor Nestor Monroy, committer jcg-admin |
| `git diff 0e2f2e1 ac02892 -- ehangor` | [H] vacío (13 archivos cambiados en total, ninguno en `ehangor/`) |
| Controles de anulación | [H] `--check-output` (función): 1 failed / restaurado 20 passed. R31: matriz real sin tabla rc=1 → con anulación OK; 2 failed / restaurado 177 passed. Conexión del gate: sin fallo (RQA130-03). Sin control propio para R1–R15 más allá de la inyección indicada (los controles N12–N16 los registró QA anterior). |

## 5. Tarea adicional: determinación sobre la 1.4.0 (`continuity-plan.rst` §12.2–§12.3, `b7f4dd6`)

Fuentes contrastadas: instrucción 1.3.0 §2 (objetivo 19), §153 (preguntas 22–25), §154–§157; matriz en
`ac02892` (= `b7f4dd6` salvo el plan); normativa §11; modelo de productos de trabajo §21 y §27.

**Veredicto [I]: justificada en el fondo, pero algo insuficiente en su formulación y su evidencia. No es excesiva.**

- [H] Lo que el §156 pide preparar existe: raíz `doc/`, RST, verificadores sobre RST (siete verificaciones en
  verde, reproducidas aquí), identificadores (RQ12, RQ13), contratos de los 48 tipos (modelo §21: 48
  elaborados, 47 cualificados). El plan no inicia la 1.4.0 (§156, §157).
- [H] Las decisiones pendientes no bloquean: la normativa §11 dice «Ninguna decisión pendiente bloquea la
  elaboración, la revisión, la experimentación ni la cualificación»; el modelo §27.3 recomienda crear el
  catálogo de requisitos de stakeholder en la 1.4.0 y solo bloquea fijar la autoridad o identidad del tipo.
- Insuficiencias (RQA130-08):
  1. [H] La fila «Plantillas y contratos… (requisito de negocio, de stakeholder, caso de uso, regla, decisión,
     hallazgo): Cumplida para su uso» exagera: hay plantillas para BR, UC, FR, SUP, decisión, hallazgo y
     experimento (`doc/standards/templates/`), pero BReq y el requisito de stakeholder no tienen plantilla
     («No (§23.2)», decisión deliberada), y el contrato de stakeholder **no está cualificado** (modelo §21:
     «No hay artefactos: ejemplo sintético; campos 5 y 8 dependen de la decisión… (§27.3)»). Debería decir:
     contratos de los seis; plantillas para UC, BR, decisión y hallazgo; BReq y StR sin plantilla por §23.2;
     StR sin cualificar hasta decidir §27.3.
  2. [H] La determinación se escribe «al cerrar la 1.3.0», pero en `b7f4dd6` siguen `PENDING` el clon limpio
     (I130-125), la verificación final y la identificación de configuraciones (I130-126), la publicación
     (I130-138) y la reverificación (I130-130). La fila «Condiciones para reanudar» (clonar, `uv sync`,
     hooks, siete verificaciones) aún no se ha comprobado en un clon limpio. [I] La determinación debería
     condicionarse explícitamente: «suficientes, una vez publicada en `develop` la configuración verificada
     desde un clon limpio».
  3. [H] La fila «Pendiente» del §12.2 no menciona las filas I130 con estado desfasado (RQA130-05) ni
     I130-07b (RQA130-06).

**¿Queda alguna obligación indispensable de la 1.3.0 pendiente que no sea de cierre?** [H] Ninguna de trabajo
sustantivo: de las 33 filas I130 no satisfechas (17 `PENDING`, 11 `PARTIAL`, 5 `NOT_VERIFIED`):
- De cierre (clon limpio, verificación final, publicación, cierre de ramas, métricas, respuesta final y
  veredicto): I130-08b, 44, 119, 125, 126, 136 (además de I130-87), 137, 138, 146 (productos 19–22),
  147–155, 157a.
- `NOT_VERIFIED` por naturaleza (la conducta no deja rastro): I130-05, 09b, 26b, 43; e I130-07b, que sí tiene
  rastro registrado (RQA130-06).
- **Ejecutables ya, no de cierre**: actualizar en la matriz I130-87, 104 y 105, cuyas condiciones pendientes
  ya se cumplen (RQA130-05). Tras asentar este informe, también I130-27, 28, 89, 127, 130 y 131. Es trabajo
  de registro, no de producto, pero mientras siga sin hacer, el §154 daría `IN_PROGRESS` y no `COMPLETED`.
- Además, las correcciones menores RQA130-01, 03 y 04 son corregibles ahora. [I] Ninguna es indispensable
  para el objetivo; si se difieren, deben quedar registradas con su clase (§131).

## 6. Límites

- [H] No se repitieron la auditoría D/E ni las comparaciones de preservación de QA130. El ciclo
  corregir→reverificar se comprobó sobre las seis correcciones y las filas indicadas.
- [H] No se hizo un clon limpio (corresponde a la coordinación, I130-125).
- [H] La comprobación R1–R15 se limitó a la inyección de R2/R15 y a leer el código de R1, R3 y R6. Sus
  controles N12–N16 los registraron rondas anteriores [D].
