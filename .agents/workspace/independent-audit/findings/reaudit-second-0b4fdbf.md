# Segunda reauditoría QA — instrucción ehangor 1.2.1 (§118 a §122 y §152)

- **Agente:** segunda reauditoría QA. No participé en el trabajo ni en las correcciones. Trabajé solo en modo lectura.
- **Configuración examinada:** `0b4fdbfa4f4cfee255eec96b7191e6cd2c50aa76`, punta de `analysis/qualification-closure`. *Worktree* desprendido `/tmp/wt121-reqa2`; entorno `/tmp/venv121-reqa2` (`uv sync`; SHA-256 de `uv.lock`: `167d22be362a…`).
- **Base de comparación:**
  - `/tmp/ev121/qa-findings.md` (QA-01 a QA-20, sobre `982765d`);
  - `/tmp/ev121/reqa-findings.md` (RQA-01 a RQA-08, sobre `fd96e7e`);
  - correcciones declaradas en `execution-register.md`, §8.1 y §8.2.
- **Commits examinados:** `fd96e7e..0b4fdbf`, 6 commits sin *merges*: `79d14b3`, `70ab05d`, `d6a844b`, `5660fc9`, `537a586` y `0b4fdbf`.
- **Fecha:** 2026-11-28 (UTC).
- **Alcance:** no hice commits. El único cambio temporal fue la anulación del §5. Restauré el archivo desde una copia, `cmp` con `git show 0b4fdbf:…` dio idéntico y `git status --short` quedó vacío.
- **Convención:** **[H]** hecho comprobado con la orden indicada; **[D]** declaración de un documento o mensaje que no comprobé; **[I]** hipótesis o juicio mío.

## 1. Resumen

1. **[H] La candidata `0b4fdbf` pasa las siete verificaciones con el árbol limpio.** `run_checks --record /tmp/ev121/reqa2-checks.json` termina con **0**, sin verificaciones sin ejecutar (`not_run: []`) y con `worktree_clean: true`. Pytest: 1033 recogidas, 1016 satisfactorias, 2 omitidas, 15 deseleccionadas, 0 fallos y 0 errores. Ya no hay ningún bloqueante.
2. **[H] El control de anulación del patrón `[a-z]+-session` discrimina.** Con el patrón anulado falla 1 prueba de 14 (la nueva) y la sonda pasa de código 1 a 0. Al restaurarlo, vuelven a pasar las 14. Coincide con el §12.4 del modelo de verificación («1 de 14»).
3. **Resolución de lo anterior:**
   - De los 8 RQA: 5 resueltos (RQA-01, 02, 04, 06 y 08) y 3 parciales (RQA-03, 05 y 07).
   - De los 6 QA parciales o diferidos: 4 resueltos (QA-04, 05, 10 y 17), 1 parcial (QA-08) y 1 diferido de forma declarada (QA-20).
   - El cambio de estado de I121-109 está resuelto.
4. **Hallazgos nuevos (RQA2-01 a RQA2-10):** 2 mayores, 7 menores y 1 trivial.
   - Los mayores son las obligaciones I121-121 e I121-125, que están en `SATISFIED` aunque dependen de actividades no realizadas (RQA2-01), y la determinación del §152, que es excesiva en el piloto RST y no tiene todo el fundamento necesario (RQA2-06).
   - **Recuento:** quedan 15 abiertos, la misma cifra que tras la reauditoría, pero la severidad baja: de 1 bloqueante y 3 mayores a 0 bloqueantes y 2 mayores.
5. **[H] Git y alcance:**
   - Los 6 mensajes pasan el validador de `0b4fdbf`, sin remolques (`git interpret-trailers --parse`: 0 líneas).
   - Los 6 tienen la identidad autorizada: autor `Nestor Monroy <46802445+NestorMonroy@…>` y *committer* `jcg-admin <169318663+jcg-admin@…>`.
   - Ninguno es un *merge*, así que G19 no aplica.
   - `git diff fd96e7e 0b4fdbf -- ehangor scripts` está vacío.
6. **§152, en síntesis:** la determinación está **parcialmente justificada**. Es correcta en lo que impide (convertir los catálogos que leen los verificadores) y en no iniciar la 1.3.0. Es **excesiva** al declarar que se puede empezar ya un piloto RST. Su **fundamento es insuficiente**: omite la condición 3 del §5 de la estrategia, la autorización de los movimientos y el recálculo del §14, y además contiene un dato erróneo sobre V3 (§6).

## 2. Resolución de los hallazgos anteriores

