# QA final independiente — instrucción ehangor 1.2.1 (§118 a §122)

- **Agente:** QA final independiente (no participó en el trabajo auditado).
- **Configuración examinada:** `982765daab334e52a39a2bfeffeabdfb0c8fc763` (rama `analysis/qualification-closure`), en el *worktree* separado `/tmp/wt121-qa`; entorno `/tmp/venv121-qa` (`uv sync`).
- **Fecha:** 2026-11-28 (UTC).
- **Alcance:** solo lectura. Sin commits. Los archivos del repositorio solo se cambiaron temporalmente en el *worktree* para los controles de anulación y para una ejecución diagnóstica de las verificaciones; cada cambio se restauró desde copia, se comprobó con `cmp` y `git status --short` quedó vacío.
- **Convención:** **[H]** hecho comprobado con la orden indicada; **[D]** declaración de un documento o de un mensaje que no comprobé; **[I]** hipótesis o juicio mío.

## 1. Resumen

1. **[H] Bloqueante: la configuración integrada no pasa las siete verificaciones.** `run_checks.py --record /tmp/ev121/qa-checks.json` sobre `982765d` termina con **1**: la verificación `format` falla (`tests/tools/documentation/test_document_readers.py:198`, línea introducida por `6a8486b`) y, con *stop-on-error*, las otras seis no se ejecutan. En una ejecución diagnóstica con ese archivo formateado de forma temporal y restaurado después, las siete dan 0 (1032 recogidas, 1015 satisfactorias, 2 omitidas, 15 deseleccionadas, 0 fallos).
2. **[H] Las cinco piezas nuevas de la 1.2.1 que anulé discriminan:** `check_report_identity`, la regla R9 del verificador de cumplimiento (también sobre la matriz real), la negativa ante una población vacía, el rechazo de remolques y la inclusión del control de informes en el gate `docs`. Las cinco fallan al anularlas y vuelven a verde al restaurarlas.
3. **[H] Se cumplen las restricciones de alcance y de Git:** ningún cambio en `ehangor/` ni en `scripts/`; 58 de 58 mensajes pasan el validador, sin remolques y con la identidad autorizada; la única integración con conflicto (`85ab99e`) nombra su archivo (G19); no hay informes `report-*`/`compliance-1-2-1*`, ni `.ehangor/`, ni `doc/` fuera de los fixtures de `tests/`; no hay enlaces activos a los informes retirados, y las referencias externas siguen intactas.
4. **Dos hallazgos mayores afectan a las autoridades:**
   - La normativa no se reconcilió tras integrar ingeniería: dice «bajo demanda» o «propuesto» para controles que ya están integrados (QA-02).
   - El modelo de productos declara «sin campos genéricos» y tiene 25 campos que solo dicen «común (§3).» (QA-03).
5. **Otros mayores:** las poblaciones de pruebas no identifican el commit examinado (QA-04); en I120-114 el registro agregado ocultó entregables pendientes al cierre de la 1.2.0 (QA-05); I121-06 e I121-31 mezclan partes verificables con conductas sin rastro (QA-06). Además hay 14 hallazgos menores de cifras, textos desactualizados y etiquetas (QA-07 a QA-20).
6. **Propongo cambiar el estado de 10 obligaciones (§3).** Ninguna `NONCOMPLIANT` ni `PENDING` de la 1.2.1 está mal clasificada. La única `NOT_VERIFIED` histórica mal clasificada es I110-03b.

## 2. Hallazgos

