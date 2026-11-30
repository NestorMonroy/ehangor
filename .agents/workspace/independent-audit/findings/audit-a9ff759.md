# Auditoría independiente — ehangor 1.4.1 (§137–§140)

Auditor independiente, solo lectura. Repositorio /tmp/ehangor, rama
research/multimedia-and-local-inference, HEAD a9ff759, base 37c76d4.
Árbol de auditoría: worktree detached /tmp/w141-audit (se elimina al final).

## Comprobaciones iniciales (hechos verificados)
- 41 commits 37c76d4..a9ff759 (incl. 6c8fa8f). Autor Nestor Monroy, committer jcg-admin.
  Asuntos ≤50, sin punto, sin trailers, sin nombres de asistentes (grep co-authored|claude|session|gpt|copilot|assistant|anthropic|openai: 0).
- git diff --stat: 30 archivos (9 A, 21 M), todos bajo doc/. Sin cambios en pyproject.toml, uv.lock, src/, tools/, tests/, .githooks.
- Sin binarios (numstat sin "-"); archivo mayor compliance-matrix.rst 615 KB (texto). 1 JSON experimental 478 líneas.

## Verificaciones intermedias
- Matriz: 136 filas I141 de 7 columnas en a9ff759: 112 SATISFIED, 13 PENDING, 5 PARTIAL, 5 NOT_VERIFIED, 1 NONCOMPLIANT (recuento propio por parser).
- Trazabilidad §12: 56 filas A-01..G-08, nombres = instrucción §36, una disposición cada una; 29/19/3/5 y desglose por grupo coinciden con §12.3 (recuento propio).
- NEED-04..07 / NEED-13: mapeo §33 n.º1..7 correcto.
- PocketPal 25b1c1c: DownloadManager.ts:76-97 tolerancia 0,1 % + firma GGUF (confirmado), pero tts/engines/phonon/index.ts:330-337 SÍ verifica SHA-256 de archivos fijados.

## Hechos verificados adicionales (sin hallazgo)
- VBP e9a2a63: 89 commits, no superficial, 4699 archivos, 928 rutas de prueba, AGPL-3.0-only + licencia comercial (pyproject.toml:10-14), 70 registros de licencia (48/11/6/5), pins.json, _render_staging (dub_generate.py:465-481), dub_core.py:250/292, discrepancia JNI (omni.cpp:5-6,23 vs LocalEngine.kt:1,37; sin RegisterNatives; desde 3cd75d4), consentimiento solo en telephony/calls.py:488, _SECRET_KEYS project_bundle.py:33, _timing capture.py:32, auto-glossary dub_translate.py: todo confirmado.
- Experimento whisper.cpp: cifras del informe (§11 cualificación) = JSON (RTF 0,100/0,182; RSS 253,6/366,9 MiB; WER 0,117/0,112; ratios 1,8x y 1,45x; diferencia de una palabra). Pesos 77,7+148,0 MB fuera de Git; sin rutas privadas.
- 22 apps: identidades = §61; commits de 12 clones contrastados con HEAD local: coinciden.
- Electron Cash eb43136: Chaquopy 17.0.0 (android/build.gradle:12), Python 3.13 (app/build.gradle:150), a709ca2d2 2026-11-02.
- Inventario: 87 = 13+24+21+15+7+5+2 (recuento de fichas).
- Productos §42: 15/15 en modelo §2.6. P-01..P-18: 18. CAP-AI: 12. Familias: 11 de §71 cubiertas.
- Cardinalidades pendientes: 10 (RC-09,10,24,25,28,29,30,33,34,36), coherente entre modelo, matriz y continuidad.
- Playback §10: alternativa A cubre 13/16 (recuento propio).
- R-52: build LGPL sin --enable-gpl (ADR-0038:23, ADR-0039:74).
- Prohibiciones: 0 .md en doc/, 0 mermaid nuevo, 0 data:image, 0 nombres *-1-4-1*, sin credenciales; menciones a OpenAI/Anthropic son APIs de terceros descritas, no autoría.