| Id | Estado en `0b4fdbf` | Evidencia (orden y salida) | Pendiente |
|---|---|---|---|
| RQA-01 | **Resuelto** | [H] `79d14b3` parte el *docstring*. En el registro oficial, `lint` da PASSED y `ruff check` dice «All checks passed!» | — |
| RQA-02 | **Resuelto** | [H] Prueba nueva `test_a_session_trailer_outside_the_last_paragraph_is_rejected`. Control del §5: anulado, 1 de 14 falla; el §12.4 registra «1 de 14» | [I] Sigue sin rechazarse `Foo-Bar-Session:` fuera del último párrafo (sonda: `OK`, código 0). Es una observación que el RQA anterior ya hizo; no es un hallazgo nuevo |
| RQA-03 | **Parcial** | [H] El §5.1 da 137 para la 1.2.1 y 545 en total (coincide con el §3.1 generado); la «Lectura» nombra I121-06a/b e I121-31a/b. **Sin corregir:**<br>- la fila normativa del §5.5 sigue con «23 con instrumento y 28 candidatas», con la cabecera «Recalculadas… sobre `3dcf0c4`». Son cifras del análisis sobre `267451a` (normativa, §10, párrafo 1); la clase vigente es 25 / 4 / 25.<br>- La «Lectura» cuenta mal los subdivididos (RQA2-03) | Fechar la fila del §5.5 en `267451a` o poner la clase vigente |
| RQA-04 | **Resuelto** | [H] Estándar de Git: RS 13, con G7. `standards/index.md` §5: RS 57. Suma de los «Recuento» de los siete estándares: 103 / 25 / 4 / 25 / 57 / 7 / 5 / 4 | — |
| RQA-05 | **Parcial** | [H] El §11.2 añade «introducido por el commit de evidencia del cierre», pero sigue en presente («**está** en su registro de cierre»). El §12.5 (línea 373) dice «Las cifras de la configuración publicada **están** en el registro de cierre». La matriz, I121-108, dice «la población… **está** en `quality/experiments/closure-1-2-1-checks.json`». `ls docs/source/quality/experiments/ \| grep closure-1-2-1` → nada | Usar el futuro, o «pendiente (I121-117.2)», hasta el commit de evidencia |
| RQA-06 | **Resuelto** | [H] `rst-representation.md` R11: «237 de 237». `check_toctree` (gate `docs`) sin problemas | — |
| RQA-07 | **Parcial** | [H] RUN-1.2.1, «Coordinación»: añade `ws/analysis-qa` (`4b0f50f`) y `ws/standards-qa` (`8f69bd1`). El campo «Ramas» (línea 195) sigue con 6 ramas de agentes, sin `ws/obligations-2`, `ws/analysis-qa` ni `ws/standards-qa` | Completar «Ramas» o remitir al registro de ramas, §5 |
| RQA-08 | **Resuelto** | [H] `git show 70ab05d`: los 9 textos «Ciclo de QA» de la tabla del §24 llevan separador «. » | — |
| QA-04 | **Resuelto** (lo que queda está en RQA-05) | [H] I121-108 cita `f9c385b`. I121-109 cita `f9c385b`, `2d0815c`, `0d62c5f`, `cf07423` y `5d290f8`, y los cinco existen y son antecesores de `0b4fdbf`. La población vigente (1033 / 1016) está en `/tmp/ev121/reqa2-checks.json`, fuera del repositorio | — |
| QA-05 | **Resuelto** | [H] I121-89 nombra I111-90 como agregado conocido sin dividir (`PARTIAL`) | — |
| QA-08 | **Parcial** | [H] El §12.4 del modelo de verificación declara la unidad («9 funciones de prueba… 23 casos»). **Sin corregir:**<br>- `verification-model.md:198`: «14, 9, 9 y 20 en `tests/documentation/`», sin unidad y con una ruta falsa (`test_check_links.py`, `test_document_disposition.py` y `test_check_report_identity.py` están en `tests/tools/documentation/`);<br>- `mechanism-inventory.md:116`: «9 en `test_check_report_identity.py`», sin unidad.<br>El §8.2 del registro dice que QA-08 se completó en `d6a844b`, pero `d6a844b` no toca esos archivos (RQA2-09) | Corregir las dos líneas |
| QA-10 | **Resuelto** | [H] I121-107 enumera las 9 ramas y su pendiente es «cerrar la rama de trabajo». I121-14a remite al §5. `git merge-base --is-ancestor` da 0 para los 9 SHA finales frente a `0b4fdbf` | — |
| QA-17 | **Resuelto** | [H] I121-14b cita el caso de PlantUML (HTTP 403 → paquete npm), con el estándar RST, §10 | — |
| QA-20 | **Diferido** (declarado) | [H] La cabecera dice «sobre la configuración candidata… (identificada en el registro de ejecuciones, RUN-1.2.1)». En RUN-1.2.1, «Examinada, publicada, resultado» sigue en «Pendientes del cierre» (línea 197): hoy la cabecera no identifica ningún commit | Rellenar RUN-1.2.1 al cerrar |
| I121-109 (cambio de estado) | **Resuelto** | [H] La evidencia cita el commit de cada cifra | — |

