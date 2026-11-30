# Hallazgos — Modeling Agent `domain` (ehangor 1.4.0, grupos M, N, O: §75–§98)

Worktree: /tmp/w140-domain, rama ws/domain desde analysis/product-vision-and-domain (0f844b6).
Estado: TERMINADO (2026-11-28). Último commit 1df2327; siete verificaciones en verde sobre él (árbol limpio).

## Hito 1 — Conceptos y nombres canónicos (para el agente `requirements`)

Estados de cualificación: **cualificado** (definición, diferencias y evidencia aprobada o
implementada suficientes), **candidato** (evidencia solo en propuestas o UC candidatos),
**descartado** (como concepto del dominio; el término puede seguir en otro glosario),
**pendiente** (falta información para decidir).

Formato: nombre canónico en español (identificador técnico en inglés) — evidencia principal.

### Cualificados
| Id | Concepto (identificador) | Evidencia principal |
|---|---|---|
| DC-01 | Contenido (`media`; identidad: `media key`) | Vocabulario §1; BR-32; §13.2 |
| DC-02 | Sitio (`site`) | BR-01, BR-03, BR-41; UC-11; vocabulario (ADR-0031 propuesta) |
| DC-03 | Fuente de contenido (`content source`): canal, playlist o feed listable | UC-04, UC-30; vocabulario §1.2 |
| DC-04 | Playlist (`playlist`), especialización de fuente de contenido | UC-04; ADR-0009; código |
| DC-05 | Entrada de playlist (`playlist entry`) | UC-04; código `PlaylistEntry` |
| DC-06 | Petición (`request`; identidad: `request identity`) | BR-32, BR-47, BR-55 (1) |
| DC-07 | Operación (`operation`) | Vocabulario §1.3; BR-55; UC-24 |
| DC-08 | Job (`job`; identidad: `job identity` / owner token) | BR-14, BR-15, BR-47; código |
| DC-09 | Cola (`queue`) | BR-10, BR-42; UC-14; visión §1 |
| DC-10 | Resultado (`job output`; identidad: `output identity`) | BR-29, BR-30, BR-31; §13.1 |
| DC-11 | Resultado derivado (`derived result`) | BR-55; UC-33 a UC-38 |
| DC-12 | Condición externa (`external condition`) | UC-11, UC-17; BR-01, BR-05, BR-08 |
| DC-13 | Ventana de ejecución (`execution window`) | UC-21; BR-37 |
| DC-14 | Perfil de descarga (`download profile`) | UC-18; BR-33 |
| DC-15 | Perfil de acceso (`access profile`) | UC-19; BR-34; BR-32 (clase de contexto de acceso) |
| DC-16 | Suscripción de contenido (`content subscription`) | UC-30, UC-31; BR-50 |
| DC-17 | Colección (`media collection`) — alcance UC-40 (objetivo y flujo básico); NO es el modelo general de organización | UC-40; BR-52 |
| DC-18 | Modelo de inferencia (`inference model`) | UC-39 |
| DC-19 | Acceso comercial (`access`): periodo inicial, modalidad | Modelo comercial aprobado; BR-54; ADR-0036 |
| DC-20 | Instalación (`installation`) | Vocabulario §3; BR-32 (parte local); UC-22, UC-23 |

### Candidatos
| Id | Concepto | Motivo |
|---|---|---|
| DC-21 | Ejecución (`execution`) | BR-55 (2) aprobada en orientación; sin uso para la obtención |
| DC-22 | Proyecto de procesamiento (`processing project`) | UC-42 candidato |
| DC-23 | Borrador (`draft`) | UC-33/UC-34 (flujos alternativos propuestos), UC-42 |
| DC-24 | Voz (`voice`) | UC-43 candidato |
| DC-25 | Resultado intermedio (`intermediate result`) | Diseño §18.3; BR-55 |

### Pendientes
Historial (sin definición propia), Medio local (UC-40: elemento sin media key), Anotación del
usuario (E8; sin evidencia en ehangor).