## Hallazgos (borrador; ver informe final)
QA141-01 media on-device §18 (l.2540, 2545) contradice experimento integrado.
QA141-02 media continuidad D141-05 cita R-49; D141-01 cita R-47 (identificadores equivocados).
QA141-03 media estado de NEED-13 incoherente (stakeholders vs continuidad §14.3 l.828-833, D141-01 l.770).
QA141-04 media estado de NEED-06 incoherente (stakeholders l.230-237 vs l.423; business-requirements:178; business-objectives:153; traceability:1622; analysis/index:137).
QA141-05 media I141-124b evidencia desactualizada (18→22) y acción correctiva incumplida por a3059b9/0ca5cc6.
QA141-06 baja visión l.327 renombre de C19 no aplicado en capacidades; capacidades l.743/977 "sin necesidad propia" sin calificar.
QA141-07 baja R-53 generaliza (PocketPal verifica SHA-256 en Phonon TTS).
QA141-08 baja INF-04 / R-37 / D141-06: "escritorio dice Apache-2.0" impreciso.
QA141-09 baja multiplatform l.89/191 "línea 13" → 12.
QA141-10 baja R-46 cita P-02 como identificador.
QA141-11 baja métricas §146 no suman a 87 por profundidad; Local AI Studio "inaccesible".
QA141-12 baja analysis/index.rst:44 duplicado "preguntas Q1 a Q8".
QA141-13 baja stakeholders l.228 NEED-05 cita VoiceStudio, VidBee (no VBP).
QA141-14 baja matriz evaluada sobre 1f3500a (cabecera l.8; I141-144a 30 commits → 41/10 fusiones).
QA141-15 informativa 12 ALREADY_COVERED dependen de flujos propuestos; continuidad §14.3 no lo arrastra.
QA141-16 informativa ampliaciones de riesgos propuestas (R-38, R-39, R-05, R-25, R-31, R-42) sin aplicar ni rastrear.
QA141-17 informativa investigaciones sin nota de reconciliación (playback l.1081 "no crear necesidad nueva").

## Verificación independiente sobre a9ff759 (worktree detached, ya eliminado)
run_checks: format, lint, types, architecture, requirements, docs, tests PASSED; 1158 recogidas / 1142 passed / 0 failed / 0 errors / 0 skipped / 16 deselected; 43 UC, 133 FR, 55 BR, 76 SUP, 28 D, 53 R; 982 obligaciones; 0 enlaces rotos; disposición 290/290; 33 PlantUML; Sphinx -W OK.
Log: /tmp/audit141-scripts/gates.log. Worktree eliminado con `git worktree remove --force` (había .venv y _build sin versionar); /tmp/ehangor sigue en a9ff759, árbol limpio.

# INFORME FINAL