## 3. Hallazgos nuevos

| Id | Severidad | Archivo | Problema | Evidencia (orden y salida) | Corrección propuesta |
|---|---|---|---|---|---|
| RQA2-01 | **Mayor** | Matriz: I121-121 e I121-125 (ambas `SATISFIED` desde `0b4fdbf`) | **Dos obligaciones en `SATISFIED` dependen de actividades que aún no se han hecho.**<br>- **I121-121:** su evidencia dice «las siete verificaciones se repiten sobre la candidata» (futuro cuando se escribió) y «pendientes 30 → 15 → 0 sin corrección asignada», antes de la reauditoría de esas correcciones. El §121 exige «*Targeted verification → Independent re-audit → Qualified result*» y «repite el ciclo mientras existan obligaciones autorizadas corregibles». Esta reauditoría encuentra 10 corregibles nuevos.<br>- **I121-125:** el §125 exige «Configuración», «Próxima actividad», «Bloque actual» y «Agentes activos». El plan de continuidad, §11, no da ninguna configuración (solo «la 1.2.1 se integra en `develop`») y remite a RUN-1.2.1, cuyos campos «Examinada, publicada, resultado» están en «Pendientes del cierre». Tampoco tiene una fila de próxima actividad | [H] Texto de las filas. `execution-register.md:197`. `continuity-plan.md` §11: tabla con Hecho, Pendiente, Bloqueos, Decisiones y Condiciones para reanudar. Instrucción, §121 y §125 | Las dos a `PENDING`, «Pendiente de la instrucción actual»:<br>- I121-121: registrar esta reauditoría y la verificación dirigida de sus correcciones;<br>- I121-125: la configuración publicada y la próxima actividad en el §11 y en RUN-1.2.1 tras publicar.<br>O bien `SATISFIED` cuando esas actividades consten |
| RQA2-02 | Menor | Matriz, I121-111 | Dice «23 controles en su tabla», pero `79d14b3` añadió uno y el §12.4 tiene ahora 24 filas de controles | [H] `awk '/^### 12.4/,/^### 12.5/'` → 24 filas de datos | «24 controles» o remitir a la tabla sin cifra |
| RQA2-03 | Menor | Matriz, §5.1, «Lectura» | Cuenta «27 subdivididos», pero su propia tabla suma 9 + 5 + 4 + 3 + 5 = **26**. «Hasta la 1.2.0: … (22 subdivididos)» debería ser **21** (9 + 5 + 4 + 3); ese descuadre es anterior y el RQA lo dejó implícito al contar 24 en `982765d` | [H] `grep -oE "^\| I1NN-[0-9]+[a-z] \|" … \| sort -u` por instrucción → 9, 5, 4, 3 y 5 bases | 26 y 21 |
| RQA2-04 | Menor | `continuity-plan.md` §11 (fila «Pendiente»); `mechanism-inventory.md` §11 (2.ª viñeta) | El plan da como pendiente «dos generadores sin salida RST (vista de ámbitos de V3, I2)». El código y el propio inventario lo contradicen: `check_compliance.py` genera las vistas con `view_problems`, que escribe «en el formato del documento» (`generated_sections.py:186-189`, `format_of(relative)`, desde `2a19894`). Además, el inventario, §12.2 y §12.3, da V3 por «Cualificado» con vistas en el formato del documento, y la fila 3 del §13 dice «vistas en Markdown o RST». La 2.ª viñeta del §11 del inventario («Adaptar a RST el verificador de cumplimiento V3») está desactualizada desde `2a19894`, y el plan la repite | [H] `grep -n view_problems tools/governance/check_compliance.py` (líneas 388-390); `generated_sections.py` (líneas 186-189) | Plan: solo I2 (histórico) sin salida RST. Inventario: retirar la viñeta o marcarla como hecha en `2a19894` |
| RQA2-05 | Menor | `continuity-plan.md` §11 (condición «dependencias de rutas… Cumplidas (sin cambio desde la 1.2.0)»); `documentation-strategy.md` §14 | El §14 se midió el 2026-11-27 y no está al día:<br>- la fila de `conf.py` dice «`source_suffix` solo `.md`», y hoy es `{".md", ".rst"}` (`conf.py:49`);<br>- «49 apariciones» en `test_check_requirements_model.py` son hoy 45;<br>- el párrafo de recálculo dice que fuera de la constante solo quedan el ejemplo de `reference_inventory.py` y `predecessor_disposition.py`, pero hay ejemplos de uso con `docs/source` en 7 módulos más: `anchors.py`, `check_links.py`, `check_report_identity.py`, `check_toctree.py`, `document_disposition.py`, `rst_reader.py` y `requirements_sources.py`.<br>El paso 1 del §18 exige «inventario de dependencias de rutas recalculado» | [H] `grep -n source_suffix docs/source/conf.py`; `grep -c 'docs/source' tests/tools/requirements/test_check_requirements_model.py` = 45; `git grep -l 'docs/source' -- ':!docs'` → 21 archivos | Recalcular el §14 sobre la candidata, o cambiar el estado de la condición en el plan a «a recalcular al iniciar el paso 1» |
| RQA2-06 | **Mayor** | `continuity-plan.md` §11, «Determinación (§152)» (entregable 29 del §135) | **La determinación es excesiva en el piloto RST y no tiene todo el fundamento necesario.** Detalle en el §6 de este documento | §6 | Reformular la determinación según el §6.4 |
| RQA2-07 | Menor | Matriz, I121-33 (`SATISFIED` desde `0b4fdbf`) | La evidencia dice que «cada agente cerró con su entrega (resultado, commits, archivos, pruebas, limitaciones, pendientes y estado de sus obligaciones)», pero ninguna autoridad versionada conserva esas entregas. El registro de ramas, §5, solo da la referencia Git y la integración, y RUN-1.2.1 solo las asignaciones. La coordinación de agentes, §7, dice «Una respuesta narrativa no basta». El contenido de las entregas es **[D]** | [H] `grep entrega` en RUN-1.2.1 → solo QA-05; registro de ramas, §5 | Citar como evidencia solo lo comprobable (SHA, integración, reasignaciones del §8) y declarar el resto como declarado; o dividir la fila |
| RQA2-08 | Menor | Matriz, I121-119 | La evidencia enumera 11 de las 14 poblaciones del §119; no nombra «brechas históricas pertinentes» ni «generadores» (la anterior versión pendiente pedía «cobertura de las catorce poblaciones»). [H] Las auditorías sí las tocaron: QA-05 y QA-14 son históricas, y el §7 de QA y el §6 de RQA cubren las vistas generadas | [H] Texto de la fila frente a la instrucción, §119 | Completar la enumeración con los hallazgos que cubren cada población |
| RQA2-09 | Menor | `execution-register.md` §8.2, último párrafo | Declara «QA-08 (unidad de las pruebas de `check_report_identity`: 9 funciones, 23 casos)» como completado en `d6a844b`. Pero `d6a844b` solo toca la matriz y el registro; la unidad se añadió en `79d14b3` y solo en el §12.4. Las líneas 198 del modelo y 116 del inventario siguen sin corregir (QA-08). Dice además que «QA-20 se cierra en la configuración candidata», y la cabecera aún no identifica ninguna | [H] `git show --stat d6a844b`; QA-08 y QA-20 (§2) | Corregir la atribución y el estado de QA-08 y QA-20 |
| RQA2-10 | Trivial | `79d14b3` | [I] Un solo commit corrige dos hallazgos de naturaleza distinta (RQA-01, el ajuste de *lint*, y RQA-02, la prueba, el control y el recuento de poblaciones), lo que roza G20 («una responsabilidad»). El mensaje lo explica | [H] `git show --stat 79d14b3`: 4 archivos | Ninguna (no se reescribe historia); tenerlo en cuenta en los commits de cierre |

