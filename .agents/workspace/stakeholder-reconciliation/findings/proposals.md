# Propuestas para autoridades fuera del `write_scope`

Texto exacto para que la coordinación (o la actividad dueña) lo aplique. Cada
propuesta indica autoridad, ubicación en `c882fdf`, texto actual, texto
propuesto, fundamento y si requiere decisión del Responsable. Ninguna se aplicó
en esta rama.

## A. Visión (`doc/product/vision.rst`)

### A-1. §4, estado de SH-03, SH-04 y SH-05 a SH-08

Fundamento: `stakeholder-catalogue.md`, §2; interesados, §2.1. Sin decisión
del Responsable (corrige la lectura, no el alcance).

- Fila «Mantenedor (SH-03)», columna «Estado». Actual: `Declarado`.
  Propuesto: `Declarado como rol; lo asume el Responsable (interesados, §2.1)`.
- Fila «Evaluador (SH-04)». Actual: `Observado (campaña del predecesor)`.
  Propuesto: `Observado (campaña del predecesor); rol de proyecto que desempeñó el Responsable`.
- Fila «Canales de distribución, … (SH-05 a SH-08)». Actual:
  `Identificados; SH-07 es hipótesis y SH-08 candidato`. Propuesto:
  `Identificados; SH-07 es una clase con efectos observados cuya inclusión como interesado está pendiente de confirmación; SH-08 candidato`.
- Añadir tras la tabla, antes de «Autoridad, contrato completo…»:
  `Ningún usuario distinto del Responsable está registrado. Las necesidades que el Responsable declaró son dirección del producto, no demanda demostrada (:ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`).`

### A-2. §8, dirección: importación e interoperabilidad

Fundamento: 1.4.3, §2 las incluye en la dirección; la visión no menciona la
importación. Sin decisión (reproduce una declaración; no aprueba alcance).

- Párrafo «**Dirección del producto:**». Actual: `… —obtención, reproducción,
  organización, transcripción, …— son **candidatas** …`. Propuesto: sustituir
  `—obtención, reproducción,` por `—obtención, importación de contenido existente, reproducción, consumo multilingüe,`
  y añadir al final del párrafo:
  `La instrucción 1.4.3 (§2) reitera esta dirección como población de análisis e incluye la importación de contenido existente y la interoperabilidad, que aún no tienen necesidad registrada (:ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`).`

## B. Necesidades nuevas (coordinación: identificadores)

Autoridad de destino: `doc/business/stakeholders-and-needs.rst`, §4 (en este
`write_scope`), pero el identificador lo reserva la coordinación
(`common.md` §5). Se aplicarán como filas nuevas cuando exista el número.

### B-1. Importación (identificador por reservar; siguiente libre: NEED-14)

| Campo | Texto propuesto |
|---|---|
| Necesidad | Incorporar a ehangor contenido multimedia y productos de información obtenidos fuera de él, para organizarlos y aprovecharlos como lo obtenido con ehangor |
| Interesado | SH-01 |
| Situación actual | Solo se administra lo que ehangor obtiene; el medio local sin job y la importación de transcripciones son preguntas Q5 y Q9 del modelo conceptual; importar una transcripción es el candidato B-02 de las capacidades |
| Resultado deseado | Lo incorporado tiene identidad y procedencia («importado») y participa en la organización y el procesamiento |
| Impacto si no se atiende | Contenido ya disponible fuera del alcance del producto; duplicación de obtenciones |
| Evidencia | 1.4.3, §2 («Importación de contenido existente»); 1.4.1, §4, paso 1 («Obtener o incorporar los videos») |
| Validación | Declarada por el Responsable como dirección (1.4.3, §2); demanda de usuarios externos: pendiente |

### B-2. Interoperabilidad (identificador por reservar)

| Campo | Texto propuesto |
|---|---|
| Necesidad | Usar las operaciones y los resultados de ehangor desde otros programas y herramientas sin interpretar texto ni convertir formatos a mano |
| Interesado | SH-01 (perfil P-E, hipótesis) |
| Situación actual | Contrato estructurado aceptado sin implementar (SUP-I01, D-17); exportación de resultados en UC-25 A8 a A10, ausentes |
| Resultado deseado | Resultados en formatos que otras aplicaciones leen y operaciones invocables por programas |
| Impacto si no se atiende | Fragmentación (NEED-06) y dependencia de la interfaz |
| Evidencia | 1.4.3, §2 («Interoperabilidad»); SUP-I01; perfil P-E |
| Validación | Declarada por el Responsable como dirección (1.4.3, §2); el perfil de usuarios que automatizan es hipótesis |

Pregunta para la coordinación: si B-2 se considera cubierta por NEED-06 y
NEED-08, basta con añadir la interoperabilidad al enunciado de NEED-06; ese
cambio de enunciado lo decide el Responsable.

## C. Análisis estratégico (`doc/business/strategy-analysis.rst`)

### C-1. §7, supuestos U-01 a U-03, columna «Cómo se valida»

Fundamento: §56; 1.4.1, §33 (la declaración no es validación externa).
Actual U-01: `Uso observado o declaraciones de usuarios; decisión explícita del Responsable`.
Propuesto: `Uso observado o declaraciones de usuarios. La declaración del Responsable (1.4.1, §33, n.º 1) fija la dirección y no valida el supuesto`.
Análogo en U-02 (n.º 2 y n.º 5) y U-03 (n.º 3), añadiendo la misma frase
tras su texto actual.

## D. Modelo conceptual (`doc/analysis/domain-model.rst`)

Ninguna disposición de concepto cambia. Preguntas nuevas propuestas para §9
(numeración por la actividad de dominio; siguiente libre: Q19):

- **Q-a (eliminación).** «¿Puede el Usuario eliminar un contenido obtenido y
  conservar sus resultados derivados (transcripción, traducción)? ¿Qué queda de
  la procedencia de esos resultados?» Origen: ES-15, H-UX-04. Ninguna regla
  examinada lo resuelve (BR-18 trata historial y archivos; IN-07, organización).
- **Q-b (progreso de estudio).** «¿El progreso de estudio (conferencias o
  pasajes estudiados) y la anotación del Usuario forman parte del dominio, del
  estado de consumo (PB-07) o de ninguna necesidad?» Origen: ES-11, ES-18,
  H-UX-02. Hipótesis sin fuente declarada.
- §2.3, fila «Biblioteca» y §2.5, fila `Library`: añadir a la justificación
  `La vista «todo lo obtenido y producido» se mantiene como vista de interfaz (procesos, §5.3; 1.4.3, §160).`
  para dejar explícito que el descarte no se apoya solo en VidBee.

## E. Capacidades (`doc/analysis/capabilities.rst`)

- C19 (§12): añadir a su evidencia
  `Escenarios ES-11 y ES-14 (procesos, §5.2) y análisis de tareas del estudiante (hallazgos de stakeholder-reconciliation, H-UX-01): los pasos de estudio que distinguen C19 de reproducir coinciden con los que un reproductor externo no satisface.`
  Disposición `EXTENDS_EXISTING`; no cambia su estado de candidata.

## F. Requisitos (`doc/requirements/use-case-model.rst` y casos de uso)

- F-1 (reitera la propuesta de actores, §5, de la 1.4.0). §1, fila «User»,
  descripción. Actual: `Persona que usa la línea de comandos en Windows 10/11 x64, posiblemente con un equipo y una conexión modestos`.
  Propuesto: `Persona que obtiene, organiza, consulta y aprovecha contenido multimedia con ehangor en el contexto que use (línea de comandos, escritorio gráfico o móvil), posiblemente con un equipo y una conexión modestos`. Requiere aceptación del Responsable (cambio de un elemento del modelo aceptado).
- F-2. UC-25 A7: añadir nota `La aplicación de destino no es actor: recibe el archivo por el sistema operativo (actores, §5).`
- F-3. Escenarios ES-11 a ES-19 como insumo de flujos alternativos de UC-33,
  UC-34 (revisión), UC-40 (quitar frente a eliminar) y del candidato C19; ningún
  caso de uso nuevo se propone.

## G. Coordinación

- G-1. Vista generada `doc/engineering/document-disposition.rst`: regenerar
  con `uv run python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst`.
  En esta rama cambian las columnas de entrantes, salientes y dependencias de
  `actors.rst`, `system-context.rst`, `processes.rst`, los dos documentos de
  negocio y los que ahora citan los hallazgos `.md` de esta actividad). El CSV
  no cambia: no hay documentos nuevos en `doc/`.