| ID | Sev. | Archivo:línea | Resumen |
|---|---|---|---|
| QA141-01 | media | on-device-inference-analysis.rst:2540, 2545 (+ 2445) | "ningún runtime se compiló ni ejecutó" y "no hay mediciones propias" son falsos en la configuración integrada (experimento whisper.cpp) |
| QA141-02 | media | continuity-plan.rst:790-794 y 770-774 | D141-05 cita R-49 (transferencia) para la clonación; D141-01 cita R-47 (desincronización) para las licencias de un reproductor |
| QA141-03 | media | continuity-plan.rst:770, 828-833 | NEED-13 aparece como "pendiente de validación"/"¿se acepta?" mientras la autoridad dice "Declarada por el Responsable" |
| QA141-04 | media | stakeholders-and-needs.rst:423; business-requirements.rst:178; business-objectives.rst:153; traceability.rst:1622; analysis/index.rst:137 | NEED-06 sigue como "hipótesis" frente a "Declarada por el Responsable" (l.237) |
| QA141-05 | media | compliance-matrix.rst:8351-8358, 10610-10623, 10873 | I141-124b "Resuelto" con evidencia de 18 regeneraciones (son 22); la acción correctiva la incumplieron a3059b9 y 0ca5cc6 |
| QA141-06 | baja | vision.rst:327; capabilities.rst:153, 287, 478, 743, 958, 977 | La visión dice que C19 pasa a "consumo multilingüe", pero capacidades sigue llamándola "Reproducción y consulta integradas"; "sin necesidad propia" sin calificar |
| QA141-07 | baja | risk-list.rst (fila R-53); local-ai-applications-analysis.rst:619, 1104 | Generaliza: PocketPal sí verifica SHA-256 en Phonon TTS (phonon/index.ts:330-337) |
| QA141-08 | baja | on-device-inference-analysis.rst:2296, 373; risk-list.rst (R-37); continuity-plan.rst (D141-06) | "VBP escritorio dice Apache-2.0": solo el README del motor; el registro de licencias de VBP pone CC-BY-NC-4.0 en la revisión 0170941 |
| QA141-09 | baja | multiplatform-organization-analysis.rst:89, 191 | "android/build.gradle, línea 13" → la línea es la 12 en eb43136 |
| QA141-10 | baja | risk-list.rst:130, 549 | R-46 cita "principio candidato P-02" como identificador, en contra de strategy-analysis §8 |
| QA141-11 | baja | reference-inventory.rst:1982-2075 | Las poblaciones por profundidad (15+15+44) no cuadran con 87; "15 (17 en la 1.4.1)" sin explicar; Local AI Studio contado como inaccesible |
| QA141-12 | baja | analysis/index.rst:44 | Texto duplicado: "preguntas Q1 a Q17; preguntas Q1 a Q8" |
| QA141-13 | baja | stakeholders-and-needs.rst:228 | NEED-05 cita VoiceStudio y VidBee, no VoiceBlueprintPro |
| QA141-14 | baja | compliance-matrix.rst:8 y fila I141-144a | La matriz dice que se evaluó sobre 1f3500a y cuenta 30 commits/8 fusiones; HEAD a9ff759 tiene 41/10 |
| QA141-15 | inf. | traceability.rst §12.3; continuity-plan.rst §14.3 | 12 ALREADY_COVERED dependen solo de flujos propuestos; la frontera no lo recoge |
| QA141-16 | inf. | on-device §16; local-ai l.1276 | Ampliaciones propuestas para R-05, R-25, R-31, R-38, R-39 y R-42 sin aplicar ni rastrear |
| QA141-17 | inf. | multimedia-playback-analysis.rst:965, 1047, 1078, 1081 | La propuesta "no crear necesidad nueva / NEED-05→C19" quedó superada por NEED-13 y no tiene nota de reconciliación |
| QA141-18 | inf. | compliance-matrix.rst I141-04; processes.rst:336+ | El contraste de escenarios que falta (PARTIAL) cabe en la tabla ES-NN que ya existe |

Detalle y correcciones: ver respuesta final de la auditoría (mismo contenido).

