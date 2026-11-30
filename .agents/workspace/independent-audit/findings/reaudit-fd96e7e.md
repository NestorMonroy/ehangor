# Reauditoría QA — instrucción ehangor 1.2.1 (§121: hallazgo → corrección → verificación dirigida → reauditoría)

- **Agente:** reauditoría QA (solo lectura; no participó en las correcciones).
- **Configuración examinada:** `fd96e7e7977c7d30e2670d9c2876882789e7733f` (punta de `analysis/qualification-closure`), *worktree* desprendido `/tmp/wt121-reqa`; entorno `/tmp/venv121-reqa` (`uv sync`, `uv.lock` SHA-256 `167d22be362a…`).
- **Base de comparación:** hallazgos `/tmp/ev121/qa-findings.md` (QA-01 a QA-20, 10 cambios de estado) sobre `982765d`; correcciones declaradas en `execution-register.md` §8.1.
- **Fecha:** 2026-11-28 (UTC).
- **Alcance:** sin commits. Único cambio temporal en el *worktree*: una línea del *docstring* de `tools/repository/check_commit_message.py` (diagnóstico y control de anulación); restaurado desde copia, `cmp` idéntico con `git show fd96e7e:…`, `git status --short` vacío.
- **Convención:** **[H]** hecho comprobado con la orden indicada; **[D]** declaración de un documento o mensaje no comprobada; **[I]** hipótesis o juicio.

## 1. Resumen

1. **[H] Bloqueante nuevo: `fd96e7e` no pasa las siete verificaciones.** `run_checks --record /tmp/ev121/reqa-checks.json` termina con **1**: `format` 0, **`lint` 1** (E501, `tools/repository/check_commit_message.py:6`, 108 > 88), que introdujo la corrección de QA-16 (`757a5ff`); las otras cinco no se ejecutan (*stop-on-error*). QA-01 está resuelto (`format` pasa), pero la candidata sigue sin poder publicarse.
2. **[H] Diagnóstico** (esa línea partida en dos de forma temporal y restaurada después): las siete dan 0. Pytest: 1032 recogidas, 1015 satisfactorias, 2 omitidas, 15 deseleccionadas, 0 fallos ni errores. `compliance matrix: OK`, disposición 252/252, `check_report_identity` sin informes, `check_toctree` 237 de 237.
3. **[H] El control de anulación de la corrección nueva no discrimina.** Anulando `[a-z]+-session` en `KNOWN_TRAILER`, las 13 pruebas del validador siguen pasando. Sin embargo, el comportamiento cambia: un `Agent-Session:` que no está en el último párrafo pasa de código 1 a código 0 (RQA-02).
4. **Recuento:**
   - De 20 hallazgos: 13 resueltos, 5 parciales y 1 no resuelto (diferido de forma declarada). QA-01 cuenta como resuelto, aunque su corrección no basta para publicar (RQA-01).
   - De 10 cambios de estado: 9 resueltos y 1 parcial.
   - Abiertos: de 30 a 7 de los anteriores, más 8 nuevos (RQA-01 a RQA-08), con un bloqueante. Hay reducción (de 30 a 15), pero no en la severidad máxima: sigue habiendo 1 bloqueante.
5. **[H] Git y alcance:** los 19 mensajes de `982765d..fd96e7e` (2 *merges*) pasan el validador de `fd96e7e`. Ninguno tiene remolques (`git interpret-trailers --parse`: 0 líneas). Los 19 tienen la identidad autorizada. Ninguno de los dos *merges* tuvo conflicto y los dos lo declaran (G19). `git diff 982765d fd96e7e -- ehangor scripts` está vacío.

## 2. Estado de cada hallazgo anterior

