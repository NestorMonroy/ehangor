# Matriz de cumplimiento

- **Responsabilidad:** reconciliar, obligación por obligación, el cumplimiento de las instrucciones operativas del Responsable y derivar de ellas el estado de cada ámbito.
- **Estado:** autoridad persistente. Creada en la instrucción 1.1.0 como matriz de la 1.0.0 por ámbitos (`succession/compliance-1-0-0.md`) y convertida en la 1.1.1 en esta autoridad única: inventario individual de obligaciones de todas las instrucciones y vista por ámbitos generada. Se mantiene con cada instrucción; no se crea una matriz por instrucción. Última comprobación: 2026-11-27.
- **Procedencia de las obligaciones:** el texto de cada instrucción entregado por el Responsable. Cada obligación conserva la sección de la que procede; no se usa ningún registro de conversaciones y no se inventa contenido que no esté en el texto.
- **Verificación:** `scripts/check_requirements_model.py` comprueba que cada obligación tenga un identificador único y un estado conocido, y regenera la vista por ámbitos (§3).

## 1. Unidades y criterios

**Unidad de medida:** la obligación es una **sección numerada** de una instrucción. Su identificador es `I<instrucción>-<sección>` (por ejemplo, `I100-33` es la 1.0.0, §33). Es estable porque las instrucciones entregadas no cambian. Si una sección contiene obligaciones con estados distintos, se divide con un sufijo (`I100-33a`, `I100-33b`); no se ha necesitado todavía.

| Tipo | Significado |
|---|---|
| Apartado | Sección de propósito o de enumeración, sin obligación propia; su estado es `NOT_APPLICABLE` |
| Obligación | Lo que debe hacerse o cumplirse |
| Restricción | Lo que no debe hacerse |
| Entregable | Producto de trabajo que debe existir |
| Criterio | Condición de aceptación de la instrucción |
| Actividad | Paso de ejecución cuyo resultado se registra |

La **evidencia** es el producto o la comprobación que respalda el estado, y el **veredicto** es el estado.

| Estado | Significado |
|---|---|
| `SATISFIED` | Satisfecha con evidencia suficiente |
| `PARTIAL` | Satisfecha en parte |
| `PENDING` | Aplicable y pendiente |
| `DEFERRED` | Pospuesta por una decisión fundamentada |
| `NOT_VERIFIED` | Sin evidencia suficiente para un veredicto |
| `NONCOMPLIANT` | Hay evidencia de incumplimiento |
| `NOT_APPLICABLE` | No corresponde, con justificación |

La existencia de un documento no basta como evidencia de completitud semántica; una prueba satisfactoria solo es evidencia de lo que verifica; la publicación no demuestra el cumplimiento de la metodología.

## 2. Regla de consolidación

El estado de un ámbito es el **más grave** de los estados de sus obligaciones aplicables, en este orden: `NONCOMPLIANT`, `PENDING`, `NOT_VERIFIED`, `PARTIAL`, `DEFERRED`, `SATISFIED`. Un ámbito sin obligaciones aplicables es `NOT_APPLICABLE`. Por tanto, un ámbito con una sola obligación pendiente o incumplida no puede figurar como satisfecho. Ningún porcentaje se publica sin su unidad (obligaciones) y su denominador (obligaciones aplicables).

## 3. Vista por ámbitos (generada)

Calculada a partir del §4 con `uv run python scripts/check_requirements_model.py --write`; no se edita a mano.

<!-- compliance-scopes:start -->
| Ámbito | Obligaciones | Aplicables | `SATISFIED` | `PARTIAL` | `NONCOMPLIANT` | Otras | Estado consolidado |
|---|---|---|---|---|---|---|---|
| Propósito y restricciones | 10 | 4 | 4 | 0 | 0 | 0 | `SATISFIED` |
| Identidad | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Consolidación del predecesor | 6 | 6 | 6 | 0 | 0 | 0 | `SATISFIED` |
| Inventario y disposición | 2 | 2 | 2 | 0 | 0 | 0 | `SATISFIED` |
| Fundamentos de Kaupamex | 14 | 14 | 10 | 4 | 0 | 0 | `PARTIAL` |
| Base cognitiva | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Metodologías | 9 | 9 | 8 | 1 | 0 | 0 | `PARTIAL` |
| Negocio y producto | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Modelo comercial | 2 | 2 | 2 | 0 | 0 | 0 | `SATISFIED` |
| Jerarquía de requisitos | 8 | 8 | 8 | 0 | 0 | 0 | `SATISFIED` |
| Casos de uso y flujos | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Derivación de FR | 4 | 4 | 3 | 0 | 1 | 0 | `NONCOMPLIANT` |
| Trazabilidad | 5 | 5 | 4 | 1 | 0 | 0 | `PARTIAL` |
| Modelos de análisis | 12 | 12 | 10 | 2 | 0 | 0 | `PARTIAL` |
| Arquitectura documental | 15 | 15 | 15 | 0 | 0 | 0 | `SATISFIED` |
| Gobernanza | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Planificación | 6 | 6 | 6 | 0 | 0 | 0 | `SATISFIED` |
| Procedencia | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Arquitectura existente | 4 | 4 | 4 | 0 | 0 | 0 | `SATISFIED` |
| Preservación funcional | 3 | 3 | 2 | 1 | 0 | 0 | `PARTIAL` |
| FFmpeg | 10 | 10 | 8 | 2 | 0 | 0 | `PARTIAL` |
| Dependencias externas | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Pruebas | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Gates | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Hooks | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Clon limpio | 1 | 1 | 1 | 0 | 0 | 0 | `SATISFIED` |
| Publicación | 12 | 12 | 12 | 0 | 0 | 0 | `SATISFIED` |
| Condiciones de cierre | 2 | 2 | 0 | 2 | 0 | 0 | `PARTIAL` |
| Investigación externa | 8 | 8 | 8 | 0 | 0 | 0 | `SATISFIED` |
| Reconciliación de instrucciones | 4 | 4 | 4 | 0 | 0 | 0 | `SATISFIED` |
| Normativa de referencia | 1 | 1 | 0 | 1 | 0 | 0 | `PARTIAL` |
| Thyrox | 5 | 5 | 4 | 1 | 0 | 0 | `PARTIAL` |
| Productos de trabajo | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
| Verificación y evidencia | 7 | 7 | 7 | 0 | 0 | 0 | `SATISFIED` |
| Aplicabilidad | 3 | 3 | 3 | 0 | 0 | 0 | `SATISFIED` |
<!-- compliance-scopes:end -->