| Id | Severidad | Archivo | Problema | Evidencia (orden y salida) | Corrección propuesta | Responsabilidad |
|---|---|---|---|---|---|---|
| QA-01 | Bloqueante | `tests/tools/documentation/test_document_readers.py` (línea 198) | La verificación `format` falla en `982765d`. La configuración integrada no es candidata a publicar (§114, §133) | [H] `uv run python -m tools.verification.run_checks --record /tmp/ev121/qa-checks.json` → `format FAILED (exit code 1)`; `not run (stop-on-error): lint, types, architecture, requirements, docs, tests`; registro con `exit_code: 1`, `worktree_clean: true`. `git blame -L198,198` → `6a8486be` («State the provenance of the RST registry guard») | `uv run ruff format tests/tools/documentation/test_document_readers.py` en un commit propio; repetir las siete verificaciones con `--record` sobre la nueva candidata | Coordinación (autor de `6a8486b`) |
| QA-02 | Mayor | `standards/index.md` (§5, fila Total; §8, «Cambios de clase»; §10: filas CM2, CM13 y VE1, candidata G11, controles C1, C3 y C4 «propuestos»); `standards/configuration-management.md` (líneas 92, 187, 237 y 248); `standards/git-branches-commits-and-hooks.md:211` (G11); `standards/verification-and-evidence.md:50` (VE1) | La normativa describe el estado anterior a la integración de ingeniería:<br>- CM13 «bajo demanda… **No como control**»; D1 (CM2) «No basta»; «19 integradas y 5 bajo demanda».<br>- G11: «el validador **acepta** `Co-Authored-By`».<br>- VE1: «incumplimiento parcial: `check_commit_message.py` termina con 1 ante un archivo inexistente».<br>Todo eso ya está corregido en el código integrado. La matriz (I121-54) afirma que C1, C3 y C4 están implementados; la autoridad normativa lo contradice | [H] `tools/verification/run_checks.py`: el gate `docs` = `(LINKS_COMMAND, DISPOSITION_COMMAND, REPORT_IDENTITY_COMMAND, DOCS_COMMAND)` (`e6243d9`, integrado en `f9c385b`, después de `15dfb0d`). `check_commit_message.py`: devuelve 2 si no puede leer el archivo y 1 con remolques (`c34f1f5`); controles QA-C4 y QA-C5 (§6). Un mensaje con `Co-Authored-By` → `trailers are not allowed`, código 1 | Reconciliar con el código integrado:<br>- CM2 y CM13 como automáticas integradas (gate `docs`), con el recuento de clases del §5, del §8 y de la línea 248.<br>- C1, C3 y C4 como implementados (commits), y C2 como único propuesto.<br>- Evidencia de G11 y de VE1 actualizada.<br>- Retirar la condición de revisión «cuando el control de CM13 se integre» | Normativa |
| QA-03 | Mayor | `knowledge-base/methodology/work-product-model.md` (17 contratos: líneas 252, 280, 307, 334-335, 361-362, 448, 477, 535-536, 562-563, 589, 617, 643-644, 671, 752-754, 834, 1247, 1570-1571) | 25 campos 17 a 19 cuyo valor completo es «común (§3).», sin motivo ni precisión del tipo. Esto contradice:<br>- la regla «Contrato revisado» del §21 («ningún campo es genérico (un valor que valdría igual para otro tipo)»);<br>- la evidencia de I110-39 («remiten a la regla común **con motivo**»);<br>- la de I120-68 («sin campos genéricos»);<br>- 1.2.1, §45 («no repetir definiciones comunes como sustituto de especificaciones individuales»).<br>Ejemplo: §14.3 BReq tiene los campos 17, 18 y 19 solo con «común (§3).» | [H] `grep -nE '^(17\|18\|19)\. \*\*[A-Za-zó]+:\*\* común \(§3\)\.?$' work-product-model.md` → 25 líneas. La estructura sí está completa: un recuento de los §11 a §18 da 48 de 48 contratos con los campos 1 a 24 | Añadir a cada campo el motivo por el que la regla común se aplica sin cambios a ese tipo, o la precisión propia (como ya hacen §11.1, campo 18, y §12.3, campo 19); o bien, si la delegación se acepta, decirlo en la regla del §21 y en la evidencia de I110-39 e I120-68 | Análisis |
| QA-04 | Mayor | `quality/verification-model.md` §11.2 (fila `pytest`), §11.8 y §12.5; matriz I121-108, I121-109, I121-117.1 | Las poblaciones de pruebas solo dicen «esta rama, 2026-11-28», sin el commit examinado que exigen §109 y §117, y ya no coinciden con la configuración integrada. Además, el §11.8 sigue presentando 777/760 como resultado «sobre el árbol de la 1.2.0», que no es el cierre de la 1.2.0 (802/787) ni el estado vigente | [H] Ejecución diagnóstica sobre `982765d` (registro `/tmp/ev121/qa-checks-formatfix.json`): 1032 recogidas / 1015 satisfactorias / 2 omitidas / 15 deseleccionadas; gobernanza 179, documentación 114 (el §12.5 dice 1021 / 1004, 169 y 113). La evidencia de I121-109 dice literalmente «rama y fecha de cada cifra» | Citar el SHA de cada medición (o remitir al registro JSON de la candidata). Marcar el §11.8 como medición de `cf07423` (o retirarlo y remitir a `closure-1-2-0-checks.json`). Volver a medir sobre la candidata cuando se cierre QA-01 | Ingeniería |
| QA-05 | Mayor | Matriz, I120-114 (y, del mismo modo, I111-90) | Registro agregado de 34 entregables con una evidencia circular («Los 34 entregables en sus autoridades»). En `2a7e964` I120-114 era `SATISFIED` mientras dos entregables seguían pendientes: el 21 (contratos; I120-68 era `PARTIAL`) y el 30 (preparación verificable para RST; la 1.2.1, §62, lo declara pendiente). Esto es justo lo que prohíbe el §90 («no ocultar criterios pendientes dentro de un registro agregado»). La evidencia vigente no cita la ejecución que los completó ni conserva el defecto original, como exige la regla del §1 de la matriz | [H] `git show 2a7e964:…/compliance-matrix.md`: I120-114 `SATISFIED`, I120-68 `PARTIAL`. Instrucción 1.2.0, §114, ítems 21 y 30. Instrucción 1.2.1, §62 | Criterios explícitos en el §4.3, al menos para los ítems 21, 30, 32 y 34 (patrón de I121-135), con el defecto de la 1.2.0 y la corrección de la 1.2.1 (I120-68, I121-76). Revisar I111-90 (24 responsabilidades) con el mismo criterio | Obligaciones |
| QA-06 | Mayor | Matriz, I121-31 e I121-06 | Granularidad (§89). I121-31 junta partes comprobables (rama, SHA inicial, entorno, `develop`/`main` sin cambios, referencias intactas) con una conducta sin rastro (ningún agente modificó *worktrees* ajenos) y la declara `SATISFIED`. En I121-06 la propia evidencia admite que «no se usaran en otras VM o proyectos no deja rastro». Ambas contradicen la regla del §1 («conducta que no deja rastro… `NOT_VERIFIED`») y la separación aplicada en I121-14a/b, I121-15a/b e I100-05g/h | [H] Texto de las filas. [H] Lo comprobable sí se cumple: reflog de `/tmp/kaupamex-docs`, `/tmp/thyrox` y `/tmp/sphinx` solo con `clone`, `git status --porcelain` vacío; `git ls-remote`: `main` = `2409ffe`, `develop` = `2a7e964` | Dividir I121-31 en 31a (lo comprobable, `SATISFIED`) y 31b (no modificar *worktrees* ajenos, `NOT_VERIFIED`, «Evidencia insuficiente»). En I121-06, separar la parte «solo VM-a753, no otras VM» o quitarla del enunciado (es alcance de la autorización, no conducta del repositorio) | Obligaciones |
| QA-07 | Menor | Matriz, I121-135 | «Pendiente» da por pendientes los resultados 2 y 3 «(I121-22, I121-23, I121-25)», pero esas tres filas son `SATISFIED` desde `ed99e59` | [H] Filas I121-22, I121-23, I121-25 (`SATISFIED`) frente a la columna «Pendiente» de I121-135 | Pasar 2 y 3 a la lista de satisfechos de la evidencia | Obligaciones |
| QA-08 | Menor | Matriz I121-14b, I121-137, I121-19, I121-111; `quality/verification-model.md` (líneas 198 y 254); `standards/templates/index.md:24` | Cifras inexactas:<br>- «52 mensajes de `267451a` a `3dcf0c4` (47 y 5 de merge)» e «Hasta `3dcf0c4`: 47 commits y 5 merges»: son 51 (46 + 5).<br>- «238 de 238 alcanzables» en `3dcf0c4`: son 237.<br>- «22 controles»: la tabla del §12.4 tiene 23 filas.<br>- `check_report_identity` con «9 pruebas»: se recogen 23 (como dice `configuration-management.md:92`).<br>- «37 hallazgos (1.2.1)»: el registro tiene 42 `H` | [H] `git rev-list --count 2a7e964..3dcf0c4` = 51; `--merges` = 5. `check_toctree` sobre `git archive 3dcf0c4 docs/source` → `237 reachable of 237`; en `982765d`, 237. `pytest tests/tools/documentation/test_check_report_identity.py` → 23 passed. `grep -oE '^\| H-[0-9]+' traceability.md \| wc -l` = 42 | Corregir las cifras o remitir a la orden que las da | Obligaciones; ingeniería; análisis |
| QA-09 | Menor | Matriz, I121-12 | La evidencia dice «el único documento nuevo es el registro de ejecuciones», pero `agent-coordination.md` también es nuevo (`267451a`). No cubre «directorios vacíos» ni «documentación ficticia» | [H] `git diff --name-status 2a7e964 982765d \| grep '^A' \| grep docs/source` → 2 documentos. [H] Sin `.gitkeep` ni directorios vacíos versionados (`git ls-files`); el único directorio vacío del árbol es `docs/build/html/_sources`, ignorado | Nombrar los dos documentos nuevos y añadir la comprobación de directorios vacíos y marcadores | Obligaciones |
| QA-10 | Menor | `project-management/repository-branches.md` §3 y §4; matriz I121-14a e I121-107 | En el §3:<br>- la introducción dice «las tres son antecesoras de `main`», pero la tabla tiene 10 filas;<br>- el cierre dice «Los SHA finales siguen alcanzables desde `main`», y es falso para los frentes `ws/*` de la 1.2.0 y para `bfb907b` (solo son antecesores de `develop`).<br>En el §4 falta `ws/obligations-2`. Las ramas de agentes de la 1.2.1 ya no existen y no se registró su SHA final (orden inverso al de `agent-coordination.md` §9). I121-107 sigue pidiendo «cerrar `ws/obligations-2`», que ya no existe. I121-14a cita el §4 como prueba de que las ramas de agentes se integraron antes de cerrarse, y el §4 no contiene ese dato | [H] `git merge-base --is-ancestor 42e7e73 main` → 1; `… develop` → 0 (igual con `bfb907b`). `git branch --list 'ws/*'` vacío; `git worktree list`: solo `/tmp/ehangor` y `/tmp/wt121-qa`. [H] La integración sí consta en la historia: segundos padres `378fb75` (`d01e18b`), `a35b429` (`796b5e1`), `b8933ef` (`15dfb0d`), `0d62c5f` (`85ab99e`); avance rápido en `f9c385b` y `2d0815c` | Corregir los textos del §3. Registrar en el §4 las ramas `ws/*` de la 1.2.1 con su SHA final y su commit de integración. Actualizar el pendiente de I121-107 y la evidencia de I121-14a | Registros; coordinación |
| QA-11 | Menor | `project-management/execution-register.md` §5.2, fila «Documentos con disposición» | Dice que el plan de continuidad, §10, «repite «249» (propuesta…)»; el plan ya está corregido | [H] `continuity-plan.md:187`: «249 elementos al cerrar la 1.2.0; 252 en el commit publicado `2a7e964`» (`ed99e59`) | Actualizar la fila | Registros |
| QA-12 | Menor | `execution-register.md` §7.1 (fila `ws/standards`) y §7.2 | La auditoría inicial registró que el merge `2a8922c` hizo, sin conflicto, ediciones normativas además del cambio de `check_compliance.py`: rutas y redacción en siete estándares, en el modelo de productos y en la plantilla de experimento. El §7 solo recoge `check_compliance.py`. Es una pérdida del resultado de la auditoría al consolidarlo (§25) | [H] `git show --remerge-diff --format= --stat 2a8922c` → 15 archivos, +92/−60 (p. ej., `engineering-mechanisms.md` 16 líneas); [D] `/tmp/ev121/audit-findings.md` §1.1 y §1.5 | Añadir al §7.2 la fila «ediciones sin conflicto dentro del merge (normativa y modelo)» y anotarla en la fila `ws/standards` del §7.1 | Registros |
| QA-13 | Menor | `work-product-model.md` §21 (filas «Registro de ejecuciones» y «Obligación»); `engineering/mechanism-inventory.md` §3, fila C4 | Quedan notas locales de agente que ya no son ciertas tras integrar: «no está en la rama de partida de este agente» y «la dimensión de vigencia no está representada en la rama de partida» (hoy lo está en la matriz §1, §3.1 y §4.2). C4 enumera solo los marcadores `windows` y `network`, pero también existe `ffmpeg` | [H] Texto de las filas; `pyproject.toml` (marcador `ffmpeg`) | Actualizar las notas y la fila C4 | Análisis; ingeniería |
| QA-14 | Menor | Matriz, I110-03b | Está en `NOT_VERIFIED` con la clase «Verificación no ejecutada», pero la propia fila dice que falta el criterio terminológico, es decir, una actividad no realizada. La regla del §1 dice: «Una actividad no realizada es `PENDING` o `NONCOMPLIANT`, no `NOT_VERIFIED`, y una verificación reproducible se ejecuta» | [H] Texto de la fila y del §1 | `PENDING`, «Pendiente de instrucciones anteriores: criterio terminológico escrito y revisión»; o ejecutar la revisión | Obligaciones |
| QA-15 | Menor | `tools/documentation/check_report_identity.py`; `execution-register.md` §6 | Hay límites no declarados: no detecta `resultados-1-2-1.md` (ni «results» ni «resultados» son términos de informe), `closure-121.md` (versión compacta) ni `status-2026.md` (solo el año). El §6 declara como límite únicamente el «identificador de sesión arbitrario» | [H] `classify()` sobre esos nombres → `None`; sobre `report-1-2-1.rst`, `informe-v1.2.1.md` y `qualification-closure-1-2-1.md` → detectados | Declarar los límites en el §6 y en CM13, o ampliar los términos con pruebas (sin afectar a `t42-results.md`) | Registros |
| QA-16 | Menor | `tools/repository/check_commit_message.py` (líneas 6 y 26); `tests/tools/repository/test_check_commit_message.py:53` | El código versionado nombra «Claude-Session». La forma genérica (`TRAILER_SHAPE`) ya rechaza ese remolque. [I] Las reglas comunes prohíben nombrarlo en documentos y commits; en el código es un caso límite | [H] `grep` de las líneas citadas | Quitar el nombre de la lista, el *docstring* y el parámetro de la prueba (la forma genérica lo cubre), o justificarlo como identificador técnico | Ingeniería |
| QA-17 | Menor | `standards/rst-representation.md:112` | Durante el experimento de PlantUML, Maven Central respondió HTTP 403 por la política de red y el JAR se obtuvo de un paquete npm. [I] Puede leerse como una forma de eludir una restricción del entorno (§14), en contraste con el borrado remoto, donde no se buscó otra vía; lo debe juzgar la coordinación. Los resultados son solo narrativos, sin registro durable (§117) | [D] Texto del estándar; no reproduje el experimento | Decidir y registrar si la vía alternativa era legítima (afecta a la evidencia de I121-14b); conservar un registro estructurado del experimento o marcarlo como declarado | Coordinación; normativa |
| QA-18 | Menor | `project-management/agent-coordination.md` §1, último párrafo | «la restricción original queda sustituida por una excepción autorizada» confunde dos tipos que el §10 y la matriz separan: excepción AC-01 para la 1.2.0 y sustitución AC-02 desde la 1.2.1 | [H] Texto frente a la matriz §1 y §4.2 | «exceptuada en la 1.2.0 (AC-01) y sustituida desde la 1.2.1 (AC-02)» | Coordinación |
| QA-19 | Menor | `continuity-plan.md:80`; `requirements/traceability.md:144`; matriz I110-04e e I110-06 | Hay etiquetas «informe» o «Informe de la 1.1.0, respuesta 1» que enlazan a `execution-register.md#run-110`, donde no hay ninguna «respuesta 1». El contenido solo está en Git. No son enlaces activos a archivos retirados, pero la etiqueta induce a error | [H] `git grep -n "informe](execution-register"` y el texto de RUN-1.1.0 | Etiqueta «registro de ejecuciones, RUN-1.1.0» y cita `git show 2a7e964:…/report-1-1-0.md` para la respuesta | Registros; obligaciones |
| QA-20 | Menor | Matriz, cabecera | «Última comprobación: … sobre `3dcf0c4`», pero la matriz cambió después (`267be0b`, `2d0815c`, `e5cd3b1`, `982765d`) | [H] `git log --oneline 3dcf0c4..982765d -- docs/source/project-management/compliance-matrix.md` | Actualizar al cerrar | Obligaciones |