| Id | Estado | Evidencia (orden y salida) | Pendiente |
|---|---|---|---|
| QA-01 | **Resuelto** | [H] `845341d` formatea `test_document_readers.py`; `ruff format --check .` → «225 files already formatted»; en el registro oficial, `format` PASSED | La candidata falla en `lint` por otra causa (RQA-01) |
| QA-02 | **Resuelto** | [H] `standards/index.md` §5: 103 / AI 25 / AD 4 / AC 25 / RS 56 / EE 7 / AP 5 / EX 4. Los «Recuento» de los siete estándares suman lo mismo por clase. CM2 y CM13 integradas (gate `docs`); C1, C3 y C4 «Implementado», C2 propuesto; G11 y VE1 con la evidencia en `982765d`. `grep` de «No como control», «19 integradas», «5 bajo demanda» y «acepta `Co-Authored`» en `docs/source` → 0 en la normativa | Un descuadre de clase anterior a la 1.2.1 que el QA no detectó (RQA-04) |
| QA-03 | **Resuelto** | [H] `grep -cE '^(17\|18\|19)\. \*\*[A-Za-zó]+:\*\* común \(§3\)\.?$' work-product-model.md` = 0 (antes, 25). Los 12 campos que aún dicen «común» añaden la precisión del tipo (p. ej., líneas 250, 447, 670). §21: el recuento propio con `awk` da 48 / 48 revisados / 47 cualificados / 7 / 6, igual a la fila Total. Recálculo de QA-03 declarado en el §21 | Defecto de redacción en la tabla del §24 (RQA-08) |
| QA-04 | **Parcial** | [H] Modelo de verificación: §11.2 y §12.5 citan `f9c385b`; §11.8 marcado como medición de `cf07423`. [H] Siguen sin corregir:<br>- matriz I121-108: «1021 recogidas en la rama de ingeniería», sin SHA;<br>- I121-109: «(rama y fecha de cada cifra)»;<br>- las cifras vigentes en `fd96e7e` (1032 / 1015) no constan en ninguna autoridad;<br>- el §11.2 remite a un registro inexistente (RQA-05) | Corregir la evidencia de I121-108 e I121-109; medir sobre la candidata |
| QA-05 | **Parcial** | [H] I120-114 con criterios I120-114.1 a .6. Los ítems 21 y 30 conservan el defecto de la 1.2.0 y su corrección (114.2, 114.4). [H] I111-90 sin cambios (`SATISFIED`, evidencia agregada). [D] El §8.1 del registro lo declara «agregado conocido (I121-89)», pero la fila I121-89 no nombra I111-90 | Nombrar I111-90 en I121-89 o darle criterios |
| QA-06 | **Resuelto** | [H] I121-06a `SATISFIED` e I121-06b `NOT_VERIFIED` («Evidencia insuficiente»); I121-31a `SATISFIED` e I121-31b `NOT_VERIFIED`. I121-126 e I121-134 actualizadas | Efecto colateral en el §5.1 y el §5.5 de la matriz (RQA-03) |
| QA-07 | **Resuelto** | [H] La columna «Pendiente» de I121-135 ya no cita 2 y 3; la evidencia dice «1 a 21, 23, 24 y 26» | — |
| QA-08 | **Parcial** | [H] Matriz: 51 (46 + 5) en I121-14b e I121-137; 237 en I121-19; «23 controles» en I121-111. `standards/templates/index.md:24`: 42 `H` (`grep -c '^\| H-[0-9]' traceability.md` = 42). [H] `verification-model.md:198` y `:254` y `mechanism-inventory.md:116` siguen diciendo «9 pruebas»; `pytest --collect-only tests/tools/documentation/test_check_report_identity.py` → 23 recogidas (9 funciones). La corrección quitó el «23» de `configuration-management.md:92` en lugar de declarar la unidad. La línea 198 sitúa esas pruebas en `tests/documentation/` y están en `tests/tools/documentation/` | Declarar la unidad (funciones o casos); corregir la ruta |
| QA-09 | **Resuelto** | [H] I121-12 nombra los dos documentos nuevos (orden incluida) y la ausencia de directorios vacíos y `.gitkeep` | [I] «Documentación ficticia» sigue sin evidencia propia (el QA anterior no lo propuso) |
| QA-10 | **Parcial** | [H] Registro de ramas:<br>- el §3 corrige las ascendencias;<br>- el §5 registra las 9 ramas de agentes con su SHA final;<br>- `git merge-base --is-ancestor <sha> fd96e7e` = 0 para las 9;<br>- segundos padres: `d01e18b`→`378fb75`, `796b5e1`→`a35b429`, `15dfb0d`→`b8933ef`, `85ab99e`→`0d62c5f`, `4b0f50f`→`d598470`, `8f69bd1`→`b4293be`;<br>- `git branch --list 'ws/*'` vacío.<br>[H] Matriz sin actualizar:<br>- I121-107 (`PENDING`) sigue pidiendo «cerrar `ws/obligations-2` y registrar las ramas de agentes con su SHA final», ya hecho en `9b9541f`;<br>- I121-14a sigue citando el §4 como prueba de la integración (el dato está en el §5) | Actualizar I121-107 e I121-14a |
| QA-11 | **Resuelto** | [H] `execution-register.md` §5.2: «El plan de continuidad, §10, fecha ambas cifras desde `ed99e59`» | — |
| QA-12 | **Resuelto** | [H] §7.1 (fila `ws/standards`) y §7.2 (fila «Siete estándares, modelo de productos y plantilla… sin conflicto», con 15 archivos, +92/−60) | — |
| QA-13 | **Resuelto** | [H] `grep 'rama de partida'` → 0 en el modelo y en `engineering/`. La fila C4 del inventario nombra `windows`, `network` y `ffmpeg` | — |
| QA-14 | **Resuelto** | [H] I110-03b `PENDING`, «Pendiente de instrucciones anteriores: escribir un criterio terminológico… y ejecutar la revisión» | — |
| QA-15 | **Resuelto** | [H] Los límites (`resultados-1-2-1.md`, `closure-121.md`, `status-2026.md`) constan en `execution-register.md` §6 y `configuration-management.md` §5 (línea 94) | — |
| QA-16 | **Resuelto en lo pedido; la corrección introdujo dos problemas** | [H] `git grep -i claude -- tools tests` → 0 | RQA-01 (lint) y RQA-02 (prueba que no discrimina) |
| QA-17 | **Parcial** | [H] `rst-representation.md` §10 «Límites del experimento», por decisión de coordinación: vía alternativa, resultados solo declarados y versión del JAR. [H] I121-14b (`NOT_VERIFIED`, «sin eludir las restricciones de permisos del entorno») solo cita como indicio el borrado remoto «sin buscar otra vía» y no recoge la vía alternativa de PlantUML, que el QA señaló como relevante para esa fila | Citar el caso en la evidencia de I121-14b |
| QA-18 | **Resuelto** | [H] `agent-coordination.md:18`: «exceptuada en la 1.2.0 (AC-01) y sustituida desde la 1.2.1 (AC-02)» | — |
| QA-19 | **Resuelto** | [H] `continuity-plan.md:80`, `traceability.md:144`, I110-04e e I110-06 dicen «informe retirado de la 1.1.0», con `git show 2a7e964:…` y RUN-1.1.0. `git grep 'informe](execution-register'` → 0 | — |
| QA-20 | **No resuelto** (diferido de forma declarada) | [H] Cabecera de la matriz: «Última comprobación: 2026-11-28, sobre `3dcf0c4`». La matriz cambió después en `267be0b`, `2d0815c`, `e5cd3b1`, `982765d`, `b6fa311` y `cfc9af8`. [D] El §8.1 dice «cabecera al cerrar» | Actualizar al cerrar |

