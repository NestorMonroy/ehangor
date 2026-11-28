# Sucesión desde queued-media-downloader

- **Responsabilidad:** registrar cómo ehangor sucede al producto `queued-media-downloader`: procedencia, inventario, disposición de cada elemento, equivalencia y resultado de la transición.
- **Estado:** transición de la instrucción ehangor 1.0.0 (2026-11-26 y 2026-11-27); reconciliada en la 1.1.0 (2026-11-27). Desde la 1.2.1 contiene solo la transición: las ejecuciones posteriores se identifican en el [registro de ejecuciones](../execution-register.md), y sus informes (1.1.0 y 1.2.0) se retiraron de aquí y se leen en Git con la orden que da ese registro (§5).

| Documento | Responsabilidad |
|---|---|
| [Línea base de procedencia](provenance-baseline.md) | Estado heredado verificado, exclusiones, licencias y diferencias funcionales |
| [Inventario y matriz de disposición](predecessor-inventory.md) | Censo de los 359 archivos del predecesor y la disposición de cada uno (generado) |
| [Equivalencia de pruebas](test-equivalence.md) | Correspondencia entre cada prueba de procedencia y su resultado en ehangor |
| [Informe final](final-report.md) | Cierre de la transición (ejecución 1.0.0): informe cuantitativo y respuestas a las preguntas de la instrucción (§94 y §95). Registro histórico |

El trabajo pendiente y la propuesta de la siguiente fase están en el [plan de continuidad](../continuity-plan.md). El cumplimiento de las instrucciones, incluida la 1.0.0, está en la [matriz de cumplimiento](../compliance-matrix.md), autoridad persistente desde la 1.1.1.

```{toctree}
:maxdepth: 1

provenance-baseline
predecessor-inventory
test-equivalence
final-report
```