### Descartados como concepto del dominio (el término se registra en el diccionario)
Content (= Contenido/`media`), Source (ambiguo: Sitio, Fuente de contenido, Procedencia),
Resource (polisémico), Asset (sin evidencia), Attempt (propiedad del Job: intentos, BR-15),
Artifact (término de ejecución; nunca para un resultado), Result sin calificar (= Resultado),
Project general, Library, Workflow, Model sin calificar (= Modelo de inferencia),
Configuration sin calificar (= perfiles; configuración efectiva es técnica), Access sin
calificar (acceso comercial / perfil de acceso / modo de red).

### Relaciones nombradas que las BR pueden usar
Petición *sobre* Contenido o Fuente; Job *realiza* Petición; Job *produce* Resultado; Job
*posee* Resultado (propiedad); Resultado derivado *deriva de* entradas; Fuente *descubre*
Entrada; Entrada *se convierte en* Job; Cola *contiene* Job; Suscripción *sigue* Fuente y
*origina* Job; Colección *referencia* elementos; Perfil de descarga *se copia en* Petición;
Petición *referencia* Perfil de acceso; Condición externa *afecta a* Sitio / red / unidad;
Ventana *gobierna* el envío de la Cola; Acceso comercial *condiciona la elegibilidad* (nunca
el estado) de los Jobs.

## Hito 2 — Modelo conceptual (commit 7c51a1a, ws/domain)
- doc/analysis/domain-model.rst reconstruido: §2 inventario (DC-01..DC-25), §2.2 evaluación de
  los 17 candidatos de §77, §2.3 organización (§78/§79 con E1–E9), §2.4 disposición §225,
  §3 ambigüedades A-01..A-15 (A-01..A-05 intactas), §4 contratos, §5 relaciones RC-01..RC-34
  (sin RC-31), §6 invariantes IN-01..IN-13, §7 tres vistas PlantUML, §8 comparación con código,
  §9 preguntas Q1..Q8.
- Diagramas: doc/analysis/diagrams/domain-model-{request-and-work,results-and-organization,
  work-conditions}.{puml,svg}; 6 filas añadidas a document-disposition.csv (insertadas tras las
  filas analysis/, sin reordenar) y vista regenerada.
- Etiquetas nuevas que otros pueden citar: analysis-domain-model-1-metodo-y-fuentes,
  -22-evaluacion-de-los-candidatos-de-la-1-4-0, -23-organizacion-del-contenido-y-del-trabajo,
  -24-disposicion-de-los-conceptos-senalados, -4-contratos-de-concepto, -5-relaciones,
  -6-invariantes, -7-vistas, -8-comparacion-con-el-codigo, -9-decisiones-pendientes.

## Hito 3 — Diccionario (e14dba5) y vocabulario (fa4b347)
- Nuevo doc/analysis/domain-dictionary.rst, etiqueta `analysis-domain-dictionary`; añadido al
  toctree de analysis/index.rst y fila en document-disposition.csv (+ vista regenerada).
- **Para el coordinador (strategy-analysis.rst §2):** sustituir el texto
  ``analysis/domain-dictionary`` por
  :ref:`diccionario del dominio <analysis-domain-dictionary-4-sinonimos-polisemia-y-ambiguedades>`
  (A-06 detallada en `analysis-domain-model-3-ambiguedades`).
- Separación de responsabilidades: los 144 términos del vocabulario se clasifican 82 D, 47 T,
  10 M, 1 A, 4 C (el conteo de 144 = filas de §1, §1.0, §1.2, §1.3, §2, §3, §4; §1.1, §5, §7
  no cuentan). Ningún término borrado. Vocabulario: campo y notas por sección + remisión DV-02.