## 3. Obligaciones cuyo estado propongo cambiar

| Obligación | Estado actual | Propuesto | Motivo | Hallazgo |
|---|---|---|---|---|
| I121-54 | `SATISFIED` | `PARTIAL` (hasta reconciliar la normativa) | La autoridad normativa contradice la evidencia de la fila: dice «bajo demanda» o «propuesto» para controles ya integrados | QA-02 |
| I121-45 | `SATISFIED` | `PARTIAL` | 25 campos que sustituyen la especificación individual por «común (§3).» | QA-03 |
| I120-68 | `SATISFIED` | `PARTIAL` | Ídem («sin campos genéricos» no se cumple) | QA-03 |
| I110-39 | `SATISFIED` | `PARTIAL` | Su evidencia («remiten a la regla común con motivo») es falsa en 25 campos | QA-03 |
| I120-114 | `SATISFIED` | `PARTIAL` (con criterios explícitos) | Agregado con evidencia circular; el entregable 21 depende de QA-03 | QA-05 |
| I121-109 | `SATISFIED` | `PARTIAL` | Falta el commit examinado de las cifras («rama y fecha») | QA-04 |
| I121-117.1 (criterio) | `SATISFIED` | `PARTIAL` | El §12.5 citado no da el commit; I121-117 sigue `PARTIAL` | QA-04 |
| I121-31 | `SATISFIED` | Dividir: 31a `SATISFIED`, 31b `NOT_VERIFIED` | Conducta sin rastro dentro de un registro satisfecho | QA-06 |
| I121-06 | `SATISFIED` | Dividir o acotar el enunciado | Ídem (otras VM o proyectos) | QA-06 |
| I110-03b | `NOT_VERIFIED` | `PENDING` | Lo que falta es una actividad, no una verificación | QA-14 |