### 2.1 Cambios de estado propuestos

| Obligación | Propuesta del QA | Estado en `fd96e7e` | Resultado |
|---|---|---|---|
| I121-54 | `PARTIAL` hasta reconciliar | `SATISFIED`; normativa reconciliada (QA-02) | **Resuelto** (se corrigió la causa) |
| I121-45, I120-68, I110-39 | `PARTIAL` | `SATISFIED`; los 25 campos especificados y el defecto registrado en cada fila | **Resuelto** (3) |
| I120-114 | `PARTIAL` con criterios | `SATISFIED` con I120-114.1 a .6 | **Resuelto** |
| I121-109 | `PARTIAL` | `SATISFIED`, con la evidencia «rama y fecha» sin cambiar | **Parcial**: el modelo ya da SHA, pero la fila no lo cita (QA-04) |
| I121-117.1 | `PARTIAL` | `SATISFIED`; el §12.5 cita ahora `f9c385b` | **Resuelto** |
| I121-31, I121-06 | Dividir | Divididas en a/b | **Resuelto** (2) |
| I110-03b | `PENDING` | `PENDING` | **Resuelto** |

## 3. Hallazgos nuevos

| Id | Severidad | Archivo | Problema | Evidencia (orden y salida) | Corrección propuesta |
|---|---|---|---|---|---|
| RQA-01 | **Bloqueante** | `tools/repository/check_commit_message.py:6` | Línea del *docstring* de 108 caracteres: `ruff check` falla y la candidata `fd96e7e` no pasa las siete verificaciones. La introdujo la corrección de QA-16 | [H] `run_checks --record /tmp/ev121/reqa-checks.json` → `lint FAILED (exit code 1)`, `E501 Line too long (108 > 88)`; `not_run`: types, architecture, requirements, docs, tests; `exit_code: 1`, `worktree_clean: true`. `git blame -L6,6` → `757a5fff` | Partir la línea («…o un identificador de sesión» / «(`<Nombre>-Session:`); se rechaza») en un commit propio; repetir `run_checks --record` sobre la nueva candidata. Con esa misma edición temporal, las siete dan 0 (§4) |
| RQA-02 | Mayor | `tests/tools/repository/test_check_commit_message.py` (`test_a_trailer_is_rejected`); `quality/verification-model.md` §12.4 | La regla nueva `[a-z]+-session` de `KNOWN_TRAILER` no tiene ninguna prueba que la discrimine. El caso `Agent-Session:` va en el último párrafo, donde también lo rechaza la forma genérica `TRAILER_SHAPE`. La corrección no registró ningún control de anulación (§111). [I] Afecta a I121-111 («controles de anulación de los mecanismos nuevos o corregidos», `SATISFIED`) | [H] Control §5: anulado → 13 de 13 pasan. Sonda `Subject here\n\nAgent-Session: x\n\nMore body.\n`: anulado → `OK`, código 0; restaurado → `trailers are not allowed: Agent-Session`, código 1 | Añadir un caso con el remolque de sesión seguido de otro párrafo, que falle al anular. Registrar el control en el §12.4. Hasta entonces, I121-111 `PARTIAL`. [I] Valorar si `[a-z]+` debe admitir guiones (`Foo-Bar-Session:` fuera del último párrafo tampoco se rechaza) |
| RQA-03 | Menor | `project-management/compliance-matrix.md` §5.1 (tabla de correspondencia y «Lectura») y §5.5 | Tras dividir I121-06 e I121-31 (`b6fa311`), las tablas que se escriben a mano no se actualizaron:<br>- §5.1 dice que la 1.2.1 tiene «132 (3 subdivididos)… 135» y el total «543», con «(25 subdivididos)». Las métricas generadas (§3.1) dan 137 y 545.<br>- Contando los identificadores con sufijo, hay 5 apartados subdivididos de la 1.2.1 (06, 14, 15, 31 y 152) y 26 en total. Ya en `982765d` eran 24, no 25.<br>- §5.5: «135 de la 1.2.1» y «23 con instrumento y 28 candidatas» como «recalculado sobre `3dcf0c4`». Son los recuentos del análisis sobre `267451a`, y la normativa vigente da 25 integradas, 4 bajo demanda y 25 candidatas.<br>`check_compliance` no comprueba estas tablas | [H] §3.1 generado: 1.2.1 = 137, Total 545. `grep -oE "^\| I121-[0-9]+[a-z] \|"` → 5 bases; todas las instrucciones → 9 + 5 + 4 + 3 + 5 = 26; en `982765d`, 24. `standards/index.md` §5 | §5.1: 1.2.1 → «132 (5 subdivididos)», 137; Total 545; subdivididos según el recuento, y añadir I121-06a/b e I121-31a/b a la «Lectura». §5.5: 137, y la clase normativa vigente con su commit |
| RQA-04 | Menor (anterior a esta vuelta; el QA no lo detectó) | `standards/git-branches-commits-and-hooks.md` (línea 223, «Recuento») y `standards/index.md` §5 | El método de G7 es «Automática integrada; revisión semántica de que no se editó a mano» (línea 207), pero el recuento solo la cuenta como AI. La revisión semántica de Ramas sería 13 y la del total 57, no 12 y 56. El §10 de la normativa también dice que «G7 conserva revisión complementaria» | [H] Cruce por guion de la columna «Método» de cada tabla de verificación con los «Recuento» de los siete estándares: la única diferencia real es G7 (las de CM2/I1 y G10 eran artefactos del análisis: `I1` en el texto y `\|` escapado). Igual en `982765d` | Añadir G7 a RS (Ramas 13, Total 57), o quitar del método la revisión semántica si no cuenta como clase |
| RQA-05 | Menor | `quality/verification-model.md` §11.2 (fila `pytest`) y §12.5 | Remite en presente («está en su registro de cierre, `quality/experiments/closure-1-2-1-checks.json`») a un archivo que no existe en `fd96e7e`. Ninguna autoridad recoge la población vigente (1032 / 1015) | [H] `ls docs/source/quality/experiments/ \| grep closure` → solo los de la 1.1.1 y la 1.2.0 | «Estará en…» o «pendiente (I121-117.2)», hasta que exista el registro de cierre |
| RQA-06 | Menor | `standards/rst-representation.md`, §16, fila R11 de la verificación | Sigue diciendo «238 de 238 alcanzables» (el mismo defecto de QA-08 en otra autoridad) | [H] `check_toctree --root docs/source` en `fd96e7e` → «237 reachable of 237 documents» | Poner 237 con su commit, o remitir a la orden |
| RQA-07 | Menor | `project-management/execution-register.md`, RUN-1.2.1 (campos «Ramas» y «Coordinación») | Las ramas de agentes y las integraciones que enumera terminan en `2d0815c`. Faltan `ws/analysis-qa`, `ws/standards-qa` y los *merges* `4b0f50f` y `8f69bd1`, y `ws/obligations-2` no está en «Ramas». El registro de ramas §5 sí los tiene: las dos autoridades no coinciden | [H] Texto de RUN-1.2.1 frente a `repository-branches.md` §5 | Completar los campos o remitir al registro de ramas §5 |
| RQA-08 | Trivial | `knowledge-base/methodology/work-product-model.md` §24 (tabla de revisión, 15 filas) | El texto «Ciclo de QA (QA-03): …» se añadió sin separador al anterior: «…y la jerarquía, §4 Ciclo de QA…», «sin defecto nuevo Ciclo de QA…» | [H] `git show 65b1030` (líneas añadidas de la tabla) | Separarlo con un punto o con «; » |