## Correcciones propuestas (detalle)
QA141-01 on-device:2540 «ningún runtime se compiló ni ejecutó; ninguna combinación de §9 está cualificada» → «esta investigación no compiló ni ejecutó ningún runtime; la única ejecución de la 1.4.1 es el experimento whisper.cpp en CPU del :doc:`análisis de cualificación </knowledge-base/research/inference-qualification-analysis>`, §11 (EXECUTABLE_NOT_QUALIFIED); ninguna combinación de §9 está cualificada». l.2545 «no hay mediciones propias» → «salvo el RSS máximo medido en whisper.cpp CPU (253,6 MiB tiny.en, 366,9 MiB base.en; whisper-cpp-cpu-transcription.json), todas son declaraciones o cálculos». l.2445 «Memoria ≈ 3,6 veces el archivo en whisper.cpp» → «≈ 3,6 veces según el README de whisper.cpp (OD); 3,4 y 2,6 veces medido en CPU (cualificación, §11)».
QA141-02 continuity:792 «visión, §13.3; riesgo R-49» → «visión, §13.3 (no R-49, que trata la transferencia a un equipo vinculado); sin riesgo registrado específico»; o registrar un riesgo propio. l.773 «C añade un reproductor como biblioteca (licencias y R-47)» → «C añade un reproductor como biblioteca (licencia del reproductor, sin riesgo registrado; R-52 si arrastra componentes GPL)».
QA141-03 continuity:829-833 «Necesidades declaradas | NEED-04 a NEED-07…» → «NEED-04 a NEED-07 y NEED-13, declaradas por el Responsable en la 1.4.1 (§33)…»; «Necesidades pendientes de validación | NEED-13 (…; D141-01); NEED-06…» → «Todas las declaradas, con interesados externos (U-01 a U-03); NEED-06 sigue siendo hipótesis en cuanto a la demanda de integración». l.770 «¿Con qué modalidad se atiende el consumo multilingüe (C19) y se acepta NEED-13 como su necesidad?» → «¿Con qué modalidad se atiende NEED-13 (declarada en la 1.4.1, §33, n.º 6) mediante C19?»; recomendación «Aceptar NEED-13 y empezar por A» → «Empezar por A…».
QA141-04 stakeholders:423 «la primera es una hipótesis sin interesado que la haya expresado» → «la primera la declaró el Responsable como dirección (1.4.1, §33, n.º 3) sin interesado externo que la haya expresado». Propuesta para la coordinación (fuera del alcance de los commits de la 1.4.1, pero son las mismas autoridades): business-requirements:178 y business-objectives:153 «NEED-06 (hipótesis)» → «NEED-06 (declarada por el Responsable; demanda: hipótesis)»; traceability:1622 «es una hipótesis (OPP-01)» → «declarada por el Responsable; la demanda sigue siendo hipótesis (OPP-01)»; analysis/index:137 «NEED-04 a NEED-06 son hipótesis» → «NEED-04 a NEED-06 están declaradas por el Responsable y sin validar con usuarios».
QA141-05 I141-124b, evidencia «18 commits … 37c76d4..1f3500a» → «22 commits en 37c76d4..a9ff759 (18 hasta 1f3500a; después, a3059b9 y 0ca5cc6 de los frentes de inventario y obligaciones y sus fusiones 12d50d1 y 1cc10f2)»; resolución «ningún frente activo edita la vista ni los índices desde entonces» → «la acción correctiva se registró en 5c0256e y el mismo frente regeneró la vista en 0ca5cc6; queda vigente para la próxima ejecución; su eficacia no está demostrada en la 1.4.1»; estado de resolución «Resuelto» → «Corregido con acción preventiva; eficacia por comprobar».
QA141-06 vision:327 «C19 pasa a «consumo multilingüe»» → «C19 queda vinculada a NEED-13 (consumo multilingüe) sin cambiar su nombre en el catálogo»; o bien renombrar C19 en capacidades (l.153, 287, 478, 958). capacidades:743 añadir «(lectura de la 1.4.0; en la 1.4.1 se vincula a NEED-13, §12)»; l.977 «sin necesidad propia» → «sin necesidad propia en la 1.4.0».
QA141-07 R-53 «Modelos descargados verificados solo por tamaño o firma de formato, sin SHA-256 (observado en PocketPal AI)» → «Modelos descargados verificados solo por tamaño o firma de formato, sin SHA-256 (observado en los modelos GGUF de PocketPal AI, DownloadManager.ts:76-97, que sí verifica SHA-256 en los archivos fijados de Phonon TTS, phonon/index.ts:330-337)». Mismo matiz en local-ai l.619 y l.1104.
QA141-08 on-device:2296 «VoiceBlueprintPro escritorio dice Apache-2.0 y su catálogo móvil CC-BY-NC» → «el README del motor de escritorio de VoiceBlueprintPro (backend/engines/omnivoice_gguf/README.md:10) dice Apache-2.0; su registro de licencias (backend/config/model_licenses.json, Serveurperso/OmniVoice-GGUF, evidencia en 0170941) y su catálogo móvil dicen CC-BY-NC-4.0; las descargas se fijan en 3616093». Ajustar igual R-37 y D141-06. El auditor no ha verificado la ficha HF en 36160938 (sin acceso): se conserva como afirmación del investigador.
QA141-09 multiplatform:89 y :191 «``android/build.gradle``, línea 13» → «línea 12».
QA141-10 risk-list:130 y :549 «(principio candidato P-02)» → «(principio candidato «independencia respecto de un runtime específico», análisis estratégico, §8)».
QA141-11 inventario §146: añadir la fila «Referencias de registro (sin investigación nueva)» y una fila de suma (profundas + especializadas + comparativas + registro + inaccesibles = 87); explicar «15 (17 en la 1.4.1)» como «17 investigadas de forma especializada en la 1.4.1, dos de ellas (vlc-android, LibVLCSharp) contadas como profundas»; Local AI Studio: «accesible, sin código» en lugar de inaccesible (o justificar el criterio).
QA141-12 analysis/index:44 «…preguntas Q1 a Q17; preguntas Q1 a Q8» → «…preguntas Q1 a Q17».
QA141-13 stakeholders:228 «referencias VoiceStudio, VidBee» → «referencias VoiceBlueprintPro (principal desde la 1.4.1), VoiceStudio, VidBee».
QA141-14 matriz l.8 «Última comprobación: 2026-11-29, sobre ``1f3500a``» → «… sobre ``a9ff759`` para las filas reconciliadas tras la integración; las demás, sobre ``1f3500a``»; I141-144a: actualizar en el cierre a 41 commits (31 y 10 fusiones) o mantener la marca «se recomprueba en I141-145».
QA141-15 continuity §14.3 «Requisitos candidatos»: añadir «y 12 ALREADY_COVERED cuya cobertura depende de aprobar flujos alternativos propuestos (traceability §12.3)».
QA141-16 continuity §14.4: añadir la actividad independiente «Aplicar o descartar las ampliaciones de R-05, R-25, R-31, R-38, R-39 y R-42 propuestas en inferencia local §16 y aplicaciones de IA local §12».
QA141-17 playback §13 (l.1078-1081): añadir la nota «Superada por la coordinación: NEED-13 registrada (d4a19db)».
QA141-18 I141-04: añadir la fila «ES-NN Curso universitario multilingüe» en processes.rst (tabla de escenarios), con su recorrido UC/NEED, para cerrar la obligación con el mecanismo existente.

