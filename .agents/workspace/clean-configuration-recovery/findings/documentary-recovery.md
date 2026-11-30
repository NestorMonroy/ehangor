# Recuperación documental desde una configuración limpia (§204)

Rol `qa` con apoyo de `devops`. Instrucción 1.4.3, §203 y §204.

## Configuración examinada

- Clon nuevo: `git clone --no-hardlinks /tmp/ehangor /tmp/w143-cleanrec-tmp/clone`
  y `git checkout 97b50c5` (desprendido). Comprobado: `git log -1` = `97b50c5
  Record coordination and incidents of 1.4.3`.
- Entorno: `uv sync --offline` (uv 0.11.32, CPython 3.13.18 del sistema): 53
  paquetes instalados desde la caché existente, sin red, código 0, 0,3 s.
  `.venv` de 284 MB. No hizo falta red.
- Fuentes usadas: solo el clon. No se usaron la conversación, `/tmp/ctx143`,
  otros `/tmp/w143-*`, temporales de ejecuciones anteriores, Thyrox ni
  proveedores de IA.

## Método

- Punto de entrada: `README.md` de la raíz (salto 0). Un salto = seguir un
  enlace o una ruta escrita explícitamente en el documento anterior. Navegación
  hecha leyendo los archivos del clon; los saltos se cuentan por el camino más
  corto encontrado (no se afirma que no exista otro más corto).
- Medición automática: `scripts/check-documentary-recovery.py` →
  `results/documentary-recovery.json`; `scripts/classify-tmp-references.py` →
  `results/doc-tmp-references.json`.

## Resultado por elemento

| Elemento | Ruta | Camino desde `README.md` | Saltos | Resultado | Defectos |
|---|---|---|---:|---|---|
| Visión | `doc/product/vision.rst` | README (tabla «Producto») → `doc/product/index.rst` → `vision.rst` | 2 | Encontrado | — |
| Estado del producto | `doc/product/vision.rst` §7 «Estado actual y estado futuro»; estado de la ejecución en `doc/project-management/execution-register.rst`, RUN-1.4.3 | README → `doc/product/index.rst` → `vision.rst` §7; README → `doc/project-management/index.rst` → `execution-register.rst` | 2 | Encontrado | RUN-1.4.3: «Examinada, publicada, resultado» y «Frontera» dicen «Se completa al cierre» (ejecución abierta en `97b50c5`; comprobado) |
| Metodología | `doc/engineering/development-case.rst`; `doc/knowledge-base/methodology/framework-integration.rst`; `doc/project-management/governance.rst` §10 | README («Desarrollo») → `development-case.rst`; README → `doc/knowledge-base/index.rst` → `framework-integration.rst` | 1–2 | Encontrado | — |
| Agent Roles | `doc/project-management/agent-coordination.rst` §16; `.agents/roles/*.md`; catálogo en `.agents/README.md` | README → `development-case.rst` (nombra ``.agents/`` y enlaza la coordinación) → `agent-coordination.rst` §16 → `.agents/roles/` | 3 | Encontrado | `README.md` y `doc/index.rst` no nombran `.agents` (comprobado); `.agents/README.md` solo se alcanza por rutas literales, no por enlace. Dos enlaces rotos: `.agents/roles/ai-ml.md:27` y `.agents/roles/core-engineering.md:12` → `../../doc/architecture/00-vocabulary.rst` (el archivo es `design-vocabulary.rst`) |
| Skills | `doc/project-management/agent-coordination.rst` §17; `.agents/skills/<skill>/SKILL.md` | README → `development-case.rst` → `agent-coordination.rst` §17 → `.agents/skills/` | 3 | Encontrado | Mismo defecto de entrada que Agent Roles |
| Autoridades | `doc/index.rst` (columna «Autoridad»); `doc/project-management/governance.rst` §2 y §3; `agent-coordination.rst` §5; tabla «Autoridad formal» de `.agents/README.md` | README → `doc/index.rst`; README → `doc/project-management/index.rst` → `governance.rst` | 1–2 | Encontrado | — |
| Decisiones pendientes | `doc/project-management/continuity-plan.rst` §14.2, §15.1 y §16.1 (D141-01 a D141-09; las nueve con estado «Pendiente…» en §16.1); `governance.rst` §8 (D-1 a D-28: 4 «Pendiente»); `doc/architecture/decisions/index.rst` (R-A1 a R-A4); `doc/analysis/domain-model.rst` §9; `doc/requirements/functional-requirements.rst` §6.2 | README → `doc/project-management/index.rst` → `continuity-plan.rst` §16.1 | 2 | Ambiguo | `governance.rst` §6 declara como línea base de las decisiones pendientes el «Registro de decisiones (§8), Estado “Pendiente”», pero ese registro solo contiene D-1 a D-28; ni `D141` ni `R-A1`…`R-A4` aparecen en `governance.rst`; R-A1 a R-A4 están en `doc/architecture/decisions/index.rst` y `architecture-classification.rst` (comprobado con `git grep`). Una sesión nueva que siga la línea base declarada no encuentra D141 ni R-A |
| Hallazgos | `doc/requirements/traceability.rst` §6 «Solicitudes de cambio y hallazgos»; `.agents/workspace/<actividad>/findings/` | README → `doc/requirements/index.rst` → `traceability.rst` §6; README → `development-case.rst` → `agent-coordination.rst` §19 → `.agents/workspace/` | 2–3 | Encontrado | — |
| Evidencia | `doc/quality/experiments/` (JSON y RST); política en `doc/quality/verification-model.rst` §9 | README → `doc/quality/index.rst` → `experiments/*` | 2 | Encontrado | Los JSON publicados registran rutas `/tmp/…` como procedencia (ver «Referencias a `/tmp`») |
| Medios experimentales | `.agents/workspace/<experimento>/scripts/` y `results/`; índice `.agents/workspace/README.md` | README → `doc/knowledge-base/index.rst` → p. ej. `search-and-retrieval-analysis.rst` (nombra ``.agents/workspace/transcript-full-text-search/scripts/``) → carpeta | 3 | Encontrado | Desde la evidencia publicada (`doc/quality/experiments/*.json`) no hay ruta al workspace: los JSON nombran el `/tmp` de origen; el vínculo está en la autoridad de destino o en el manifiesto (`origin`). Las 6 actividades de tipo experimento son nombradas por su autoridad de destino; de las 39 actividades, 14 (comprobado) |
| Continuidad | `doc/project-management/continuity-plan.rst` (§16 para la 1.4.3); `.agents/skills/handoff/SKILL.md`; «Frontera» de los hallazgos | README → `doc/project-management/index.rst` → `continuity-plan.rst` | 2 | Encontrado | §16 de la 1.4.3 sin frontera de cierre (ejecución abierta) |