**Observación, sin hallazgo [I]:** `tests/test_populations.py` usa como muestra el archivo real `test_check_commit_message.py`, y por eso `79d14b3` tuvo que cambiar 13 → 14 y 18 → 19. Es un acoplamiento que ya existía: cada prueba nueva del validador rompe esa prueba. Podría usarse un fixture propio.

## 4. Las siete verificaciones

**Ejecución oficial:**

- **Orden:** `UV_PROJECT_ENVIRONMENT=/tmp/venv121-reqa2 uv run python -m tools.verification.run_checks --record /tmp/ev121/reqa2-checks.json`
- **Hora:** 2026-11-28T03:19:11Z.
- **Commit:** `0b4fdbf`, con el árbol limpio (`worktree_clean: true`).
- **Resultado: código 0.**

| Verificación | Código | Detalle |
|---|---:|---|
| format | 0 | — |
| lint | 0 | — |
| types | 0 | 3,4 s |
| architecture | 0 | — |
| requirements | 0 | «requirements model: OK», «compliance matrix: OK» |
| docs | 0 | 54,7 s: `check_links`; disposición 252/252 con 0 problemas; `check_report_identity` «179 narrative documents; 0 per-version reports»; `sphinx-build -W` |
| tests | 0 | 175,0 s |

`not_run: []`. Versiones: ruff 0.17.6, mypy 2.4.1, import-linter 2.17, sphinx 8.2.3, pytest 9.2.0; Python 3.13.18.