**Estados revisados que propongo mantener:**

- **I121-30 `NONCOMPLIANT`:** es real, por la edición concurrente de la matriz (`9f189e0` y el conflicto de `85ab99e`), y la fila tiene su acción correctiva.
- **Parciales de la 1.2.1:** I121-28, 83, 89, 94, 117 y 135 son reales y su clase es correcta. I121-89 debe incorporar el §4 de este documento. I121-135 requiere QA-07.
- **Pendientes de la 1.2.1:** las 27 son actividades de cierre y la clase «Pendiente de la instrucción actual» es correcta. I121-114 sigue `PENDING` y QA-01 la bloquea.
- **`NOT_VERIFIED`:** I121-14b e I121-15b, correctas.
- **Cambios históricos de esta ejecución:**
  - Correctos: I120-05a pasa a `SATISFIED` con AC-01 (excepción) y vigencia «exceptuada en su ejecución»; I111-91 se separa en 91a y 91b; I100-05g se separa en 05g y 05h.
  - Dependen de QA-03: I110-39 e I120-68, que pasaron de `PARTIAL` a `SATISFIED`.

## 4. Granularidad (§89): muestra de 39 filas `SATISFIED`

La muestra tiene 26 filas históricas elegidas al azar (semilla 121) y 13 de la 1.2.1:

