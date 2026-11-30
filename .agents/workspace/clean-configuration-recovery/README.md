# clean-configuration-recovery

Prueba de recuperación desde una configuración limpia (instrucción ehangor
1.4.3, §203–§206). Rol `qa` con apoyo de `devops`. Contenido operativo; **no es
una autoridad**: las autoridades de destino (`manifest.json`,
`target_authorities`) prevalecen.

## Qué se hizo

Una sesión nueva, sin la conversación ni temporales de otras actividades,
clonó el repositorio con `git clone --no-hardlinks` en un directorio
desechable, desprendió `97b50c5`, instaló el entorno con `uv sync --offline` y:

1. Localizó los once elementos del §204 desde `README.md`
   (`findings/documentary-recovery.md`).
2. Ejecutó los gates en el clon: `run_checks` (siete PASSED) y
   `sphinx-build -E -W` (código 0) (`results/gates.json`).
3. Recuperó tres experimentos (§205) (`findings/experimental-recovery.md`).
4. Comprobó la independencia de ejecución (§206) y las dependencias no
   declaradas (§203) (`findings/independence.md`).

El directorio desechable se borró al terminar.

## Resultado resumido

| Parte | Resultado |
|---|---|
| §204 | 10 elementos encontrados, 1 ambiguo (decisiones pendientes); 2 enlaces rotos en contratos de rol; `.agents/` sin enlace desde los puntos de entrada |
| §205 | FTS: reproducción exacta. Multiplexación: reproducción parcial (MKV distintas, como se declara). Sonda de integración: exacta sobre los commits registrados (no referenciados) y reconstrucción con los mismos veredictos. Línea de integración de la 1.4.2: ver `findings/experimental-recovery.md` |
| §206 | Sin dependencia de ejecución de Thyrox, referencias ni `/tmp`; coincidencias de la búsqueda clasificadas como referencia documental o dato de prueba |
| §203 | Sin dependencia de la conversación, de un agente ni de un proveedor de IA; tres casos de temporales no preservados; caché de uv como condición de entorno |

Propuestas (no aplicadas): `findings/proposals.md`.

## Contenido

| Ruta | Papel |
|---|---|
| `assignment.md` | Contrato de asignación |
| `findings/documentary-recovery.md` | §204 y gates |
| `findings/experimental-recovery.md` | §205 |
| `findings/independence.md` | §206 y §203 |
| `findings/proposals.md` | Propuestas para autoridades y actividades |
| `scripts/check-documentary-recovery.py` | Enlaces, rutas de entrada, índice del workspace, menciones de `/tmp`, referencias inversas |
| `scripts/classify-tmp-references.py` | Clasificación léxica de las líneas de `doc/` con `/tmp/` |
| `scripts/check-runtime-independence.py` | Búsquedas, fuentes de `uv.lock` y origen de los módulos de `ehangor --help` |
| `scripts/compare-muxing-run.py` | Comparación de una ejecución de `run.sh` con la evidencia publicada |
| `scripts/diff-json-paths.py` | Rutas de clave distintas entre dos JSON |
| `scripts/reconstruct-synthetic-probe.sh` | Reconstrucción de la sonda de `integration-consistency` |
| `results/` | Salidas de los guiones y registros pequeños |

## Cómo reproducir

Desde la raíz de un clon desechable de `97b50c5` con `uv sync` hecho
(`W=.agents/workspace/clean-configuration-recovery` en una copia de esta rama):

```shell
python3 -I $W/scripts/check-documentary-recovery.py <clon> > documentary-recovery.json
python3 -I $W/scripts/classify-tmp-references.py <clon> > doc-tmp-references.json
python3 -I $W/scripts/check-runtime-independence.py <clon> > runtime-independence.json
python3 -I .agents/workspace/recovery-inventory/scripts/verify_preserved.py
```

Los comandos de cada experimento están en `findings/experimental-recovery.md`.
`reconstruct-synthetic-probe.sh` crea commits en el clon que se le pasa: solo
sobre un clon desechable.
