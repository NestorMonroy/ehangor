# experiment-reproduction

Ejecutar un experimento aislado de modo que su resultado sea evidencia y que
otro agente pueda reproducirlo desde el repositorio.

- Autoridades: [modelo de verificación, §9](../../../doc/quality/verification-model.rst)
  (clases de evidencia, registro de cierre);
  [coordinación de agentes](../../../doc/project-management/agent-coordination.rst)
  (política de versionado del Persistent Agent Workspace).
- Práctica de origen: experimentos de la 1.4.1 (transcripción en CPU,
  multiplexación sintética) y de la 1.4.2 (Qwen3-ASR en CPU, orden de
  Model2Vec), cuyos guiones quedaron fuera del repositorio (`/tmp/exp142`) y
  cuyo resultado sí se versionó en `doc/quality/experiments/`.

## Propósito

Separar el resultado publicado (evidencia canónica) de los medios para
reproducirlo, y conservar ambos sin duplicar.

## Condiciones de uso

Cuando una asignación pida medir, comparar o comprobar un comportamiento con
una ejecución; al recuperar un experimento anterior.

## Procedimiento

1. Registrar en el manifiesto las condiciones: hardware, sistema, versiones,
   modelo o entrada (URL, revisión, SHA-256, licencia), presupuesto de disco y
   commit de partida.
2. Guiones y configuración propios en
   `.agents/workspace/<task_id>/scripts/` y `configuration/`, declarados en
   `reproduction` del manifiesto. Los gates `format` y `lint` no examinan
   `.agents/workspace` (`pyproject.toml`, `extend-exclude`): los `.py` nuevos
   se comprueban con `ruff check <ruta>` y `ruff format --check <ruta>`
   (`.agents/context/common.md` §6); las copias conservadas de una ejecución
   anterior no se reformatean. `mypy` no los examina.
3. Descargas, entornos y salidas intermedias fuera del repositorio.
4. Ejecutar sin tuberías que oculten el código; registrar tiempo de CPU además
   del de pared si la máquina está compartida.
5. Resultado en un registro JSON en `doc/quality/experiments/` (autoridad de la
   evidencia; lo integra la coordinación con su fila de disposición). El
   workspace referencia ese JSON y no lo copia; si el JSON ya registra las
   condiciones, `executions` cita su ruta en lugar de repetirlas.
6. Al terminar, borrar lo descargado si el presupuesto lo exige, conservando
   URL, revisión y SHA-256.
7. Para comprobar las siete verificaciones como evidencia:
   `uv run python -m tools.verification.run_checks --record <ruta>.json` sobre
   un árbol limpio.
8. Registrar cada comprobación de reproducción en `verification` del
   manifiesto con el campo `reproduction_class`, uno de los cinco grados del
   §205 de la instrucción 1.4.3, y el fundamento en `summary`:
   - `media-recovery` (recuperación de medios): se localizaron los guiones,
     configuraciones y entradas y su identidad coincide (SHA-256 registrado o
     correspondencia con el resultado), sin ejecutarlos;
   - `reconstruction` (reconstrucción): un medio perdido se escribe de nuevo;
     nunca se presenta como el original;
   - `partial-reproduction` (reproducción parcial): se repite una parte (p. ej.
     la finalización desde las entradas conservadas, sin la inferencia) o el
     resultado coincide solo en parte;
   - `exact-reproduction` (reproducción exacta): la repetición desde los medios
     conservados da el mismo resultado byte a byte;
   - `independent-reproduction` (reproducción independiente): la repite otro
     entorno o agente, con versiones o máquina distintas, sin reutilizar sus
     salidas; la misma VM con las mismas versiones no es independiente.
   Un valor libre en `kind` no sustituye a `reproduction_class`.

## Restricciones

- No versionar pesos, medios de terceros, entornos ni builds.
- No afirmar reproducibilidad sin haber repetido la ejecución desde los medios
  conservados; si no se repitió, declararlo.
- Un hash identifica, no reconstruye: sin el contenido, la disposición es «no
  recuperado».

## Evidencia

Registro JSON versionado; guiones y configuración versionados en el
workspace; manifiesto con condiciones e identidades.

## Resultado esperado

Un experimento cuyo resultado tiene autoridad en `doc/quality/experiments/` y
cuyos medios de reproducción están en `.agents/workspace/<task_id>/`.
