# Contexto específico del análisis — ehangor 1.4.0

Base: rama `analysis/product-vision-and-domain` en `0f844b6` (incluye ws/plantuml).
Visión de trabajo vigente (autoridad del coordinador, NO la modifiques):
- doc/product/vision.rst v2.0 — identidad: obtener, conservar, organizar y aprovechar contenido
  multimedia e información derivada; no imponer modelo de organización (proyectos, colecciones…);
  clasificación de afirmaciones (§14); principios (§10); contradicciones (§13.3).
- doc/business/strategy-analysis.rst — BACCM, estado actual/futuro, problemas (observado/inferido/
  hipótesis), riesgos para el valor, estrategia de cambio, incertidumbres U-01..U-05.
- doc/business/stakeholders-and-needs.rst — SH-01..SH-08, perfiles P-A..P-E, NEED-01..NEED-12,
  OPP-01..OPP-05, tabla de relaciones (§6) con StReq-01..StReq-08 previstos, escenarios de
  organización en referencias (§8).
Hallazgos de investigación: /tmp/ctx140/findings/current-state.md (estado actual, clasificación de
capacidades, 15 contradicciones C-1..C-15) y /tmp/ctx140/findings/references.md (estructuras de
organización por producto, escenarios E1–E9, terminología, fundamentos BABOK/PMBOK/UML/GRAPPLE con
líneas de /tmp/babok/babok.txt, /tmp/pmbok8/pmbok8.txt, /tmp/uml24-src/uml24.txt).

## Propiedad temporal de autoridades (solo el propietario modifica)
| Autoridad | Propietario |
|---|---|
| doc/product/vision.rst, doc/business/strategy-analysis.rst, doc/business/stakeholders-and-needs.rst, compliance-matrix, execution-register, continuity-plan, agent-coordination | coordinador (entrega propuestas en tu archivo de hallazgos) |
| doc/business/business-objectives.rst, business-model-and-case.rst, doc/analysis/system-context.rst, actors.rst, processes.rst, capabilities.rst, doc/product/product-roadmap.rst | agente `business` |
| doc/analysis/domain-model.rst, domain-dictionary.rst (nuevo), behavior-models.rst, analysis/index.rst, doc/architecture/00-vocabulary.rst | agente `domain` |
| doc/requirements/business-rules.rst, requirements-classification.rst, business-requirements.rst, stakeholder-requirements.rst (nuevo), traceability.rst; doc/knowledge-base/methodology/work-product-model.rst (§11, §12, §27.3) | agente `requirements` |
| doc/engineering/document-disposition.csv | cualquiera puede AÑADIR filas de sus archivos nuevos (y regenerar la vista); el coordinador resuelve fusiones |

Si necesitas un cambio en una autoridad ajena, escríbelo como propuesta en tu archivo de hallazgos.
Coordina nombres de conceptos leyendo /tmp/ctx140/findings/domain.md (lo actualiza el agente domain).

## Reglas del análisis
- Necesidad antes que solución; no imponer Project/Collection/etc.; concepto ≠ clase; proceso de
  negocio ≠ secuencia técnica; actor ≠ interesado; objetivo ≠ requisito; capacidad ≠ funcionalidad
  aprobada; requisito elaborado ≠ aprobado; hipótesis ≠ necesidad validada.
- Preserva identidades y estados (UC, BR, FR, SUP, OBJ, BReq, C, D, R). No renumeres. Lo nuevo es
  candidato/propuesta. No declares aprobado nada.
- No inventes cifras, métricas, usuarios ni cardinalidades: marca conocido/inferido/candidato/pendiente.
- Diagramas en PlantUML: fuente doc/<área>/diagrams/<documento>-<tema>.puml + SVG con
  `uv run python -m tools.documentation.diagrams.render_diagrams`, citado con `.. figure::` (mira cómo
  lo hizo ws/plantuml en doc/requirements/diagrams/ y doc/architecture/diagrams/); fila de disposición
  para cada .puml y .svg. No crees Mermaid. Cada diagrama responde a una pregunta de análisis escrita
  junto a él.
- Cada documento: cabecera con :Responsabilidad:, :Estado: (qué hizo la 1.4.0) y etiquetas de sección
  `.. _<ruta>-<n>-<slug>:` solo donde se referencien; las existentes no cambian.
- Verifica: check_links (0 rotos propios), sphinx -W, check_requirements_model, check_compliance, y
  las siete verificaciones sobre tu último commit.