- Divergencias DV-01..DV-15 en el diccionario §6. Propuestas para autoridades ajenas:
  - Coordinador: visión §12 encabezado «Resultado» → «Resultado esperado» (DV-11); A-10
    «procedencia» calificada en visión §10.4 (DV-10); estrategia documental §12 y
    knowledge-base/index.rst l.35 remiten al vocabulario como ontología/diccionario (DV-14);
    work-product-model §13.4/§13.5 autoridad del diccionario (DV-13: el agente requirements
    solo tiene §11, §12, §27.3 → decide el coordinador).
  - Agente requirements: DV-06 estados del resultado BR-29 vs §13.13; DV-07 ciclo de vida
    §13.13 (entrada directa a SKIPPED, CANCELLATION_REQUESTED→COMPLETED, purga de SKIPPED);
    DV-12 UC-42 «un job es una ejecución»; DV-10 en BR-46.

## Hito 4 — Comportamiento (e381ff7), índice (c434ad6), vista de disposición (1df2327)
- behavior-models.rst: §1.1 conceptos con comportamiento; §1.2 dimensiones; §1.3 job T-01..T-16
  (T-08c aceptada sin implementar) + divergencias B-01..B-05; §1.4 resultado RT-01..RT-09 (BR-29;
  RT-01 y RT-08 inferidas); §1.5 pausa de la cola QT-01..QT-03 (G-01 redefinida); §1.6 acceso
  comercial Android/iOS CT-01..CT-03 (Windows pendiente D-27); §1.7 suscripción (sin diagrama);
  §2.1 siete clases de sucesos; §2.2 tres interacciones de análisis; §2.3 inventario (G-04 sigue).
  Etiqueta nueva: analysis-behavior-models-13-ciclo-de-vida-del-job. Las etiquetas -1, -2, -3
  existentes se conservan.
- 7 diagramas nuevos (4 estados, 3 secuencia) + 14 filas de disposición.
- index.rst: inventario actualizado; G-01..G-03 y G-06 actualizadas; nuevas G-09..G-12.
- Mermaid: domain-model.rst ya no tiene bloque; quedan system-context.rst y processes.rst
  (autoridad del agente business). La retirada de sphinxcontrib-mermaid depende de ellos.

## Verificaciones (sobre 1df2327, árbol limpio)
format, lint, types, architecture, requirements (check_requirements_model OK; check_compliance OK),
docs (check_links 0 rotos; disposición 326/326; sphinx -W), tests (1185 passed, 2 skipped): PASSED.

## Posibles conflictos de integración
- document-disposition.csv: 21 filas añadidas tras las filas analysis/ (1 .rst + 20 diagramas);
  la vista .rst regenerada. Otros agentes también la regeneran: el coordinador debe regenerar tras
  fusionar.
- analysis/index.rst toctree: añadida `domain-dictionary`.

## Limitaciones
- Sin elicitación con usuarios: la cualificación descansa en decisiones del Responsable, reglas,
  UC y lectura estática de referencias (G-12).
- findings/business.md no tenía aún procesos nuevos al cerrar; se usaron P1–P6 vigentes.
- Las definiciones nuevas del diccionario son propuestas; nada se declara aprobado.
- No se modificó código, requisitos, visión ni autoridades ajenas.

## Correcciones de auditoría (ws/domain2 desde eb93219)
- 5f0c176 (QA140-03): DV-11, DV-13, DV-14 cerradas; DV-10 aplicada en la visión, abierta en BR-46
  (BR-46 sigue diciendo «procedencia» sin calificar → agente requirements); A-06 y A-10 actualizadas;
  l.562 y «Enlace desde el análisis estratégico» reescritos.
- fd1263c (QA140-04, QA140-10): sin multiplicidad en el extremo de la colección (RC-24) ni de la
  suscripción (RC-10); RC-10 con extremo pendiente (9 relaciones con extremo pendiente); candidatos
  con borde discontinuo real (`#F5F5F5;line.dashed`); SVG regenerados.
- Siete verificaciones en verde sobre fd1263c (árbol limpio).