Poblaciones (`-m "not windows and not network"`), de `tests` en el registro:

| Población | Collected | Passed | Failed | Skipped | Deselected | Errors |
|---|---:|---:|---:|---:|---:|---:|
| Producto | 561 | 544 | 0 | 2 | 15 | 0 |
| Verificadores | 135 | 135 | 0 | 0 | 0 | 0 |
| Gobernanza | 180 | 180 | 0 | 0 | 0 | 0 |
| Documentación | 114 | 114 | 0 | 0 | 0 | 0 |
| Herramientas | 19 | 19 | 0 | 0 | 0 | 0 |
| Infraestructura de pruebas | 24 | 24 | 0 | 0 | 0 | 0 |
| **Total** | **1033** | **1016** | **0** | **2** | **15** | **0** |

Deseleccionadas: `windows` 10 y `network` 5, todas del producto. Respecto a `fd96e7e` (diagnóstico de la reauditoría: 1032 / 1015) hay +1 en Gobernanza: la prueba nueva de `79d14b3`. Las 561 del producto no cambian.

## 5. Control de anulación: remolque de sesión fuera del último párrafo

Hecho en `/tmp/wt121-reqa2`, con copia previa en `/tmp/reqa2-tools/ccm.bak`.

| Paso | Orden | Resultado |
|---|---|---|
| Antes | `uv run pytest -q -p no:cacheprovider tests/tools/repository/test_check_commit_message.py` | 14 passed |
| Anulación | `sed -i 's/\|\[a-z\]+-session\|/\|/' tools/repository/check_commit_message.py`. Línea 27 resultante: `r"^(?:co-authored-by\|signed-off-by\|generated-by\|assisted-by"` | — |
| Anulado | La misma suite | **1 failed, 13 passed:** `test_a_session_trailer_outside_the_last_paragraph_is_rejected` |
| Sonda (anulado) | `Subject here\n\nAgent-Session: x\n\nMore body.\n` | `OK`, código 0 |
| Restaurado | `cp` desde la copia; `cmp` con `git show 0b4fdbf:…` idéntico; `git status --short` vacío | 14 passed. Sonda: `trailers are not allowed: Agent-Session`, código 1 |

Conclusión [H]: la prueba nueva protege el patrón. Coincide con lo declarado en el §12.4 del modelo de verificación.

## 6. Evaluación independiente del §152 (I121-152a)

### 6.1 Qué exige la instrucción

- [H] §2: la 1.2.1 «no constituye… una autorización para comenzar la versión 1.3.0». §3, objetivo 25, y §152: «Establece mediante auditoría independiente si existen condiciones suficientes para iniciar la versión 1.3.0. No inicies dicha versión». §135, resultado 29: «Determinación fundamentada». §150, preguntas 79 y 80: ¿se cumplen las condiciones?, ¿qué condiciones impiden iniciarla?
- [H] La instrucción no enumera las condiciones de la 1.3.0. Las autoridades que las fijan son:
  - la estrategia documental, §5 (condiciones para convertir y retirar) y §18 (los ocho pasos con su condición de inicio);
  - la §76 de la instrucción (cualificación de la infraestructura RST);
  - el estándar RST («No autoriza ninguna conversión: la conversión empieza cuando se cumplan las condiciones de la estrategia documental, §5»);
  - el §151 (`physical_migration: NOT_STARTED`, `mass_format_conversion: NOT_STARTED`, `next_instruction_readiness: ASSESSED`).

### 6.2 Contraste de cada parte de la determinación