- **Históricas:** I100-07, I100-25, I100-52, I100-76, I100-91a, I110-04e, I110-06, I110-25, I110-32, I110-66, I111-10, I111-14, I111-48, I111-61, I111-64, I111-67, I111-76, I111-90, I120-19, I120-51, I120-54, I120-68, I120-73, I120-80, I120-86 e I120-123, más I120-114, revisada aparte.
- **De la 1.2.1:** I121-06, 08, 11, 12, 13, 19, 31, 36, 38, 45, 54, 109 y el criterio 117.1.

| Fila | Agrupa condiciones con estados o evidencias distintos | Juicio |
|---|---|---|
| I120-114, I111-90 | Sí: 34 y 24 entregables con una sola evidencia | Separar en criterios (QA-05) |
| I121-31, I121-06 | Sí: lo comprobable junto a conductas sin rastro | Separar (QA-06) |
| I120-123 | Siete condiciones de calidad con evidencias distintas, todas presentes | [I] Aceptable; si alguna cambiara de estado, convertirla en criterios |
| I121-12, I121-13 | Listas de restricciones con evidencias distintas; a I121-12 le falta evidencia para dos elementos | Completar la evidencia (QA-09); no hace falta dividir |
| I121-11 | Lista de restricciones con una evidencia común (diff y recuentos) | Conforme a la regla del §1 |
| I120-68, I110-39 | No agrupan, pero su estado no corresponde a la evidencia | QA-03 |
| Las 29 restantes | Una condición, o varias con la misma evidencia | Sin problema |

