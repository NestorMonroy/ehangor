# Representación en reStructuredText

- **Responsabilidad:** estándar de representación de la documentación propia de ehangor en reStructuredText: encabezados, identificadores, etiquetas, metadatos, listas, tablas, referencias, inclusiones, diagramas, plantillas, glosario, navegación y contenido generado, con sus excepciones.
- **Estado:** estándar propuesto, establecido en la instrucción ehangor 1.2.0 (§93). Rige desde su aprobación por el Responsable para los documentos que se escriban o conviertan a RST. **No autoriza ninguna conversión**: la conversión empieza cuando se cumplan las condiciones de la [estrategia documental, §5](../engineering/documentation-strategy.md#5-condiciones-para-migrar-y-para-retirar-originales).
- **Fuentes:** la decisión confirmada de que RST es el formato canónico propio (instrucción 1.2.0, §87); el [análisis de Sphinx](../knowledge-base/research/sphinx-analysis.md) (usos medidos de `toctree`, `:ref:`, etiquetas e inclusiones en su `doc/`), del que solo se recupera lo necesario (§88); comprobaciones con docutils y Sphinx 8.2.3 del entorno fijado en `uv.lock`, citadas donde se usan. **Las convenciones de este estándar son decisiones de ehangor**, no reglas de RST ni de Sphinx, salvo donde se dice que la herramienta las impone.

## 1. Necesidad

La conversión a RST exige que el verificador tenga un lector RST que produzca el mismo modelo que el lector Markdown ([estrategia documental, §3](../engineering/documentation-strategy.md#3-dependencia-de-markdown-del-verificador)). Un lector solo puede escribirse si cada construcción tiene **una** forma: si cada documento convertido eligiera sus encabezados, tablas o marcas, el lector tendría que adivinar, y la preservación de identificadores, estados y relaciones no se podría comprobar. RST admite varias formas para casi todo (subrayados de encabezado arbitrarios, cuatro clases de tabla, metadatos como campos o como `meta`); este estándar fija una.

## 2. Alcance y excepciones

Se aplica a los documentos propios de la raíz documental (hoy `docs/source/`, objetivo `doc/`) cuando estén en RST. **No se convierten** y conservan su formato (instrucción 1.2.0, §93):

| Excepción | Ejemplos | Motivo |
|---|---|---|
| Material de terceros | `knowledge-base/references/` | No es documentación propia; no se modifica |
| Archivos que lee la plataforma | `README.md`, `LICENSE` | GitHub los presenta; la documentación puede incluirlos (§9) |
| Licencias | `LICENSE`, avisos de licencia de terceros | Texto legal que no se reescribe |
| Fuentes bibliográficas | Material de referencia y sus inventarios de procedencia | Conservan su forma original |
| Formatos estructurados | Evidencia JSON y texto de `quality/experiments/`, `document-disposition.csv`, `pyproject.toml` | Los leen programas; su formato es su contrato |
| Configuración | `conf.py` | Es código |

## 3. Encabezados

| Nivel | Forma | Ejemplo |
|---|---|---|
| Título del documento (uno por documento) | `=` encima y debajo | `=====` / `Normativa` / `=====` |
| Sección | `-` debajo | `Necesidad` / `---------` |
| Subsección | `~` debajo | — |
| Cuarto nivel | `^` debajo; se evita: si hace falta, el documento probablemente tiene dos responsabilidades | — |

El subrayado tiene al menos la longitud del título. Es la convención de `doc/internals/organization.rst` de Sphinx (035a07c): título con `=` encima y debajo, secciones con `-`, subsecciones con `~`. Docutils deduce los niveles por el orden de aparición, así que la tabla solo es necesaria para que todos los documentos coincidan; un salto de nivel incoherente es un error de docutils. **Los números de sección pueden seguir en el texto del título**, pero no son identidad: se cita por etiqueta (§5).

## 4. Metadatos

Los metadatos de cada familia ([gestión de configuración, §7](configuration-management.md#7-metadatos-58)) se escriben como **lista de campos inmediatamente después del título**, con los mismos nombres que la cabecera Markdown:

```rst
=========
Normativa
=========

:Responsabilidad: autoridad normativa propia de ehangor.
:Estado: estándar propuesto.
:Fuentes: …
```

Comprobado con el entorno fijado (2026-11-27): docutils convierte esa lista en el nodo `docinfo` del documento, Sphinx la presenta en la página y la construcción con `-W` termina con 0. Una lista de campos **antes** del título, en cambio, Sphinx la toma como metadatos de archivo y no la muestra (comprobado: el texto no aparece en el HTML); se reserva para los campos propios de Sphinx (`:orphan:`, `:tocdepth:`). No se usa `.. meta::`, que produce etiquetas `<meta>` de HTML para buscadores y no se presenta al lector. La referencia `kaupamex-docs` usa `.. meta::` con campos de artefacto, tipo, estado, versión y fechas (por ejemplo, `source/normativa/procedimientos/proc-git-workflow.rst`); no se adopta: oculta el estado al lector y su campo de versión contradice la identidad persistente.

## 5. Identificadores y etiquetas

| Elemento | Etiqueta | Ejemplo |
|---|---|---|
| Documento | Una etiqueta antes del título: la ruta sin extensión relativa a la raíz documental, con `/` sustituida por `-`, **fijada al crear o convertir el documento y no cambiada si se mueve** | `.. _standards-configuration-management:` |
| Artefacto con identificador de catálogo | El identificador en minúsculas | `.. _uc-03:`, `.. _adr-0020:` |
| Sección citada desde otro documento | Etiqueta del documento, guion y un nombre corto en inglés | `.. _standards-configuration-management-naming:` |

Las etiquetas están en minúsculas, en inglés y en *kebab-case*. **Solo se etiqueta lo que se cita**, además del documento. Sphinx exige que sean únicas en todo el proyecto: comprobado con el entorno fijado, una etiqueta repetida en dos documentos produce el aviso `duplicate label`, que con `-W` hace fallar la construcción. La etiqueta del documento es la que conserva su identidad cuando cambia la ruta (lección de Sphinx sobre páginas movidas, [análisis de Sphinx, §5](../knowledge-base/research/sphinx-analysis.md#5-identidad-persistente-y-páginas-movidas-39)).

## 6. Referencias

| Referencia | Forma | Regla |
|---|---|---|
| A un documento o una sección propios | `` :ref:`texto <etiqueta>` `` | Forma preferente: no depende de la ruta |
| A un documento por su ruta | `` :doc:`ruta` `` | Solo en índices y listas de navegación, donde la ruta es el dato |
| A un término | `` :term:`término` `` | Destino en el glosario (§12) |
| Externa | `` `texto <https://…>`__ `` | Enlace anónimo; la URL junto al texto |
| A un archivo del repositorio fuera de la raíz documental | Ruta literal entre comillas invertidas dobles | No se enlaza con una ruta relativa que dependa de la profundidad |

Comprobado con el entorno fijado: una referencia `:ref:` a una etiqueta inexistente produce el aviso `undefined label`, que con `-W` hace fallar la construcción. `nitpicky` se evalúa con la migración ([análisis de Sphinx, §4](../knowledge-base/research/sphinx-analysis.md#4-nitpicky-y-sus-excepciones-39)).

## 7. Listas

- Viñetas con `-`.
- Listas numeradas con números explícitos (`1.`) cuando otro texto cita el número (por ejemplo, los pasos del flujo básico de un caso de uso, que se citan como «paso 3» y que el verificador lee como lista numerada); `#.` en el resto.
- Las marcas que el verificador lee dentro de una lista (por ejemplo, `` `[estado: …]` `` en los flujos alternativos) se conservan con el mismo texto.
- Las listas de campos se reservan para los metadatos (§4) y las listas de definiciones para definir términos dentro de un documento que no son del glosario.

## 8. Tablas

| Caso | Forma |
|---|---|
| Catálogos y tablas que lee un verificador o un generador | `.. list-table::` con `:header-rows: 1` y `:widths:`: **una sola forma** para el lector RST |
| Tablas largas o con celdas de varias líneas | `.. list-table::` (directriz) |
| Tablas cortas de celdas breves | Tabla simple de docutils |
| Datos que ya tienen una fuente estructurada versionada | `.. csv-table::` con `:file:` sobre esa fuente; no se copian sus filas |

No se usan tablas de rejilla dibujadas a mano: son difíciles de mantener y de comparar en un *diff*.

## 9. Inclusiones

- `.. include::` solo para **presentar** un archivo cuya autoridad está en otro sitio sin duplicarla; es el patrón con el que el `doc/` de Sphinx presenta `CHANGES.rst`, `AUTHORS.rst` y otros archivos de la raíz ([análisis de Sphinx, §1](../knowledge-base/research/sphinx-analysis.md#1-árbol-doc-37)).
- `.. literalinclude::` para fragmentos de código o configuración, con `:lines:` o `:pyobject:`, en vez de copiarlos.
- No se incluye un texto normativo dentro de otro documento normativo: se cita por etiqueta.

## 10. Diagramas

| Clase | Directiva | Situación |
|---|---|---|
| Procesos, flujos, contexto, planificación | `.. mermaid::` | `sphinxcontrib-mermaid` 1.0.0 está en `uv.lock`; `mermaid_version = "11.4.1"` en `conf.py` |
| Modelos UML formales (clases, estados, secuencias) | PlantUML, herramienta preferente (instrucción 1.2.0, §87) | **Pendiente de cualificación**: `sphinxcontrib.plantuml` no está instalado en el entorno fijado (`ModuleNotFoundError`), y falta decidir entre generar en la construcción o versionar la salida con un control ([estrategia documental, §11](../engineering/documentation-strategy.md#11-recursos-gráficos-111-48)). Hasta entonces los modelos siguen en Mermaid |

La fuente del diagrama es editable y está en el documento o junto a él; nunca solo una imagen generada.

## 11. Plantillas

Las plantillas metodológicas ([`templates/`](templates/index.md)) muestran la estructura de un producto de trabajo **dentro de un bloque** `.. code-block:: rst`, de modo que sus etiquetas y sus campos de ejemplo no se convierten en etiquetas reales del proyecto (las etiquetas son globales, §5). Las plantillas de presentación de Sphinx (HTML con Jinja) irían en `_templates/` de la raíz documental; no se mezclan (§75).

## 12. Glosario

Un solo glosario, `glossary.rst` en la raíz documental, con la directiva `.. glossary::` y secciones por tipo de vocabulario; los documentos lo citan con `:term:`. Al migrar sustituye a `architecture/00-vocabulary.md`, que se convierte y no se copia ([estrategia documental, §12](../engineering/documentation-strategy.md#12-glosario-111-49)).

## 13. Navegación

- `toctree` con `:caption:` en el índice raíz, por bloques de lector ([estrategia documental, §13](../engineering/documentation-strategy.md#13-navegación-111-50)).
- Índices de área con `:maxdepth: 1` y la lista explícita de documentos; no se usa `:glob:` en índices nuevos, porque incluye documentos sin decidir su orden ni su lugar.
- `:hidden:` solo cuando la página presenta los documentos en su texto.
- Ningún documento fuera de todo `toctree`: la construcción con `-W` lo rechaza.

## 14. Contenido generado

Las secciones generadas se delimitan con comentarios RST:

```rst
.. functional-requirements:start

.. list-table::
   …

.. functional-requirements:end
```

Comprobado con docutils del entorno fijado: `.. functional-requirements:start` se analiza como comentario (nodo `comment`) y no aparece en el HTML. El contenido entre marcas lo escribe el generador (`--write`) y el verificador lo compara; nunca se edita a mano.

## 15. Contrato del estándar

| Elemento | Contenido |
|---|---|
| Propósito | El del §1: una forma por construcción, para que la conversión preserve contenido y relaciones y un lector RST pueda comprobarlo |
| Alcance | §2 |
| Autoridad | Lo aprueba el Responsable; lo aplica quien escribe o convierte un documento a RST y quien escribe el lector RST del verificador |
| Elementos sujetos | Documentos propios en RST, sus etiquetas, sus metadatos y las secciones generadas |
| Excepciones | §2 |
| Relaciones | [Estrategia documental](../engineering/documentation-strategy.md) (dirección, condiciones y transición); [gestión de configuración](configuration-management.md) (metadatos por familia, nombres, N9); [plantillas metodológicas](templates/index.md); [modelo de verificación](../quality/verification-model.md) |
| Procedimiento de aplicación | La transición de ocho pasos de la [estrategia documental, §18](../engineering/documentation-strategy.md#18-transición-en-ocho-pasos-120-92); un documento se convierte entero, en un commit de formato separado de cualquier movimiento |
| Mecanismos de verificación | §16 |
| Evidencia | Construcción con `-W` y salidas del verificador con los dos lectores sobre el mismo contenido |
| Condiciones de revisión | Al cualificar PlantUML; al escribir el lector RST; al convertir el primer área piloto |

## 16. Condiciones y verificación

Mientras `source_suffix` de `conf.py` solo admita `.md`, la construcción no lee ningún `.rst`: las comprobaciones que dependen de ella son candidatas hasta que la configuración admita RST.

| Condición | Criterio de cumplimiento | Verificación | Mecanismo |
|---|---|---|---|
| R1. Encabezados con la forma del §3 | Un solo título con `=` encima y debajo; secciones `-`; subsecciones `~` | Automática (candidata) | Lector RST del verificador; docutils ya rechaza los niveles incoherentes en la construcción |
| R2. Metadatos como lista de campos tras el título | El árbol de docutils tiene `docinfo` con `Responsabilidad` y `Estado` según la familia | Automática (candidata) | Lector RST sobre el árbol de docutils |
| R3. Etiqueta de documento antes del título, estable | Existe; no cambia al mover el documento | Automática (candidata) para la existencia; revisión semántica para la estabilidad | Lector RST; comparación de etiquetas antes y después de un movimiento |
| R4. Etiquetas únicas y referencias resueltas | Sin avisos `duplicate label` ni `undefined label` | Automática (candidata) | Construcción con `-W` cuando admita `.rst` |
| R5. Referencias internas con `:ref:`; `:doc:` solo en navegación | — | Revisión semántica | — |
| R6. Catálogos y tablas leídas por herramientas en `list-table` | El lector encuentra las tablas en esa forma | Automática (candidata) | Lector RST |
| R7. Inclusiones solo para presentar o citar código | — | Revisión semántica | — |
| R8. Diagramas con fuente editable; UML formal en PlantUML cuando esté cualificado | — | Revisión semántica; la cualificación de PlantUML es una decisión pendiente | — |
| R9. Plantillas en bloques de código, sin etiquetas reales | — | Automática (candidata) por R4; revisión semántica | Construcción con `-W` |
| R10. Un solo glosario; términos citados con `:term:` | Un único `glossary`; sin términos sin destino | Automática (candidata) | Construcción con `-W` |
| R11. Ningún documento fuera de un `toctree`; sin `:glob:` en índices nuevos | — | Automática para los huérfanos (la construcción con `-W` ya falla); revisión semántica para `:glob:` | Construcción con `-W` (`test_a_document_outside_every_toctree_fails`) |
| R12. Contenido generado entre comentarios de marca, igual a su cálculo | El verificador no informa de diferencias | Automática (candidata) | Verificador con lector RST |
| R13. Las excepciones del §2 conservan su formato | — | Revisión semántica | — |

**Recuento:** 13 condiciones. Por clase (una condición mixta cuenta en cada clase que la verifica): automática 1 (R11), automática candidata 8 (R1, R2, R3, R4, R6, R9, R10, R12), revisión semántica 7 (R3, R5, R7, R8, R9, R11, R13), evidencia experimental 0, aprobación 0, externa 0.
