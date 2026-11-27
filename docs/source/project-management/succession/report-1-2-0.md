# Informe de la instrucción 1.2.0

- **Responsabilidad:** métricas (§129 y §130), respuestas a las preguntas de cierre (§131 a §136) y estado de cierre (§137) de la ejecución de la instrucción ehangor 1.2.0, con su evidencia.
- **Naturaleza:** registro histórico de una ejecución (§62). Sus cifras valen para su fecha; el estado vigente está en las autoridades que cita: [matriz de cumplimiento](../compliance-matrix.md), [plan de continuidad, §10](../continuity-plan.md#10-continuidad-tras-la-120-106-110-a-113), [registro de ramas](../repository-branches.md). Se crea porque la 1.1.1 mostró que unas respuestas no versionadas no se pueden verificar después (I111-91 e I111-99 a I111-101 quedaron `NOT_VERIFIED`).
- **Estado:** escrito el 2026-11-27 sobre `develop` = `dd9523d`. El trabajo se hizo en la rama `analysis/engineering-and-documentation-governance` con cinco frentes paralelos (normativa, productos de trabajo, herramientas, obligaciones, referencias), por orden expresa del Responsable que sustituye a la restricción de subagentes del §5 (I120-05a, `NONCOMPLIANT` como desviación autorizada).
- **Evidencia de ejecución:** [`closure-1-2-0-checks.json`](../../quality/experiments/closure-1-2-0-checks.json) (siete verificaciones sobre `dd9523d`, árbol limpio) y [`closure-1-2-0-clean-clone.json`](../../quality/experiments/closure-1-2-0-clean-clone.json) (clon limpio de `develop` con los repositorios de referencia ocultos).

## 1. Métricas (§129)

| Población | Unidad | Total | Examinada | Cualificada | Pendiente |
|---|---|---:|---:|---:|---:|
| Ramas Git | Rama | 11 (4 iniciales, `develop`, la de trabajo y 5 auxiliares locales) | 11 | 2 permanentes y 9 temporales con disposición | 4 remotas sin borrar (H-37) |
| Obligaciones individuales | Obligación | 406 (418 apartados) | 406 | 357 `SATISFIED` | 49 (27 `PARTIAL`, 1 `PENDING`, 1 `DEFERRED`, 17 `NOT_VERIFIED`, 3 `NONCOMPLIANT`) |
| Productos de trabajo | Tipo | 43 | 43 | 35 con ejemplos | 8 |
| Contratos individuales | Contrato | 40 | 40 | 35 | 5 (3 tipos sin contrato) |
| Relaciones semánticas | Relación | 12 | 12 | 12 | 0 |
| Normas | Estándar / condición | 7 / 91 | 7 / 91 | 0 aprobados; 23 condiciones automáticas | 7 por aprobar |
| Plantillas | Plantilla | 16 evaluadas | 16 | 7 creadas, 6 verificadas | 1 sin verificar (FR) |
| Mecanismos propios | Mecanismo | 28 (más 6 módulos de apoyo) | 28 | 28 con contrato | Ver inventario, §11 |
| Mecanismos de referencia evaluados | Mecanismo de Thyrox | 17 | 17 | 17 clasificados | 0 |
| Responsabilidades mezcladas | Hallazgo | 11 | 11 | 1 separada (cumplimiento) | 10 con disposición |
| Mecanismos trasladados | Mecanismo / módulo de pruebas | 14 / 8 | — | 14 | 0 |
| Mecanismos adaptados | Mecanismo | 1 propio inspirado en una referencia (`check_toctree.py`); 0 trasladados de Thyrox (sin licencia) | — | 1 | 0 |
| Dependencias de rutas | Origen | 14 | 14 | 14 con efecto | Todas hasta la migración |
| Documentos | Archivo de `docs/source` | 249 | 249 | 249 con disposición | 3 `DEFER` |
| Evidencias | Registro durable nuevo | 2 | 2 | 2 | 0 |
| Hallazgos | Entrada del registro | 37 hallazgos y 4 solicitudes | 37 | — | Ver el registro |

## 2. Pruebas (§130)

Regla anti doble conteo: cada prueba pertenece a una sola población, la del directorio de su archivo (`tests/populations.py`); la tabla sale de `pytest --population-summary` y figura en los dos registros JSON.

| Población | Passed | Failed | Skipped | Deselected |
|---|---:|---:|---:|---:|
| Producto | 546 (544 en el clon limpio) | 0 | 0 (2 en el clon limpio: build de ffmpeg no obtenida) | 15 (10 `windows`, 5 `network`) |
| Herramientas | 18 | 0 | 0 | 0 |
| Documentación | 49 | 0 | 0 | 0 |
| Gobernanza | 68 | 0 | 0 | 0 |
| Otras: verificadores 85, infraestructura de pruebas 21 | 106 | 0 | 0 | 0 |
| **Total sin duplicación** | **787** (785) | **0** | **0** (2) | **15** |

Las 691 satisfactorias de la 1.1.1 no eran todas pruebas del producto: las del producto son 561 recogidas, las mismas que antes; el crecimiento (802 frente a 706 recogidas) es de herramientas y no aumenta la cobertura funcional.

## 3. Respuestas (§131 a §136)

**Repositorio y Git.**
1. HEAD inicial: `main` = `origin/main` = `2409ffe8a0f4de7f1573e956af9805a41568b820`, árbol limpio.
2. `develop` no existía.
3. Se creó desde `main` = `2409ffe` y se publicó con seguimiento.
4. `main`, `close-qualification-gaps` (`2409ffe`), `instruction-1-1-0` (`5e1af48`) y `analyze-libvlcsharp-android` (`bb96157`).
5. Ninguna: las tres temporales eran antecesoras de `main` (`git merge-base --is-ancestor` = 0; `rev-list --left-right` 0 delante).
6. Las tres, en local con `git branch -d`; el borrado remoto fue rechazado (HTTP 403) y queda para el Responsable (H-37).
7. Por ascendencia antes de borrar y con los SHA finales registrados en el [registro de ramas](../repository-branches.md).
8. [Estándar de ramas, commits y hooks](../../standards/git-branches-commits-and-hooks.md): `main` estable, `develop` de integración, temporales por responsabilidad, promoción a `main` con ocho criterios.
9. `develop` = `dd9523de2b17a9928463b0450d578772ded92f2a` al escribir este informe (el commit que lo añade lo sigue).
10. `main` = `2409ffe`, sin cambios.
11. La rama de trabajo, cerrada en local tras integrar; su referencia remota no se puede borrar desde este entorno (H-37). Las cinco auxiliares eran locales y se cerraron.

**Referencias.**
12. Thyrox es referencia de conocimiento, no proveedor: se eliminó la interpretación vigente y se conservó su procedencia ([Thyrox, §11](../../knowledge-base/research/thyrox-analysis.md#11-naturaleza-de-la-referencia-120-18-y-22)).
13. Análisis de Thyrox, matriz de aplicabilidad, inventario de referencias, integración de marcos, modelo de productos, plan de continuidad, modelo de verificación, estrategia documental y registro de hallazgos (H-26).
14. Los 17 del §25, con los 16 criterios del §26 ([Thyrox, §13](../../knowledge-base/research/thyrox-analysis.md#13-evaluación-de-los-mecanismos-prioritarios-120-25-y-26)).
15. «Un rechazo no es un 0» (`ADOPT`).
16. El detector de `toctree` y la idea del veredicto indecidible (`ADAPT`).
17. Ninguna: Thyrox no tiene licencia que autorice copiar (`package.json` `UNLICENSED`, sin `LICENSE`).
18. Ninguna trasladada; el detector propio tiene 23 pruebas propias.
19. En el docstring del mecanismo, en el análisis de Thyrox (ruta y commit) y con el procedimiento de incorporación de la [investigación externa](../../knowledge-base/methodology/external-research.md).
20. Clon limpio de `develop` con los tres repositorios de referencia ocultos: siete verificaciones con código 0.
21. Thyrox, kaupamex-docs, el repositorio de Sphinx y los libros: solo para investigar o actualizar conocimiento.

**Herramientas.**
22. 28 mecanismos y 6 módulos de apoyo ([inventario](../../engineering/mechanism-inventory.md)).
23. Producto, verificación de requisitos y de cumplimiento, documentación, repositorio, investigación, experimentos, dependencias y orquestación (inventario, §3 y §4).
24. 11 hallazgos de mezcla (inventario, §6); el principal, `check_requirements_model.py`.
25. Requisitos, flujos, identificadores, enlaces, vistas generadas, decisiones, plan de E3, trazabilidad y, hasta la 1.2.0, cumplimiento de instrucciones (inventario, §8).
26. Requisitos, enlaces, plan y decisiones (los tres últimos `DEFER` hasta tener una biblioteca común).
27. Cumplimiento (`tools/governance/check_compliance.py`), anclas y secciones generadas (módulos de `tools/documentation/`).
28. `scripts/` se conserva solo para las órdenes de quien instala o valida el producto: `acquire_ffmpeg.py` y la campaña de Windows.
29. `tools/` por responsabilidad: documentation, requirements, governance, verification, research, experiments, repository; hooks en `.githooks/`.
30. 14 traslados en commits propios, la separación del verificador de cumplimiento, la raíz documental en una constante, hooks con `core.hooksPath`, poblaciones de pruebas y rama y población en el registro de ejecución.
31. Separar enlaces, plan y decisiones; unificar la escritura entre marcas; trasladar `acquire_ffmpeg.py` si se cambian los mensajes del producto; probar la campaña en Windows.
32. Porque ninguna necesidad real lo pedía y la instrucción lo prohíbe (§5 y §49); los mecanismos existentes bastan.
33. Documentación = autoridades; estado operativo = datos de ejecución no versionados; evidencia = registros versionados con su naturaleza; artefactos generados = vistas comprobadas ([verificación, §9](../../quality/verification-model.md#9-política-de-evidencia); inventario, §5).

**Normativa y análisis.**
34. Gestión de configuración; ramas, commits y hooks; representación RST; requisitos, modelado y trazabilidad; referencias e investigación externa; verificación y evidencia; separación de mecanismos ([normativa](../../standards/index.md)). Todos propuestos.
35. PMBOK 8 (configuración, línea base), BABOK 5.1 a 5.5, prácticas de Sphinx, Kaupamex y Thyrox como referencias, y las decisiones de ehangor marcadas como propias.
36. 43 tipos en 8 familias ([modelo de productos](../../knowledge-base/methodology/work-product-model.md)).
37. 40.
38. 35.
39. Requisito de stakeholder (no existe), registros de gestión y obligación (sin contrato); objetivo, interesado, actor y condición de fallo (campos desconocidos).
40. Caso de uso, requisito funcional, regla de negocio, requisito suplementario, decisión, hallazgo y experimento ([plantillas](../../standards/templates/index.md)).
41. Los 12 del §76, con factibilidad e identidad persistente añadidas (modelo, §22).
42. Las 12, con correcciones C10 a C12 ([relaciones, §6](../../knowledge-base/traceability/semantic-relations.md)).
43. C7 a C13 (H-32 a H-34), vocabularios no controlados (H-35) y defectos de forma (H-36).
44. Ninguna general: profundidad por necesidad; quedan BABOK capítulos 3, 4, 6, 7 y 8 y COSMIC para cuando se necesiten.

**Obligaciones y requisitos.**
45. 418 apartados (97, 81, 102 y 138).
46. 406 obligaciones individuales.
47. Una fila canónica con todas las procedencias; los apartados posteriores remiten a ella en la tabla de correspondencia.
48. Columna «Procedencia» y §4.1 de la matriz; ningún identificador renumerado.
49. I100-33 (FR de paso), I111-89b (recomendación de la 1.2.0 con una condición sin cumplir) e I120-05a (subagentes, autorizado).
50. La unidad pasó de apartado a obligación evaluable con criterio y veredicto propios; el verificador de cumplimiento comprueba la correspondencia completa.
51. Son de paso, con identificador posicional, sin catálogo canónico propio; el generador trunca dos pasos con lista (H-34).
52. Atomización con el procedimiento cualificado (18 pasos y 17 casos), identificadores asignados con correspondencia histórica y aprobación del Responsable ([FR, §6 y §7](../../requirements/functional-requirements.md#6-identidad-de-los-requisitos-111)).

**Documentación y calidad.**
53. Raíz configurable, detector de `toctree`, dependencias recalculadas, estándar RST propuesto, separación de cambios.
54. Las 14 de la [estrategia, §14](../../engineering/documentation-strategy.md#14-dependencias-de-rutas-111-60).
55. `check_toctree.py` (MyST y RST) y Sphinx; el verificador de requisitos aún no lee RST.
56. El verificador de requisitos (lector RST) y la construcción (`source_suffix`).
57. Construcción con `-W` y verificador de enlaces en verde; matriz de disposición comprobada uno a uno (249).
58. 561 recogidas (546 satisfactorias).
59. 241 recogidas en las demás poblaciones (herramientas, documentación, gobernanza, verificadores, infraestructura).
60. Los siete: format, lint, types, architecture, requirements (requisitos y cumplimiento), docs y tests.
61. Todos 0, en el repositorio y en el clon limpio.
62. Los 15 del frente de herramientas ([verificación, §11.6](../../quality/verification-model.md)), los 3 del detector de `toctree` y el de la tabla de correspondencia del verificador de cumplimiento.
63. Clon de GitHub en un directorio nuevo, entorno virtual nuevo, con `/tmp/kaupamex-docs`, `/tmp/thyrox` y `/tmp/sphinx` renombrados: siete verificaciones en verde; los hooks se activaron con `install` (`check` pasó de 1 a 0).
64. El lector RST del verificador de requisitos (necesario antes de convertir `requirements/`) y la aprobación de la normativa ([plan de continuidad, §10](../continuity-plan.md#10-continuidad-tras-la-120-106-110-a-113)).
65. Sí.
66. Sí.

## 4. Estado de cierre (§137)

| Ámbito | Estado real |
|---|---|
| Producto | `ANALYSIS` |
| Repositorio | `main` `PRESERVED`; `develop` `ESTABLISHED`; ramas históricas `RECONCILED`; ramas concluidas `CLOSED` en local, **remotas pendientes** (H-37); política de ramas e integración `ESTABLISHED` como propuesta |
| Referencias | Thyrox `IMPLEMENTATION_REFERENCE`; kaupamex-docs `METHODOLOGICAL_REFERENCE`; Sphinx `DOCUMENTATION_REFERENCE`; proveedor–consumidor `NOT_APPLICABLE`; dependencia externa `NOT_INTRODUCED`; aplicabilidad `RECONCILED`; procedencia `PRESERVED` |
| Ingeniería | Inventario `ESTABLISHED`; responsabilidades y contratos `QUALIFIED`; mezclas `IDENTIFIED`; organización y disposición de `scripts/` `QUALIFIED`; duplicados `NOT_INTRODUCED`; réplica de Thyrox `NOT_STARTED` |
| Documentación | Raíz `doc` y formato RST como objetivo; autoridades `PRESERVED`; identidad y gestión de configuración `ESTABLISHED` como propuesta; normativa `ESTABLISHED` sin aprobar; dependencias `RECONCILED`; preparación de la migración `PARTIAL` (falta el lector RST); migración y conversión `NOT_STARTED` |
| Análisis | Población `RECONCILED`; contratos `PARTIAL` (40 de 43, 35 cualificados); relaciones `QUALIFIED`; plantillas `PARTIAL` (6 de 7 verificadas); criterios `ESTABLISHED` |
| Gobierno | Obligaciones `RECONCILED`; autoridad de cumplimiento y evidencia histórica `PRESERVED`; frontera `PERSISTED` |
| Requisitos | Identificadores, estados y catálogo preliminar `PRESERVED`; método `QUALIFIED`; reconciliación masiva `NOT_STARTED` |
| Calidad | Poblaciones `CLASSIFIED`; contratos de verificación `QUALIFIED`; pruebas negativas y anulaciones `VERIFIED`; verificaciones finales y clon limpio independiente `VERIFIED`; evidencia `PRESERVED` |
| Arquitectura | Existente `PRESERVED`; futura `DEFERRED` |
| Desarrollo | E3, móviles y campaña de Windows `NOT_STARTED` |
| Publicación | Cambios `INTEGRATED_IN_DEVELOP`; promoción a `main` `NOT_PERFORMED`; rama de trabajo `CLOSED` en local, remota pendiente (H-37); árbol `CLEAN`; siguiente instrucción `ASSESSED` |