## 4. Las siete verificaciones

| Ejecución | Commit | Árbol | Resultado |
|---|---|---|---|
| **Oficial:** `UV_PROJECT_ENVIRONMENT=/tmp/venv121-reqa uv run python -m tools.verification.run_checks --record /tmp/ev121/reqa-checks.json` (2026-11-28T02:54:55Z) | `fd96e7e` | Limpio (`worktree_clean: true`) | **Código 1.** `format` 0, `lint` 1 (RQA-01). No se ejecutaron `types`, `architecture`, `requirements`, `docs` ni `tests` |
| **Diagnóstica:** la línea 6 partida en dos de forma temporal; registro fuera de `/tmp/ev121`: `/tmp/reqa-diag-checks-lintfix.json` (02:59:30Z); restaurada después (`cmp` idéntico, `git status` vacío) | `fd96e7e` + 1 línea | No limpio (`worktree_clean: false`) | **Código 0:**<br>- format 0, lint 0, types 0 (3,6 s), architecture 0, tests 0 (174,9 s);<br>- requirements 0: «requirements model: OK», «compliance matrix: OK»;<br>- docs 0 (60,0 s): disposición 252/252 con 0 problemas, «179 narrative documents; 0 per-version reports», `sphinx-build -W` |

Poblaciones de pytest de la ejecución diagnóstica (`-m "not windows and not network"`):