## Matriz: contraste de estados
- Sin SATISFIED infundados entre los comprobados (I141-05, 13, 14, 16a, 23, 24, 36, 42, 61, 104, 108, 117-119, 130, 131, 162a, 163). Matices: I141-162a y I141-163 SATISFIED en cuanto a la forma, pero con los defectos QA141-02/03 en su contenido; I141-124b (QA141-05).
- PENDING/PARTIAL correctos: I141-04 (QA141-18), 07, 10, 46, 110, 126 (no existe una tabla de los 56 grupos), 137-142, 144c, 145, 146, 164, 165. I141-137..140 pueden pasar a SATISFIED cuando este informe se asiente en RUN-1.4.1 y se apliquen o preserven sus correcciones; I141-141 tiene evidencia independiente en este informe (7 gates PASSED en a9ff759), pero falta la verificación de la configuración final después de las correcciones.
- Métricas §146 presentes (inventario); §147-§152 pendientes y declaradas PENDING (I141-146): correcto.

## Juicio sobre la preparación para la 1.5.0 (continuity §14.3)
Justificada con reservas. La frontera existe y se puede localizar: 56 candidatos con una sola disposición cada uno, contratos de UC recuperados (§12.4-12.5), Q1-Q17, 10 cardinalidades pendientes, D141-01..09 con su forma completa, criterios de cualificación definidos y, verificados por muestreo, sin hechos fabricados. No hay que repetir la investigación. Antes de cerrar hay que corregir QA141-02 y QA141-03, porque afectan a las dos decisiones (D141-01, D141-05) de las que depende la reconciliación de UC-33..UC-40, y QA141-04, por la coherencia de las necesidades de entrada. Ninguna de las tres invalida la determinación: son defectos de identificador y de estado, no ausencias de evidencia. La determinación pasa a estar plenamente justificada cuando esas tres correcciones estén aplicadas y I141-137..142 cerrados en la configuración final.

# REVERIFICACIÓN sobre 0b8258f («Correct findings of the independent audit»)
Solo lectura; worktree detached /tmp/w141-audit2, eliminado (`--force`, había .venv/_build). Un commit, 18 archivos bajo doc/, sin trailers ni nombres de asistentes.

## (4) Gates sobre 0b8258f
7/7 PASSED; 1158 recogidas / 1142 passed / 0 failed / 0 errors / 0 skipped / 16 deselected; 43 UC, 133 FR, 55 BR, 76 SUP, 28 D, 53 R; 982 obligaciones; Sphinx -W OK. Log: /tmp/audit141-scripts/gates2.log.

