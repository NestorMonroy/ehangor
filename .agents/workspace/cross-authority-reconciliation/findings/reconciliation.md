# Reconciliación de propuestas entre autoridades

Actividad `cross-authority-reconciliation`. Rama
`ws/cross-authority-reconciliation` desde
`process/agent-development-reconciliation@698bae0`. Fecha: 2026-11-30 (UTC).
Roles: `knowledge-management` con `business-analysis`.

Resultados posibles: **Aplicada** (tal como se propuso), **Aplicada con
corrección** (la verificación cambió el texto; se dice qué y por qué),
**Ya cubierta** (`ALREADY_COVERED`: no se aplica; se cita dónde está),
**Rechazada** (con motivo), **Fuera de alcance** (queda para su dueño).

## 1. Tabla propuesta → verificación → resultado → commit

| Id | Origen | Autoridad | Verificación (nivel) | Resultado | Commit |
|---|---|---|---|---|---|
| AR-P-02 | `agent-roles-and-skills/findings/proposals.md` | `governance.rst` §2 | Etiqueta `project-management-agent-coordination-16-catalogo-de-agent-roles` existe; coordinación §15, fila *Agent Role*, dice lo mismo («subdividen lo que el gobierno atribuye al Agente de implementación y a la coordinación del ejecutor») (Inspeccionado) | Aplicada; versión 1.1 anotada | §4 |
| AR-P-03 | ídem | `development-case.rst` §5 | El párrafo «Desarrollo mediante agentes (1.4.3)» (línea 573 en la base) ya cubre la relación salvo la nombración del *Agent Role* por asignación (Inspeccionado) | Aplicada con corrección: frase añadida a ese párrafo en lugar de un párrafo nuevo, para no duplicarlo (`EXTENDS_EXISTING`) | §4 |
| AR-P-04 | ídem | `actors.rst` §3 | Solapamiento: `stakeholder-reconciliation` añadió §3.1 con las ocho nociones del §52 (más que las seis de coordinación §15). El párrafo propuesto repetiría §3.1 (Inspeccionado) | Ya cubierta. En su lugar: §3.1 enlaza coordinación §15; actores §2 deja de decir «en integración» (el catálogo está integrado: `git merge-base --is-ancestor ws/agent-roles-and-skills HEAD` = 0) | §4 |
| AR-P-04 (derivada) | Contradicción hallada al verificar AR-P-04 | `agent-coordination.rst` §15 | La fila «Actor» decía que Responsable, Evaluador y Agente de implementación son actores sobre el proyecto; actores §2 (autoridad) dice que solo el Evaluador es actor, del sistema de validación. La introducción citaba «seis nociones» del §3 sin §3.1 (Inspeccionado) | Aplicada: fila e introducción corregidas; prevalece actores | §4 |
| AR-P-05 | ídem | `doc/architecture/00-vocabulary.rst` | Excluida por la asignación (vocabulario de diseño: otro agente) | Fuera de alcance | — |
| TX-P1, TX-P2 | `thyrox-evaluation/findings/proposals.md` | `agent-coordination.rst` §4 y §7 | §4 tiene la «Nota (1.4.3)» (línea 62) y §7 la frase en cursiva (línea 102) que sitúan contexto y hallazgos en `.agents/` y conservan el antecedente (Inspeccionado) | Ya cubierta | — |
| TX-P3, TX-P4 | ídem | `.agents/context/common.md` §2 y §3 | Líneas 37 y 57 contienen ambas reglas (Inspeccionado) | Ya cubierta | — |
| TX-P5 | ídem | `reference-inventory.rst`, ficha de Thyrox | Recomprobado: `git ls-tree -r` frente a `git hash-object --no-filters` de cada archivo: `59dfd02` 7 069 blobs, 0 ausentes, 0 distintos, 7 extra (`__pycache__`); `5bc5c6b` 7 781, 0, 0, 22 extra (`__pycache__`) (Ejecutado, §2) | Aplicada con corrección: se conserva la procedencia anterior («hasta la 1.4.3 … por fechas, inferencia») en lugar de borrarla; `:Estado:` anotado | §4 |
| TX-P6 | ídem | `reference-inventory.rst`, inaccesibles y ficha | `git -C /tmp/thyrox cat-file -t 5bc5c6b` = `commit`; `rev-list --count` = 9 892; `rev-parse origin/feature/provider-consolidation-recovery` = `5bc5c6b2…`; superficial en `develop` (Ejecutado) | Aplicada con corrección: la entrada de la lista de inaccesibles no se borra sin rastro (queda «hasta la 1.4.3 figuraba aquí…»); también se corrige «sin clon en `/tmp`» de la columna de revisión, que la propuesta no nombraba | §4 |
| TX-P5/P6 (derivada) | — | `thyrox-analysis.rst` §17.1 | Decía «propuesta de corrección en los hallazgos»; ya no es propuesta | Aplicada: remite al inventario corregido y a la recomprobación | §4 |
| TX-P10 | ídem | Vista generada de disposición | La vista no está en el `write_scope`; además la propuesta describe el estado de `25b3b18`, ya integrado | Fuera de alcance (coordinación). Ver §3 para el efecto de esta rama | — |
| SH-A-1 | `stakeholder-reconciliation/findings/proposals.md` | `vision.rst` §4 | Interesados §2.1: SH-03 rol de quien asume las decisiones técnicas (Responsable); SH-04 rol desempeñado por el Responsable en T42; SH-07 clase con efectos observados; línea 209: participación efectiva solo de SH-02 (Inspeccionado) | Aplicada (corrección de estado documentado); versión anotada sin cambio de dirección | §4 |
| SH-A-2 | ídem | `vision.rst` §8 | Añadir la importación a la enumeración de la dirección **cambia la dirección**. La importación no figura en la visión; la interoperabilidad sí (principio 5, §10). Interesados §4.1 (línea 530) registra que la 1.4.3 §2 las incluye sin necesidad. El texto de la instrucción 1.4.3 no está disponible en este entorno: la cita se apoya en esas autoridades, no en la instrucción (Inspeccionado) | Aplicada en parte: «Nota de estado (1.4.3)» factual tras el párrafo; la sustitución en la enumeración queda para el Responsable (`proposals.md`, R-1) | §4 |
| SH-C-1 | ídem | `strategy-analysis.rst` §7 | Interesados §4.1: «una dirección declarada no se eleva a demanda demostrada»; U-01 listaba la decisión del Responsable como información que valida (Inspeccionado) | Aplicada con corrección: se cita §4.1 en lugar de los números de la 1.4.1 (la propuesta daba n.º 2 y 5 para U-02; §4.1 da n.º 2, 5 y 6 para NEED-05; la instrucción 1.4.1 no está disponible para dirimirlo) | §4 |
| SH-D (Q-a) | ídem | `domain-model.rst` §9 | ES-15 y la fila «Eliminación» de procesos §5.3 («Sin regla explícita»); BR-18 (purga) y BR-52 (eliminar un resultado propio, sin efecto declarado sobre derivados) leídas; IN-07 (Inspeccionado) | Aplicada como **Q20**, añadiendo BR-52 a lo examinado; procesos §5.3 remite a Q20 | §4 |
| SH-D (Q-b) | ídem | `domain-model.rst` §9 | Solapa en parte con Q3 (anotación) y Q17 (estado de consumo); el progreso de estudio no lo pregunta ninguna (Inspeccionado). H-UX-02 es hipótesis | Aplicada con corrección como **Q21**, limitada al progreso de estudio y relacionada con Q3 y Q17 | §4 |
| SH-D (Library) | ídem | `domain-model.rst` §2.3 y §2.5 | §12.4 (fila Library, integrada por `domain-and-requirements-independence`) ya dice que el descarte se funda en que no añade responsabilidad, «no que VidBee use otro mecanismo (§160)»; procesos §5.3 recoge la vista. §2.3 y §2.5 no se apoyan en VidBee (Inspeccionado) | Ya cubierta | — |
| SH-E | ídem | `capabilities.rst` §12 | ES-11 y ES-14 existen en procesos §5.2; H-UX-01 marcado **inferencia** en los hallazgos de origen; reproducción §14.4 existe (Inspeccionado) | Aplicada en §12.1, conservando la marca de inferencia y el estado de candidata | §4 |
| DR-P-01 | `domain-and-requirements-independence/findings/05-proposals-for-other-authorities.md` | `behavior-models.rst` §1.2 | Coherente con modelo conceptual §12.9 (revisión: relación RC-37; modelo: grados de evidencia, D141-07; índice: técnico, §2.13 «el índice sigue a la revisión vigente»); continuidad §16.1 existe (Inspeccionado) | Aplicada; `:Estado:` anotado | §4 |
| DR-P-02 | ídem | `processes.rst`, fila P5 | UC-34 A3 y A6, UC-36 A1 y UC-38 A2 contienen entradas importadas o aportadas, todas `[estado: ausente; propuesto]` (Inspeccionado) | Aplicada con corrección: «obtenidos o producidos; también importados, solo en flujos propuestos … y sin necesidad registrada», para no presentar lo importado como entrada aceptada | §4 |
| DR-P-03 | ídem | `capabilities.rst` §10 | UC-33 **no** tiene flujo de importación (búsqueda de «import» y «aport» en su especificación: 0 coincidencias); «importar una transcripción» es el candidato `B-02` de capacidades §11. R-48 sí menciona «resultado importado» (Inspeccionado) | Aplicada con corrección: «UC-33 (importar transcripción)» sustituido por «el candidato `B-02` (§11)» | §4 |
| DR-P-04, DR-P-05, DR-P-06 | ídem | Requisitos (1.5.0), Responsable, vocabulario de diseño | Excluidas por la asignación | Fuera de alcance | — |
| MR-P-05 | `methodological-reconciliation/findings/proposals.md` | `iteration-plan-e2.rst` | ADR-0041, campo «Ajusta»: decisión 1 de ADR-0022; decisiones 2 a 4 vigentes (Inspeccionado) | Aplicada, con la vigencia de las decisiones 2 a 4 | §4 |
| MR-P-06 | ídem | `risk-list.rst` | R-59 a R-62 libres en todas las ramas locales (`git grep` por rama) y en los árboles de trabajo; gobierno §10 los enumeraba como «propuesta de la 1.4.3»; las respuestas citadas existen (common.md §2, §6, §7, §8; coordinación §5, §7, §8, §13; plantilla de asignación) (Inspeccionado) | Aplicada como R-59 a R-62 en las dos tablas, probabilidad e impacto «Sin cualificar»; gobierno §10 remite a ellos | §4 |
| MR-P-07 | ídem | Requisitos (verificación) | Clasificación de requisitos §6.1: los términos de detección incluyen yt-dlp y SQLite, **no** Whisper, Moonshine, Qwen3-ASR ni LLM. Búsqueda propia (`grep -i -E "whisper|moonshine|qwen3|\bLLM\b|modelo de lenguaje"` sobre BR, FR, SUP, BReq, StReq, modelo de casos de uso y especificaciones): 0 coincidencias de Whisper, Moonshine, Qwen3 y LLM; «modelo de lenguaje» en UC-35 (líneas 11 y 26) y en el modelo de casos de uso (línea 309), no inventariado en §6 (Ejecutado) | Cubierta **en parte**; el residuo queda para el agente de requisitos (1.5.0) en `proposals.md`, R-4 | — |
| KR-3 | `recovery-inventory/findings/knowledge-recovery.md`, propuesta 3 | `agent-coordination.rst` §19.4 | Los guiones están registrados por nombre y SHA-256 en los JSON publicados (por ejemplo `asr-cpu-comparison.json#provenance.scripts.<nombre>.sha256`); los hallazgos de agentes conservados sí se renombraron (`/tmp/ctx142/findings/speech.md` → `findings/speech-agent.md`) (Inspeccionado) | Aplicada con corrección: la regla se limita a lo que una evidencia nombra; lo demás puede renombrarse con `origin` | §4 |
| KR-3 (derivada) | Contradicción hallada | `agent-coordination.rst` §19.1 y §19.6; `common.md` §3 y §6 | `pyproject.toml:51` excluye `.agents/workspace` de `ruff` (integrado con `knowledge-recovery`); coordinación decía «``ruff`` examina los ``.py`` de ``.agents/``» y common.md «Los `.py` del workspace pasan los gates». Comprobado: `ruff check .` código 0; `ruff check .agents/workspace` informa errores; `ruff check .agents/workspace/recovery-inventory/scripts` sin errores (Ejecutado) | Aplicada: textos corregidos a lo comprobado | §4 |
| KR-4 | ídem, propuesta 4 | Documentos de `doc/knowledge-base/research/` que citan `/tmp` | Correspondencia origen → copia conservada con SHA-256 recalculado: 142 artefactos, 142 coinciden (`scripts/origin-map.py`, Ejecutado; control negativo: un byte añadido a una copia da `MISMATCH` y salida 1) | Aplicada con corrección: se **añade** la ubicación conservada junto a la ruta de `/tmp` en lugar de sustituirla; se amplía a todas las citas de medios propios con copia conservada (lista en §2.2) | §4 |