| Población | Collected | Passed | Failed | Skipped | Deselected | Errors |
|---|---:|---:|---:|---:|---:|---:|
| Producto | 561 | 544 | 0 | 2 | 15 | 0 |
| Verificadores | 135 | 135 | 0 | 0 | 0 | 0 |
| Gobernanza | 179 | 179 | 0 | 0 | 0 | 0 |
| Documentación | 114 | 114 | 0 | 0 | 0 | 0 |
| Herramientas | 19 | 19 | 0 | 0 | 0 | 0 |
| Infraestructura de pruebas | 24 | 24 | 0 | 0 | 0 | 0 |
| **Total** | **1032** | **1015** | **0** | **2** | **15** | **0** |
| (ffmpeg, aparte) | 12 | 6 | 0 | 2 | 4 | 0 |

[H] Coinciden con el diagnóstico del QA anterior sobre `982765d`. Las correcciones no añadieron ninguna prueba, lo que concuerda con RQA-02. Las 561 del producto no cambian.

## 5. Control de anulación: patrón genérico de remolques de sesión (`757a5ff`)

Hecho en `/tmp/wt121-reqa`, con copia previa en `/tmp/reqa-ccm.bak`.

| Paso | Orden | Resultado |
|---|---|---|
| Antes | `uv run pytest -q -p no:cacheprovider tests/tools/repository/test_check_commit_message.py` | 13 passed |
| Anulación | `sed -i 's/\|\[a-z\]+-session\|/\|/'` (`KNOWN_TRAILER` sin la alternativa) | — |
| Anulado | La misma suite | **13 passed: no discrimina** |
| Sonda (anulado) | Mensaje con `Agent-Session: x` seguido de otro párrafo | `[12] Subject here: OK`, código **0** |
| Restaurado | `cp` desde copia; `cmp` idéntico; `git status --short` vacío | Sonda → `trailers are not allowed: Agent-Session`, código **1**; suite 13 passed |

