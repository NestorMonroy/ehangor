# Coordinación e integración de frentes

Actividad `agent-integration-coordination` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar los contextos de asignación entregados a los frentes y los guiones y registros de integración de la coordinación.

## Autoridades de destino

- `doc/project-management/execution-register.rst`
- `doc/project-management/agent-coordination.rst`

## Evidencia publicada

- (ninguno)

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `assignments/vision-and-domain-analysis-context.md` | assignment | `1ac7087027b7…` | sin hash registrado |
| `assignments/multimedia-and-local-inference-context.md` | assignment | `3827481a611a…` | sin hash registrado |
| `assignments/differential-research-context.md` | assignment | `5ef07651c330…` | sin hash registrado |
| `scripts/merge-multimedia-run.sh` | script | `fc081f53e4e8…` | sin hash registrado |
| `scripts/merge-differential-run.sh` | script | `1a6ec5e58534…` | sin hash registrado |
| `results/merge-log.txt` | result | `53e0833d61ae…` | sin hash registrado |
| `results/regen-log.txt` | result | `c0b8308e19e8…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `scripts/merge-*.sh` fusionaban `ws/<frente>` con `--no-ff` y registraban si el frente tocó autoridades compartidas (results/merge-log.txt); results/regen-log.txt registra las regeneraciones de la vista de disposición.

## Limitaciones

- (ninguno)

## No conservado (con disposición)

- `/tmp/ctx140/common.md, /tmp/ctx141/common.md, /tmp/ctx142/common.md` — SUPERSEDED: Contexto común anterior sustituido por el contexto persistente
- `/tmp/ctx141/instr141.txt, /tmp/ctx141-audit-instr.txt, /tmp/ctx142-obl-instr.txt` — DISCARDED: Copias de instrucciones operativas del Responsable
- `/tmp/ctx141/risks.py` — INTEGRATED: 11/11 identificadores R-43 a R-53 presentes
- `/tmp/ctx141/fix_index.py` — DISCARDED: Corrección puntual de un conflicto de fusión del índice
- `/tmp/ctx141/dd-before.rst` — SUPERSEDED: Copia de la vista generada
- `/tmp/ctx140 y /tmp/ctx141 (registros *.log, html-c, ffmpeg-html)` — DISCARDED: Salidas de gates y construcciones

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