## 4. Obligaciones individuales

La columna «Pendiente» dice la acción y el criterio de resolución de lo que no está satisfecho; las dependencias están en el [plan de continuidad, §8](continuity-plan.md#8-pendientes-reconciliados-110-66).

<!-- compliance-obligations:start -->
| Id | Procedencia | Tipo | Obligación | Ámbito | Estado | Evidencia | Pendiente |
|---|---|---|---|---|---|---|---|
| I100-01 | 1.0.0, §1 | Apartado | Objetivo principal | Propósito y restricciones | `NOT_APPLICABLE` | Propósito; sus obligaciones están en las secciones siguientes | — |
| I100-02 | 1.0.0, §2 | Apartado | Objetivos específicos | Propósito y restricciones | `NOT_APPLICABLE` | Enumeración de objetivos desarrollados en las secciones siguientes | — |
| I100-03 | 1.0.0, §3 | Obligación | Identidad oficial del producto | Identidad | `SATISFIED` | ADR-0037; búsqueda de mayúsculas (cumplimiento, §2) | — |
| I100-04 | 1.0.0, §4 | Obligación | Naturaleza del repositorio sucesor | Consolidación del predecesor | `SATISFIED` | Historia independiente; [informe final](succession/final-report.md) | — |
| I100-05 | 1.0.0, §5 | Restricción | Restricciones de ejecución | Propósito y restricciones | `SATISFIED` | E3, móviles y campaña sin iniciar; predecesor intacto | — |
| I100-06 | 1.0.0, §6 | Restricción | Continuidad y stop-on-error | Propósito y restricciones | `SATISFIED` | Stop-on-error en `run_checks.py` y hooks | — |
| I100-07 | 1.0.0, §7 | Actividad | Verificación del estado real | Consolidación del predecesor | `SATISFIED` | [Informe final, §2](succession/final-report.md#2-respuestas-95) | — |
| I100-08 | 1.0.0, §8 | Actividad | Referencia cuantitativa esperada | Consolidación del predecesor | `SATISFIED` | Cifras del predecesor comparadas en el informe final, §1 | — |
| I100-09 | 1.0.0, §9 | Entregable | Inventario exhaustivo del repositorio | Inventario y disposición | `SATISFIED` | [Inventario](succession/predecessor-inventory.md) generado | — |
| I100-10 | 1.0.0, §10 | Entregable | Matriz de disposición | Inventario y disposición | `SATISFIED` | 359 archivos, 0 sin disposición | — |
| I100-11 | 1.0.0, §11 | Actividad | Obtención de la referencia metodológica | Fundamentos de Kaupamex | `SATISFIED` | Referencia `8fa9ef9` registrada | — |
| I100-12 | 1.0.0, §12 | Obligación | Alcance del análisis | Fundamentos de Kaupamex | `PARTIAL` | Árbol inventariado; clasificado por subdirectorio, no con las 17 categorías | Inventario por elemento con categorías ([inventario de Kaupamex](../knowledge-base/research/kaupamex-inventory.md)) |
| I100-13 | 1.0.0, §13 | Obligación | Fundamentos conceptuales de revisión obligatoria | Fundamentos de Kaupamex | `SATISFIED` | FND_00 a FND_10 leídos completos | — |
| I100-14 | 1.0.0, §14 | Obligación | Reconciliación crítica de los fundamentos | Fundamentos de Kaupamex | `SATISFIED` | Inconsistencias F-01 a F-14 | — |
| I100-15 | 1.0.0, §15 | Obligación | Análisis de la arquitectura documental de Kaupamex | Fundamentos de Kaupamex | `SATISFIED` | Análisis de Kaupamex, §4 | — |
| I100-16 | 1.0.0, §16 | Entregable | Matriz de reutilización metodológica | Fundamentos de Kaupamex | `SATISFIED` | Matriz de reutilización (análisis, §5) | — |
| I100-17 | 1.0.0, §17 | Obligación | Propósito de la base cognitiva | Base cognitiva | `SATISFIED` | `knowledge-base/` | — |
| I100-18 | 1.0.0, §18 | Obligación | Integración de los marcos existentes | Metodologías | `SATISFIED` | Integración de marcos, §6 (H-17 resuelto) | — |
| I100-19 | 1.0.0, §19 | Obligación | Fundamentos de UML y GRAPPLE | Metodologías | `SATISFIED` | [GRAPPLE](../knowledge-base/methodology/grapple.md) | — |
| I100-20 | 1.0.0, §20 | Obligación | Productos de trabajo metodológicos | Base cognitiva | `SATISFIED` | Modelo de productos, §1 (H-18 resuelto) | — |
| I100-21 | 1.0.0, §21 | Actividad | Organización candidata de la base cognitiva | Base cognitiva | `SATISFIED` | Índice de la base de conocimiento | — |
| I100-22 | 1.0.0, §22 | Obligación | Separación conceptual obligatoria | Negocio y producto | `SATISFIED` | `business/` y `product/` separados | — |
| I100-23 | 1.0.0, §23 | Entregable | Objetivos de negocio | Negocio y producto | `SATISFIED` | OBJ-01 a OBJ-05 (candidatos) | — |
| I100-24 | 1.0.0, §24 | Entregable | Propuesta de valor | Negocio y producto | `SATISFIED` | Visión; objetivos, §2 | — |
| I100-25 | 1.0.0, §25 | Entregable | Modelo comercial | Modelo comercial | `SATISFIED` | Modelo de negocio, §4; D-25 a D-28 abiertas | — |
| I100-26 | 1.0.0, §26 | Obligación | Jerarquía conceptual de referencia | Jerarquía de requisitos | `SATISFIED` | Jerarquía de requisitos | — |
| I100-27 | 1.0.0, §27 | Obligación | Niveles de requisitos | Jerarquía de requisitos | `SATISFIED` | Ídem | — |
| I100-28 | 1.0.0, §28 | Obligación | Revisión de las reglas de negocio | Jerarquía de requisitos | `SATISFIED` | Clasificación de BR (aprobación pendiente, PR-07) | — |
| I100-29 | 1.0.0, §29 | Entregable | Requisitos de negocio | Jerarquía de requisitos | `SATISFIED` | BReq-01 a BReq-07 | — |
| I100-30 | 1.0.0, §30 | Obligación | Casos de uso existentes | Casos de uso y flujos | `SATISFIED` | 41 especificaciones verificadas | — |
| I100-31 | 1.0.0, §31 | Obligación | Casos de uso candidatos | Casos de uso y flujos | `SATISFIED` | UC-41 a UC-43 candidatos | — |
| I100-32 | 1.0.0, §32 | Obligación | Análisis de los flujos | Casos de uso y flujos | `SATISFIED` | 437 flujos con estado explícito | — |
| I100-33 | 1.0.0, §33 | Obligación | Derivación de requisitos funcionales | Derivación de FR | `NONCOMPLIANT` | El generador convierte cada paso del sistema en un FR; faltan campos por FR | Atomización semántica (1.5.0) con el [procedimiento cualificado](../requirements/functional-requirements.md#4-cualificación-preliminar-110) |
| I100-34 | 1.0.0, §34 | Obligación | Requisitos suplementarios y no funcionales | Jerarquía de requisitos | `SATISFIED` | Clasificación de los SUP | — |
| I100-35 | 1.0.0, §35 | Obligación | Reconciliación descendente y ascendente | Trazabilidad | `SATISFIED` | Matriz descendente y análisis ascendente | — |
| I100-36 | 1.0.0, §36 | Actividad | Inventario previo de modelos | Modelos de análisis | `SATISFIED` | Inventario de modelos (comportamiento, §3) | — |
| I100-37 | 1.0.0, §37 | Entregable | Contexto del producto | Modelos de análisis | `SATISFIED` | Contexto del sistema | — |
| I100-38 | 1.0.0, §38 | Entregable | Modelo de actores | Modelos de análisis | `SATISFIED` | Modelo de actores | — |
| I100-39 | 1.0.0, §39 | Entregable | Modelos de procesos | Modelos de análisis | `SATISFIED` | Modelo de procesos | — |
| I100-40 | 1.0.0, §40 | Obligación | Modelado mediante UML y BPMN | Modelos de análisis | `SATISFIED` | Diagramas de actividades y secuencias | — |
| I100-41 | 1.0.0, §41 | Entregable | Modelo de capacidades | Modelos de análisis | `SATISFIED` | Modelo de capacidades | — |
| I100-42 | 1.0.0, §42 | Entregable | Modelo conceptual del dominio | Modelos de análisis | `SATISFIED` | Modelo conceptual | — |
| I100-43 | 1.0.0, §43 | Entregable | Diccionario canónico del modelo | Modelos de análisis | `SATISFIED` | Vocabulario | — |
| I100-44 | 1.0.0, §44 | Entregable | Modelos de estados | Modelos de análisis | `PARTIAL` | 2 modelos; brechas G-01 a G-03 | Modelos de la cola, del resultado y del acceso comercial (PR-01, PR-02) |
| I100-45 | 1.0.0, §45 | Entregable | Modelos de interacción | Modelos de análisis | `PARTIAL` | 5 secuencias; brecha G-04 | Secuencias de 6 flujos (PR-03) |
| I100-46 | 1.0.0, §46 | Obligación | Modelado de reglas y decisiones | Modelos de análisis | `SATISFIED` | Clasificación de reglas y decisiones | — |
| I100-47 | 1.0.0, §47 | Obligación | Principios de organización | Arquitectura documental | `SATISFIED` | Áreas por responsabilidad | — |
| I100-48 | 1.0.0, §48 | Obligación | Estructura documental candidata | Arquitectura documental | `SATISFIED` | `docs/source/` | — |
| I100-49 | 1.0.0, §49 | Obligación | Sistema documental | Arquitectura documental | `SATISFIED` | Sphinx, Furo, MyST fijados | — |
| I100-50 | 1.0.0, §50 | Obligación | Diagramas y recursos gráficos | Arquitectura documental | `SATISFIED` | 26 diagramas Mermaid construidos con `-W` | — |
| I100-51 | 1.0.0, §51 | Obligación | Metadatos documentales | Arquitectura documental | `SATISFIED` | Encabezado de viñetas | — |
| I100-52 | 1.0.0, §52 | Obligación | Verificación documental | Arquitectura documental | `SATISFIED` | `check_requirements_model.py` y `-W` | — |
| I100-53 | 1.0.0, §53 | Obligación | Construcción documental | Arquitectura documental | `SATISFIED` | Gate `docs` | — |
| I100-54 | 1.0.0, §54 | Entregable | Relaciones semánticas | Trazabilidad | `SATISFIED` | [Relaciones semánticas](../knowledge-base/traceability/semantic-relations.md) | — |
| I100-55 | 1.0.0, §55 | Obligación | Trazabilidad bidireccional | Trazabilidad | `PARTIAL` | `VERIFIES` no se comprueba por prueba (H-07) | Convención de trazabilidad de pruebas (PR-04) |
| I100-56 | 1.0.0, §56 | Entregable | Matriz de completitud del análisis | Trazabilidad | `SATISFIED` | Matriz de completitud del análisis | — |
| I100-57 | 1.0.0, §57 | Obligación | Gestión de solicitudes y hallazgos | Gobernanza | `SATISFIED` | Registro S-n y H-n | — |
| I100-58 | 1.0.0, §58 | Obligación | Gestión del proyecto con PMBOK 8 | Gobernanza | `SATISFIED` | Plan de continuidad, §3 | — |
| I100-59 | 1.0.0, §59 | Obligación | Preservación de la planificación | Planificación | `SATISFIED` | Plan de continuidad, §1 | — |
| I100-60 | 1.0.0, §60 | Actividad | Preparación del repositorio destino | Consolidación del predecesor | `SATISFIED` | Repositorio destino creado | — |
| I100-61 | 1.0.0, §61 | Actividad | Transferencia selectiva | Consolidación del predecesor | `SATISFIED` | Matriz de disposición | — |
| I100-62 | 1.0.0, §62 | Obligación | Preservación de procedencia | Procedencia | `SATISFIED` | [Línea base de procedencia](succession/provenance-baseline.md) | — |
| I100-63 | 1.0.0, §63 | Obligación | Migración de identidad | Identidad | `SATISFIED` | ADR-0037; paquete `ehangor` | — |
| I100-64 | 1.0.0, §64 | Obligación | Organización física del código | Arquitectura existente | `SATISFIED` | Paquete renombrado sin cambiar componentes | — |
| I100-65 | 1.0.0, §65 | Obligación | Persistencia y datos existentes | Preservación funcional | `SATISFIED` | Sin migraciones de datos del usuario | — |
| I100-66 | 1.0.0, §66 | Obligación | Decisión de transición | FFmpeg | `SATISFIED` | ADR-0038 | — |
| I100-67 | 1.0.0, §67 | Entregable | Inventario de dependencias | Dependencias externas | `SATISFIED` | [Registro de dependencias](../engineering/dependency-register.md) | — |
| I100-68 | 1.0.0, §68 | Obligación | Reutilización de mecanismos existentes | FFmpeg | `SATISFIED` | Localizador existente reutilizado | — |
| I100-69 | 1.0.0, §69 | Obligación | Procedencia de los binarios actuales | FFmpeg | `SATISFIED` | Manifiesto `third_party/ffmpeg/SOURCE.md` | — |
| I100-70 | 1.0.0, §70 | Obligación | Alternativa mínima reproducible | FFmpeg | `SATISFIED` | `scripts/acquire_ffmpeg.py` | — |
| I100-71 | 1.0.0, §71 | Restricción | Alcance permitido de implementación | FFmpeg | `SATISFIED` | Cambios limitados a la obtención y verificación | — |
| I100-72 | 1.0.0, §72 | Obligación | Verificación de equivalencia de FFmpeg | FFmpeg | `PARTIAL` | Equivalencia en Linux; Windows pendiente de la campaña | Campaña de Windows |
| I100-73 | 1.0.0, §73 | Obligación | Git LFS | FFmpeg | `SATISFIED` | Sin `.gitattributes` ni `filter=lfs` | — |
| I100-74 | 1.0.0, §74 | Entregable | Clasificación de la arquitectura | Arquitectura existente | `SATISFIED` | Clasificación de la arquitectura | — |
| I100-75 | 1.0.0, §75 | Obligación | Mecanismos que deben preservarse | Arquitectura existente | `SATISFIED` | Mecanismos preservados | — |
| I100-76 | 1.0.0, §76 | Entregable | Decisiones arquitectónicas pendientes | Arquitectura existente | `SATISFIED` | Decisiones pendientes, §4 de la clasificación | — |
| I100-77 | 1.0.0, §77 | Obligación | Preservación de pruebas | Pruebas | `SATISFIED` | Equivalencia de pruebas; 15 deseleccionadas declaradas | — |
| I100-78 | 1.0.0, §78 | Obligación | Gates de calidad | Gates | `SATISFIED` | Siete verificaciones | — |
| I100-79 | 1.0.0, §79 | Obligación | Hooks y publicación | Hooks | `SATISFIED` | `commit-msg` y `pre-push` | — |
| I100-80 | 1.0.0, §80 | Obligación | Pruebas negativas | Pruebas | `SATISFIED` | Negativas de hooks, gates y verificador (H-14 y H-21 corregidos) | — |
| I100-81 | 1.0.0, §81 | Obligación | Verificación desde un clon limpio | Clon limpio | `SATISFIED` | Informe final, §4 | — |
| I100-82 | 1.0.0, §82 | Restricción | Aislamiento | Pruebas | `SATISFIED` | `tests/real_environment_guard.py` | — |
| I100-83 | 1.0.0, §83 | Restricción | Validación multiplataforma | Preservación funcional | `SATISFIED` | Windows no presentado como verificado | — |
| I100-84 | 1.0.0, §84 | Criterio | Criterios de consolidación | Preservación funcional | `PARTIAL` | Código y pruebas preservados en Linux; Windows sin verificar | Campaña de Windows |
| I100-85 | 1.0.0, §85 | Criterio | Criterios metodológicos | Fundamentos de Kaupamex | `PARTIAL` | «Análisis del árbol completo»: ver I100-12 | Inventario por elemento |
| I100-86 | 1.0.0, §86 | Criterio | Criterios de análisis | Modelos de análisis | `SATISFIED` | Inventario, brechas y clasificación del conocimiento (la completitud exigida es la del inventario) | — |
| I100-87 | 1.0.0, §87 | Criterio | Criterios de requisitos | Jerarquía de requisitos | `SATISFIED` | Exige identificación **o** derivación trazable de FR: hay identificación trazable | — |
| I100-88 | 1.0.0, §88 | Criterio | Criterios documentales | Arquitectura documental | `SATISFIED` | Construcción con `-W`, verificadores y pruebas negativas | — |
| I100-89 | 1.0.0, §89 | Criterio | Criterios relativos a FFmpeg | FFmpeg | `PARTIAL` | Capacidades en Windows sin cualificar | Campaña de Windows |
| I100-90 | 1.0.0, §90 | Criterio | Criterios de continuidad | Planificación | `SATISFIED` | Plan de continuidad, §7 | — |
| I100-91 | 1.0.0, §91 | Actividad | Publicación progresiva | Publicación | `SATISFIED` | Publicación progresiva | — |
| I100-92 | 1.0.0, §92 | Entregable | Publicación de la línea base | Publicación | `SATISFIED` | `050afa5` en `origin/main` | — |
| I100-93 | 1.0.0, §93 | Entregable | Entregables canónicos | Publicación | `SATISFIED` | Entregables del informe final | — |
| I100-94 | 1.0.0, §94 | Entregable | Informe cuantitativo final | Publicación | `SATISFIED` | Informe final, §1 | — |
| I100-95 | 1.0.0, §95 | Entregable | Informe final de ejecución | Publicación | `SATISFIED` | Informe final, §2 | — |
| I100-96 | 1.0.0, §96 | Criterio | Estado esperado | Condiciones de cierre | `PARTIAL` | `functional_equivalence` sin Windows | Campaña de Windows |
| I100-97 | 1.0.0, §97 | Apartado | Directiva final | Propósito y restricciones | `NOT_APPLICABLE` | Directiva final | — |
| I110-01 | 1.1.0, §1 | Apartado | Objetivo principal | Propósito y restricciones | `NOT_APPLICABLE` | Propósito | — |
| I110-02 | 1.1.0, §2 | Apartado | Objetivos específicos | Propósito y restricciones | `NOT_APPLICABLE` | Objetivos desarrollados después | — |
| I110-03 | 1.1.0, §3 | Obligación | Identidad del producto | Identidad | `SATISFIED` | Sin cambios de identidad | — |
| I110-04 | 1.1.0, §4 | Restricción | Restricciones generales | Propósito y restricciones | `SATISFIED` | Sin subagentes, E3, móviles ni dependencias nuevas | — |
| I110-05 | 1.1.0, §5 | Restricción | Continuidad de ejecución | Propósito y restricciones | `SATISFIED` | Ejecución continua | — |
| I110-06 | 1.1.0, §6 | Actividad | Estado del repositorio | Consolidación del predecesor | `SATISFIED` | Informe 1.1.0, respuesta 1 | — |
| I110-07 | 1.1.0, §7 | Actividad | Recuperación de investigaciones pendientes | Investigación externa | `SATISFIED` | Investigaciones localizadas en su rama | — |
| I110-08 | 1.1.0, §8 | Obligación | Cualificación de las investigaciones existentes | Investigación externa | `SATISFIED` | Clasificación del conocimiento en cada investigación; H-13 | — |
| I110-09 | 1.1.0, §9 | Obligación | Preservación y publicación | Publicación | `SATISFIED` | `bb96157` integrado | — |
| I110-10 | 1.1.0, §10 | Actividad | Recuperación de las obligaciones originales | Reconciliación de instrucciones | `SATISFIED` | Obligaciones reconstruidas del texto de la 1.0.0 | — |
| I110-11 | 1.1.0, §11 | Entregable | Matriz canónica de cumplimiento | Reconciliación de instrucciones | `SATISFIED` | Esta matriz; en la 1.1.0 solo por ámbitos, completada con obligaciones individuales | — |
| I110-12 | 1.1.0, §12 | Entregable | Reconciliación cuantitativa | Reconciliación de instrucciones | `SATISFIED` | Reconciliación cuantitativa (§4) | — |
| I110-13 | 1.1.0, §13 | Actividad | Obtención de la referencia | Fundamentos de Kaupamex | `SATISFIED` | Referencia comprobada | — |
| I110-14 | 1.1.0, §14 | Obligación | Alcance obligatorio del análisis | Fundamentos de Kaupamex | `PARTIAL` | Árbol inventariado; lectura parcial | Ver I111-19 y el inventario de Kaupamex |
| I110-15 | 1.1.0, §15 | Entregable | Inventario de la base cognitiva | Fundamentos de Kaupamex | `SATISFIED` | Cobertura con denominadores (análisis, §7) | — |
| I110-16 | 1.1.0, §16 | Obligación | Fundamentos FND_00–FND_10 | Fundamentos de Kaupamex | `SATISFIED` | Análisis, §10 | — |
| I110-17 | 1.1.0, §17 | Obligación | Normativa y estándares | Normativa de referencia | `PARTIAL` | 10 de 54 archivos leídos o muestreados | Ver I111-21 |
| I110-18 | 1.1.0, §18 | Obligación | Plantillas y productos reales | Fundamentos de Kaupamex | `SATISFIED` | Análisis, §9 | — |
| I110-19 | 1.1.0, §19 | Obligación | Reconstrucción de la cadena metodológica | Fundamentos de Kaupamex | `SATISFIED` | Análisis, §11 | — |
| I110-20 | 1.1.0, §20 | Obligación | Fuentes y marcos | Metodologías | `SATISFIED` | Integración de marcos, §5 | — |
| I110-21 | 1.1.0, §21 | Obligación | BABOK | Metodologías | `SATISFIED` | Integración de marcos, §7 | — |
| I110-22 | 1.1.0, §22 | Obligación | PMBOK 8 | Metodologías | `SATISFIED` | Integración de marcos, §8 | — |
| I110-23 | 1.1.0, §23 | Obligación | UML, GRAPPLE y modelado de negocios | Metodologías | `PARTIAL` | Sin inspección visual de figuras en la 1.1.0 | Ver I111-28 |
| I110-24 | 1.1.0, §24 | Obligación | COSMIC | Metodologías | `SATISFIED` | Integración de marcos, §10 | — |
| I110-25 | 1.1.0, §25 | Obligación | Clean Code y fundamentos arquitectónicos | Metodologías | `SATISFIED` | Integración de marcos, §11 | — |
| I110-26 | 1.1.0, §26 | Obligación | Naturaleza de la investigación | Thyrox | `SATISFIED` | Análisis de Thyrox, §2 | — |
| I110-27 | 1.1.0, §27 | Obligación | Inspección de mecanismos | Thyrox | `PARTIAL` | 13 de 68 `check_*` leídos | Ver I111-32 y I111-33 |
| I110-28 | 1.1.0, §28 | Obligación | Verificadores documentales candidatos | Thyrox | `SATISFIED` | Análisis de Thyrox, §3 | — |
| I110-29 | 1.1.0, §29 | Obligación | Mecanismos adicionales de investigación prioritaria | Thyrox | `SATISFIED` | Análisis de Thyrox, §3 | — |
| I110-30 | 1.1.0, §30 | Obligación | Contratos Provider–Consumer | Thyrox | `SATISFIED` | Análisis de Thyrox, §5 | — |
| I110-31 | 1.1.0, §31 | Entregable | Responsabilidad de la investigación | Investigación externa | `SATISFIED` | [Metodología](../knowledge-base/methodology/external-research.md) | — |
| I110-32 | 1.1.0, §32 | Obligación | Tipos de conocimiento | Investigación externa | `SATISFIED` | Ídem, §2 | — |
| I110-33 | 1.1.0, §33 | Obligación | Secuencia de investigación | Investigación externa | `SATISFIED` | Ídem, §3 | — |
| I110-34 | 1.1.0, §34 | Obligación | Investigación de repositorios externos | Investigación externa | `SATISFIED` | Ídem, §4 | — |
| I110-35 | 1.1.0, §35 | Obligación | Afirmaciones de ausencia | Investigación externa | `SATISFIED` | Ídem, §5 | — |
| I110-36 | 1.1.0, §36 | Obligación | Aplicación a las investigaciones existentes | Investigación externa | `SATISFIED` | Ídem, §7 | — |
| I110-37 | 1.1.0, §37 | Obligación | Objetivo | Productos de trabajo | `SATISFIED` | [Modelo de productos](../knowledge-base/methodology/work-product-model.md) | — |
| I110-38 | 1.1.0, §38 | Obligación | Inventario candidato | Productos de trabajo | `SATISFIED` | Ídem, §2 | — |
| I110-39 | 1.1.0, §39 | Obligación | Contrato de cada producto de trabajo | Productos de trabajo | `SATISFIED` | Ídem, §3 | — |
| I110-40 | 1.1.0, §40 | Obligación | Relaciones semánticas | Trazabilidad | `SATISFIED` | Relaciones, §4 | — |
| I110-41 | 1.1.0, §41 | Restricción | Preservación de autoridades existentes | Jerarquía de requisitos | `SATISFIED` | Ningún identificador ni estado cambiado | — |
| I110-42 | 1.1.0, §42 | Obligación | Requisitos funcionales preliminares | Derivación de FR | `SATISFIED` | FR, §4.1 | — |
| I110-43 | 1.1.0, §43 | Obligación | Cobertura semántica | Derivación de FR | `SATISFIED` | FR, §4.2 | — |
| I110-44 | 1.1.0, §44 | Obligación | Cualificación de los FR | Derivación de FR | `SATISFIED` | FR, §4.3 y §4.4 | — |
| I110-45 | 1.1.0, §45 | Obligación | Restricciones externas cambiantes | Jerarquía de requisitos | `SATISFIED` | Investigación externa, §6; H-16 | — |
| I110-46 | 1.1.0, §46 | Obligación | Inventario documental actual | Arquitectura documental | `SATISFIED` | Estrategia documental, §1 | — |
| I110-47 | 1.1.0, §47 | Obligación | Dirección documental hacia reStructuredText | Arquitectura documental | `SATISFIED` | Estrategia documental, §4 | — |
| I110-48 | 1.1.0, §48 | Obligación | Preparación de verificadores | Arquitectura documental | `SATISFIED` | Estrategia documental, §3; rechazo de población vacía | — |
| I110-49 | 1.1.0, §49 | Obligación | Sphinx y PlantUML | Arquitectura documental | `SATISFIED` | Estrategia documental, §6 | — |
| I110-50 | 1.1.0, §50 | Obligación | Organización documental candidata | Arquitectura documental | `SATISFIED` | Estrategia documental, §7 | — |
| I110-51 | 1.1.0, §51 | Obligación | Contrato de veredictos | Verificación y evidencia | `SATISFIED` | Modelo de verificación, §2 | — |
| I110-52 | 1.1.0, §52 | Obligación | Cobertura de verificadores | Verificación y evidencia | `SATISFIED` | Ídem, §3 | — |
| I110-53 | 1.1.0, §53 | Obligación | Stop-on-error | Verificación y evidencia | `SATISFIED` | Ídem, §4 | — |
| I110-54 | 1.1.0, §54 | Obligación | Verificación incremental e integral | Verificación y evidencia | `SATISFIED` | Ídem, §5 | — |
| I110-55 | 1.1.0, §55 | Obligación | Pruebas negativas | Verificación y evidencia | `SATISFIED` | Ídem, §7; 8 pruebas negativas nuevas | — |
| I110-56 | 1.1.0, §56 | Obligación | Investigación de antecedentes | Verificación y evidencia | `SATISFIED` | Ídem, §6 | — |
| I110-57 | 1.1.0, §57 | Obligación | Transformación de hallazgos en prevención | Verificación y evidencia | `SATISFIED` | Ídem, §6 | — |
| I110-58 | 1.1.0, §58 | Obligación | Clasificaciones | Aplicabilidad | `SATISFIED` | [Matriz de aplicabilidad](../knowledge-base/research/applicability-matrix.md) | — |
| I110-59 | 1.1.0, §59 | Obligación | Información mínima | Aplicabilidad | `SATISFIED` | Ídem, §2 y §3 | — |
| I110-60 | 1.1.0, §60 | Obligación | Dimensiones independientes | Aplicabilidad | `SATISFIED` | Ídem, §1 | — |
| I110-61 | 1.1.0, §61 | Obligación | Reconciliación de la obligación original | FFmpeg | `SATISFIED` | Registro de dependencias, §4 | — |
| I110-62 | 1.1.0, §62 | Obligación | Dirección de tratamiento | FFmpeg | `SATISFIED` | Ídem | — |
| I110-63 | 1.1.0, §63 | Obligación | Alcance estratégico del producto | Planificación | `SATISFIED` | Plan de continuidad, §7 | — |
| I110-64 | 1.1.0, §64 | Obligación | Modelo comercial | Modelo comercial | `SATISFIED` | Plan de continuidad, §7 | — |
| I110-65 | 1.1.0, §65 | Obligación | Horizontes y unidades existentes | Planificación | `SATISFIED` | Plan de continuidad, §7 | — |
| I110-66 | 1.1.0, §66 | Obligación | Reconciliación de pendientes | Gobernanza | `SATISFIED` | Plan de continuidad, §8 | — |
| I110-67 | 1.1.0, §67 | Obligación | Secuencia candidata | Planificación | `SATISFIED` | Plan de continuidad, §6 | — |
| I110-68 | 1.1.0, §68 | Obligación | Criterios de secuenciación | Planificación | `SATISFIED` | Plan de continuidad, §6 | — |
| I110-69 | 1.1.0, §69 | Entregable | Entregables obligatorios | Publicación | `SATISFIED` | Informe 1.1.0 | — |
| I110-70 | 1.1.0, §70 | Obligación | Metadatos | Arquitectura documental | `SATISFIED` | Encabezados de responsabilidad y estado | — |
| I110-71 | 1.1.0, §71 | Criterio | Reconciliación | Reconciliación de instrucciones | `SATISFIED` | Informe 1.1.0, §2 | — |
| I110-72 | 1.1.0, §72 | Criterio | Investigación | Fundamentos de Kaupamex | `PARTIAL` | Cobertura medida pero baja | Ver I111-19 |
| I110-73 | 1.1.0, §73 | Criterio | Metodología | Metodologías | `SATISFIED` | Integración de marcos y modelo de productos | — |
| I110-74 | 1.1.0, §74 | Criterio | Documentación | Arquitectura documental | `SATISFIED` | Construcción y verificadores | — |
| I110-75 | 1.1.0, §75 | Criterio | Calidad y publicación | Publicación | `SATISFIED` | Informe 1.1.0, §6 | — |
| I110-76 | 1.1.0, §76 | Entregable | Informe cuantitativo | Publicación | `SATISFIED` | Informe 1.1.0, §1 | — |
| I110-77 | 1.1.0, §77 | Entregable | Informe de cumplimiento | Publicación | `SATISFIED` | Informe 1.1.0, §2 | — |
| I110-78 | 1.1.0, §78 | Entregable | Informe de aplicabilidad | Publicación | `SATISFIED` | Informe 1.1.0, §3 | — |
| I110-79 | 1.1.0, §79 | Entregable | Preguntas obligatorias | Publicación | `SATISFIED` | Informe 1.1.0, §4 | — |
| I110-80 | 1.1.0, §80 | Criterio | Estado objetivo | Condiciones de cierre | `PARTIAL` | `kaupamex_reference` y `semantic_derivation_method` por debajo del objetivo | Ver I111-19 e I111-70 |
| I110-81 | 1.1.0, §81 | Apartado | Directiva final | Propósito y restricciones | `NOT_APPLICABLE` | Directiva final | — |
<!-- compliance-obligations:end -->

## 5. Reconciliación cuantitativa

Recalculada el 2026-11-27 con las funciones de `scripts/check_requirements_model.py` (`use_case_rows`, `functional_requirements`, `defined_identifiers`) al iniciar la 1.1.1, sobre `5e1af48`. Las referencias históricas no se imponen: se comparan.

| Elemento | Unidad | Referencia | Recalculado | Diferencia |
|---|---|---|---|---|
| Identificadores UC | Identificador | 43 | 43 | — |
| UC aceptados / candidatos / retirados | Especificación o identificador | 38 / 3 / 2 | 38 / 3 / 2 | — |
| Flujos básicos / alternativos / de excepción | Flujo | 41 / 310 / 86 | 41 / 310 / 86 | — |
| Total de flujos | Flujo | 437 | 437 | — |
| Pasos de flujos básicos | Paso | 213 | 213 | — |
| BR | Regla | 55 | 55 | — |
| SUP | Requisito | 76 | 76 | — |
| Decisiones | `D-n` | 28 | 28 | (más 38 ADR, otra unidad) |
| Riesgos | Riesgo | 42 | 42 | — |
| Criterios de aceptación | Criterio | 137 | 137 | — |
| FR preliminares | Requisito generado | 133 | 133 | — |
| Pruebas satisfactorias / deseleccionadas | Prueba | 665 / 15 | Ver el [registro de verificación de cierre](../quality/verification-model.md#9-política-de-evidencia) | — |
| Gates | Verificación | 7 | 7 | — |

**Unidades que no se mezclan:** flujos no son pasos; pasos no son FR; obligaciones de las instrucciones no son requisitos del producto; criterios de aceptación no son pruebas.

## 6. Historia de esta autoridad

| Momento | Cambio |
|---|---|
| Instrucción 1.1.0 | Matriz de la 1.0.0 en 32 ámbitos, con el estado al iniciar y tras la 1.1.0 (`succession/compliance-1-0-0.md`, conservada en el historial de Git) |
| Instrucción 1.1.1 | Renombrada a `compliance-matrix.md` y trasladada a `project-management/`; obligaciones individuales de la 1.0.0, la 1.1.0 y la 1.1.1; vista por ámbitos derivada por mecanismo. Los 32 ámbitos ejecutivos se conservan como nombres de ámbito; se añaden los ámbitos de las instrucciones posteriores |
