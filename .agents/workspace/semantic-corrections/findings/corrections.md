# Correcciones de la auditoría semántica AS-01 a AS-09 (1.4.3, §200)

Fuente: `.agents/workspace/independent-audit/findings/audit-semantic-97b50c5.md`
(leída completa). Base: `8dd4824` (rama `ws/semantic-corrections`). Cada
hallazgo se comprobó contra el árbol antes de corregirlo; la evidencia es
Inspeccionado (ruta:línea en `8dd4824`) salvo donde se indica Ejecutado.
Inferencias marcadas como **[Inferencia]**.

## 1. Tabla de disposiciones

| Hallazgo | Comprobación | Disposición | Commit | Verificación |
|---|---|---|---|---|
| AS-01 | Se sostiene, con una precisión (§2.1) | CORRECTED | `6c96540` | `scripts/check-adr-audit-points.py`: `8dd4824` 41 fichas, 18 problemas (9 fichas × punto ausente y rango), código 1; tras el commit 0 problemas, código 0 (Ejecutado) |
| AS-02 | Se sostiene | PARTIALLY_CORRECTED | `6c96540`, `a1f041e`, `9c5a6bf` | Tensión registrada en `adr-audit.md` (ADR-0032, puntos 9, 15, 16; §148; R-A5), ADR-0032 `:Revalidación (1.4.3):`, multiplataforma §17.5 y trazabilidad §14.1. Falta el índice de decisiones y el plan de continuidad (fuera de alcance: `proposals.md`, P-1 y P-2). La decisión es del Responsable (R-A5) |
| AS-03 | Se sostiene; además `documentation-strategy.rst:703` no estaba entre las líneas cambiadas por la ejecución (el diff tocó la línea 607) | CORRECTED | `fd32f47` | `git grep "diccionario canónico" -- doc` tras el commit: solo el antecedente conservado en las dos filas y `succession/final-report.rst:91` (registro histórico declarado, §2.3) |
| AS-04 | Se sostiene | CORRECTED | `957eac2` (modelo), `9c5a6bf` (fila de trazabilidad) | Filas distintas Q1 a Q21 en `domain-model.rst` (`grep -oE '^   \* - Q[0-9]+$' \| sort -u`: 21); ninguna mención de 19 preguntas ni «Q1 a Q19» fuera de la etiqueta RST (que no se renombra) |
| AS-05 | Se sostiene | CORRECTED | `99a77f3` | La fila cita el `:Estado:` vigente de `target-architecture-and-evolution.rst:8` y su `:Estado histórico:` (línea 9) |
| AS-06 | Se sostiene; además actores §2 llamaba al Evaluador «Rol de proyecto (SH-04)» y actores §3 contaba SH-01 a SH-08 como interesados (misma contradicción) | CORRECTED (las distinciones); la lectura de ADR-0023 queda para el Responsable | `1999a95` | `agent-coordination.rst` §15, `actors.rst` §2, §3 y §3.1 y `stakeholders-and-needs.rst` §2.1 dan los nueve roles del gobierno como roles de proyecto y cuentan SH-03 y SH-04 aparte; el diff de `agent-coordination.rst` toca solo la línea 349 (§15) |
| AS-07 | Se sostiene | CORRECTED | `9c5a6bf` | La fila cita lo que dice D-28 (`requirements-analysis.rst:5943-5948` y `:5490`); búsqueda de «doblaje solo en servidor», «servidor para tareas pesadas» y «solo en servidor» en `doc/`: solo negaciones y la columna de licencias de la alternativa B de la Parte 3, §7.4 (Ejecutado) |
| AS-08 | Se sostiene | CORRECTED | `3ecd22f` | `vision.rst` §8 y `stakeholders-and-needs.rst` §4.1 dicen lo mismo: la 1.4.3, §2 la enumera como dirección y población de análisis; incorporarla a la visión es decisión pendiente del Responsable (propuesta R-1 de `cross-authority-reconciliation`) |
| AS-09 | Se sostiene | CORRECTED | `90ac1ae` | Las tres filas leen Elaboración (E2); `iteration-plan-e1.rst:7` y `iteration-plan-e2.rst:7` declaran Elaboración; ningún documento declara `:Fase RUP: Construcción` (`grep -rn`, sin coincidencias); el plan de E3 no declara fase |

Ausencia de regresión: gates completos sobre el último commit (§4).

## 2. Detalle por hallazgo

### 2.1 AS-01 — 17 puntos por ADR

