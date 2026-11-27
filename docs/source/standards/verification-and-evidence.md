# Verificación, calidad y evidencia

- **Responsabilidad:** estándar de las obligaciones de verificación y de evidencia de ehangor: qué debe cumplir un verificador, cuándo se verifica, qué cuenta como evidencia y qué no puede declararse sin ella, remitiendo al modelo de verificación para el detalle.
- **Estado:** estándar propuesto, establecido en la instrucción ehangor 1.2.0 (§57 y §58). Rige desde su aprobación por el Responsable. El inventario de verificadores, el contrato de veredictos, los criterios de cualificación y la política de evidencia siguen en el [modelo de verificación](../quality/verification-model.md); este estándar no los duplica.
- **Fuentes:** instrucciones 1.1.0 y 1.1.1 (verificación y evidencia) y 1.2.0 (§59, §94 a §100), tal como las recoge el modelo de verificación.

## 1. Necesidad

El modelo de verificación describe qué garantiza cada verificador y qué no; el caso de desarrollo fija las siete verificaciones. Falta el lugar que diga cuáles de esas reglas son obligatorias para todo trabajo y cómo se comprueba cada una. Las lecciones registradas (un validador cuyo código enmascaró una tubería, una población vacía que pudo dar un resultado satisfactorio) muestran que una regla de verificación sin control se incumple sin que nadie lo vea.

## 2. Contrato del estándar

| Elemento | Contenido |
|---|---|
| Propósito | El del §1 |
| Alcance | Verificadores propios, las siete verificaciones, pruebas, experimentos y evidencia que respalda estados o decisiones. No decide qué pruebas tiene el producto |
| Autoridad | Lo aprueba el Responsable; lo aplica quien ejecuta verificaciones, escribe un verificador o declara un resultado |
| Elementos sujetos | Códigos de salida, registros de ejecución, evidencia versionada, declaraciones de cumplimiento |
| Excepciones | La validación en Windows se ejecuta en la campaña final, no en cada cambio, por decisión del Responsable ([plan de E2, §7](../project-management/iteration-plan-e2.md#7-campaña-final-de-validación-en-windows); [ADR-0029](../architecture/decisions/adr-0029-process-tree-termination-on-windows.md)); mientras tanto se declara pendiente |
| Relaciones | [Modelo de verificación](../quality/verification-model.md) (contrato de veredictos §2, criterios de cualificación §8, [política de evidencia §9](../quality/verification-model.md#9-política-de-evidencia)); [caso de desarrollo](../engineering/development-case.md#comprobaciones-locales-antes-de-integrar-en-main) (siete verificaciones, estados del producto, definición de terminado); [estándar de Git](git-branches-commits-and-hooks.md) (hooks y gates) |
| Procedimiento de aplicación | Comprobaciones acotadas durante el trabajo; las siete antes de publicar; registro de cierre y clon limpio al cerrar una instrucción |
| Mecanismos de verificación | §3 |
| Evidencia | Registros de `run_checks.py --record`, registros de clon limpio, experimentos de `quality/experiments/` |
| Condiciones de revisión | Al añadir o trasladar un verificador; al cambiar las siete verificaciones; ante un falso verde detectado |

## 3. Condiciones y verificación

| Condición | Criterio de cumplimiento | Verificación | Mecanismo |
|---|---|---|---|
| VE1. Todo verificador distingue coherente (0), incoherente (1) y sin veredicto (2); una población vacía nunca es un resultado satisfactorio | Pruebas negativas del verificador | Automática | Pruebas de `tests/` de cada verificador, ejecutadas por `pytest` |
| VE2. El código que decide si se continúa se lee directamente, sin tuberías que lo enmascaren | — | Automática en `run_checks.py` y los hooks; revisión semántica en secuencias manuales | `tools/verification/run_checks.py` (stop-on-error); procedimiento del caso de desarrollo |
| VE3. Las siete verificaciones pasan antes de publicar | — | Automática | Hook `pre-push` |
| VE4. Una prueba no ejecutada nunca cuenta como satisfactoria; la evidencia de Linux nunca cuenta como validación en Windows | Los resultados distinguen ejecutadas, omitidas y no ejecutadas | Revisión semántica y externa (requiere el entorno Windows) | — |
| VE5. Lo que respalda un estado vigente se versiona o se regenera con una orden versionada; la evidencia temporal no se cita | Clase de evidencia de la política | Revisión semántica | — |
| VE6. El cierre de una instrucción conserva el registro con los campos de la política de evidencia | El registro existe con `commit`, órdenes, entorno, fecha, códigos y `worktree_clean` | Automática para los campos; evidencia experimental para la ejecución | `run_checks.py --record` |
| VE7. Los mecanismos propios funcionan desde un clon limpio, sin las referencias | Siete verificaciones con 0 en el clon | Evidencia experimental | Registro de clon limpio |
| VE8. Una corrección de un verificador tiene una prueba discriminante que falla al anularla | Control de anulación registrado | Evidencia experimental | Controles de anulación del modelo de verificación |
| VE9. Un resultado satisfactorio de consistencia estructural no se declara corrección semántica ni aprobación | — | Revisión semántica | — |
| VE10. Un verificador nuevo se cualifica con los criterios del modelo de verificación antes de confiar en él | — | Revisión semántica | — |

**Recuento:** 10 condiciones. Por clase (una condición mixta cuenta en cada clase que la verifica): automática 4 (VE1, VE2, VE3, VE6), automática candidata 0, revisión semántica 5 (VE2, VE4, VE5, VE9, VE10), evidencia experimental 3 (VE6, VE7, VE8), aprobación 0, externa 1 (VE4).