## (1) Estado de cada hallazgo
- QA141-01 RESUELTO: on-device l.2540/2545/2445 acotan «esta investigación», remiten al experimento y dan RSS 253,6/366,9 MiB y 3,4/2,6 veces medidos.
- QA141-02 RESUELTO: D141-01 «licencia del reproductor, sin riesgo registrado; R-52 si arrastra componentes GPL»; D141-05 «sin riesgo registrado específico».
- QA141-03 RESUELTO: §14.3 incluye NEED-13 entre las declaradas; validación externa pendiente para todas; D141-01 reformulada y la recomendación ya no pide «aceptar NEED-13».
- QA141-04 RESUELTO: stakeholders:423, business-requirements:178, business-objectives:153, traceability:1622, analysis/index:137.
- QA141-05 RESUELTO: 22 regeneraciones; registro «Abierto», «eficacia por comprobar». Pero ver QA141-19.
- QA141-06 RESUELTO: visión «sin cambiar su nombre en el catálogo»; capacidades l.743/977 calificadas como 1.4.0.
- QA141-07 RESUELTO: R-53 y local-ai l.619/1104 acotados a GGUF con la excepción Phonon.
- QA141-08 RESUELTO en INF-04 (README del motor frente a model_licenses.json). Residual informativo: R-37 y D141-06 siguen con «apache-2.0 en la revisión fijada» (descargas en 3616093); el auditor no pudo verificar la ficha HF en esa revisión.
- QA141-09 RESUELTO (línea 12 en l.89 y l.191).
- QA141-10 RESUELTO (R-46 cita el principio por nombre y análisis estratégico §8).
- QA141-11 RESUELTO en lo sustancial: fila «Referencias sin investigación por profundidad = 13» y explicación de las 17. Comprobación propia en las fichas: profunda 9, especializada 17, comparativa 40, registro 14, inaccesible 7 = 87; 13 = 14 + 7 − 8 (cuatro registros anteriores contados como profundos y cuatro como comparativos). La cifra cuadra; el texto no dice que 8 registros o inaccesibles se cuentan en otras clases (ver QA141-20).
- QA141-12 RESUELTO. QA141-13 RESUELTO. QA141-14 RESUELTO (cabecera: «sobre a9ff759 y las correcciones que la siguen»; I141-144a conserva la marca de recomprobación).
- QA141-15 RESUELTO (§14.3 «12 ALREADY_COVERED…»). QA141-16 RESUELTO (§14.4, actividad 7). QA141-17 RESUELTO (playback l.1081, nota «Superada…d4a19db»). QA141-18 RESUELTO (ES-09, ES-10; I141-04 SATISFIED).

## (2) Errores nuevos / deducciones
- ES-09 y ES-10 (processes.rst:389-398): sin deducciones sin marcar. ES-10 se apoya en on-device §10.4 («aplazar, no fallar»; «sin degradar a otra en silencio»), que ya clasifica esos escenarios como NEW_CANDIDATE de investigación; disposición «Investigación… sin caso de uso nuevo»; Q13 citada. ES-09: pasos sin UC coherentes con capacidades §11-12, playback §10 y traceability §12 (F-06); referencia a ES-08 existente (l.384). Correctos.
- Fila nueva de métricas del inventario: cifra correcta; redacción incompleta (QA141-20, baja).
- RUN-1.4.1 «Auditoría independiente» (execution-register.rst:516-517): cifras correctas (5 media, 9 baja, 4 inf.; 7 verificaciones en a9ff759; 30 archivos en doc/). Afirma «corregidos» y «reservas… corregidas» antes de esta reverificación: lo que ahora se constata sí es cierto, salvo el efecto colateral QA141-19. Falta mencionar la reverificación (QA141-21, informativa).
- QA141-19 (media, nuevo): compliance-matrix.rst:7198 (fila I140-158, incumplimiento histórico de la 1.4.0 por la colisión de ADR-0039): su «Pendiente» pasó de «Registro en la tabla de incumplimientos (§5.3), resuelto» a «…abierto hasta comprobar la eficacia de la acción preventiva», mientras su registro (l.10607) sigue «Resuelto» con «Números de ADR únicos en 261d966». Cambio no pedido (QA141-05 era solo I141-124b), modifica una disposición histórica (contra I141-136) y crea una contradicción interna que check_compliance no detecta. Corrección: l.7198 «…(§5.3), abierto hasta comprobar la eficacia de la acción preventiva» → «…(§5.3), resuelto».
- QA141-20 (baja, nuevo): reference-inventory, fila «Referencias sin investigación por profundidad»: «Diferencia… referencias de registro, sin investigación nueva, o inaccesibles» → «Diferencia entre las 87 y las 74 contadas por profundidad: de las 14 de registro y las 7 inaccesibles de las fichas, 8 se cuentan en otra clase por su investigación anterior (cuatro profundas: queued-media-downloader, kaupamex-docs, Thyrox, Sphinx; cuatro comparativas), y quedan 13». (Identificar las cuatro comparativas en el texto, si se adopta.)
- QA141-21 (informativa, nuevo): execution-register.rst:517, añadir «Reverificación sobre 0b8258f: 18 hallazgos resueltos (QA141-08 con un residuo informativo); nuevo QA141-19 (I140-158) y QA141-20; siete verificaciones con código 0».
- Sin errores en el resto del diff (vision, capabilities, stakeholders, business-*, traceability, research, risk-list, continuity).

