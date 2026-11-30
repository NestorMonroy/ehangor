# systematic-debugging

Ante un fallo (gate, verificador, prueba, guion, integración), detener la
actividad afectada, comprender la causa con evidencia discriminante, corregir y
reverificar, sin repetir indefinidamente la misma estrategia.

- Autoridades: `.agents/context/common.md` §7;
  [coordinación de agentes, §8](../../../doc/project-management/agent-coordination.rst)
  (causas de fallo y no repetición de la
  misma estrategia);
  [modelo de verificación, §10](../../../doc/quality/verification-model.rst)
  (stop-on-error, controles de anulación).
- Práctica de origen: incidencias de RUN-1.4.2 (guion que rompió una
  `list-table` al tomar el comienzo de la tabla siguiente como fin de la
  última fila, rechazado por `check_compliance`; falso positivo de claves
  duplicadas del CSV por buscar subcadenas; asuntos de 51 caracteres rechazados
  por el *hook*).

## Propósito

Corregir la causa, no el síntoma, y dejar constancia de que la corrección
discrimina.

## Condiciones de uso

Cuando una orden termina con código distinto del esperado, un verificador da un
resultado inesperado o una integración produce conflictos o rupturas.

## Procedimiento

1. Detener la actividad afectada; seguir con las independientes.
2. Reproducir el fallo con la orden mínima, sin tuberías, leyendo su código.
3. Clasificar la causa: defecto localizado, falta de contexto, herramienta
   desconocida, dependencia, estrategia, recursos o bloqueo.
4. Formular una hipótesis y una comprobación que la distinga de las
   alternativas (por ejemplo, comparar la primera columna en lugar de buscar
   subcadenas).
5. Corregir; restaurar archivos dañados desde Git (`git checkout -- <archivo>`)
   antes de repetir un guion que los modificó.
6. Reverificar con la misma orden y con el gate afectado; si se cambió un
   verificador, demostrar que falla ante el defecto (control de anulación).
7. Registrar la incidencia en los hallazgos (síntoma, causa, corrección,
   evidencia); el coordinador la lleva al campo «Incidencias» del registro de
   ejecuciones.

## Restricciones

- No usar `--no-verify` ni debilitar un verificador o una prueba para pasar.
- No repetir la misma estrategia sin información nueva.
- Un error de entorno (por ejemplo, 403 de una página) no es un veredicto
  sobre el objeto investigado.

## Evidencia

Orden y código antes y después; diferencia aplicada; resultado del control de
anulación cuando corresponda.

## Resultado esperado

Causa identificada, corrección verificada e incidencia registrada.