| Parte de la determinación | Condiciones de las autoridades | Comprobación | Juicio |
|---|---|---|---|
| «Hay condiciones técnicas para empezar la 1.3.0 por la reorganización física, que no depende del formato» | §18, paso 2: condición «Paso 1». El paso 1 tiene cuatro piezas: raíz configurable, `conf.py` sin profundidad fija, lector RST con pruebas e inventario de dependencias de rutas recalculado. Verificación del paso 3: las siete verificaciones y el clon limpio | [H] Hay raíz configurable: `DOCUMENTATION_ROOT`, que usan `run_checks.py` (líneas 37-72) y los verificadores. Lectores RST de V2/V4 y V3, cualificados en el inventario, §12.3. `check_toctree` lee MyST y RST. [H] **El inventario de rutas no está recalculado** (RQA2-05). [H] Hay que verificar el clon limpio de la base (I121-115 sigue `PENDING`). [H] La gestión de configuración, en su cabecera, dice: «Rige desde su aprobación por el Responsable; hasta entonces orienta el trabajo y **no autoriza renombrados ni movimientos**». La dirección `doc/` sí está confirmada (estrategia, §8 y §17), pero la instrucción, §2, dice que la 1.2.1 no autoriza la 1.3.0 | **Justificada en lo técnico, con dos omisiones.** Falta recalcular el §14 (es parte del paso 1, no un hecho cumplido como dice el plan). Y la determinación no dice que el movimiento necesita la autorización expresa del Responsable (una instrucción 1.3.0 o DN-01), porque la normativa sin aprobar no autoriza movimientos |
| «…y por un piloto RST de bajo acoplamiento» | Estrategia, §5: «**Antes de convertir cualquier documento:** 1. lector… 2. detector… **3. Hay una tabla de correspondencia de anclas antiguas a etiquetas nuevas**». §18, paso 4 (conversión): condición «**Pasos 1 a 3** y condiciones del §5». Estándar RST: la conversión empieza cuando se cumple el §5 | [H] `grep -rn 'correspondencia' docs/source \| grep -i 'ancla\|etiqueta'` → la tabla solo se menciona como condición (estrategia, líneas 98, 173 y 354); no existe. [H] Los pasos 2 y 3 no se han hecho. [H] El lector acepta sin error R1, R2, R3, R6 y R15 (inventario, §12.4); R14 consta en el §12.4 como decisión de representación sin fijar. La estrategia, §5.1, admite comprobarlas en el piloto | **Excesiva.** La condición 3 del §5 no se cumple y, según el §18, el piloto (paso 4) va después de la reorganización (pasos 2 y 3), no a la vez. [I] Si «piloto» significa un documento nuevo escrito en RST, y no una conversión, la determinación debe decirlo; aun así, el estándar RST rige «para los documentos que se escriban» desde su aprobación (DN-03, pendiente) |
| «La conversión de catálogos que leen los verificadores exige antes que el lector imponga las condiciones de forma pendientes y que el Responsable apruebe el estándar RST (DN-03) y la normativa» | Estrategia, §5 y §15; inventario, §12.4; normativa, §11 (DN-01 a DN-07) | [H] Las seis condiciones no impuestas constan en la estrategia, §5.1, y en el plan; el inventario, §12.4, enumera cinco más R14 aparte. DN-03 está pendiente (`standards/index.md:295`) | **Justificada** |
| «**No se inicia la 1.3.0**» | §2 y §152 | [H] No hay ninguna rama ni commit de la 1.3.0 (`git branch -a`; I121-152b); no existe ningún `doc/` versionado fuera de `tests/` | **Justificada** |
| Tabla de condiciones del §11 | §76 (seis requisitos por mecanismo) | [H] La tabla no evalúa la condición 3 del §5 ni el clon limpio. Da por cumplidas las dependencias de rutas «sin cambio desde la 1.2.0», y no es cierto (RQA2-05). Atribuye a V3 una falta de salida RST que el código desmiente (RQA2-04). Los seis requisitos del §76 sí están en el inventario, §12.3, mecanismo por mecanismo, aunque la determinación no lo cita | **Fundamento insuficiente** |

### 6.3 Veredicto

**[I] La determinación está parcialmente justificada.**

- **Correcta:** no iniciar la 1.3.0 y no convertir los catálogos hasta que el lector imponga la forma y se apruebe DN-03.
- **Excesiva:** declara que se puede empezar ya un piloto RST, y lo impiden la condición 3 del §5 y el orden del §18.
- **Insuficiente en su fundamento:**
  - omite la autorización que necesita el movimiento;
  - da por cumplido el inventario de rutas, que no está recalculado;
  - no se apoya en el clon limpio;
  - contiene un dato erróneo sobre V3.

A la pregunta 79 del §150 la respuesta es «no todas». A la 80: la aprobación de la normativa (DN-01 y DN-03), la tabla de anclas (antes de cualquier conversión), el recálculo del §14 y el clon limpio de la base.

### 6.4 Redacción propuesta (para el responsable del plan)

> **Determinación (§152), contrastada por la auditoría independiente:** se cumplen las condiciones técnicas del paso 1 de la estrategia documental, §18, salvo recalcular el inventario de dependencias de rutas (§14). Con ese recálculo, y con autorización expresa del Responsable para mover el árbol (la gestión de configuración no autoriza movimientos mientras no se apruebe, DN-01), la 1.3.0 podría empezar por la reorganización física (pasos 2 y 3). Ninguna conversión, ni siquiera un piloto, cumple todavía la estrategia, §5: falta la tabla de correspondencia de anclas (condición 3) y la conversión va después de los pasos 2 y 3. La conversión de catálogos exige además que el lector imponga R1, R2, R3, R6, R14 y R15, y que se apruebe DN-03. **No se inicia la 1.3.0.**

