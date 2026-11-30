# differential-evaluation

Comparar un mecanismo, práctica o comportamiento de una referencia con lo que
ehangor ya tiene, por responsabilidad y comportamiento, y darle una disposición
con el vocabulario existente.

- Autoridades: [matriz de aplicabilidad](../../../doc/knowledge-base/research/applicability-matrix.rst)
  (clasificaciones `ADOPT` … `NOT_EVALUATED`);
  [trazabilidad](../../../doc/requirements/traceability.rst) (cobertura
  `ALREADY_COVERED` … `UNVERIFIED`);
  [metodología de investigación externa](../../../doc/knowledge-base/methodology/external-research.rst).
- Práctica de origen: profundización diferencial de la 1.4.2 (`ws/coverage`,
  matriz diferencial) y evaluación de Thyrox (1.2.0, 1.4.3 §48).

## Propósito

Decidir con fundamento si algo de una referencia aporta a ehangor, sin
confundir coincidencia de nombre con equivalencia ni disponibilidad con
autorización.

## Condiciones de uso

Al evaluar una referencia externa (repositorio, aplicación, libro), un
candidato funcional frente al modelo vigente o una práctica de otro proyecto.

## Procedimiento

1. Identificar el elemento por referencia, revisión y ruta.
2. Para cada elemento, registrar los doce puntos (1.4.3, §48): problema que
   resuelve; contrato efectivo; evidencia disponible; dependencias;
   restricciones; complejidad; estado de cualificación; cobertura existente en
   ehangor (con la autoridad o el código que la da); necesidad real (con su
   `NEED-NN`, regla o caso de uso, o su ausencia); aplicabilidad; disposición
   recomendada; condiciones de reutilización (licencia leída en la revisión).
3. Buscar la cobertura existente por comportamiento: leer la autoridad o el
   código de ehangor que realiza la responsabilidad, no solo buscar el nombre.
4. Disposición: clasificación de aplicabilidad para mecanismos y prácticas;
   cobertura para comportamientos del producto. No crear otra taxonomía; la
   equivalencia con las categorías del §49 de la 1.4.3 se declara en la
   autoridad de aplicabilidad.
5. Si la evidencia nueva contradice una disposición anterior, conservar la
   anterior, la evidencia nueva, el fundamento, el impacto y la nueva
   disposición (common.md §8).
6. Persistir con `findings-preservation`.

## Restricciones

- Sin licencia aplicable no se copia: se identifica el contrato y, si se
  justifica, se propone una realización propia (1.4.3, §50).
- La reutilización de código no se presume la alternativa de menor costo.
- Una referencia es conocimiento, no dependencia.

## Evidencia

Tabla de los doce puntos por elemento con rutas y revisiones; nivel de
evidencia de cada celda; búsquedas de ausencia con su método completo.

## Resultado esperado

Filas propuestas para la matriz de aplicabilidad o la trazabilidad, con
disposición fundada y autoridad de destino.