## 5. Las siete verificaciones

| Ejecución | Commit | Árbol | Resultado |
|---|---|---|---|
| Oficial: `uv run python -m tools.verification.run_checks --record /tmp/ev121/qa-checks.json` (2026-11-28T02:28:43Z) | `982765d` | Limpio (`worktree_clean: true`) | **Código 1.** `format` 1; no se ejecutaron `lint`, `types`, `architecture`, `requirements`, `docs` ni `tests` |
| Diagnóstica: el mismo archivo formateado temporalmente con `ruff format`; registro `/tmp/ev121/qa-checks-formatfix.json` (02:32:56Z); restaurado (`cp` desde copia, `git status --short` vacío) | `982765d` + 1 archivo formateado | No limpio (`worktree_clean: false`) | **Código 0.** format 0, lint 0, types 0, architecture 0, requirements 0, docs 0 (`check_links`, `document_disposition`: 252/252, `check_report_identity`: «179 narrative documents; 0 per-version reports», `sphinx-build -W`), tests 0 |

Poblaciones de pytest de la ejecución diagnóstica (`-m "not windows and not network"`), de `tests` en el registro:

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

Las 561 pruebas del producto y su resultado (544, 2 y 15) coinciden con el cierre de la 1.2.0.

**Limitación:** la ejecución diagnóstica se lanzó sin `UV_PROJECT_ENVIRONMENT` y usó `.venv` del *worktree*, creado desde el mismo `uv.lock` (SHA-256 `167d22be362a…`); ese directorio, ignorado por Git, desaparece al retirar el *worktree*. Las versiones de las herramientas constan en el registro.

## 6. Controles de anulación