## 2. Evidencia de las comprobaciones

### 2.1 Copias de Thyrox

```sh
git -C /tmp/thyrox ls-tree -r <rev> -- src tests        # blobs del árbol
(cd <copia> && find src tests -type f | git hash-object --no-filters --stdin-paths)
```

Comparación por ruta y hash con Python (la de `comm` falló por orden de
clasificación y se descartó). Resultado en la tabla (TX-P5).

### 2.2 Citas de `/tmp` en `doc/knowledge-base/research/`

Población: líneas con `/tmp/exp14*`, `/tmp/ctx14*`, `/tmp/ref141/qual-*`,
`/tmp/scripts141inf`, `/tmp/audit*`, `/tmp/ev1*` en los documentos de
investigación, salvo `multiplatform-organization-analysis.rst` (excluido; solo
cita clones de terceros). Las rutas de clones de referencia (`/tmp/ref141/<repo>`,
`/tmp/ref142`, `/tmp/<repo>`) no se tocan: son referencias de terceros sin
copia conservada por política (coordinación §19.6, «Recuperable mediante
referencias»).

Con ubicación conservada añadida (la ruta de `/tmp` se mantiene):

| Documento | Línea en la base | Cita | Copia conservada |
|---|---|---|---|
| `speech-processing-analysis.rst` | 10, 719 | `/tmp/exp142/speech/…` | `asr-cpu-comparison/` |
| `speech-processing-analysis.rst` | 972 | `/tmp/exp142/experiments` (Qwen3-ASR) | `qwen3-asr-transcription/` |
| `inference-qualification-analysis.rst` | 9, 784 | `/tmp/ref141/qual-exp` | `whisper-cpp-cpu-transcription/` (guiones, salida bruta, registros) |
| `inference-qualification-analysis.rst` | 1288 | `wer_paired.py` | `inference-qualification-research/scripts/` (SHA-256 `45b48b75a7c6…`) |
| `linked-device-execution-analysis.rst` | 793 | `/tmp/ctx142/findings/linked-devices.md` | `linked-device-execution-research/findings/linked-devices-agent.md` |
| `multimedia-playback-analysis.rst` | 321 | `/tmp/exp141-playback` | `multilingual-muxing/results/baseline-run/` |
| `multimedia-playback-analysis.rst` | 1339 | `/tmp/exp142/playback{,-scripts}/` | `multilingual-muxing/` |
| `smolchat-android-analysis.rst` | 327, 565, 914 | `/tmp/exp142/smolchat/…` | `smolchat-android-research/` |
| `search-and-retrieval-analysis.rst` | 143, 279, 495, 731 | `/tmp/exp142/retrieval/…` | `search-and-retrieval-research/`, `transcript-full-text-search/` |
| `search-and-retrieval-analysis.rst` | 356, 731 | `/tmp/exp142/experiments/m2v-harness` | `model2vec-batch-order/` |

