# Estrategia documental

- **Responsabilidad:** inventariar el sistema documental de ehangor, fijar la dirección hacia reStructuredText y las condiciones verificables de la transición, y evaluar una organización documental candidata, sin iniciar la conversión.
- **Estado:** propuesta normativa de la instrucción ehangor 1.1.0 (§46 a §50), 2026-11-27, completada en la 1.1.1 (§43 a §50 y §60 a §63) con la raíz objetivo `doc/` (§8 a §13) y la preparación de la reorganización (§14 a §16). **Ni la migración física ni la conversión masiva se han iniciado**: los documentos Markdown de `docs/source/` son la autoridad hasta que se cumplan las condiciones del §5 y del §16.

## 1. Inventario documental

Población: archivos versionados bajo `docs/source/` el 2026-11-27 (`git ls-files`).

| Formato | Archivos | Uso |
|---|---|---|
| Markdown (`.md`) | 207 | Toda la documentación propia y el material de referencia de terceros |
| JSON | 7 | Resultados en bruto de experimentos (excluidos de la construcción: `exclude_patterns = ["**/*.json"]`) |
| Texto (`.txt`) | 1 | Salida completa de las búsquedas de ausencia |
| Python | 1 | `conf.py` |
| reStructuredText | 0 | — |

| Área | Archivos | Responsabilidad | Autoridad principal |
|---|---|---|---|
| `knowledge-base/` | 70, de los cuales 59 son material de terceros en `references/` | Por qué trabajamos así; investigación | Fundamentos, metodología, investigación |
| `requirements/` | 51 | Qué debe hacer el producto | Catálogos de BR, BReq, UC, FR, SUP; trazabilidad |
| `architecture/` | 45 | Cómo está construido y cómo podría evolucionar | Partes 0 a 3 del diseño y 38 ADR |
| `project-management/` | 16 | Gobierno, planes, riesgos, sucesión | Gobierno, plan de continuidad |
| `quality/` | 14 | Experimentos, evidencia y modelo de verificación | Modelo de verificación |
| `analysis/` | 7 | Modelos de análisis | Contexto, actores, procesos, capacidades, dominio, comportamiento |
| `engineering/` | 6 | Caso de desarrollo, dependencias, procedimientos | Caso de desarrollo |
| `product/`, `business/` | 3 y 3 | Visión, hoja de ruta; objetivos y modelo de negocio | Visión, hoja de ruta, objetivos |

**Elementos del sistema documental:**

