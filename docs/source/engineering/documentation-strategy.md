# Estrategia documental

- **Responsabilidad:** inventariar el sistema documental de ehangor, fijar la dirección hacia reStructuredText y las condiciones verificables de la transición, y evaluar una organización documental candidata, sin iniciar la conversión.
- **Estado:** propuesta normativa de la instrucción ehangor 1.1.0 (§46 a §50), 2026-11-27. **La conversión masiva no se ha iniciado** y no está autorizada: los documentos Markdown vigentes son la autoridad hasta que se cumplan las condiciones del §5.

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
| Diagramas | 26 bloques Mermaid, convertidos en directivas por un gancho `source-read` de `conf.py`; `mermaid_version = "11.4.1"` |
| Plantillas | No hay plantillas documentales separadas ([modelo de productos, §1](../knowledge-base/methodology/work-product-model.md#1-productos-metodológicos)) |
| Secciones generadas | 8 tablas entre marcas `<!-- nombre:start -->` y `<!-- nombre:end -->` en 6 documentos: `completeness-matrix`, `functional-requirements`, `traceability-matrix`, `uc-realization`, `platform-applicability`, `decision-register`, `e3-coverage`, `e3-dependencies` |
| Evidencia | `quality/experiments/` (Markdown con resultados en JSON o texto) |
| Verificadores | `check_requirements_model.py` y la construcción con `-W` ([modelo de verificación](../quality/verification-model.md)) |
| Dependencias de construcción | Sphinx 8.2.3, Furo 2025.9.25, MyST 4.0.1, sphinxcontrib-mermaid 1.0.0, fijadas en `uv.lock` (grupo `docs`) |
| Acoplamiento | `conf.py` usa `scripts.check_requirements_model.github_anchor` como función de anclas de MyST: el sitio y el verificador calculan las anclas igual |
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
| Mermaid | 26 diagramas | No observado | — |
| Etiquetas y referencias | Anclas de GitHub | `autosectionlabel` y etiquetas | Gates de `:ref:` y `:doc:` |
| Referencias rotas y huérfanos | Construcción con `-W` | Gates de Thyrox | `check_rst_referencias.py`, `check_rst_toctree.py` |

**Criterio por responsabilidad del modelo:**

| Modelo | Mecanismo preferente |
|---|---|
| UML formal (clases, estados, secuencias, casos de uso) | PlantUML, como candidato preferente (instrucción 1.1.0, §49) |
| Flujos y procesos informales, contexto, gráficos de planificación | Mermaid |

**PlantUML queda pendiente de cualificación:** requiere decidir cómo se renderiza (Java y JAR en la construcción, o SVG prerenderizados como en la referencia) y cómo se fija su versión. Ningún diagrama Mermaid se sustituye por obligación estética.

## 7. Organización documental candidata

Matriz de disposición para una futura reorganización. **No se crea ningún directorio** en esta instrucción.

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