Conclusión [H]: el patrón tiene efecto observable, pero ninguna prueba lo protege (RQA-02).

## 6. Coherencia de cifras entre autoridades en `fd96e7e`

| Cifra | Autoridad de referencia (valor comprobado) | Resultado |
|---|---|---|
| Condiciones normativas y clases | `standards/index.md` §5: 103 / 25 / 4 / 25 / 56 / 7 / 5 / 4 | [H] Coinciden por estándar y en total con los «Recuento» de los siete estándares. Las listas de los recuentos coinciden con la columna «Método» de sus tablas salvo G7 (RQA-04). §8: población +12 = 103, y la explicación «25 integradas y 4 bajo demanda» coincide |
| Productos de trabajo | Modelo §21: 48 / 48 / 48 / 48 revisados / 47 / 48 reales / 7 / 6 + 1 parcial | [H] Coinciden con el recuento propio (`awk`). El recálculo de QA-03 (31 → 48 revisados) está explicado. Matriz §5.5: 48 / 48 / 47, igual |
| Obligaciones | Matriz §3.1 (generada): 545; 1.2.1 = 137 (99 / 6 / 27 / 0 / 4 / 1); `check_compliance` OK | [H] El §5.1 (135, 543, subdivididos) y el §5.5 (135; 23 + 28) no coinciden (RQA-03). Filas I121 tocadas: correctas, salvo I121-107, I121-14a, I121-108 e I121-109 (QA-04, QA-10) y la cabecera (QA-20) |
| Pruebas | Medido en `fd96e7e` (diagnóstico): 1032 / 1015 / 2 / 15 | Modelo §11.2 y §12.5: 1021 / 1004, de `f9c385b` (fechadas, no vigentes). Matriz I121-108: 1021, sin SHA. Registro de cierre citado e inexistente (RQA-05). Pruebas de `check_report_identity`: «9» (funciones) frente a 23 recogidas, sin declarar la unidad (QA-08) |
| Controles de anulación | Modelo §12.4: 23 filas; matriz I121-111: 23 | [H] Coinciden. Falta el control de `757a5ff` (RQA-02) |
| Navegación | `check_toctree`: 237 de 237 | Matriz I121-19: 237. `rst-representation.md` R11: 238 (RQA-06) |
| Ramas | `git branch -a`: 4 remotas temporales; `ws/*` locales: 0 | Registro de ramas §3 a §5 coherente (9 SHA comprobados). RUN-1.2.1, incompleto (RQA-07) |
| Registro de ejecuciones §5 a §8 | §5.2, §6, §7.1, §7.2 y §8.1 | [H] Coherentes con las correcciones. El §8.1 declara corregidos QA-04 y QA-10 entero, pero las filas de la matriz no se tocaron (parciales, §2) |
| Hallazgos | `traceability.md`: 42 `H` | Plantillas: 42 en `982765d` |

