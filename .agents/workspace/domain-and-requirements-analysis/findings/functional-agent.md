# Hallazgos functional — ehangor 1.4.1 (Parte VI §33–§38, VII §39–§42 funcional, §118, §12)

Worktree /tmp/w141-functional, rama ws/functional desde research/multimedia-and-local-inference (6c8fa8f).
Autoridades propias: doc/analysis/capabilities.rst, doc/requirements/traceability.rst, doc/requirements/business-rules.rst.

## Estado
- [x] worktree, hooks
- [ ] §10 poblaciones
- [x] §10 poblaciones reconstruidas (ver abajo)

## §10 Poblaciones vigentes (desde autoridades, HEAD 6c8fa8f)
check_requirements_model: 43 UC, 41 specs, 41 basic flows, 396 alt/exc, 213 basic steps, 133 FR, 137 criteria, 55 BR, 76 SUP, 28 D, 42 R — OK.
| Población | Antecedente §10 | Vigente | Autoridad / explicación |
| UC aceptados | 38 | 38 (UC-01..11, UC-14..40) | use-case-model §4; +3 candidatos (UC-41..43) +2 retirados (UC-12, UC-13) = 43 identificadores; 41 especificaciones |
| FR | 133 | 133 | functional-requirements §3 (generado) |
| FR "alcance básico" | 43 | 43 FR con flujo básico implementado (UC-01..UC-10); 90 pendientes | traceability §4 «43 FR implementados de 133»; INFERENCIA: el antecedente designa los FR implementados |
| Capacidades | 19 | 19 (C01..C19; C19 candidata) + 8 subcapacidades C16.1..C16.8 | capabilities §1, §4.1 |
| Necesidades | 12 | 12 (NEED-01..12; NEED-12 del proyecto) | stakeholders-and-needs §4 |
| Interesados | 8 | 8 (SH-01..08) | ídem §2 |
| BR revisadas | 55 | 55 (10 §1 + 45 §2; 0 propuestas; 2 filas retiradas con 3 versiones; 4 VBR fuera) | business-rules §6.1 |
| Conceptos | 25 | 25 DC (DC-01..20 cualificados, DC-21..25 candidatos) | domain-model §4 |
| Relaciones | 33 | 33 RC (RC-01..34, RC-31 no asignada a propósito) | domain-model §5 |
| Invariantes | 13 | 13 (IN-01..13) | domain-model §6 |
| Modelos de estados | 4 | 4 conceptos con modelo (job, resultado, cola-pausa, acceso comercial); el inventario §1.8 tiene 6 filas (+ciclo ampliado del análisis §13.13, sub-modelo del job, + suscripción = 2 condiciones sin modelo) | behavior-models §1.1, §1.8 |
| Clases de sucesos | 7 | 7 | behavior-models §2.1 |
| Interacciones | 3 | 3 | behavior-models §2.2 |
Sin diferencias de población; las diferencias son de lectura (43 identificadores frente a 38 aceptados; 6 filas frente a 4 modelos; RC-34 como último id con 33 relaciones).

## §36–§38 (escrito en traceability.rst §12, sin commit aún)
- 56 candidatos: ALREADY_COVERED 29 (17 por flujo básico/regla aprobada, 12 solo por flujos alternativos propuestos), EXTENDS_EXISTING 19, NEW_CANDIDATE 3 (C-05, F-03, F-06), DEFERRED 5 (A-05, A-08, B-07, D-05 -> C19; G-01 -> UC-42 candidato), CONFLICT/NOT_APPLICABLE/UNVERIFIED 0.
- Omisiones/contradicciones UC: UC-34 sin exportar; importar transcripción ausente; objetivo UC-33 exige tiempos vs UC-34 A3; UC-38 una sola voz vs hablantes; UC-38 sin multipista; UC-25 alcance sobre derivados; UC-08/09 tipos de job de procesamiento; revisiones sin consulta ni concepto; traducción sin propósito/criterios.
- Colisión de nombres: A-NN (ambigüedades del modelo conceptual), B-NN/G-NN (modelo de comportamiento), D-N (decisiones) vs ids de control A-01..G-08 -> se escriben como literales y con nota.

## Commits (rama ws/functional, base 6c8fa8f)
- 6e2361e Trace the 56 functional research candidates (traceability §12: 12.1 método, 12.2 tabla individual, 12.3 sumas, 12.4 contratos UC, 12.5 cobertura/omisiones/contradicciones/dependencias)
- 27cc1e5 Relate capabilities to domains, playback and AI (capabilities §11 dominios, §12 C19, §13 CAP-AI, §14 productos §39–§42; contrato C19 columna Necesidad apunta a la propuesta)
- feff325 Reconcile rule population with finding groups (business-rules §7: 7.1 grupos, 7.2 población, 7.3 identidad, 7.4 efecto de candidatos)
- a684a42 Regenerate the document disposition view
- Siete gates VERDES sobre a684a42 (árbol limpio): 1142 passed, 16 deselected
check_requirements_model tras cada commit: 43 UC, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R — OK. sphinx -W OK, check_links 0, compliance OK.