## 7. Coherencia de cifras entre autoridades en `0b4fdbf`

| Cifra | Referencia comprobada | Resultado |
|---|---|---|
| Obligaciones | Matriz, §3.1 generada: 545; 1.2.1 = 137 (106 / 5 / 21 / 0 / 4 / 1); `check_compliance` OK | §5.1: 137 y 545, coinciden. Subdivididos 27 → 26 y 22 → 21 (RQA2-03). §5.5: «137 de la 1.2.1», coincide; fila normativa sin actualizar (RQA-03) |
| Normativa | `standards/index.md` §5: 103 / 25 / 4 / 25 / 57 / 7 / 5 / 4 | [H] La suma de los «Recuento» de los siete estándares coincide en cada clase (22 + 28 + 10 + 15 + 9 + 11 + 8 = 103; RS 13 + 13 + 6 + 7 + 7 + 6 + 5 = 57) |
| Productos de trabajo | Modelo, §21 | [H] `fd96e7e..0b4fdbf` solo cambia el §24 (puntuación); el §21 queda como lo comprobó el RQA (48 / 48 / 47 / 7 / 6) |
| Modelo de verificación, §11 y §12 | §12.4: 24 controles; §12.5: 1021, medido en `f9c385b` | Matriz I121-111: «23» (RQA2-02). §11.2 y §12.5 en presente sobre un registro que no existe (RQA-05). Línea 198: ruta y unidad (QA-08). Población vigente medida: 1033 / 1016 (§4), sin autoridad aún |
| Registro de ramas, §3 a §5 | `git ls-remote`: `main` = `2409ffe`, `develop` = `2a7e964`, 4 ramas remotas temporales; ninguna `ws/*` local; *worktrees*: solo `/tmp/ehangor` y este | [H] Los 9 SHA del §5 son antecesores de `0b4fdbf` |
| Registro de ejecuciones, §7 y §8 | §8.2 frente a los commits | La tabla RQA-01 a RQA-08 → commits es correcta en las atribuciones de `79d14b3` y `70ab05d`. Atribución de QA-08 y estado de QA-20 (RQA2-09). «Ramas» de RUN-1.2.1 (RQA-07) |
| Plan de continuidad, §11 | Matriz, normativa, inventario | Lo hecho coincide: AC-01 a AC-04 existen; 48 contratos y 47 cualificados; 7 estándares y 103 condiciones. Lo pendiente contradice el inventario y el código en V3 (RQA2-04); la condición de rutas, mal declarada (RQA2-05). Seis condiciones RST no impuestas (R14 incluida), frente a las cinco del inventario, §12.4, que trata R14 aparte: diferencia de redacción, sin hallazgo |

## 8. Matriz: obligaciones `SATISFIED` y `PENDING` de la 1.2.1

**`PENDING` (21, igual que en el §3.1 generado):** I121-107, 114, 115, 122, 136, 137, 138, 139, 140 a 151 y 152a.

- [H] Corresponden exactamente a las actividades de cierre:
  - verificación final con registro (114);
  - clon limpio (115);
  - integración y publicación (138);
  - cierre de la rama de trabajo (107 y 139);
  - respuesta final (136 y 140 a 151);
  - commits de cierre (137);
  - veredicto final de VM-a753 (122);
  - determinación tras la auditoría (152a).
- [I] Las tres últimas son actividades de cierre, aunque no estén en la lista del encargo.
- **Faltan dos:** I121-121 e I121-125 deberían estar aquí (RQA2-01).

**`SATISFIED` que dependen de actividades no realizadas:**

| Obligación | Dependencia | Propuesta |
|---|---|---|
| I121-121 | Verificación dirigida y reauditoría de la última corrección (esta reauditoría y la corrección de sus hallazgos) | `PENDING` (RQA2-01) |
| I121-125 | Configuración publicada y próxima actividad en la frontera | `PENDING` (RQA2-01) |
| I121-108 | Ninguna para el estado (el recálculo sobre `f9c385b` es la actividad), pero su evidencia afirma en presente un registro de cierre que no existe | Mantener `SATISFIED` y corregir el tiempo verbal (RQA-05) |
| I121-11, 12, 14a, 152b | «Se recomprueba en la configuración publicada / al publicar» | [I] Aceptable: son restricciones que se cumplen hasta ahora. [H] En `0b4fdbf`: `ehangor/` y `scripts/` sin cambios; ningún `.rst` en `docs/source`; ninguna rama ni commit de la 1.3.0; `main` y `develop` remotos sin cambios. Recomprobar al publicar |
| I121-33 | No depende de una actividad futura, pero el contenido de las entregas es declarado | Corregir la evidencia (RQA2-07) |