Cada anulación se hizo en `/tmp/wt121-qa` con un guion externo. Después se ejecutó la suite afectada y se restauró desde copia; `cmp` dio idéntico y `git status --short` quedó vacío.

| Id | Mecanismo (1.2.1) | Anulación | Antes | Anulado | Restaurado |
|---|---|---|---|---|---|
| QA-C1 | `check_report_identity.classify` (`b1d7817`) | Devuelve siempre `None` | 23 passed | 9 fallos de 31 (`test_check_report_identity.py` + `tests/tools/verification`) | 31 passed |
| QA-C2 | Regla R9, `compliance_changes.verdict_problems` | Condición de veredicto prohibido siempre falsa | — | 8 fallos de 151 (`tests/tools/governance`), p. ej. `test_a_verdict_that_contradicts_a_covering_change_fails[doc-Excepción-NONCOMPLIANT]` | 151 passed |
| QA-C2b | R9 sobre la matriz real (código intacto) | I120-05a vuelve a `NONCOMPLIANT` | `compliance matrix: OK` (543) | `I120-05a is NONCOMPLIANT but AC-01 (Excepción) covers its execution` y la falta de «Acción correctiva:» → 2 problemas | Matriz restaurada, `git status` vacío |
| QA-C3 | Negativa ante una población vacía, `requirements_sources.refusal_reasons` | Devuelve `[]` en lugar de los motivos «empty population» | — | 2 fallos de 122 (`test_an_empty_catalog_population_is_refused[markdown]` y `[rst]`) | 122 passed |
| QA-C4 | Rechazo de remolques, `check_commit_message.py` (`c34f1f5`) | `trailers = []` | — | 4 fallos de 13. Un mensaje con `Co-Authored-By` → `OK`, código 0 | 13 passed. El mismo mensaje → `trailers are not allowed`, código 1 |
| QA-C5 | El gate `docs` ejecuta `check_report_identity` (`e6243d9`) | Orden retirada del gate | — | 1 fallo de 8 (`test_the_docs_gate_checks_links_disposition_and_reports_before_building`) | 8 passed |

Comprobación adicional del §71 [H]: una matriz sin filas de obligaciones en una raíz temporal → `compliance-obligations has no obligation (empty population)`, `REFUSED`, código 2.

Mis resultados coinciden con los declarados en el modelo de verificación §12.4 (2 de 36, 4 de 13 y 1 de 8) y en la matriz §5.4 (8 fallos con R9).

## 7. Coherencia de cifras entre autoridades

| Cifra | Autoridad de referencia (valor comprobado) | Discrepancias |
|---|---|---|
| Obligaciones | Matriz §3.1 generada: 543 (408 + 135); 1.2.1: 99/6/27/2/1 (`check_compliance`: OK, 543) | Ninguna en las cifras. Recuento de commits en I121-14b e I121-137 (QA-08) |
| Tipos, contratos, ejemplos y plantillas | Modelo §21: 48 / 48 / 47 cualificados / 48 contraejemplos / 7 / 6 + 1 parcial (recuento propio de la tabla: igual) | Matriz §5.5: igual. `standards/templates/index.md`: «37 hallazgos» (QA-08) |
| Condiciones normativas | `standards/index.md` §5 y §8: 103 (suma de los siete estándares 22+28+15+11+10+8+9 = 103) | Clases «19 integradas y 5 bajo demanda» desactualizadas: CM2 y CM13 ya están integradas (QA-02) |
| Mecanismos | Inventario §1 y §3: 32 mecanismos (32 filas), 16 módulos de apoyo, 12 responsabilidades mezcladas | Fila C4 sin el marcador `ffmpeg` (QA-13) |
| Pruebas | Medido en `982765d`: 1032 / 1015 / 2 / 15 | Modelo de verificación §11.2 y §12.5: 1021 / 1004, sin SHA; §11.8: 777 / 760; matriz I121-108: 1021 (QA-04). Pruebas de `check_report_identity`: 9 frente a 23 (QA-08) |
| Controles de anulación | Modelo de verificación §12.4: 23 filas | Matriz I121-111: «22» (QA-08) |
| Documentos en navegación | `check_toctree`: 237 de 237 (en `3dcf0c4` y en `982765d`) | Matriz I121-19: «238 de 238» (QA-08) |
| Disposición | `document_disposition`: población 252, filas 252, 0 problemas | Registro de ejecuciones §5.2 todavía dice que el plan repite 249 (QA-11) |
| Hallazgos y solicitudes | `requirements/traceability.md`: 42 `H`, 5 `S` | Plantillas: 37 (QA-08); la medición de `finding.md` es anterior a H-38 |
| Ramas | `git ls-remote`: 4 temporales remotas, más `main` = `2409ffe` y `develop` = `2a7e964` | Registro de ramas §3 (textos sobre `main`) y §4 (sin `ws/obligations-2` ni SHA de los agentes de la 1.2.1) (QA-10) |
| Plan de continuidad | Llega hasta la 1.2.0 (§10: 91 condiciones, 43 tipos, con su fecha) | Coherente como histórico. La sección de la 1.2.1 está pendiente (I121-125) |
| Estrategia documental | §14: 15 dependencias de rutas; «232 a 249» ya corregido | Ninguna |