## §34 dominios
Las 19 capacidades cubren los 5 dominios; único dominio sin cobertura aceptada: Media Consumption (solo C19 candidata). C16.3 en dos dominios (comprensión y transformación).

## §35 C19 — PROPUESTA AL COORDINADOR (autoridad de necesidades: stakeholders-and-needs.rst)
- Corresponde parcialmente a NEED-04, NEED-05, NEED-06, NEED-07; ninguna expresa el resultado (consumir/comprender en el idioma elegido, navegar medio<->texto).
- Proponer NEED nueva: «Consumir y comprender el contenido multimedia en su idioma original o en otros idiomas disponibles, eligiendo la pista de audio y los subtítulos y pasando del medio a su transcripción, traducción o subtítulos y de vuelta». SH-01; validación: declarada (1.4.1 §33 punto 6); demanda: hipótesis. Capacidad C19 (contribuyen C02, C16.1, C16.2, C16.4, C16.6). OBJ-05 si se aprueba; BReq-06 o propio (Responsable).
- Ampliar NEED-05: la transcripción completa es producto por sí misma, consultable sin traducir ni doblar (§33 punto 5).
- Tabla de relaciones de necesidades (§6): añadir la nueva NEED → C19; procesos P5.3 (propuesta en processes.rst: «Sin necesidad registrada propia» → la nueva NEED).
- Visión §13.3 (tensión C19 sin necesidad): resolver con la NEED propuesta si el Responsable la acepta.

## §118 CAP-AI: ninguna capacidad nueva. 1 cubierta (03), 6 ampliaciones (02, 04, 05, 07, 10, 12), 2 internas (06, 08), 1 regla (09), 1 alternativa tecnológica (01), 1 diferida sin necesidad (11).

## §39–§42 PROPUESTAS AL AGENTE CONCEPTUAL (domain-model / diccionario)
- «Temporizada» como atributo de la transcripción; formas: generada, importada (aportada por el User), publicada por el sitio, revisada.
- Concepto «revisión de un resultado» (UC-33 A6, UC-34 A7) distinto de DC-23 Borrador.
- Propósito de la traducción como atributo de la especificación (BR-55 (1)); varias traducciones por propósito coexisten; guion de doblaje DERIVES_FROM traducción (resultado intermedio, DC-25/DC-23).
- Inventario §42: 1 contenido (Source Media=DC-01), 7 resultados derivados/especializaciones (DC-11), 2 intermedios (Source Audio, Dub Script), 2 valores de atributo (Technical Translation, Study Notes), 1 revisión, 1 artefacto técnico (Semantic Index), 1 sin concepto (Glossary: candidato C-05/F-03).
- Q5 (identidad del medio local) condiciona A-01.

## PROPUESTAS PARA UC/FR (autoridad modelo de casos de uso; 1.5.0) — no aplicadas
UC-34 flujo Exportar; UC-33 flujo Importar transcripción + tiempos opcionales; UC-38 voz por hablante (sin clonación) y composición multipista; UC-25 alcance sobre resultados derivados; UC-08/UC-09 tipos de job de procesamiento y avance por etapa; consulta de revisiones; propósito de traducción + SUP de calidad.

## §12 BRF
- 55 reglas; 69 pertenencias; 39 en ≥1 grupo; 16 en ninguno (todas coherentes); 35 fichas con marca BRF; 4 miembros sin marca (BR-28, BR-43 en BRF-07; BR-13, BR-32 en BRF-05).
- Diferencia: BR-32 ficha «Coherente» pero miembro de BRF-05; ficha BR-13 sin BRF-05. Propuesta 1.5.0: citar BRF-05 en BR-13.
- Tabla de identidad 1.4.1 vs §27.2/§5.2: coincide en 5, compatible en 1 (cambio sustantivo, decisión abierta), amplía en 1 (consolidación: elegir identidad canónica), nueva en 1 (contradicción = estado de espera, no clase de cambio).
- Candidatos: BR-55 (1) refinamiento (propósito de traducción) mismo id; 2 propuestas de regla sin id (conservar revisión anterior; traducción no sustituye a otra de distinto propósito).

## Limitaciones
- Evidencia de reproductores y de VBP tomada de los hallazgos de playback y vbp (solo comprobé capture.py _timing y glosario automático de dub_translate.py en VBP e9a2a63).
- No se modifican visión, necesidades, modelo conceptual, diccionario, UC, FR ni SUP.