**Los `PARTIAL` (I121-83, 89, 94, 117 y 135) están bien clasificados:** I121-83 depende del clon limpio; I121-117, del registro de cierre (117.2); I121-135, de 122, 138 y 152a. I121-89 e I121-94 son trabajo real que no se hizo en esta ejecución, y lo declaran.

## 9. Obligaciones que pueden cerrarse ya

[I] Ninguna `PENDING` puede pasar a `SATISFIED` solo con lo que hay versionado en `0b4fdbf`. Con la evidencia de esta reauditoría:

| Obligación | Cierre posible | Condición |
|---|---|---|
| I121-114 | Sí, si `0b4fdbf` se declara candidata | `/tmp/ev121/reqa2-checks.json` (código 0, árbol limpio, commit `0b4fdbf`) debe pasar al repositorio como `closure-1-2-1-checks.json` en el commit de evidencia, con las comprobaciones del §3.2 del registro. Si las correcciones de RQA2 cambian la candidata, hay que repetir `run_checks --record` |
| I121-117 (117.2) | Junto con I121-114 | El mismo registro, versionado |
| I121-152a | Sí, con la determinación corregida | Registrar esta evaluación (§6) en el registro de ejecuciones, §8, y ajustar el §11 del plan (RQA2-06), o registrar que el Responsable acepta la determinación vigente con las salvedades del §6 |
| I121-121 | Tras corregir RQA2 | Verificación dirigida de las correcciones de RQA2-01 a RQA2-09 (todas documentales) y registro de esta vuelta. [I] Que haga falta otra reauditoría completa lo decide la coordinación: los hallazgos son menores salvo dos de redacción y de estado |
| I121-137 | No todavía | Los commits `fd96e7e..0b4fdbf` son válidos ([H] 6 de 6); faltan los commits de cierre |

**Siguen `PENDING` hasta que se ejecuten:** I121-107, 115, 122, 125, 136, 138, 139 y 140 a 151.

## 10. Restricciones (punto 7)

| Comprobación | Resultado |
|---|---|
| Mensajes `fd96e7e..0b4fdbf` | [H] 6 de 6 pasan `check_commit_message.py`, tomado de `git show 0b4fdbf:…` y ejecutado con `python3 -I` fuera del *worktree*. Asuntos de 36 a 48 caracteres |
| Remolques | [H] `git interpret-trailers --parse`: 0 líneas en los 6 |
| Identidad | [H] 6 de 6: autor Nestor Monroy (`46802445+NestorMonroy@users.noreply.github.com`), *committer* jcg-admin (`169318663+jcg-admin@users.noreply.github.com`) |
| G19 | [H] `git rev-list --merges --count fd96e7e..0b4fdbf` = 0: no aplica |
| Producto | [H] `git diff --stat fd96e7e 0b4fdbf -- ehangor scripts`: vacío. 11 archivos en total, +103/−48 |
| Asistentes | [H] 0 menciones de «claude», «asistente» o «assistant» en los 6 mensajes |
| Informes por versión | [H] `check_report_identity`: 0 (gate `docs`) |

## 11. Recuento de pendientes (§121)

| Categoría | Tras la reauditoría (`fd96e7e`) | Ahora (`0b4fdbf`) |
|---|---:|---:|
| QA abiertos | 6 | 2 (QA-08 parcial, QA-20 diferido) |
| Cambios de estado sin aplicar | 1 | 0 |
| RQA abiertos | 8 | 3 (RQA-03, 05 y 07, parciales, menores) |
| Nuevos | — | 10 (2 mayores, 7 menores, 1 trivial) |
| **Total** | **15** | **15** |
| Bloqueantes / mayores | 1 / 3 | **0 / 2** |

[I] El número no baja, pero la severidad sí: el bloqueante desapareció y la candidata pasa las siete verificaciones. Todos los hallazgos nuevos son documentales o de estado de la matriz, sin efecto en el código ni en el producto.

## 12. Limitaciones

- No releí los 48 contratos ni las 103 condiciones. Comprobé los recuentos por guion o suma y el diff `fd96e7e..0b4fdbf` línea por línea.
- No repetí los controles de anulación del §12.4 distintos del del §5, ni el clon limpio (I121-115), ni el experimento de PlantUML.
- La evaluación del §152 es un juicio [I] sobre hechos [H] citados. La instrucción no enumera las condiciones de la 1.3.0; usé las autoridades del §6.1.
- El registro `/tmp/ev121/reqa2-checks.json` está fuera del repositorio. No es evidencia durable mientras no se versione.