## 8. Restricciones (punto 6 del encargo)

| Restricción | Resultado |
|---|---|
| Ningún informe `report-*` ni `compliance-1-2-1*` nuevo | [H] `git diff --name-status 2a7e964 982765d`: solo se añaden `agent-coordination.md` y `execution-register.md`; `report-1-1-0.md` y `report-1-2-0.md` se borran. `check_report_identity`: 0 |
| Sin `.ehangor/`, `doc/` canónico, directorios vacíos ni marcadores | [H] 0 rutas `.ehangor/`; `doc/` solo dentro de `tests/tools/requirements/fixtures/rst/`; sin `.gitkeep`; 0 `.rst` en `docs/source` |
| Credenciales | [H] Ninguna en las líneas añadidas (`git diff -U0 \| grep` de tokens, claves y contraseñas) |
| Inglés en identificadores y español en documentos; `ehangor` en minúscula | [H] Sin identificadores en español entre los `def`/`class` añadidos; 0 «Ehangor» en las líneas añadidas |
| Nadie nombra a Claude ni a un asistente | [H] Ni en los mensajes de commit ni en los documentos nuevos. Hay una mención previa en `development-case.md:242` («Un asistente de IA», `fd20093`, ajena a esta ejecución) y el literal «Claude-Session» en el validador y su prueba (QA-16) |
| Mensajes de `2a7e964..982765d` | [H] 58 de 58 pasan `tools/repository/check_commit_message.py` (0 fallos; 5 merges); sin remolques |
| Identidad | [H] 58 de 58: autor `Nestor Monroy <46802445+NestorMonroy@…>`, committer `jcg-admin <169318663+jcg-admin@…>` |
| G19 | [H] `git merge-tree --write-tree --name-only` de los padres de cada merge: solo `85ab99e` tiene conflicto (`compliance-matrix.md`) y su cuerpo lo nombra. `git show --remerge-diff`: 0 líneas en `d01e18b`, `796b5e1`, `15dfb0d` y `5770640` (sin ediciones dentro del merge) |
| Producto | [H] `git diff --stat 2a7e964 982765d -- ehangor scripts`: vacío. `pyproject.toml`: `types-docutils` (dev) y el marcador `ffmpeg` |
| Repositorios de referencia | [H] `git status --porcelain` vacío en los tres; el reflog solo registra `clone` (kaupamex `8fa9ef9`, sphinx `035a07c`, thyrox HEAD `59dfd02` en `develop`; `origin/feature/provider-consolidation-recovery` = `5bc5c6b`) |
| `main` y `develop` | [H] `git ls-remote`: `main` = `2409ffe`, `develop` = `2a7e964` (sin cambios) |

## 9. Enlaces a archivos retirados (punto 7 del encargo)

[H] `git grep -nE "report-1-(1|2)-0"` no devuelve ningún enlace Markdown activo, entrada de `toctree` ni rol a esos archivos. Las 31 menciones restantes son texto o `git show 2a7e964:…` (matriz 12, modelo 5, configuración 6, normativa 4, registro 2, hallazgos 1, verificador 1). El único defecto es de etiquetas (QA-19).

## 10. Limitaciones

- No comprobé:
  - las cifras que el §5.4 de la matriz y el §12.4 del modelo declaran para controles distintos de los cinco que anulé;
  - el experimento de PlantUML (QA-17);
  - el clon limpio (pendiente, I121-115).
- No releí uno por uno los 48 contratos ni las 103 condiciones. Comprobé su estructura (24 campos, recuentos y campos de las decisiones DN-01 a DN-09) y una muestra.
- El juicio sobre si citar «común (§3)» es aceptable (QA-03) depende de la interpretación del §45; lo presento como contradicción con los criterios que el propio modelo y la matriz declaran.
- Registros de esta auditoría: `/tmp/ev121/qa-checks.json` (oficial) y `/tmp/ev121/qa-checks-formatfix.json` (diagnóstico, árbol no limpio; no vale como registro de la candidata).