Sin cambio, porque no hay copia conservada: `speech-processing-analysis.rst:74`
(pesos y audio), `inference-qualification-analysis.rst:70, 1143, 1278`
(clon, binarios, pesos y audio de terceros), `:1432` y
`reference-inventory.rst:343, 1856–2040` (fichas de corpus leídas, no
conservadas), `reference-inventory.rst:1824–1848` (instantáneas HTML de
terceros), `smolchat-android-analysis.rst:380` (compilación reconstruible) y
`:452` (`hs_err_null_*.log`, sin copia en ningún manifiesto).

Efecto de preservación: según coordinación §19.7, una carpeta cuyos medios cita
una autoridad queda `PRESERVED_AS_EVIDENCE` y no se retira mientras la cita
siga; las nueve carpetas de la tabla quedan en ese caso.

## 3. Efecto en la vista generada de disposición

`document_disposition --check-output` sobre la base `698bae0`: código 0. Con
los cambios de esta rama: «view out of date». La vista no se commitea
(`write_scope`); la coordinación la regenera una vez al integrar
(`proposals.md`, C-1).

## 4. Commits

| Commit | Autoridad | Propuestas |
|---|---|---|
| `6c49d1e` | Carpeta de la actividad | — |
| `7362ba6` | `reference-inventory.rst` | TX-P5, TX-P6 |
| `75fad01` | `governance.rst` **y** `thyrox-analysis.rst` | AR-P-02, MR-P-06 (§10); TX-P5/P6 derivada (incidencia abajo) |
| `e6b779c` | `development-case.rst` | AR-P-03 |
| `fd28a03` | `actors.rst` | AR-P-04 |
| `fd1ae88` | `agent-coordination.rst` | AR-P-04 derivada, KR-3 y su derivada |
| `3166b09` | `.agents/context/common.md` | KR-3 derivada |
| `4fb80a5` | `vision.rst` | SH-A-1, SH-A-2 (parte factual) |
| `7579a95` | `strategy-analysis.rst` | SH-C-1 |
| `013f3fc` | `domain-model.rst` | SH-D (Q20, Q21) |
| `6bf2a5c` | `processes.rst` | DR-P-02; enlaces a Q20 y Q21 |
| `6bedf1f` | `behavior-models.rst` | DR-P-01 |
| `da697d5` | `capabilities.rst` | DR-P-03, SH-E |
| `80e1eb9` | `iteration-plan-e2.rst` | MR-P-05 |
| `f199b81` | `risk-list.rst` | MR-P-06 |
| `4d58e15` | `speech-processing-analysis.rst` | KR-4 |
| `7c245b4` | `inference-qualification-analysis.rst` | KR-4 |
| `80dfe78` | `linked-device-execution-analysis.rst` | KR-4 |
| `f253287` | `multimedia-playback-analysis.rst` | KR-4 |
| `efaa5d6` | `smolchat-android-analysis.rst` | KR-4 |
| `62e3336` | `search-and-retrieval-analysis.rst` | KR-4 |