## (3) Matriz en 0b8258f
Recuento propio de I141: 136 = 117 SATISFIED, 9 PENDING, 4 PARTIAL, 5 NOT_VERIFIED, 1 NONCOMPLIANT; coincide con la tabla de población modificada.
- I141-04: SATISFIED (ES-09/ES-10). Justificado.
- I141-124b: NONCOMPLIANT; registro «Abierto», «eficacia por comprobar». Justificado. Detalle menor: su columna «Afectado» sigue en «37c76d4..1f3500a» mientras la evidencia ya usa a9ff759 (informativo).
- I141-137..140: SATISFIED, con evidencia en RUN-1.4.1. Justificados a la vista de esta reverificación, una vez corregido QA141-19, que entra en el ámbito semántico de I141-138 («identidades inconsistentes»). I141-137 se da por satisfecha aunque I141-126 (56 grupos) siga PENDING: es aceptable porque la auditoría se hizo y esa ausencia quedó registrada, no satisfecha.
- I141-141/142 siguen PENDING (verificación de la configuración final): correcto; esta reverificación aporta la evidencia de los gates sobre 0b8258f.

## Juicio actualizado (continuity §14.3)
Justificada. Las reservas QA141-02..04 están resueltas. Antes del cierre queda pendiente QA141-19 (una línea de la matriz), que no afecta a la frontera de la 1.5.0.

# SEGUNDA REVERIFICACIÓN (df18d1e y 98aa34c), solo lectura, sin gates
Ambos commits: autor/committer vigentes, sin trailers ni nombres de asistentes. Leído con `git show` (sin worktree).

## QA141-19..21 en df18d1e: corregidos
- QA141-19: compliance-matrix.rst:7198 vuelve a «…(§5.3), resuelto», coherente con el registro de I140-158 («Resuelto»).
- QA141-20: fila del inventario con la explicación 14 + 7 − 8 (4 profundas, 4 comparativas) = 13. Comprobado contra las fichas.
- QA141-21: RUN-1.4.1 registra la reverificación sobre 0b8258f y QA141-19..21.

