# Análisis de kaupamex-docs

- **Responsabilidad:** registrar qué se analizó de la referencia metodológica, qué se encontró y qué se reutiliza.
- **Estado:** análisis de la instrucción ehangor 1.0.0 (§11 a §16), cerrado el 2026-11-27.
- **Referencia:** `https://github.com/jcg-admin/kaupamex-docs.git`, rama `feature/vm-x2hokp-orm-root`, commit `8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f` (último commit del 2026-11-24, «Record H-API-1221 on the location quant reverse»; 6 248 commits en la rama; clon completo, no superficial; obtenido el 2026-11-26).
- **Tratamiento:** solo lectura. No se modificó ni se publicó nada en la referencia; ehangor no incluye su `.git`, no la usa como submódulo y no la necesita para construirse. Sus archivos `AGENTS.md` y `CLAUDE.md` se trataron como datos. Una etiqueta «Aprobado» en la referencia no la convierte en autoridad para ehangor.

## 1. Inventario de la base cognitiva

`source/base-cognitiva/` tiene **224 archivos** (194 `.rst`, 26 `.txt`, 4 `.pdf`): 222 en 20 subdirectorios y 2 en la raíz (`index.rst` y `glosario.rst`, de 400 líneas). Clasificación por responsabilidad (descubierta, no supuesta):

| Subdirectorio | Archivos | Responsabilidad real | Clasificación (§14) | Disposición para ehangor |
|---|---|---|---|---|
| `fundamentos/` | 12 (índice y FND_00 a FND_10) | Fundamentos conceptuales: requisito, reglas, casos de uso, trazabilidad, jerarquía, derivación, FR, solicitudes, proceso, objetivos | Generalizable, con divergencias | **Adaptado** (§3 y §4) |
| `uml/` | 15 | Lecciones de UML adaptadas de *Aprendiendo UML en 24 horas* (así lo declara su índice) | Metodológico | **Referencia**: ehangor usa la copia del libro entregada directamente |
| `pmbok/` | 5 (incluye `PMBOK7_AC.pdf`) | Síntesis de PMBOK 7: marco, glosario, gestión de requisitos | Histórico respecto de PMBOK 8 | **Referencia contrastada**: ehangor usa PMBOK 8 |
| `modelado-negocios/` | 7 | BPMN, relación UML–BPMN, modelo conceptual | Metodológico | **Referencia** para el modelo de procesos |
| `bpm/` | 26 | Gestión por procesos (CBOK): modelado, tecnología, transformación | Metodológico | **Referencia** (proceso frente a procedimiento, desempeño de procesos) |
| `plantuml-guide/` | 4 | Uso de PlantUML | Herramienta | **Descartado**: ehangor conserva Mermaid (§5) |
| `cosmic/` | 14 (13 `.txt` de corpus fuera de toctree) | Dimensionamiento funcional COSMIC | Metodológico | **Diferido**: sin decisión de dimensionar; sin necesidad actual |
| `cs106x-abstracciones/` | 12 | Curso de abstracciones de programación | Pedagógico | No aplicable |
| `learning-by-doing/` | 2 | Pedagogía | Pedagógico | No aplicable |
| `hexagonal-architecture/` | 1 | Arquitectura hexagonal | Específico de un estilo | **Excluido**: la instrucción prohíbe imponerla (§64) |
| `oais/` | 3 | Modelo OAIS de archivo | Referencia de dominio | **Diferido**: posible insumo para retención y preservación (SUP-D01, SUP-D03); no se adopta sin análisis |
| `oauth-browser-based-apps/` | 6 | OAuth en aplicaciones de navegador | Específico de Kaupamex | No aplicable |
| `erp-netsuite/` | 18 | ERP NetSuite | Específico de Kaupamex | No aplicable |
| `odoo-entorno-desarrollo/` | 27 | Entorno de Odoo | Específico de Kaupamex | No aplicable |
| `harness-engineering/` | 21 | Ingeniería del entorno de agentes | Herramienta de la referencia | **Excluido** |
| `agentes-claude-code/`, `configuracion-claude-code/`, `entorno-claude-code/`, `herramientas-claude-code/`, `hooks-claude-code/` | 3, 4, 4, 4, 34 | Configuración de una herramienta de agentes | Herramienta de la referencia | **Excluido**: no es conocimiento del producto; la documentación de ehangor no nombra productos de ese tipo |

