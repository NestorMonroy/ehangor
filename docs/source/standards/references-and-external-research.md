# Referencias e investigación externa

- **Responsabilidad:** estándar de cómo ehangor cita fuentes, enlaza documentos y usa referencias externas (repositorios, libros, plataformas), y de las obligaciones que rigen la investigación externa, remitiendo a su metodología.
- **Estado:** estándar propuesto, establecido en la instrucción ehangor 1.2.0 (§57 y §58). Rige desde su aprobación por el Responsable. El procedimiento de investigación sigue en la [metodología de investigación externa](../knowledge-base/methodology/external-research.md); este estándar no lo repite.
- **Fuentes:** instrucción 1.2.0, §18 a §23 (naturaleza de las referencias, independencia, licencias y procedencia); [matriz canónica de aplicabilidad](../knowledge-base/research/applicability-matrix.md).

## 1. Necesidad

ehangor investiga repositorios (`kaupamex-docs`, Thyrox, Sphinx), libros (BABOK v3, PMBOK 8, *UML en 24 horas*) y plataformas. La instrucción 1.2.0 corrige que Thyrox se interpretara como proveedor de ehangor (§18): una referencia mal clasificada se convierte en dependencia. Hace falta una norma que fije que toda referencia es conocimiento y no dependencia, cómo se cita para que se pueda comprobar, y qué hace falta para que lo investigado entre en ehangor.

## 2. Contrato del estándar

| Elemento | Contenido |
|---|---|
| Propósito | El del §1 |
| Alcance | Citas a fuentes, enlaces internos y externos, uso de repositorios de referencia, incorporación de prácticas o mecanismos externos, material de terceros de `knowledge-base/references/` |
| Autoridad | Lo aprueba el Responsable; lo aplica quien investiga, cita o incorpora. Incorporar una práctica al alcance del producto es una decisión del Responsable |
| Elementos sujetos | Enlaces, citas, documentos de `knowledge-base/research/`, búsquedas de `quality/experiments/`, filas de la matriz de aplicabilidad, material de terceros |
| Excepciones | Los enlaces rotos del material de terceros se informan y no hacen fallar la verificación, porque ese material no se modifica |
| Relaciones | [Metodología de investigación externa](../knowledge-base/methodology/external-research.md) (procedimiento, afirmaciones de ausencia, restricciones cambiantes); [inventario de referencias](../knowledge-base/research/reference-inventory.md); [matriz de aplicabilidad](../knowledge-base/research/applicability-matrix.md); [gestión de configuración, N9](configuration-management.md#8-estándar-de-nombres-59) |
| Procedimiento de aplicación | La secuencia y el procedimiento para repositorios externos de la metodología; para adoptar, la clasificación en la matriz de aplicabilidad y la decisión que corresponda |
| Mecanismos de verificación | §3 |
| Evidencia | Documentos de investigación con referencia y commit; búsquedas versionadas; clon limpio sin las referencias |
| Condiciones de revisión | Al incorporar una referencia nueva; al cambiar una restricción externa consultada; al convertir a RST (referencias por etiqueta) |

## 3. Condiciones y verificación

| Condición | Criterio de cumplimiento | Verificación | Mecanismo |
|---|---|---|---|
| RF1. Los enlaces internos resuelven, con su ancla | El verificador no informa de enlaces rotos en documentos propios | Automática | `check_requirements_model.py` (enlaces) y construcción con `-W` |
| RF2. Una cita a un libro lleva su localizador (capítulo, sección o página); una cita a un repositorio, la ruta y el commit | — | Revisión semántica | — |
| RF3. No se atribuye a una fuente lo que no dice; una afirmación de ausencia se respalda con una búsqueda reproducible | La búsqueda y su salida están versionadas | Evidencia experimental y revisión semántica | Búsquedas de `quality/experiments/` |
| RF4. Las referencias se usan en solo lectura y ninguna es dependencia de ejecución, construcción, gestión ni verificación | Las siete verificaciones pasan desde un clon limpio sin las referencias | Evidencia experimental | Registro de clon limpio ([estándar de Git, P3](git-branches-commits-and-hooks.md#4-promoción-de-develop-a-main)) |
| RF5. Toda práctica externa que se adopta tiene su clasificación de aplicabilidad y su procedencia | Fila en la matriz de aplicabilidad o tabla de procedencia en su estándar | Revisión semántica | — |
| RF6. La investigación no cambia por sí sola el alcance del producto | Un hallazgo que afecta al alcance pasa por el control de cambios | Aprobación | [Gobierno, §5](../project-management/governance.md#5-control-de-cambios) |
| RF7. El material de terceros no se modifica | Sus enlaces rotos se informan aparte; ningún commit lo cambia salvo su incorporación | Automática para el informe; revisión semántica para el cambio | `check_requirements_model.py` (terceros) |
| RF8. El material incorporado declara licencia y procedencia | — | Revisión semántica | Inventario de referencias |
| RF9. Una restricción externa cambiante se cita con su fecha de consulta | — | Externa y revisión semántica | — |
| RF10. Un inventario de una referencia corresponde uno a uno con los archivos del commit examinado | `reference_inventory.py` termina con 0 | Automática (candidata) | `scripts/experiments/reference_inventory.py`, con pruebas propias pero fuera de las siete verificaciones |

**Recuento:** 10 condiciones. Por clase (una condición mixta cuenta en cada clase que la verifica): automática 2 (RF1, RF7), automática candidata 1 (RF10), revisión semántica 6 (RF2, RF3, RF5, RF7, RF8, RF9), evidencia experimental 2 (RF3, RF4), aprobación 1 (RF6), externa 1 (RF9).
