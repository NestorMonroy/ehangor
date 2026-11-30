# Propuestas para autoridades fuera del `write_scope`

Actividad `methodological-reconciliation` (instrucción 1.4.3). Cada propuesta
da archivo, texto actual, texto nuevo y motivo. Las marcadas **necesaria**
hacen falta para que los gates pasen al integrar; las demás son
recomendaciones que la coordinación o el Responsable pueden rechazar.

## P-01 (necesaria) — Fila nueva del CSV de disposición para ADR-0041

Archivo: `doc/engineering/document-disposition.csv`. Insertar después de la
fila de `adr-0040-…` (línea 85), manteniendo el orden por ruta:

```csv
architecture/decisions/adr-0041-early-investigation-and-evidence-based-approval.rst,ADR-0041: Investigación temprana y aprobación proporcional a la evidencia,Canónica,Orientación aceptada,PRESERVE,doc/architecture/decisions/adr-0041-early-investigation-and-evidence-based-approval.rst,NONE,"Creado en RST en la 1.4.3 (§93): revalidación de ADR-0022; ajusta su decisión 1 (regla de equilibrio)",,Construcción con `-W`; enlaces del verificador
```

Después: regenerar la vista una sola vez con
`uv run python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst`.

Motivo: sin fila, `document_disposition --check-output` termina con 1
(«missing row: architecture/decisions/adr-0041-…»; ejecutado el 2026-11-30).

## P-02 (necesaria para la coherencia del registro) — Índice de ADR

Archivo: `doc/architecture/decisions/index.rst`.

Texto actual (fila 0022):

```rst
   * - :doc:`0022 </architecture/decisions/adr-0022-hybrid-approach-and-task-decomposition>`
     - Enfoque híbrido (predictivo y ágil) y descomposición en slices
     - Aceptada (tamaño de tarea ajustado por 0023)
```

Texto nuevo:

```rst
   * - :doc:`0022 </architecture/decisions/adr-0022-hybrid-approach-and-task-decomposition>`
     - Enfoque híbrido (predictivo y ágil) y descomposición en slices
     - Aceptada (tamaño de tarea ajustado por 0023; regla de equilibrio revalidada y ajustada por 0041)
```

Fila nueva, al final de la tabla (después de la 0040):

```rst
   * - :doc:`0041 </architecture/decisions/adr-0041-early-investigation-and-evidence-based-approval>`
     - Investigar pronto lo costoso, riesgoso o difícil de revertir; aprobarlo con evidencia suficiente y justificación proporcional
     - Orientación aceptada (instrucción 1.4.3, §93); aplicación propuesta
```

Motivo: la convención del propio índice («la anterior recibe una nota que
remite a él»). El `toctree` con `glob` ya incluye el archivo; no hace falta
otro cambio.

## P-03 (opcional) — Estado de filas del CSV de documentos modificados

Archivo: `doc/engineering/document-disposition.csv`, columna `state`. Solo si
la coordinación quiere que la vista refleje la revisión de la 1.4.3:

| Fila | Texto actual de `state` | Texto nuevo |
|---|---|---|
| `engineering/development-case.rst` | `Versión 1.0 sin estado de aprobación declarado en el documento` | `Versión 1.1 (1.4.3, propuesta); 1.0 sin estado de aprobación declarado` |
| `project-management/governance.rst` | `Vigente` | `Vigente; versión 1.1 (1.4.3) con el enfoque de desarrollo (§10)` |

Las filas de `framework-integration`, `grapple`, `work-product-model` y
`external-research` copian el campo `:Estado:` antiguo; actualizarlas es
cosmético y no lo exige ningún verificador (comprobado: la verificación de
disposición solo informó la fila ausente de P-01).

## P-04 (recomendada) — Estado de la Parte 3 de la arquitectura

Archivo: `doc/architecture/03-target-architecture-and-evolution.rst` (en la
rama del renombrado: `target-architecture-and-evolution.rst`), línea 7.
Responsable: el agente que renombra los documentos de arquitectura o la
coordinación.

Texto actual (comienzo): `:Estado: Analysis and Design cerrado (instrucciones 2.3.0 y 2.4.0; …`