**Incidencia.** El *hook* rechazó el commit de `thyrox-analysis.rst` (asunto
de 52 caracteres); el archivo quedó preparado y entró en el commit siguiente,
`75fad01` («Relate agent roles to project roles in governance»), cuyo mensaje
no lo menciona. No se reescribe la historia (prohibido por `common.md` §4); el
contenido es correcto y completo. Desde entonces la función de commit
comprueba la longitud del asunto antes de preparar archivos.

## 5. Verificación

- Siete gates (`run_checks`) sobre `62e3336` con el árbol limpio salvo la
  vista generada regenerada (única modificación): format, lint, types,
  architecture, requirements, docs y tests en verde; 1 142 pruebas correctas,
  16 deseleccionadas; código 0. Vista restaurada con `git checkout --`
  después.
- Sin regenerar la vista: `document_disposition --check-output` informa
  «view out of date» (sobre la base `698bae0` termina con 0): el gate `docs`
  falla hasta que la coordinación la regenere (C-1). La regeneración cambia
  15 bloques (conteos de referencias entrantes y salientes y la lista de
  dependencias desde Markdown de `.agents/`).
- `check_links`: 0 enlaces rotos. `check_compliance`: OK (1 086
  obligaciones). Sphinx con `-E -W`: sin avisos.
- Todas las rutas `.agents/workspace/…` añadidas a las autoridades existen
  (comprobado sobre el diff).

## Frontera

- Hecho: todas las propuestas del encargo verificadas y resueltas (tabla §1), commits §4, verificación §5.
- Falta: verificación de la coordinación; integración con regeneración de la
  vista; decisiones de `proposals.md` (Responsable y 1.5.0).
- Para reanudar: `git log 698bae0..ws/cross-authority-reconciliation`; repetir
  §2 con las órdenes indicadas.