- **Comprobación.** `adr-audit.md` en `8dd4824`: las fichas de ADR-0015,
  0024, 0025, 0036, 0037 y 0040 agrupan «4–10»; 0027 y 0028, «4–9». Los
  puntos 13 y 14 están agrupados en 0024, 0025, 0027, 0036, 0037, 0040 **y
  0041**. El auditor dice «en siete» dentro de las ocho: son seis de las
  ocho; la séptima es ADR-0041, que no lista. Se corrigen las nueve.
- **Causa.** Condensación de las fichas de menor riesgo (la del auditor es
  inferencia; no hay registro que la confirme).
- **Evidencia preservada.** Texto anterior: `git show
  8dd4824:.agents/workspace/architecture-revalidation/findings/adr-audit.md`
  (líneas 96, 123, 126, 132, 135, 159, 162, 171, 174).
- **Cambio.** Relectura completa de los nueve ADR y redacción de los puntos 4
  a 10 y 13 a 14 con lo que dice cada texto; donde el ADR no enumera
  supuestos o alternativas, la ficha lo dice («no los enumera», «no
  registra») en vez de inventarlos. Ninguna disposición cambia. Nota de
  revisión en «Población» del propio archivo. `manifest.json` de
  `architecture-revalidation`: nuevo sha256 del archivo y R-A5 en
  `reserved_decisions`.
- **Precisiones añadidas al completar** (no cambian disposiciones): ADR-0024
  nombra herramientas de la realización Python (0019); ADR-0025: 0040
  registra que el origen del material anterior al predecesor no está
  verificado; ADR-0037: su texto dice que el uso simultáneo de ambos
  productos sobre el mismo estado no se verificó.
- **Índice.** `doc/architecture/decisions/index.rst:154` afirma que los 17
  puntos de cada ADR están en los hallazgos; tras la corrección es exacto.
  No se edita (contiene `toctree`; reglas de la ejecución).

### 2.2 AS-02 — Servidor y ADR-0032, decisión 7

- **Comprobación.** ADR-0032: opción 3 «Convertir el producto en
  cliente-servidor. Rechazada por ahora» (línea 42); decisión 7 «No se
  construye un servidor» (línea 69). La opción remite a la Parte 3, §7.4,
  cuya alternativa B («Motor remoto») compara la ejecución del motor
  (descargas) y «necesita otro equipo autorizado». D-28 (nueva en la 2.6.0,
  según la línea de versiones de `requirements-analysis.rst:8`; ADR-0032 es
  de la 2.3.0) mantiene «Local; remoto; proveedor del User; híbrido»
  (`requirements-analysis.rst:5943-5946`). La 1.4.3, §112 y §173, mantiene
  el servidor como alternativa.
- **Causa.** La auditoría de ADR trató ADR-0032 solo por los niveles de
  reutilización (R-A1) y no contrastó la decisión 7 con §173.
- **Cambio.** Tensión registrada sin resolverla: decisión reservada **R-A5**
  (alternativas a/b/c) en `adr-audit.md` §152; puntos 9, 15 y 16 de
  ADR-0032; fila «Servicio común» de §148; campo `:Revalidación (1.4.3):` de
  ADR-0032 (una línea, texto del ADR sin cambio); multiplataforma §17.5;
  trazabilidad §14.1.
- **[Inferencia]** del auditor, no adoptada como hecho: que no haya
  contradicción material porque la decisión 7 trate solo la cola. El texto
  no lo delimita; por eso se registra como decisión reservada.
- **Pendiente.** Índice de decisiones (motivo de 0032 y lista de decisiones
  reservadas) y plan de continuidad §16.1: propuestas P-1 y P-2.

### 2.3 AS-03 — «Diccionario canónico»

- **Comprobación.** `grapple.rst:90` y `documentation-strategy.rst:703`.
  El `design-vocabulary.rst` (líneas 10, 11, 16, 25) da el significado al
  diccionario del dominio desde la 1.4.0 (§88).
- **Cambio.** Ambas filas remiten el significado al diccionario del dominio y
  conservan la formulación anterior como antecedente.
- **Fuera de cambio.** `doc/project-management/succession/final-report.rst:91`
  dice «El vocabulario es el diccionario canónico»: el documento declara su
  naturaleza de «registro histórico de la ejecución de la instrucción
  1.0.0. Sus cifras valen para su fecha» (línea 9). No se modifica.

### 2.4 AS-04 — Preguntas del modelo conceptual