- G-2. Índice del workspace (`.agents/workspace/README.md`, propiedad de
  `knowledge-recovery`): añadir la fila
  `| [`stakeholder-reconciliation/`](stakeholder-reconciliation/README.md) | Hallazgos de agentes | Interesados, actores, necesidades declaradas y procesos del usuario | 8 | `PENDING_INTEGRATION` | `stakeholders-and-needs.rst`, `actors.rst`, `system-context.rst`, `processes.rst`, `business-objectives.rst` |`
- G-3. Herramienta de diagramas: con PlantUML 1.2026.10, `salt` no funciona
  dentro de `@startuml` y `@startsalt` no pasa `read_source`. Opciones para el
  rol de DevOps o documentación: (a) admitir `@startsalt … @endsalt` en
  `tools/documentation/diagrams/plantuml.py` con su prueba discriminante;
  (b) mantener los *wireframes* con rectángulos y tablas Creole (lo usado aquí).
  Sin decisión del Responsable salvo que cambie la norma de diagramas.
- G-4. Registro del catálogo: el conteo por clase de evidencia y las
  categorías de BABOK están en interesados, §2.1 a §2.3; la matriz de
  cumplimiento puede citar esas secciones para §52 a §56.

## H. Decisiones que solo puede tomar el Responsable

- Confirmar o no SH-07 como interesado (pendiente desde la 1.4.0).
- Asignar el rol Mantenedor o Evaluador a otra persona, si se desea que SH-03
  o SH-04 sean interesados distintos.
- Aceptar F-1.
- D141-01 (modalidad de consumo), que condiciona ES-11, ES-14 y los
  prototipos `lecture-study-view` y `translation-review`.