| Elemento | Situación |
|---|---|
| Índices | `index.md` raíz y uno por área, con `toctree` (algunos con `:glob:`) |
| Diagramas | 22 bloques Mermaid (cifra corregida en la 1.1.1; la 1.1.0 registró 26, y un recuento por bloque da 22; detalle en el §11), convertidos en directivas por un gancho `source-read` de `conf.py`; `mermaid_version = "11.4.1"` |
| Plantillas | No hay plantillas documentales separadas ([modelo de productos, §1](../knowledge-base/methodology/work-product-model.md#1-productos-metodológicos)) |
| Secciones generadas | 8 tablas entre marcas `<!-- nombre:start -->` y `<!-- nombre:end -->` en 6 documentos: `completeness-matrix`, `functional-requirements`, `traceability-matrix`, `uc-realization`, `platform-applicability`, `decision-register`, `e3-coverage`, `e3-dependencies` |
| Evidencia | `quality/experiments/` (Markdown con resultados en JSON o texto) |
| Verificadores | `check_requirements_model.py` y la construcción con `-W` ([modelo de verificación](../quality/verification-model.md)) |
| Dependencias de construcción | Sphinx 8.2.3, Furo 2025.9.25, MyST 4.0.1, sphinxcontrib-mermaid 1.0.0, fijadas en `uv.lock` (grupo `docs`) |
| Acoplamiento | `conf.py` usa `tools.documentation.anchors.github_anchor` como función de anclas de MyST: el sitio y el verificador calculan las anclas igual |
| Documentos huérfanos | 0: la construcción con `-W` falla con un documento fuera de todo `toctree` (prueba `test_a_document_outside_every_toctree_fails`) |
| Duplicaciones | Ninguna copia manual de las tablas generadas: el verificador falla si difieren |
| Contenido histórico | `project-management/succession/` (transición), planes de E1 y E2, resultados de T42 |

## 2. Lo que se preserva y lo que se adapta

| Mecanismo | Disposición | Motivo |
|---|---|---|
| Construcción con `-W --keep-going` | Preservar | Hace que cualquier aviso propio falle |
| Secciones generadas entre marcas | Preservar; adaptar las marcas a RST | Evitan autoridades duplicadas |
| `check_requirements_model.py` | Adaptar antes de convertir nada (§3) | Su lectura depende de Markdown |
| Anclas al estilo de GitHub | Sustituir por etiquetas explícitas en RST | Las anclas derivadas del título cambian al editar un título |
| Mermaid | Preservar donde el diagrama no es un modelo UML formal (§6) | — |
| Material de terceros en `references/` | Preservar en Markdown | No es documentación propia |

## 3. Dependencia de Markdown del verificador

`check_requirements_model.py` (42 funciones) lee Markdown en estos puntos, todos expresiones regulares sobre texto:

| Lectura | Forma Markdown | Equivalente RST necesario |
|---|---|---|
| Población de documentos | `rglob("*.md")`, `glob("uc-*.md")` | Sufijos `.md` y `.rst` durante la transición |
| Enlaces y anclas | Enlaces Markdown con ruta y ancla; títulos con almohadilla; anclas de GitHub | `:doc:`, `:ref:` y etiquetas `.. _id:` |
| Secciones | Encabezado `## título` | Título con subrayado |
| Pasos del flujo básico | Lista numerada `1. …` | `#.` o `1.` en RST |
| Flujos alternativos y de excepción | `- **A1. …**` con la marca `` `[estado: …]` `` | Una forma RST equivalente, con la misma marca |
| Catálogos | Filas de tabla `\| BR-NN \|` | `.. list-table::` o tablas de rejilla |
| Secciones generadas | Comentarios HTML `<!-- x:start -->` | Comentarios RST `.. x:start` |
| Bloques de código | Cercas de tres comillas invertidas | `.. code-block::` |

**Cambio necesario:** separar la lectura (un lector por formato que produzca el mismo modelo: documentos, secciones, tablas, listas, enlaces y etiquetas) de las comprobaciones, que no deben cambiar. Las pruebas actuales (71) se repetirían con documentos RST equivalentes, y la condición de aceptación sería que los dos lectores den las mismas poblaciones sobre el mismo contenido. **No se permite que una población vacía dé un resultado satisfactorio:** desde esta instrucción, el verificador rehúsa con código 2 si no encuentra especificaciones, lo que protege la transición frente a un lector que no reconozca ningún documento RST.

## 4. Dirección hacia reStructuredText

**Propuesta normativa:** la documentación canónica propia de ehangor se escribirá en reStructuredText con Sphinx. Motivos, por aspecto:

| Aspecto | Markdown con MyST (hoy) | reStructuredText (propuesta) |
|---|---|---|
| Navegación | `toctree` en bloques MyST | `toctree` nativo |
| Referencias cruzadas | Enlaces con anclas derivadas del título | Etiquetas explícitas y estables (`:ref:`), que no cambian al editar un título |
| Identificadores estables | Por convención en el texto | Etiqueta por artefacto (por ejemplo, `.. _uc-03:`) |
| Metadatos | Encabezado de viñetas | Campos o `.. meta::` con significado fijo |
| Plantillas | — | Directivas propias si se necesitan, con verificador |
| Diagramas | Mermaid por gancho | Mermaid y PlantUML como directivas |
| Verificación | Verificador propio sobre texto | El mismo verificador con lector RST; posibles gates de Thyrox (`check_rst_toctree.py`) |
| Construcción reproducible | Versiones fijadas | Igual |
| Mantenibilidad | Buena para prosa | Mejor para tablas largas y referencias |
| Consumo automatizado | Expresiones regulares | Árbol de docutils, sin expresiones regulares frágiles |

**No se convierten:** `README.md` y `LICENSE` (los usa GitHub), el material de terceros de `references/`, los formatos estructurados de evidencia (JSON, texto) y los recursos bibliográficos.

## 5. Condiciones para migrar y para retirar originales

**Antes de convertir cualquier documento:**

1. El verificador tiene un lector RST con pruebas que demuestran poblaciones idénticas a las del lector Markdown sobre contenido equivalente.
2. Existe un detector de entradas de `toctree` rotas y de documentos huérfanos que funcione con las dos sintaxis (la construcción con `-W` lo da hoy; `check_rst_toctree.py` de Thyrox es el candidato si se decide consumirlo).
3. Hay una tabla de correspondencia de anclas antiguas a etiquetas nuevas, para que ningún enlace quede roto.

**Antes de retirar un documento Markdown convertido:**

| Se preserva | Cómo se comprueba |
|---|---|
| Identificadores | Mismo conjunto de UC, BR, SUP, D, R, FR antes y después (salida del verificador) |
| Contenido | Diferencia textual revisada sin pérdidas |
| Estados | Misma matriz de completitud |
| Relaciones | Misma matriz de trazabilidad |
| Referencias | 0 enlaces rotos y construcción con `-W` |
| Criterios | Mismo número de criterios de aceptación (137) |
| Autoridades | Un solo documento canónico por artefacto |
| Evidencia | Enlaces a `quality/experiments/` resueltos |

Y además: las siete verificaciones pasan y el clon limpio también.

**Secuencia propuesta** (no iniciada): (1) lector RST y pruebas; (2) piloto en un área de bajo acoplamiento, `knowledge-base/methodology/`, sin catálogos que el verificador lea; (3) áreas sin secciones generadas; (4) `requirements/`, con las marcas convertidas. Cada paso se publica por separado y se puede revertir.

## 6. Sphinx, PlantUML y Mermaid

| Mecanismo | ehangor | `kaupamex-docs` | Thyrox |
|---|---|---|---|
| Sphinx y tema | 8.2.3 y Furo | 8.2.3 y Furo | Gates que cargan Sphinx (`check_rst_sintaxis.py`) |
| Formato | MyST | RST | RST (lo que verifica) |
| PlantUML | No | `sphinxcontrib.plantuml` más la extensión propia `plantuml_cached.py`, que sirve SVG prerenderizados sin Java; 897 directivas; una hoja de estilos `plantuml-styles.puml` versionada (no hay JAR en el repositorio) | — |
| Mermaid | 22 diagramas | No observado | — |
| Etiquetas y referencias | Anclas de GitHub | `autosectionlabel` y etiquetas | Gates de `:ref:` y `:doc:` |
| Referencias rotas y huérfanos | Construcción con `-W` | Gates de Thyrox | `check_rst_referencias.py`, `check_rst_toctree.py` |

**Criterio por responsabilidad del modelo:**

| Modelo | Mecanismo preferente |
|---|---|
| UML formal (clases, estados, secuencias, casos de uso) | PlantUML, como candidato preferente (instrucción 1.1.0, §49) |
| Flujos y procesos informales, contexto, gráficos de planificación | Mermaid |

**PlantUML queda pendiente de cualificación:** requiere decidir cómo se renderiza (Java y JAR en la construcción, o SVG prerenderizados como en la referencia) y cómo se fija su versión. Ningún diagrama Mermaid se sustituye por obligación estética.

## 7. Organización documental candidata (1.1.0)

Matriz de la 1.1.0, conservada como antecedente; la evaluación vigente con la raíz `doc/` está en el §9. **No se crea ningún directorio** en esta instrucción.

| Área candidata (§50) | Hoy | Disposición | Condición |
|---|---|---|---|
| Base cognitiva | `knowledge-base/` | Conservar | — |
| Normativa | No existe: gobierno y caso de desarrollo | Diferir | Que haya principios, estándares y procedimientos suficientes para separarlos del gobierno; evaluar en la fase 1.2.0 |
| Negocio | `business/` | Conservar | — |
| Producto | `product/` | Conservar | — |
| Análisis | `analysis/` | Conservar | — |
| Requisitos | `requirements/` | Conservar | — |
| Gestión del proyecto | `project-management/` | Conservar | — |
| Calidad | `quality/` | Conservar | — |
| Ingeniería | `engineering/` | Conservar | — |
| Arquitectura existente | `architecture/` (implementada y objetivo juntas, clasificadas por estado) | Conservar | Separar la arquitectura objetivo cuando se cualifique |
| Distribución | No existe: registro de dependencias, SUP-C12, SUP-C13 | Diferir | Decisión de canales (D-27) |
| Cumplimiento | No existe: `LICENSE`, manifiesto de ffmpeg, registro de dependencias | Diferir | Cualificación comercial de la build de ffmpeg (H-10) |
| Operaciones | No existe: procedimiento de actualización de yt-dlp en `engineering/` | Diferir | Que haya más de un procedimiento operativo |
| Incorporación | No existe: `README.md` y caso de desarrollo | Diferir | — |

Ninguna estructura se declara definitiva sin reconciliar antes las autoridades actuales.

## 8. Dirección documental aprobada (1.1.1, §43)

El Responsable fija en la 1.1.1 esta dirección. **Su aprobación no autoriza la migración general**: esta instrucción la cualifica.

| Elemento | Dirección | Estado en ehangor | Condición de adopción |
|---|---|---|---|
| Raíz documental | `doc/` | `docs/source/` | Inventario de dependencias (§14) y cambios del §16 |
| Directorio `source/` | No se conserva | Existe | Ídem |
| Sistema documental | Sphinx | Sphinx 8.2.3 | Ya cumplido |
| Formato canónico propio | reStructuredText | Markdown con MyST | Condiciones del §5 |
| Tema | Furo | Furo | Ya cumplido |
| Directorio generado | `doc/_build/` | `docs/build/` | Un solo directorio de salida para la orden, `.gitignore` y `exclude_patterns`; el análisis de Sphinx muestra el problema de tener dos ([§3](../knowledge-base/research/sphinx-analysis.md#3-construcción-y-raíces-40)) |
| Modelos UML formales | PlantUML preferente | Mermaid | Decidir renderizado y versión (§11) |
| Referencias | Etiquetas estables y referencias semánticas | Anclas derivadas del título | Tabla de correspondencia de anclas (§5) |
| Nombres | Estables, por responsabilidad | Ver [gestión de configuración](configuration-management.md#8-estándar-de-nombres-59) | Censo y disposición |
| Versiones documentales | Gestión de configuración | [Gestión de configuración](configuration-management.md) | Aprobación de esa propuesta |
| Plantillas | Metodológicas separadas de las de presentación | No hay ninguna de las dos | §10 |

## 9. Estructura candidata con raíz `doc/` (1.1.1, §44 a §46)

Cada área se juzga por contenido real, necesidad, autoridad y relaciones. **No se crea ningún directorio** ahora; `_build/` nunca se versiona y `_themes/` solo existiría con un tema propio.

| Área candidata | Responsabilidad (§45) | Contenido real hoy | Disposición | Condición |
|---|---|---|---|---|
| `knowledge-base/` | Conocimiento y fundamentos | `knowledge-base/` (77 archivos; 59 de terceros) | Crear al migrar | — |
| `standards/` | Normativa y convenciones | Disperso: caso de desarrollo, convenciones de código (ADR-0011), [gestión de configuración](configuration-management.md), modelo de verificación | `DEFER` | Reconciliar qué es normativa y qué es ingeniería; la referencia separa principio, estándar, procedimiento y restricción ([kaupamex, §13](../knowledge-base/research/kaupamex-analysis.md)). Prioridad de cualificación de esta etapa (§46) |
| `business/` | Negocio y valor | 3 archivos | Crear al migrar | — |
| `product/` | Identidad, visión, alcance, evolución | 3 archivos | Crear al migrar | — |
| `analysis/` | Problema y modelos | 7 archivos | Crear al migrar | — |
| `requirements/` | Requisitos y su ciclo de vida | 51 archivos | Crear al migrar, en el último paso (§16) | Lector RST del verificador |
| `project-management/` | Gobierno, planificación y continuidad | 18 archivos | Crear al migrar | — |
| `engineering/` | Prácticas y procedimientos de ingeniería | 9 archivos (con los dos creados en la 1.1.1) | Crear al migrar | Separar la normativa a `standards/` cuando se cualifique |
| `architecture/` | Arquitectura existente y conocimiento preservado | 45 archivos | Crear al migrar | — |
| `quality/` | Cualificación, pruebas y evidencia | 15 archivos | Crear al migrar | — |
| `distribution/` | Empaquetado y distribución | Ninguno propio | `DEFER` | Decisión de canales (D-27) |
| `compliance/` | Licencias y obligaciones **externas** | `LICENSE`, manifiesto de ffmpeg, registro de dependencias | `DEFER` | Cualificación comercial de la build de ffmpeg. **No** reúne el cumplimiento de instrucciones, que sigue en `project-management/compliance-matrix` |
| `operations/` | Operación y mantenimiento | Un procedimiento (actualizar yt-dlp) | `DEFER` | Más de un procedimiento operativo |
| `development/` | Guías para desarrolladores | `README.md` y caso de desarrollo | `DEFER` | — |
| `usage/`, `tutorial/`, `man/` | Uso, aprendizaje, referencia de órdenes | Ninguno: la CLI existe pero no hay guía aprobada | `NOT_APPLICABLE` en esta etapa | No se escriben tutoriales ni manuales de capacidades no aprobadas (§46) |
| `changes/` | Historial de versiones **del producto** | Ninguno: no hay publicaciones | `NOT_APPLICABLE` | Primera publicación. Las versiones de instrucciones **no** son versiones del producto |
| `glossary.rst` | Navegación del vocabulario | `architecture/00-vocabulary.md` | Ver §12 | — |
| `authors.rst`, `faq.rst`, `support.rst` | — | Ninguno | `NOT_APPLICABLE` | Sin contenido real |
| `conf.py`, `Makefile`, `make.bat`, `index.rst` | Configuración y entrada | `conf.py` e `index.md` | `conf.py` e índice: mover. `Makefile` y `make.bat`: `NOT_APPLICABLE` | La construcción sigue por `uv` y `run_checks.py`; no se añaden órdenes paralelas |
| `_static/`, `_templates/`, `_themes/` | Presentación | Ninguno | Solo si hacen falta | — |

**Prioridad de la etapa (§46):** cualificar base cognitiva, normativa, negocio, producto, análisis, requisitos, gestión y calidad. Ingeniería, arquitectura, operaciones y distribución se **preservan** como están.

## 10. Plantillas (1.1.1, §47)

| Tipo | Ubicación objetivo | Contenido | Hoy |
|---|---|---|---|
| Presentación | `doc/_templates/` | Plantillas Jinja o HTML de Sphinx | Ninguna |
| Metodológicas | `doc/standards/templates/` | Estructura de requisitos, casos de uso, reglas, decisiones, hallazgos, riesgos, evidencias | Ninguna separada: la estructura del UC la fija ADR-0014 y la de cada catálogo, su propio documento |

No se mezclan las dos. Una plantilla metodológica solo se crea con un verificador que la compruebe o un artefacto real que la use; la referencia muestra el riesgo de plantillas duplicadas (dos de ADR en dos áreas, [kaupamex](../knowledge-base/research/kaupamex-analysis.md)).

## 11. Recursos gráficos (1.1.1, §48)

**Inventario:** 22 bloques Mermaid en 10 documentos; ninguna imagen ni fuente PlantUML.

| Clase | Diagramas actuales | Tipo Mermaid | Ubicación objetivo |
|---|---|---|---|
| Recursos de presentación | Ninguno | — | `doc/_static/` |
| Imágenes documentales | Ninguna | — | Junto al documento que las usa |
| Diagramas de análisis | Contexto, procesos, dominio | `flowchart`, `flowchart`, `classDiagram` | En su documento; el dominio es **modelo UML** |
| Modelos UML | Dominio; clases, estados y secuencias de la arquitectura (`01-…`, `02-…`); estados de requisitos | `classDiagram` (2), `stateDiagram-v2` (2), `sequenceDiagram` (5), `erDiagram` (1) | Candidatos a PlantUML, con la fuente editable junto al documento |
| Diagramas de procesos | Procesos de negocio, validación, plan de E3, modelo de UC, análisis de causas | `flowchart` (5), `ishikawa-beta` (1) | Mermaid |
| Arquitectura existente | `01-…` y `03-…` | `graph` (2), `flowchart` (3) | Mermaid, preservados |
| Artefactos generados | Ninguno versionado | — | Generados en la construcción |

Ningún diagrama se mueve a `_static/` por ser un diagrama: un modelo conserva su fuente editable en su documento, su autoridad y sus relaciones. **Sustitución por PlantUML:** solo para los 10 modelos UML formales, uno a uno, cuando se decida entre generar en la construcción (exige Java y el JAR en cada entorno) o versionar la salida con una regla que la regenere desde la fuente, como hace Sphinx con su único `.puml` ([análisis de Sphinx, §8](../knowledge-base/research/sphinx-analysis.md#8-gráficos-plantillas-y-presentación-39)).

## 12. Glosario (1.1.1, §49)

**Autoridad actual:** `architecture/00-vocabulary.md`, declarado diccionario canónico (una palabra por concepto). El [modelo conceptual](../analysis/domain-model.md) remite a él y no define de nuevo. Las 22 entradas de `references/clean-code-guidelines/glossary/` son material de terceros y no forman parte del vocabulario propio.

| Vocabulario | Dónde está hoy |
|---|---|
| Metodológico | [Modelo de productos de trabajo](../knowledge-base/methodology/work-product-model.md), [relaciones](../knowledge-base/traceability/semantic-relations.md), §4 del vocabulario («Conceptos del proceso») |
| Del negocio | [Objetivos y modelo de negocio](../business/index.md) |
| Del dominio | §1 del vocabulario |
| De la solución | §2 y §3 del vocabulario (ejecución y estructura) |
| Técnico | §5 a §7 del vocabulario (verbos de datos, forma, terceros) |

**Propuesta:** al migrar, `doc/glossary.rst` **sustituye** al vocabulario con la directiva `glossary` (una entrada por término, en secciones por tipo de vocabulario) y los documentos lo citan con `:term:`. No conviven dos glosarios: el vocabulario se convierte, no se copia. El glosario nombra y define; el modelo conceptual sigue siendo quien relaciona los conceptos.

## 13. Navegación (1.1.1, §50)

Navegación candidata por necesidad del lector, no por carpeta: cinco `toctree` con título en `doc/index.rst`.

| Bloque | Documentos de entrada |
|---|---|
| Fundamentos y normativa | Base de conocimiento; normativa cuando exista |
| Negocio y producto | Negocio; visión y hoja de ruta |
| Análisis y requisitos | Análisis; requisitos; trazabilidad |
| Gestión del proyecto | Gobierno, planes, cumplimiento, continuidad, sucesión |
| Ingeniería y calidad | Ingeniería, arquitectura, calidad |
| Referencias | Glosario, material de terceros, inventario de referencias |

**Criterios de documento no navegable:** (1) fuera de todo `toctree` (la construcción con `-W` ya falla); (2) solo alcanzable con `:hidden:` o `:glob:` sin estar enlazado desde ningún documento; (3) material de terceros sin entrada en el índice de referencias. El (1) ya es ejecutable; el (2) y el (3) se comprobarían con el detector de `toctree` del §5.

## 14. Dependencias de rutas (1.1.1, §60)

Búsqueda de `docs/`, `docs/source`, `docs/build` y referencias a `.md` en todos los archivos versionados fuera de `docs/` y en los documentos, el 2026-11-27. No hay CI ni `Makefile` en el repositorio; los ganchos (`.githooks/`, `tools/repository/git_hooks.py`) no dependen de rutas documentales.

| Origen | Dependencia | Efecto de pasar a `doc/` sin `source/` |
|---|---|---|
| `tools/verification/run_checks.py` | `DOCS_COMMAND` construye `DOCUMENTATION_ROOT` (`tools/documentation/layout.py`, hoy `docs/source`) en `docs/build/html` (1.2.0) | Cambiar la constante y la salida |
| `docs/source/conf.py` | La raíz del repositorio es la carpeta con `pyproject.toml` más cercana, sin suponer la profundidad (1.2.0); `source_suffix` solo `.md`; `exclude_patterns` | Añadir `.rst`; excluir `_build` |
| `tools/requirements/check_requirements_model.py` y `tools/governance/check_compliance.py` | Rutas relativas a `DOCUMENTATION_ROOT` y opción `--documentation-root` (1.2.0; en `cf43cf5`, 18 constantes `Path("docs/source/…")`); `rglob("*.md")` y `glob("uc-*.md")` | Sufijos (§15) |
| `tests/tools/requirements/test_check_requirements_model.py` | 49 apariciones de `docs/source` en los datos de prueba; las pruebas de raíz documental construyen el mismo modelo bajo `doc` | Cambiar junto con el verificador |
| `tests/documentation/test_documentation_build.py` | Copia `conf.py` a la raíz documental de una carpeta temporal; construye también bajo `doc` | Ninguno: sigue la constante |
| `tools/research/reference_inventory.py` | Ejemplo de uso con `docs/source/…` en el docstring | Actualizar el ejemplo |
| `tools/research/predecessor_disposition.py` | Tabla de correspondencia del predecesor (`doc/…` → `docs/source/…`) y salida en `docs/source/…` | **No cambiar**: es la evidencia de una disposición histórica. El predecesor ya usaba `doc/` |
| `scripts/windows/validation_campaign.ps1` | Comentario con la ruta del documento de la campaña | Actualizar el comentario |
| `pyproject.toml` | `extend-exclude` de Ruff: `docs/build`, `docs/source/**/*.md` | Cambiar las dos |
| `.gitignore` | `/docs/build/` | `/doc/_build/` |
| `README.md` | 13 enlaces a `docs/source/…` (índice general, 9 índices de área y 3 documentos) y la orden de construcción | Cambiar |
| `third_party/ffmpeg/SOURCE.md` | Enlaces a ADR-0018 y ADR-0038 con `../../docs/source/…` | Cambiar |
| Documentos de `docs/source/` | 16 documentos citan la ruta `docs/source` en el texto (ejemplos, evidencias, órdenes); 1 enlace relativo sale de `docs/source` hacia `scripts/`; 2 enlaces absolutos a GitHub apuntan a `third_party/ffmpeg` | Los del texto, según sean vigentes o históricos (§16); el enlace relativo cambia de profundidad |
| Enlaces internos | 1 168 enlaces a `.md` entre documentos | Siguen válidos si se mueve el árbol entero sin cambiar rutas relativas; cambian al convertir a RST |
| Evidencia | Resultados JSON en `quality/experiments/`, excluidos de la construcción | Se mueven con su documento |

La disposición de cada documento está en la [matriz de disposición documental](document-disposition.md).

## 15. Compatibilidad de los verificadores (1.1.1, §63)

| Mecanismo | Depende de | Debe cambiar antes de adoptar RST en exclusiva |
|---|---|---|
| `check_requirements_model.py` | Markdown (enlaces, encabezados `##`, tablas con barras, listas, marcas en comentarios HTML), rutas fijas (18 constantes), identificadores por expresión regular, anclas de GitHub (`github_anchor`) | Un lector por formato que produzca el mismo modelo, y rutas desde una sola raíz configurable (§3) |
| `run_checks.py` | Las dos rutas de construcción | Solo las rutas |
| `test_check_requirements_model.py` | Documentos Markdown de prueba en `docs/source/` | Repetir cada prueba con su documento RST equivalente; las mismas poblaciones con los dos lectores |
| `test_documentation_build.py` | `conf.py` en `docs/source/`; documentos `.md`; MyST | Ruta, profundidad de `conf.py` y casos RST |
| `conf.py` | MyST y `myst_heading_slug_func` del verificador | Mantener MyST mientras haya Markdown (terceros, transición); etiquetas en RST |

**No se retira ningún Markdown** hasta demostrar, con las salidas del verificador, que se conservan identificadores, estados, relaciones, criterios y enlaces (§5).

## 16. Separación de cambios (1.1.1, §62)

Seis clases de cambio, cada una en commits propios y verificables por separado, en este orden:

| Orden | Clase | Contenido | Verificación independiente |
|---|---|---|---|
| 1 | Corrección de mecanismos | Raíz configurable en el verificador, `conf.py` sin profundidad fija, lector RST con pruebas | Las 7 verificaciones sin mover nada |
| 2 | Reorganización física | `git mv docs/source doc` y las rutas del §14 | Mismas poblaciones del verificador antes y después; construcción con `-W`; diferencia solo de renombrados |
| 3 | Cambios de formato | Conversión a RST por áreas (§5) | Poblaciones idénticas por área |
| 4 | Reconciliación semántica | Mover contenido entre áreas (`standards/`), fusionar o dividir | Matriz de disposición y trazabilidad |
| 5 | Navegación | Índices y `toctree` del §13 | Construcción con `-W`; 0 huérfanos |
| 6 | Retirada de autoridades anteriores | Borrar el Markdown convertido; renombrar registros (`final-report.md`) | Condiciones del §5 |

Mezclar 2 y 3 en un commit impediría comprobar que el movimiento no perdió contenido: `git` deja de reconocer el renombrado cuando el contenido cambia a la vez.