Propuesta: añadir al final del campo:
`El cierre se refiere a la configuración de esas instrucciones; el diseño objetivo sigue abierto a revalidación con evidencia nueva (ADR-0041; caso de desarrollo, §1.2 y §1.3).`

Motivo: instrucción 1.4.3, §118 («No considerar inmutable un modelo
conceptual por haber cerrado una instrucción anterior») y §96.

## P-05 (opcional) — Planes de E2 y E1

- `doc/project-management/iteration-plan-e1.rst:11`: **sin cambio**. Plan
  cerrado; configuración histórica (§98).
- `doc/project-management/iteration-plan-e2.rst:11`: texto actual
  `:Estado: en curso (enfoque híbrido, :doc:\`ADR-0022 <…>\`)`. Propuesta:
  añadir `; regla de equilibrio ajustada por ADR-0041 (1.4.3)`. Motivo: E2
  depende de las decisiones 2–4 de ADR-0022, que siguen vigentes; la nota es
  solo de trazabilidad.

## P-06 (recomendada) — Lista de riesgos: riesgos del desarrollo mediante agentes

Archivo: `doc/project-management/risk-list.rst` (autoridad de la
coordinación; identificadores `R-NN` reservados por ella). `governance.rst`
§10 menciona estos riesgos como «propuesta de la 1.4.3». Candidatos, sin
identificador asignado:

| Riesgo candidato | Causa | Efecto | Respuesta existente |
|---|---|---|---|
| Afirmaciones no sustentadas de un agente (deducción presentada como hecho, fuente no examinada citada) | Generación sin evidencia; PMBOK 8, Guía 2.1.6.6 (alucinaciones) | Decisiones del Responsable sobre bases falsas | Niveles de evidencia (`common.md` §8); verificación independiente (coordinación, §8) |
| Conflicto de escritura entre frentes paralelos | Varias ramas tocan la misma autoridad | Conflictos de integración, regeneraciones repetidas | Propiedad de autoridades y propuestas (coordinación, §5) |
| Pérdida de trabajo o de contexto al interrumpirse un agente | Agotamiento de presupuesto, compactación | Repetición de trabajo; hallazgos perdidos | Persistencia progresiva (coordinación, §7; `common.md` §6) |
| Verificación aparente | Un verificador que solo comprueba existencia | Falsa conformidad | Evidencia discriminante (`common.md` §7) |

## P-07 (para el agente de requisitos) — Ejemplos del §128–§132

`work-product-model.rst` §28.2 registra los ejemplos de adquisición,
transcripción, traducción, persistencia y concurrencia **como guía
metodológica**. No se tocó ningún requisito. Al reconciliar requisitos
(Parte XX de la instrucción), comprobar con esa guía que ningún UC, FR, SUP o
BR use yt-dlp, Whisper/Moonshine/Qwen3-ASR, un LLM o SQLite como definición
del concepto (en lugar de como restricción aprobada o evidencia de una
realización).

## P-08 (para la visión; autoridad de la coordinación)

`doc/product/vision.rst`: ningún cambio necesario. Observación: el
metadato `:Fase RUP: Inicio` es coherente con la lectura por producto de
trabajo (caso de desarrollo, §1.2). Si se quisiera explicitar, añadir a la
visión §7 («Estado actual y estado futuro») una frase que remita a la
madurez por capacidad del caso de desarrollo, §1.2. No se propone texto
porque la visión es autoridad transversal y no hay contradicción.

## P-09 (para el agente de renombrado de arquitectura)

El contenido nuevo de esta rama **no** enlaza `00-vocabulary`,
`01-architecture`, `02-flows-…` ni `03-target-…` ni sus etiquetas: usa
`/architecture/index` y `/architecture/architecture-classification`, que no
cambian de nombre. Las líneas de enlaces que el renombrado modifica en
`development-case.rst` (119, 139, 216 en la base), `grapple.rst` (75, 95,
107, 122), `work-product-model.rst` (170, 1077, 1174) y ADR-0022 (31) no se
tocaron aquí; la integración debería resolverse sin conflictos de contenido.
Verificar tras integrar ambas ramas que `check_links` termina con 0.