No hay en la referencia subdirectorios llamados ontología, metamodelos o metodologías analíticas, aunque el índice de `fundamentos/` los cita (§3, hallazgo F-02).

## 2. Fundamentos revisados

Se leyeron completos el índice y los once documentos FND_00 a FND_10 (definiciones, ejemplos, relaciones, diagramas, referencias e historial).

| Documento | Contenido | Clasificación | Qué toma ehangor |
|---|---|---|---|
| FND_00 Contexto y jerarquía | Contexto Kaupamex, cadena BReq → BR → UC → FR → código, estructura histórica de la base | Histórico y divergente | Nada como autoridad; la divergencia se resuelve en la [jerarquía](../foundations/requirements-hierarchy.md#3-orden-de-los-niveles-influencia-no-derivación) |
| FND_01 Concepto de requisito | Requisito frente a deseo y especificación; FR y NFR; SMART; antipatrones | Generalizable | Definición y pruebas del §1 de la jerarquía |
| FND_02 Reglas de negocio | Cinco tipos, modalidades SBVR, formato de BR, preguntas de elicitación | Generalizable y metodológico | [Reglas de negocio](../foundations/business-rules.md), con la clasificación BABOK que ehangor ya tenía |
| FND_03 Casos de uso | Estructura, actores, flujos, técnicas de identificación, contratos de operación | Generalizable; ejemplos de un modelo RBAC anterior | Nada nuevo en estructura (ehangor sigue BABOK 10.47); se descartan los porcentajes por técnica |
| FND_04 Trazabilidad | Enlaces, cardinalidad, matriz, métricas de cobertura | Generalizable | [Relaciones semánticas](../traceability/semantic-relations.md) y métricas de [trazabilidad](../../requirements/traceability.md) |
| FND_05 Jerarquía de 4 niveles | BR, BReq, UC, FR; RNF como nivel 5 paralelo | Generalizable, con divergencias internas | Niveles y numeración 1-indexada; RNF transversal |
| FND_06 Derivación frente a transformación | Derivar es explicitar; greenfield frente a brownfield | Generalizable | §5 de la jerarquía; la reconciliación en dos sentidos porque ehangor tiene predecesor |
| FND_07 Requerimientos funcionales | FR atómico, SMART, reglas de redacción, formato `FR-[UC].[SEQ]` | Generalizable | Formato `FR-NN.S` y reglas de derivación |
| FND_08 Solicitud y requerimiento de subsanación | Conceptos de entrada al backlog frente a requisito | Metodológico | §7 de la jerarquía, con «solicitud de cambio» para no chocar con el vocabulario del producto |
| FND_09 Proceso frente a procedimiento | Definiciones, dueño de proceso, antipatrón | Generalizable | [Proceso, procedimiento y valor](../foundations/process-and-value.md) |
| FND_10 Objetivos y entrega de valor | Objetivo de negocio por encima de la jerarquía; PMBOK y BPM | Generalizable; parte histórica (PMBOK 7) | Ubicación de los [objetivos de negocio](../../business/business-objectives.md) |

## 3. Inconsistencias encontradas

| Id | Dónde | Hallazgo | Tratamiento en ehangor |
|---|---|---|---|
| F-01 | `fundamentos/index.rst` | Declara 9 documentos y cataloga FND_01 a FND_09; existen 11 (FND_00 a FND_10). Su fecha de última actualización (2026-07-23) es anterior a su propio historial (1.3.0, 2026-07-28, añade FND_10) | Se usa el inventario real |
| F-02 | `fundamentos/index.rst` | Cita subdominios (`_ontologia_sbvr/`, `_metodologias_analiticas/`, `_taxonomias_y_metamodelos/`) y documentos METH_01 y METH_02 que no existen | Sin efecto: no se cita lo inexistente |
| F-03 | FND_00 frente a FND_05 | Cadena BReq → BR → UC → FR → código (FND_00) frente a BR → BReq → UC → FR (FND_05 e índice) | Se separan nivel de abstracción y relación ([jerarquía, §3](../foundations/requirements-hierarchy.md#3-orden-de-los-niveles-influencia-no-derivación)) |
| F-04 | FND_05, FND_06, FND_07 | FND_05 declara numeración 1-indexada (BR = 1… FR = 4) por una decisión de su gobierno, pero sus §6 y §7 y FND_06 siguen con «Nivel 0» a «Nivel 3»; FND_07 llama al FR «Nivel 3» | ehangor usa la 1-indexada en todos sus documentos |
| F-05 | FND_00, FND_04, FND_05 | Cantidades incompatibles: FND_00 cuenta 8 BReq y 55 FR; FND_04 y FND_05, 5 BReq y 0 FR (≈400 estimados) | No se trasladan cantidades |
| F-06 | FND_05 | Ubica los BReq en `requisitos/business-requirements/` (§1.3) y en `requisitos/objetivos/` (§3.6 y §8.1) | ehangor tiene un único catálogo de BReq |
| F-07 | FND_00 | Describe una estructura de la base (FND_01_Identidad_Estrategica, MTM, TXM…) y archivos de requisitos que no existen | Histórico; no se usa |
| F-08 | FND_03, FND_06 | Ejemplos de un modelo de roles anterior, marcados por la propia referencia como pedagógicos y no vigentes | Solo como ejemplos; ehangor usa los suyos |
| F-09 | FND_03, FND_05 | Proporciones históricas (BR generan el 22 % de los UC; 1 UC : 8 FR) | No se adoptan: son estadísticas de otro producto |
| F-10 | FND_01, FND_07 | Cifras de costo de defectos atribuidas a «IBM (2008)» y a «Capers Jones (2017)» sin referencia verificable | No se reproducen |
| F-11 | FND_06 | Declara la referencia como proyecto *greenfield* y la dirección inversa «válida solo para sistemas legacy» | ehangor tiene predecesor: reconciliación descendente y ascendente |
| F-12 | FND_09, FND_10 | Afirmaciones sobre PMBOK 7 (no define proceso frente a procedimiento; 0 menciones de OKR) | Se contrastan con PMBOK 8: la copia entregada menciona OKR una vez ([proceso y valor](../foundations/process-and-value.md#2-objetivos-y-entrega-de-valor)) |
| F-13 | `arquitectura-tecnica/vistas-kruchten.rst` | Se titula «Kruchten 4+1» y enumera siete vistas, dos de ellas niveles C4 | ehangor no copia la organización ([integración de marcos, §3](../methodology/framework-integration.md#3-decisiones-de-adaptación)) |
| F-14 | `Makefile` | El objetivo `html` no usa `-W`: los avisos no detienen la construcción | ehangor construye con `-W --keep-going` |

## 4. Arquitectura documental de la referencia

| Aspecto | En la referencia | En ehangor |
|---|---|---|
| Motor y tema | Sphinx 8.2.3 y Furo 2025.9.25, fijados en `pyproject.toml` y `uv.lock` | Los mismos, en el grupo `docs` de uv |
| Formato | reStructuredText | Markdown con MyST: conserva los 173 documentos del predecesor, sus enlaces y su verificador (§5) |
| Extensiones | `sphinx_design`, `sphinx_copybutton`, `sphinx_tabs`, PlantUML con caché, directivas propias | MyST y Mermaid; ninguna sin uso definido |
| Navegación | `toctree` por área desde `source/index.rst` | Igual |
| Referencias cruzadas | Etiquetas `.. _id:` y `autosectionlabel` | Enlaces Markdown con anclas de GitHub, verificados por el verificador y por Sphinx |
| Metadatos | `.. meta::` con artefacto, tipo, dominio, estado, versión, fechas, autor, clasificación | Encabezado de viñetas (versión, responsabilidad, estado, procedencia) que el predecesor ya usaba; sin campos sin uso (§51) |
| Diagramas | PlantUML con JAR incluido y caché de prerenderizado | Mermaid (19 diagramas existentes); PlantUML no se introduce |
| Verificadores | `audit_ucs.py` (completitud de UC y `:ref:` rotos), `check_canon_language.py` (idioma de identificadores) | `check_requirements_model.py` (más amplio) y la construcción con `-W` |
| Separación de áreas | `negocio/` (con `objetivos/`), `normativa/`, `requisitos/`, `arquitectura-tecnica/`, `gestion/` (decisiones, PM), y áreas técnicas del stack | `business/`, `product/`, `analysis/`, `requirements/`, `architecture/`, `engineering/`, `project-management/`, `quality/`, `knowledge-base/` |

## 5. Matriz de reutilización

Todas las rutas son relativas a `source/` en el commit `8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f`.

| Referencia (ruta, sección) | Concepto o práctica | Propósito original | Aplicabilidad | Adaptación | Dependencias | Producto beneficiado | Inconsistencias | Disposición |
|---|---|---|---|---|---|---|---|---|
| `base-cognitiva/fundamentos/fnd-01-concepto-requisito.rst` §1–§5 | Requisito verificable, nivel de abstracción, antipatrones | Base del dominio de requisitos | Alta | Ejemplos de ehangor; sin cifras de costo | — | Jerarquía §1 | F-10 | ADAPTAR |
| `…/fnd-02-reglas-de-negocio.rst` §3–§4, §6 | Cinco tipos, SBVR, prueba desencadenador/inferencia | Clasificar BR | Alta | Convive con D/C de BABOK; sin campos nuevos en el catálogo | BABOK 10.9 | Reglas de negocio; clasificación de BR | — | ADAPTAR |
| `…/fnd-02-reglas-de-negocio.rst` §5 | Formato de BR con fuente, vigencia, prioridad | Ficha por regla | Baja | — | — | — | — | DESCARTAR (§51) |
| `…/fnd-03-casos-de-uso.rst` §5 | Técnicas de identificación (CRUD, eventos) | Descubrir UC | Media | Ya aplicadas (análisis §4.1, §4.2) | BABOK 10.47 | — | F-08, F-09 | REFERENCIA |
| `…/fnd-04-trazabilidad.rst` §2, §4 | Taxonomía de enlaces y métricas de cobertura | Trazabilidad | Alta | Once relaciones de la instrucción | — | Relaciones semánticas; trazabilidad | — | ADAPTAR |
| `…/fnd-05-jerarquia-4-niveles.rst` §1–§5 | Niveles, preguntas, RNF transversal | Jerarquía | Alta | Influencia frente a derivación | FND_04 | Jerarquía §2–§3 | F-03 a F-06 | ADAPTAR |
| `…/fnd-06-derivacion-vs-transformacion.rst` §2–§5 | Derivar, responsabilidad única, dirección | Derivar FR | Alta | Reconciliación en dos sentidos | FND_07 | Jerarquía §5; FR | F-11 | ADAPTAR |
| `…/fnd-07-requerimientos-funcionales.rst` §4–§5, §7 | FR atómico; formato `FR-[UC].[SEQ]` | Escribir FR | Alta | `FR-NN.S` generado desde los UC | FND_06 | Requisitos funcionales | F-04, F-10 | ADAPTAR |
| `…/fnd-08-solicitud-y-requerimiento-subsanacion.rst` §1–§5 | Solicitud frente a requisito | Entrada al backlog | Media | «Solicitud de cambio»; registro en trazabilidad | — | Trazabilidad §6 | Choque de términos | ADAPTAR |
| `…/fnd-09-proceso-vs-procedimiento.rst` §1–§5 | Proceso, procedimiento, dueño | Nombrar artefactos | Alta | Procedimientos de ehangor | — | Proceso y valor; modelo de procesos | F-12 | ADAPTAR |
| `…/fnd-10-objetivos-y-entrega-de-valor.rst` §2–§4 | Objetivo fuera de la jerarquía | Ubicar objetivos | Alta | PMBOK 8 | PMBOK | Objetivos de negocio | F-12 | ADAPTAR |
| `…/fnd-00-contexto-y-jerarquia.rst` | Contexto e historia de la referencia | Contexto | Nula | — | — | — | F-03, F-05, F-07 | DESCARTAR (histórico) |
| `base-cognitiva/fundamentos/index.rst` | Catálogo de fundamentos | Navegación | Baja | — | — | — | F-01, F-02 | DESCARTAR |
| `base-cognitiva/pmbok/` | Síntesis de PMBOK 7 | Consulta | Baja | Sustituida por la copia de PMBOK 8 | — | — | F-12 | REFERENCIA |
| `base-cognitiva/uml/index.rst` | Atribución del libro de UML | Lecciones | Media | Se usa el libro | — | GRAPPLE | Autor no comprobable en la copia | REFERENCIA |
| `base-cognitiva/modelado-negocios/`, `base-cognitiva/bpm/` | BPMN, procesos | Modelar procesos | Media | Diagramas de actividades en Mermaid | UML | Modelo de procesos | — | REFERENCIA |
| `base-cognitiva/cosmic/` | Dimensionamiento COSMIC | Tamaño funcional | Baja ahora | — | — | Planificación futura | Corpus fuera de toctree | DIFERIR |
| `base-cognitiva/oais/` | Modelo de archivo OAIS | Preservación | Por analizar | — | — | Retención (SUP-D01, SUP-D03) | — | DIFERIR |
| `conf.py`, `pyproject.toml` | Sphinx, Furo, versiones fijadas | Construir el sitio | Alta | MyST en lugar de rst | uv | Sistema documental | F-14 | ADAPTAR |
| `index.rst` y `*/index.rst` | `toctree` por área | Navegación | Alta | Áreas por responsabilidad | — | Arquitectura documental | — | ADAPTAR |
| `negocio/objetivos/` | Objetivos en su propio dominio | Ubicar objetivos | Alta | `business/business-objectives.md` | FND_10 | Objetivos de negocio | — | ADAPTAR |
| `gestion/decisiones/` | Decisiones en gestión | Registro | Media | ehangor mantiene los ADR en arquitectura y las D-n en el análisis y el gobierno | — | — | — | REFERENCIA |
| `arquitectura-tecnica/vistas-kruchten.rst`, `arquitectura-tecnica/perspectivas/` | Vistas y perspectivas | Arquitectura | Media | Clasificación por estado; perspectivas como SUP | — | Clasificación de la arquitectura | F-13 | ADAPTAR |
| `scripts/audit_ucs.py` | Completitud estructural de UC | Verificar UC | Media | Ya cubierto por `check_requirements_model.py` | — | — | — | REFERENCIA |
| `scripts/check_canon_language.py` | Idioma de identificadores | Verificar código | Baja | Ruff y la revisión cubren SUP-S03 | — | — | — | DESCARTAR |
| `base-cognitiva/*-claude-code/`, `harness-engineering/` | Configuración de agentes | Entorno de la referencia | Nula | — | — | — | — | EXCLUIR |

## 6. Límites del análisis

- Las áreas excluidas o no aplicables se inventariaron y clasificaron por su índice y su contenido declarado; no se leyeron en su totalidad.
- La referencia evoluciona: este análisis vale para el commit indicado.