## 98aa34c (a) on-device §12.6 Privacidad (§110)
- Las 10 preguntas = §110. Secciones citadas correctas: §2.1 (on-device/edge/local), §10.3, §10.4 («sin degradar en silencio»), §11.4, §12.1, §12.3; local-ai §4 (jsDelivr, envío de benchmarks, l.540) y §5.1 punto 20 (envío a un servicio del proyecto); DC-18 con revisión inmutable (modelo l.1386); DC-28 = Destino de ejecución; Q13; procedencia mínima (modelo l.989); avance recuperable (l.912-916); ES-05; multiplataforma §9. Las condiciones están marcadas como propuestas (EA).
- QA141-22 (baja): fila «Qué proveedores intervienen»: «perfiles de acceso (UC-19)» no corresponde: UC-19 es acceso a sitios (cookies y proxy; actores Media site y Proxy) y no trata proveedores de inferencia. Además, «ALREADY_COVERED en lo especificado» sobrevalora la cobertura: UC-34/UC-35 solo tienen el proveedor como precondición («un proveedor configurado por el User», l.26) y el aviso y la clave están en UC-34 A5 [ausente; propuesto] y SUP-SEC01. Corrección: «Lo que existe» → «UC-34 y UC-35 admiten un proveedor configurado por el User (precondición); aviso de salida y tratamiento de la clave en UC-34 A5 (propuesto) y SUP-SEC01»; «Estado» → «EXTENDS_EXISTING (flujos propuestos); procedencia candidata».
- QA141-23 (baja): párrafo inicial «VoiceBlueprintPro extrae la voz de los hablantes sin exigir consentimiento salvo en las llamadas salientes» omite que el doblaje en el teléfono Android sí exige `consent` (VBP §7.2, cuarto punto; PhoneDub.kt:16, 43, 59). Corrección: «…salvo en las llamadas salientes y en el doblaje en el teléfono Android (§7.2)».

## 98aa34c (b) continuidad §14.5 y §14.6
- §14.5: los 56 grupos y sus responsabilidades coinciden con el §126; las secciones citadas existen y tratan lo indicado (capacidades §11, §12, §13, §14.1, §14.2; multiplataforma §3, §6-§11; local-ai §3, §5.1-§5.3, §7, §11; on-device §2.2, §3, §4, §6, §7, §9.3, §10.2-§10.5, §11, §11.4, §12.1, §12.3, §12.4, §12.6, §13.1-§13.6, §14; cualificación §3-§11; reproducción §6, §7.2; VBP §4-§9, §13).
  - QA141-24 (baja): grupo BC «Verificación, integración y publicación» → «Cubierto al cierre», con autoridad «RUN-1.4.1, campo «Examinada, publicada, resultado»», que hoy dice «Se completa al cierre», mientras I141-141, I141-142, I141-144c e I141-145 siguen PENDING. Es una afirmación anticipada que sostiene el SATISFIED de I141-126. Corrección: «Pendiente del cierre (I141-141, I141-142, I141-144c, I141-145)». El §126 pide cobertura con disposición, no satisfacción, así que I141-126 puede seguir SATISFIED con esa disposición honesta.
  - Informativa: AN cita VBP §10; la recuperación de un trabajo está en §11.4 (§10.2 solo cubre el checkpoint de Android). Propuesta: «§10.2 y §11.4».
- §14.6: los 13 antecedentes = §10. Valores comprobados: 43 UC (38 + 3 candidatos UC-41..43 + 2 retirados; verificador 43/41 especificaciones); 133 FR; 43 FR implementados (traceability l.604); NEED 13; SH 8; 55 BR, 69 pertenencias, 39 con grupo, 16 sin grupo (business-rules §7.2); 28/39/16; 7 clases de sucesos (behavior-models §2.1); 3 interacciones «(análisis)» y 6 flujos vigentes (§2.3).
  - Informativa: «Modelos de estados 4» es correcto si se cuentan conceptos (behavior-models §1: Job, Resultado, Cola, Acceso comercial), pero el inventario §1.8 tiene 6 filas (incluye el ciclo ampliado y la Suscripción con «No; dos condiciones»). Propuesta: añadir a la lectura «conceptos con modelo de estados (behavior-models, §1); el inventario §1.8 tiene seis filas».

## (c) Matriz en 98aa34c
Recuento I141: 120 SATISFIED, 8 PENDING, 2 PARTIAL (I141-07, I141-46), 5 NOT_VERIFIED, 1 NONCOMPLIANT; coincide con las tablas de población modificadas.
- I141-10 SATISFIED: justificado (§14.6; ver la nota informativa).
- I141-110 SATISFIED: justificado (§12.6), con QA141-22/23 como precisiones.
- I141-126 SATISFIED: justificado si se aplica QA141-24.

## Conclusión
QA141-19..21 corregidos. Nuevos: QA141-22, QA141-23, QA141-24 (bajos) y dos notas informativas. Ninguno afecta al juicio sobre la preparación para la 1.5.0.