## Comprobaciones automáticas

- Enlaces Markdown relativos (`README.md` y 173 `.md` de `.agents/`): 273
  comprobados; 113 rotos, de ellos 111 dentro de copias conservadas por
  contenido (`predecessor-analysis-space/snapshot/`, control negativo de
  `documentation-root-migration`), que no se consideran defectos (coordinación
  de agentes, §19.4); 2 rotos operativos (Agent Roles, arriba).
- Rutas citadas entre comillas invertidas en `README.md`, `.agents/README.md`
  y `.agents/context/*.md`: 25 comprobadas, 0 inexistentes.
- Índice `.agents/workspace/README.md`: 39 carpetas, 39 filas, ninguna carpeta
  fuera del índice, todas con `README.md` y `manifest.json`.
- Identidad de los artefactos conservados (`python3 -I
  .agents/workspace/recovery-inventory/scripts/verify_preserved.py`):
  `manifests=39 artifacts=621 unverifiable=27 problems=0`, código 0. Los 27 no
  verificables son entradas sin SHA-256 (p. ej. skills y autoridades
  integradas de `agent-roles-and-skills`).

## Referencias a `/tmp`

- Menciones de `/tmp/` en archivos versionados: 4 917 en 215 archivos de
  `.agents/` y 473 en 54 archivos de `doc/` (`results/documentary-recovery.json`).
- Clasificación léxica por línea de `doc/` (criterio en el guion;
  `results/doc-tmp-references.json`): 19 con ubicación conservada, 47 con
  identidad de revisión o SHA-256, 21 con URL pública, 102 registros del
  entorno de ejecución (intérpretes `.venv`, temporales de pytest), 2
  declaradas desechables y 223 sin resolver en la misma línea. El criterio es
  por línea y sobreestima «sin resolver» en tablas de varias líneas (por
  ejemplo, 105 de las 223 están en `reference-inventory.rst`, cuyas filas
  llevan el commit en otra línea; no se ha comprobado fila a fila).
- Comprobado en líneas concretas sin ubicación conservada ni identidad:
  - `doc/analysis/domain-model.rst:17` y `:21` citan fuentes por número de
    línea de `/tmp/babok/babok.txt` y `/tmp/uml24-src/uml24.txt`; esos textos
    no están en el repositorio. La cita se puede seguir por capítulo y sección
    del libro, no por las líneas.
  - `doc/quality/experiments/asr-cpu-comparison.json` nombra los guiones por
    su ruta `/tmp/exp142/speech/scripts/…`; están conservados en
    `.agents/workspace/asr-cpu-comparison/` (su `README.md` y su manifiesto
    lo indican), pero el JSON no lo dice.

## Gates en el clon

`results/gates.json` y `results/run-checks-console.txt`:

- `uv run --offline python -m tools.verification.run_checks`: código 0;
  format, lint, types, architecture (14 contratos), requirements, docs y tests
  (1142 pasadas, 16 deseleccionadas) PASSED.
- `uv run --offline sphinx-build -E -W -q -b html doc <tmp>/html`: código 0,
  sin avisos.

## Frontera

Hecho: navegación de los once elementos, comprobaciones automáticas,
clasificación de `/tmp` y gates. No queda nada pendiente en este archivo. Nada de esta sección depende de la
conversación: se reproduce con los dos guiones citados sobre un clon de
`97b50c5`.
