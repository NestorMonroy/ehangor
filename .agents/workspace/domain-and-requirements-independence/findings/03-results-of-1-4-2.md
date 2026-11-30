# Hito 3 — Aprovechamiento de los resultados de la 1.4.2 (§175–§185)

Autoridad actualizada: `doc/requirements/traceability.rst` §14.2.

## Qué se examinó

Investigaciones de la 1.4.2 (`doc/knowledge-base/research/`: off-grid-ai,
model-residency-and-memory, model-artifact-acquisition, smolchat-android,
speech-processing, search-and-retrieval, linked-device-execution,
multimedia-playback, inference-qualification) y sus identificadores de hallazgo
(OGP, RES, MA, SC-*, SP, SR, LD, PB, QF, INF), buscados en business, product,
requirements, analysis, risk-list y continuity-plan.

## Dónde llegan hoy (Inspeccionado)

| Prefijo | Autoridades que lo citan fuera de la base de conocimiento |
|---|---|
| OGP | risk-list (R-39, R-42, R-43, R-50) |
| RES | risk-list (R-38, R-55) |
| MA | risk-list (R-53) |
| SC-* | risk-list (R-33, R-39) |
| SP | risk-list (R-38, R-45, R-53) |
| SR | risk-list (R-42); capacidades; diccionario; modelo conceptual; trazabilidad |
| LD | risk-list (R-33, R-38, R-54) |
| PB | risk-list (R-47, R-51, R-54, R-57); continuity-plan; modelo conceptual |
| QF | risk-list (R-38, R-39, R-58); modelo conceptual; diccionario |
| ASR | ninguna (los resultados ASR llegan por SP-11/SP-13 y D141-07) |

Conclusión (inferencia): la retroalimentación de la 1.4.2 llegó sobre todo a
**riesgos** y a las **preguntas del dominio**; casi nada llegó a requisitos o criterios,
lo que es coherente con no implementar, pero deja cuatro huecos para la 1.5.0.

## Huecos y propuestas (no aplicadas)

| Tema | Hueco | Propuesta para la 1.5.0 | Autoridad |
|---|---|---|---|
| Routing/sustitución (§178) | Ningún requisito exige registrar el modelo efectivo ni informar de una sustitución | Regla candidata de procedencia del modelo efectivo y no degradación silenciosa | agente `requirements` |
| Voz (§180) | BR-38 no define la verificación de un resultado derivado; ningún criterio de UC-33 mide cobertura temporal | Condición de verificación de un resultado derivado temporizado; criterio de aceptación de D141-07 | agente `requirements`; Responsable (D141-07) |
| Model2Vec (§183) | SR-12 «No cubierta» en requisitos | Criterio: asociación entrada–resultado por identidad, no por posición | agente `requirements` |
| Preservación (§185) | Sin regla para transformación con pérdida; BR-53 solo archivos; D141-03 formulada con `--embed-subs` | Distinción preservación/transformación/exportación/sustitución autorizada/pérdida/reversibilidad sin opciones de herramientas | agente `requirements`; Responsable |

## Conformidades comprobadas

- Ninguna implementación de OGAM declarada cualificada (continuity-plan §15.2).
- Ningún porcentaje de memoria como constante en requisitos/análisis/negocio/riesgos
  (búsqueda `N %` cerca de «memoria»/«RAM»: sin coincidencias).
- Ningún gestor de residencia ni Model Router implementado ni propuesto como requisito.
- Ningún modelo universal seleccionado (UC-33..UC-43 sin motores; D141-07 sin umbrales).
- Ninguna autoridad obliga a un reproductor propio (D141-01; R-57).
- Búsqueda sin LLM obligatorio: capacidades §5 y §15.3; diccionario §1.1.