- **Comprobación.** Filas Q20 y Q21 añadidas por `013f3fc`; `:Estado:`,
  §12, §12.1, §12.10 y §12.11 hablaban de 19 preguntas.
- **Cambio.** 21 preguntas en esos lugares, con el origen de Q20 y Q21 (§9);
  filas Q20 y Q21 en la tabla de §12.10 («Abierta (nueva)»). La etiqueta
  `analysis-domain-model-1210-preguntas-q1-a-q19` se conserva para no romper
  referencias; solo cambia el título. Trazabilidad §14.3, fila «5. Dominio»:
  «Q1 a Q21».
- **Pendiente.** Plan de continuidad, fila D141-08 (línea 2251) y línea 2375:
  propuesta P-3.

### 2.5 AS-05 — Estado de la arquitectura objetivo

Fila de `framework-integration.rst` (§17) actualizada: cita el `:Estado:`
reclasificado y el `:Estado histórico:`; la valoración pasa a «Conforme tras
la reclasificación del §141».

### 2.6 AS-06 — Distinciones del §52

- **Comprobación.** `agent-coordination.rst:349` incluía los tres de
  ADR-0023 entre los roles de proyecto; `actors.rst` §3.1 lista solo los
  nueve del gobierno, §2. `governance.rst` §2 pone a Responsable del
  proyecto, Agente y Evaluador en la columna «Lo asume hoy». ADR-0023,
  decisión 1, los llama «Tres roles». `stakeholders-and-needs.rst:209`
  contaba 8 interesados con SH-03 y SH-04. Además: `actors.rst:90`
  («Rol de proyecto (SH-04)») y `actors.rst:115` («SH-01 a SH-08»).
- **Cambio.** §15 de la coordinación sigue a actores, §3.1; actores, §3.1
  registra que ADR-0023 los llama roles y que esa lectura está pendiente del
  Responsable; actores, §2 describe al Evaluador como rol de ADR-0023
  desempeñado por SH-02 que aporta la evidencia de Windows de «Cualificación
  técnica» (gobierno, §2); el conteo separa 6 interesados y 2 roles.
- **No decidido.** Si los tres de ADR-0023 son *Project Roles* del §52: es
  lectura de un ADR aceptado y queda para el Responsable (P-4).

### 2.7 AS-07 — D-28

Fila corregida: «D-28 no lo establece: dice que no todas las funciones
necesitan servicios externos …; no dice nada del doblaje en particular»,
más la referencia a la tensión de ADR-0032 (R-A5).

### 2.8 AS-08 — Importación

Las dos autoridades dicen ahora lo mismo, sin decidir la dirección: la 1.4.3,
§2, la enumera; incorporarla a la enumeración de la visión es decisión
pendiente del Responsable (`cross-authority-reconciliation/findings/proposals.md`,
R-1).

### 2.9 AS-09 — Fase del alcance heredado

- **Comprobación.** Caso de desarrollo §1 (fases): Elaboración con E1 y E2;
  Construcción «C1… (según el plan de desarrollo)»; ajuste de 2026-11-25:
  UC-07 a UC-10 pasan a E2 y el hito de Elaboración depende de la campaña.
  Planes de E1 y E2: `:Fase RUP: Elaboración`. Plan de E3: sin fase,
  ejecución no autorizada.
- **Cambio.** Filas «Diseño» e «Implementación» leen Elaboración (E2) para
  el alcance heredado. ADR-0041 («una iteración del alcance heredado puede
  estar en Construcción») expresa una posibilidad y no contradice la tabla.

## 3. Incidencias

- Ninguna corrección cambia una disposición de ADR, un identificador, un
  estado de requisito ni el texto de un ADR (salvo la línea
  `:Revalidación (1.4.3):` de ADR-0032).
- El gate `docs` falla solo por «view out of date» de
  `document-disposition.rst`; la causa es la carpeta nueva
  `.agents/workspace/semantic-corrections/` (la vista lista sus archivos).
  Comprobado regenerando la vista en el árbol y restaurándola (§4).

## 4. Verificación ejecutada

Ver `verification.md`.

## Frontera

- Hecho: AS-01 a AS-09 comprobados y corregidos dentro del alcance; tabla
  §1; propuestas en `proposals.md`.
- Falta (otros): P-1 a P-3 (coordinación: índice de decisiones, plan de
  continuidad); P-4 y R-A5 (Responsable); regenerar la vista de
  disposición al integrar.
- Reanudar: `git log 8dd4824..ws/semantic-corrections`; reejecutar
  `scripts/check-adr-audit-points.py` y los gates de `verification.md`.
