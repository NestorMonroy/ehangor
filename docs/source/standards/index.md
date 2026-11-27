# Normativa

- **Responsabilidad:** autoridad normativa propia de ehangor: distinguir las piezas normativas, fijar el contrato que cumple cada estándar y cómo se verifica cada una de sus condiciones, y catalogar los estándares vigentes o propuestos con la necesidad que satisface cada uno.
- **Estado:** propuesta normativa establecida en la instrucción ehangor 1.2.0 (§55 a §59). Cada estándar rige desde su aprobación por el Responsable; hasta entonces orienta el trabajo. La aprobación no cambia por publicar un commit ([gestión de configuración, §6](configuration-management.md#6-criterios-de-gestión-de-configuración-57)).
- **Ubicación:** `docs/source/standards/` prepara la ubicación objetivo `doc/standards/` (§56). Forma parte de la raíz documental vigente `docs/source/`; no es una segunda raíz. Se traslada con el resto del árbol según la [estrategia documental](../engineering/documentation-strategy.md#16-separación-de-cambios-111-62).

## 1. Qué gobierna y qué no

La normativa dice **qué es obligatorio en ehangor y cómo se comprueba**. No explica por qué una práctica es buena (eso es la base cognitiva), no decide el alcance ni las prioridades (gestión del proyecto), no contiene requisitos del producto ni decisiones de arquitectura, y no es evidencia.

| Autoridad | Responsabilidad | Relación con la normativa |
|---|---|---|
| [Base de conocimiento](../knowledge-base/index.md) | Fundamentos, metodología, investigación y material de referencia | Un estándar cita los fundamentos como fuentes; un fundamento **no obliga** por sí mismo (§58) |
| [Gestión del proyecto](../project-management/index.md) | Gobierno, roles, decisiones, líneas base, planes, cumplimiento de instrucciones | Las decisiones del Responsable (`D-n`) y las instrucciones son el origen de las políticas; la normativa no decide el alcance |
| [Requisitos](../requirements/index.md) | Qué debe hacer el producto | Un estándar fija cómo se escriben y relacionan los requisitos remitiendo a sus autoridades; no contiene requisitos |
| [Arquitectura](../architecture/index.md) | Diseño implementado, arquitectura objetivo, ADR | Las convenciones de código siguen en sus ADR (ADR-0011, ADR-0019); la normativa no decide arquitectura |
| Documentación de utilización | Guías de uso del producto | No existe en esta etapa ([estrategia documental, §9](../engineering/documentation-strategy.md#9-estructura-candidata-con-raíz-doc-111-44-a-46)) |
| [Calidad](../quality/index.md) | Verificadores, experimentos y evidencia | La normativa fija qué condición se comprueba y con qué clase de verificación; la evidencia vive en calidad |
| [Ingeniería](../engineering/index.md) | Caso de desarrollo, procedimientos técnicos, inventario y organización de herramientas | Los procedimientos de ingeniería aplican normas; la normativa no inventaría herramientas |

## 2. Piezas normativas

Cada término nombra una cosa distinta. **No se usan como sinónimos** (§55): un documento de esta sección es un estándar; cada condición numerada dentro de él es una norma.

| Pieza | Definición en ehangor | Obliga | Ejemplo en ehangor |
|---|---|---|---|
| Principio | Enunciado rector general que orienta las decisiones cuando ninguna norma concreta las resuelve. No se verifica directamente: se verifica la norma que lo concreta. Prevalece sobre las demás piezas en caso de conflicto | Sí, como orientación | «La identidad de un producto de trabajo se determina por su responsabilidad» (instrucción 1.2.0, §60); los principios del §3 de la instrucción |
| Política | Decisión del Responsable que fija una intención obligatoria para un ámbito sin detallar cómo se cumple | Sí | Sin GitHub Actions ([ADR-0021](../architecture/decisions/adr-0021-tdd-and-windows-validation-without-ci.md)); no crear etiquetas por instrucción operativa (instrucción 1.2.0, §14); ninguna referencia externa es dependencia (§22) |
| Norma | Regla obligatoria individual, con un criterio de cumplimiento que permite decidir si se cumple | Sí | N1 del [estándar de nombres](configuration-management.md#8-estándar-de-nombres-59); cada condición numerada de un estándar |
| Estándar | Conjunto cohesionado de normas sobre un ámbito, con el contrato del §3 de este documento. Es la unidad documental de esta sección | Sí, por sus normas | [Gestión de configuración documental](configuration-management.md) |
| Convención | Norma que elige una forma entre alternativas equivalentes; su valor es la uniformidad, no la corrección | Sí, dentro de su estándar | *kebab-case* en los nombres; mensajes al estilo de Tim Pope; caracteres de subrayado de los encabezados RST |
| Directriz | Recomendación que orienta el juicio sin obligar. Apartarse de ella no es un incumplimiento, pero se explica si alguien lo pregunta | No | Preferir `list-table` para tablas largas en RST |
| Procedimiento | Secuencia ordenada de pasos que aplica una o más normas, con entradas, salidas y un punto de comprobación | Sí, cuando un estándar lo exige | [Procedimiento de commit y publicación](../engineering/development-case.md#procedimiento-de-commit-y-publicación-stop-on-error); [actualización de yt-dlp](../engineering/yt-dlp-update-procedure.md) |
| Técnica | Forma de realizar una tarea, independiente de quién la exige. No obliga por sí misma: la exige un procedimiento o un estándar | No | `git merge-base --is-ancestor` para comprobar la ascendencia; técnicas de BABOK v3 ([integración de marcos](../knowledge-base/methodology/framework-integration.md)) |
| Plantilla | Estructura reutilizable para producir un producto de trabajo. Deriva del contrato del producto y no lo sustituye | No; obliga el contrato | [Plantillas metodológicas](templates/index.md) |
| Criterio | Condición que permite decidir si algo cumple | — (lo usa una norma o un control) | Criterio de cumplimiento de una norma; criterios de promoción de `develop` a `main` |
| Control | Mecanismo o actividad que comprueba un criterio y actúa sobre el resultado: bloquea, avisa o registra. Un *gate* es un control que bloquea el avance | — | Hook `commit-msg`, hook `pre-push`, las siete verificaciones de `scripts/run_checks.py`, revisión del Responsable |
| Evidencia | Registro que demuestra que un hecho ocurrió o que un criterio se cumplió | — | Registro de cierre con códigos de salida ([política de evidencia](../quality/verification-model.md#9-política-de-evidencia)) |

**Fundamento frente a obligación (§58).** Un fundamento de la base de conocimiento explica qué significa un concepto o qué recomienda una fuente; una norma de ehangor es una decisión propia. Un estándar cita sus fuentes, pero **no atribuye a BABOK, PMBOK 8, UML ni GRAPPLE convenciones decididas para ehangor**: cuando una regla es propia, el estándar lo dice.

**Prevalencia.** Ante un conflicto: la instrucción vigente del Responsable, después los principios, las políticas, los estándares y los procedimientos; las directrices nunca prevalecen sobre una norma. La referencia metodológica `kaupamex-docs` declara la misma precedencia del principio sobre estándares y procedimientos ([análisis de kaupamex-docs, §8](../knowledge-base/research/kaupamex-analysis.md#8-estructura-normativa-110)). Un conflicto encontrado se registra como hallazgo; no se resuelve editando la pieza de menor rango para que coincida.

## 3. Contrato de un estándar

Cada estándar de esta sección declara los doce elementos del §58, en este orden:

| Elemento | Qué responde |
|---|---|
| Propósito | Qué necesidad satisface (§57: no hay norma sin necesidad identificada) |
| Alcance | Dónde se aplica y dónde no |
| Autoridad | Quién lo aprueba y quién lo aplica |
| Elementos sujetos | Qué artefactos, actos o mecanismos gobierna |
| Condiciones | Las normas, numeradas dentro del estándar |
| Excepciones | Casos que no cumplen una condición sin incumplir el estándar, con su justificación |
| Relaciones | Autoridades a las que remite y que no duplica |
| Criterios de cumplimiento | Cómo se decide que cada condición se cumple |
| Procedimiento de aplicación | Pasos o procedimiento existente que lo aplica |
| Mecanismos de verificación | Control que comprueba cada condición y su clase (§4) |
| Evidencia | Qué queda registrado y dónde |
| Condiciones de revisión | Cuándo se revisa el estándar |

Las condiciones de cada estándar se presentan en una tabla con su criterio de cumplimiento y su verificación; así los elementos «condiciones», «criterios de cumplimiento» y «mecanismos de verificación» se leen juntos. **Los identificadores de condición (`G1`, `N1`…) son locales a su estándar**: sirven para citarlas, no son un sistema de identificadores globales (§65).

## 4. Clases de verificación

Cada condición declara cómo se comprueba (§59). **No se automatiza con expresiones regulares lo que exige juicio**: un mecanismo ejecutable solo comprueba lo que puede determinar válidamente.

| Clase | Significado | Ejemplo |
|---|---|---|
| Automática | Un mecanismo ejecutable versionado la decide con un código de salida. Se indica el mecanismo | Longitud del asunto del commit (`scripts/check_commit_message.py`) |
| Automática (candidata) | Es decidible por una orden, pero ningún control integrado la ejecuta todavía. Se indica la orden; se cuenta aparte, nunca como verificación existente | Identidad de autor y *committer* de los commits nuevos |
| Revisión semántica | Exige juicio sobre el significado; la hace un rol con criterio explícito | Asunto en imperativo; que un nombre describa la responsabilidad |
| Evidencia experimental | Se demuestra ejecutando algo y conservando el resultado | Verificación desde un clon limpio |
| Aprobación | Depende de una decisión del Responsable registrada | Promoción de `develop` a `main` |
| Externa | Depende de condiciones fuera del repositorio | Política de red del entorno; configuración de GitHub |

## 5. Catálogo de estándares

| Estándar | Ámbitos (§57) | Necesidad que satisface |
|---|---|---|
| [Gestión de configuración documental](configuration-management.md) | Identidad documental, gestión de configuración, nomenclatura, metadatos | Que cada producto de trabajo tenga una identidad estable por su responsabilidad, un estado declarado y un nombre comprobable, sin copias por instrucción operativa |

## 6. Plantillas

Las plantillas metodológicas están en [`templates/`](templates/index.md), preparación de `doc/standards/templates/`. Las plantillas de presentación de Sphinx irían en `_templates/` en la raíz documental (objetivo `doc/_templates/`); hoy no existe ninguna y no se crea el directorio sin una plantilla real. **Las dos responsabilidades no se mezclan** (§75): una plantilla metodológica estructura un producto de trabajo; una de presentación cambia cómo se dibuja el sitio.

```{toctree}
:maxdepth: 1

configuration-management
templates/index
```