## 7. Git y alcance (`982765d..fd96e7e`)

| Comprobación | Resultado |
|---|---|
| Mensajes | [H] 19 de 19 pasan `check_commit_message.py`, tomado de `git show fd96e7e:…` y ejecutado con `python -I` fuera del *worktree*. 2 *merges* (`git rev-list --count --merges` = 2) |
| Remolques | [H] `git interpret-trailers --parse` sobre los 19: 0 líneas |
| Identidad | [H] 19 de 19: `Nestor Monroy <46802445+NestorMonroy@…>` como autor y `jcg-admin <169318663+jcg-admin@…>` como *committer* |
| G19 | [H] `git merge-tree --write-tree --name-only` de los padres de `4b0f50f` y `8f69bd1`: sin conflictos. `git show --remerge-diff --stat`: vacío (sin ediciones dentro del *merge*). Los dos cuerpos dicen «No file conflicted» |
| Producto | [H] `git diff --stat 982765d fd96e7e -- ehangor scripts`: vacío. En total, 21 archivos, +237/−176 |
| Informes por versión | [H] `check_report_identity` (diagnóstico): 0 |

## 8. Recuento de pendientes (§121)

| Categoría | Antes (`982765d`) | Después (`fd96e7e`) |
|---|---:|---:|
| Hallazgos QA abiertos | 20 (1 bloqueante, 5 mayores, 14 menores) | 6: QA-04, QA-05 (mayores, parciales); QA-08, QA-10, QA-17 (menores, parciales); QA-20 (menor, no resuelto) |
| Cambios de estado propuestos sin aplicar | 10 | 1 (I121-109) |
| Hallazgos nuevos | — | 8: RQA-01 bloqueante; RQA-02 mayor; RQA-03 a RQA-07 menores; RQA-08 trivial |
| **Total abierto** | **30** | **15** |
| Bloqueantes | 1 (QA-01) | 1 (RQA-01) |

Hay reducción, de 30 a 15, pero el número de bloqueantes no baja. RQA-01 y RQA-02 los introdujo la propia vuelta de corrección. [I] El origen es que `757a5ff` se integró sin ejecutar `lint` ni comprobar el control de anulación (§109 y §111).

## 9. Limitaciones

- La ejecución diagnóstica no es evidencia de la candidata: el árbol no estaba limpio, y su registro está fuera de `/tmp/ev121` para respetar la salida única.
- No releí los 48 contratos ni las 103 condiciones uno por uno. Comprobé:
  - los recuentos, con guiones sobre las tablas;
  - los campos 17 a 19 que cambió `65b1030`, por sus líneas añadidas.
- No repetí los controles de anulación del §12.4 distintos del de `757a5ff`, ni el experimento de PlantUML.
- El veredicto sobre «9 pruebas» frente a 23 (QA-08) depende de la unidad que se elija. Lo clasifico como parcial porque ningún documento declara la unidad.
