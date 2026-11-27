# Separación de responsabilidades y mecanismos de ingeniería

- **Responsabilidad:** estándar que fija cómo se separan el código del producto, los mecanismos de ingeniería, la documentación, las pruebas y la evidencia u operación, y qué debe cumplir cada mecanismo de ingeniería propio (hooks, verificadores, generadores, instrumentos de experimentos).
- **Estado:** estándar propuesto, establecido en la instrucción ehangor 1.2.0 (§29 a §35, §41 a §47 y §57). Rige desde su aprobación por el Responsable. **Define la norma; no inventaría ni organiza herramientas**: el inventario de mecanismos y su organización concreta pertenecen a la sección de [ingeniería](../engineering/index.md) ([inventario de mecanismos](../engineering/mechanism-inventory.md)).
- **Fuentes:** instrucción 1.2.0, §29 a §35 (separación de responsabilidades y contrato de los mecanismos) y §138 (no acumular mecanismos); [análisis de Thyrox](../knowledge-base/research/thyrox-analysis.md) como referencia, sin que Thyrox sea dependencia.

## 1. Necesidad

Hasta la 1.2.0, `scripts/` reunía hooks, verificadores, generadores, la orquestación de las siete verificaciones, la obtención de ffmpeg e instrumentos de experimentos, y `check_requirements_model.py` mezclaba varias responsabilidades (instrucción 1.2.0, §29 y §36). La 1.2.0 los separó en `tools/<responsabilidad>/` y `.githooks/` ([inventario, §9 y §10](../engineering/mechanism-inventory.md#9-organización-de-herramientas-41-a-45)). Sin una norma, separar o trasladar un mecanismo se decidiría por su ubicación o por cómo lo hace otro repositorio, y no por su responsabilidad y su contrato.

## 2. Naturalezas que se separan

| Naturaleza | Ubicación vigente | Regla |
|---|---|---|
| Código del producto | `ehangor/` | No importa mecanismos de ingeniería ni pruebas (hoy: 0 archivos de `ehangor/` importan `scripts` ni `tools`, `grep` del 2026-11-27) |
| Mecanismos de ingeniería | `tools/<responsabilidad>/` (documentation, requirements, governance, verification, research, experiments, repository); puntos de entrada de hooks en `.githooks/`; `scripts/` solo para las órdenes de quien instala o valida el producto (`acquire_ffmpeg.py`, campaña de Windows) | Cada uno con una responsabilidad y el contrato del §3 |
| Documentación | `docs/source/` | No contiene código ejecutable salvo `conf.py` |
| Pruebas | `tests/` | Las pruebas del producto y las de los mecanismos se distinguen al medir |
| Evidencia y estado operativo | Evidencia versionada en `quality/experiments/`; el estado operativo del usuario no se versiona | No se introduce `.ehangor/` (instrucción 1.2.0, §5); la evidencia no es autoridad del estado vigente |

## 3. Contrato de un mecanismo

Cada mecanismo de ingeniería declara (instrucción 1.2.0, §34): responsabilidad, entradas, salidas, códigos de salida según el contrato de veredictos ([verificación y evidencia, VE1](verification-and-evidence.md#3-condiciones-y-verificación)), población y exclusiones, dependencias, invocadores, pruebas y procedencia si se adaptó de una referencia. El contrato se registra en el inventario de mecanismos de la sección de ingeniería, no en este estándar.

## 4. Contrato del estándar

| Elemento | Contenido |
|---|---|
| Propósito | El del §1 |
| Alcance | Todo mecanismo de ingeniería propio y la separación de las cinco naturalezas del §2 |
| Autoridad | Lo aprueba el Responsable; lo aplica quien crea, cambia, separa o traslada un mecanismo |
| Elementos sujetos | Archivos de `tools/` y `scripts/`, hooks, verificadores, generadores, instrumentos de experimentos y sus pruebas |
| Excepciones | `conf.py` es código dentro de la documentación porque Sphinx lo exige |
| Relaciones | [Verificación y evidencia](verification-and-evidence.md); [estándar de Git](git-branches-commits-and-hooks.md) (hooks); [gestión de configuración](configuration-management.md) (nombres, traslados en commits propios); [caso de desarrollo](../engineering/development-case.md) (tabla de *scripts*); [referencias e investigación externa](references-and-external-research.md) (adaptación sin dependencia) |
| Procedimiento de aplicación | Antes de separar o trasladar: cualificar responsabilidad, contrato, dependencias, rutas y pruebas (instrucción 1.2.0, §47); el traslado en un commit propio y las siete verificaciones después |
| Mecanismos de verificación | §5 |
| Evidencia | Inventario de mecanismos; pruebas; clon limpio |
| Condiciones de revisión | Al completar el inventario de mecanismos; al trasladar el primer mecanismo; al decidir una organización candidata de herramientas |

## 5. Condiciones y verificación

| Condición | Criterio de cumplimiento | Verificación | Mecanismo |
|---|---|---|---|
| EM1. El código del producto no importa mecanismos de ingeniería ni pruebas | Ningún módulo de `ehangor/` importa `scripts` o `tests` | Automática (candidata) | Un contrato `forbidden` de `import-linter` (hoy no existe); la búsqueda del §2 |
| EM2. Cada mecanismo tiene una sola responsabilidad y su contrato registrado | El inventario de mecanismos lo registra | Revisión semántica | Inventario de mecanismos |
| EM3. Una responsabilidad mezclada se separa solo después de cualificarla | Existe la cualificación previa | Revisión semántica | — |
| EM4. Los mecanismos funcionan desde un clon, sin herramientas ni repositorios ajenos al proyecto | Siete verificaciones con 0 en un clon limpio | Evidencia experimental | Registro de clon limpio |
| EM5. El nombre de un mecanismo describe su responsabilidad, no la tarea que lo creó | — | Revisión semántica | — |
| EM6. Cada mecanismo reutilizable tiene pruebas | Existe al menos un módulo de `tests/` que lo ejerce | Automática (candidata) | Correspondencia entre `tools/`, `scripts/` y `tests/` (poblaciones de pruebas) |
| EM7. Un experimento vive en `tools/experiments/` y su resultado en `quality/experiments/`; su resultado no es autoridad | — | Revisión semántica | — |
| EM8. Un mecanismo adaptado de una referencia declara su procedencia y no la necesita para ejecutarse | Procedencia escrita; clon limpio sin la referencia | Revisión semántica y evidencia experimental | Clon limpio |
| EM9. Ni `scripts/` ni `tools/` acumulan mecanismos sin responsabilidad cualificada | — | Revisión semántica | — |

**Recuento:** 9 condiciones. Por clase (una condición mixta cuenta en cada clase que la verifica): automática 0, automática candidata 2 (EM1, EM6), revisión semántica 6 (EM2, EM3, EM5, EM7, EM8, EM9), evidencia experimental 2 (EM4, EM8), aprobación 0, externa 0.
