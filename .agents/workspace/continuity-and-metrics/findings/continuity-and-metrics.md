# Hallazgos — continuity-and-metrics

Rama `ws/continuity-and-metrics` desde
`process/agent-development-reconciliation@37adc62`. Fecha: 2026-11-30 (UTC).
Roles: `research` con `knowledge-management`. Autoridad de destino:
`doc/project-management/continuity-plan.rst`, §16.2 a §16.6.

## Hito 1 — Premisas y fuentes

| Comprobación | Resultado | Nivel |
|---|---|---|
| Población de §191 | **59 grupos**, no 75: A–Z (26), AA–AZ (26), BA–BG (7); bloques de 7, 10, 9, 10, 9, 8 y 6 filas (`sed -n 3720,3812p` de la instrucción; 59 filas `^| [A-Z]{1,2} |`). La instrucción 1.4.3 no menciona «75» salvo en §75 y §175. 75 era la población de la 1.4.2 (plan, §15.5) | Inspeccionado |
| Autoridad de la tabla de grupos y de las métricas | §192–§193 no asignan otra; §191 manda integrarla «mediante los mecanismos existentes». Antecedentes en el plan de continuidad (§14.5, §15.5, §15.6). El registro de ejecuciones (RUN-1.4.2) también lleva cifras, pero es de la coordinación | Inspeccionado |
| §16 y §16.1 del plan | Existen (`2193`–`2375` en la base); §16.1 trata D141 y §173. No se duplican: §16.4 y §16.5 remiten a ellos | Inspeccionado |
| Integradas hasta `37adc62` | 9 fusiones *first-parent* + `8a9befc` (`integration-consistency`, sin fusión) + `b76c634` y `c882fdf` (coordinación). La carpeta de `knowledge-recovery` es `recovery-inventory/` | Ejecutado (`git log --first-parent 5d15513..37adc62`) |
| Estado posterior a la base | `process/agent-development-reconciliation` avanzó a `97b50c5` durante esta actividad: fusión de `knowledge-recovery-second-pass` (`4c7d65c`), manifiestos completados (`adff5b0`), propuestas de la segunda pasada (`c250cf2`) y RUN-1.4.3 «Coordinación» e «Incidencias» (`97b50c5`). Esta actividad mide y describe `37adc62`, como pide el encargo; las filas C, D, G, K del §16.2 cambian al integrar (propuestas, `proposals.md`) | Ejecutado (`git log 37adc62..process/agent-development-reconciliation`) |

## Hito 2 — Cobertura de los 59 grupos (§16.2)

Método: para cada grupo, la autoridad de destino declarada por la actividad
(README, `manifest.json`, «Frontera») se abrió en `37adc62` y se comprobó la
sección (`awk` de títulos RST, `grep` de las etiquetas usadas en `:ref:`).

Recuento: Cubierto 46 (2 con restricción: F, AB; 4 «regla»: U, V, W, X;
1 con decisiones pendientes: AY), Parcial 9 (B, C, D, G, K, Z, BA, BF, BG),
Pendiente 4 (BB–BE), Fuera de alcance 0.

Hechos medidos que fundan estados parciales:

- **K**: 4 carpetas integradas sin `manifest.json`
  (`domain-and-requirements-independence`, `methodological-reconciliation`,
  `semantic-document-identity`, `thyrox-evaluation`) y 2 manifiestos sin
  `reproduction` ni `limitations` (`recovery-inventory`,
  `stakeholder-reconciliation`), frente a los ocho campos obligatorios de la
  coordinación de agentes, §19.5. Corregido después en `adff5b0` según su
  mensaje (no comprobado campo a campo por esta actividad).
- **C, D, G**: 84 filas `DEFERRED` en `inventory.tsv` (77 directorios + 7);
  resueltas en `c093e1a` según su mensaje (no comprobado aquí).
- **Z**: la fila I141-124b sigue `NONCOMPLIANT`; el resultado de la línea de
  la 1.4.3 se añade al cierre (`integration-consistency/README.md`).
- **B**: 0 identificadores I143 en la matriz (`compliance.i143_rows`).

Inferencia marcada: los grupos U–X se dan por cubiertos como **regla**
escrita; si la ejecución las cumplió lo verifica la auditoría de coordinación
(BE), que no se ha integrado.

## Hito 3 — Métricas (§16.3)

Guion: `scripts/measure-execution-metrics.py` (`ruff check` y
`ruff format --check` sin errores). Resultados: `results/metrics-5d15513.json`
y `results/metrics-37adc62.json` (con `--run-gates`).

Hechos destacados:

- Siete verificaciones con código 0 en los árboles extraídos de **ambas**
  configuraciones; 1158 recogidas / 1142 satisfactorias / 0 fallidas / 16
  deseleccionadas en ambas.
- Obligaciones: 1086 en ambas; seis obligaciones de cierre de la 1.4.2 pasan
  de `PENDING` a `SATISFIED` (2) o `NOT_VERIFIED` (4); 0 filas I143.
- Vista generada: 11 commits *first-parent* la cambian (las 9 fusiones,
  `b76c634`, `8a9befc`) y 3 commits de rama, los tres de
  `ws/semantic-document-identity` (`d3ba212`, `14f26c9`, `9571f86`),
  integrados por `2d0082b`; esa actividad tenía delegación exclusiva del CSV
  y de la vista (su README, «Alcance de escritura»). Comprobado con
  `git merge-base --is-ancestor` contra el segundo padre de cada fusión. Una
  primera lectura atribuyó `9571f86` a `ws/architecture-revalidation`
  porque `git branch --contains` lo lista (la rama parte de `698bae0`, que ya
  lo contiene); se descartó.
- No medibles desde el repositorio (`NOT_VERIFIED`, «Evidencia no
  localizada»): instancias, *handoffs*, recuperaciones; incidencias en
  `37adc62` (las registra `97b50c5`, posterior).

Incidencias del medio (corregidas antes de publicar resultados):

1. `document_disposition` usa `git ls-files`: en un árbol de `git archive`
   el gate `docs` fallaba en ambas configuraciones por «not a git
   repository». Corrección: el guion indexa el árbol en un repositorio
   temporal (`git init`, `git add -A -f`), sin commits.
2. La tabla generada de métricas de la matriz tiene dos tablas con las mismas
   columnas (obligaciones, 1086; criterios, 1130): el primer analizador
   sobrescribía «Total» con la segunda. Corregido en `1271fa2` (se detiene en
   la primera fila «Total»); los resultados versionados son de la versión
   corregida.
3. Con otros agentes ejecutando gates en paralelo, una medición con
   `--run-gates` tardó hasta 24 min (frente a ≈10 min).

## Hito 4 — Frontera y preparación (§16.4 a §16.6)

- §16.4 sigue los diez aspectos del §227 más «Bloqueos».
- §16.5 no repite la tabla de la trazabilidad, §14.3 (que ya tiene el orden
  del §169): registra los cambios posteriores a ella hasta `37adc62`; la
  trazabilidad dice «Q1 a Q19» y el modelo tiene Q1 a Q21 (propuesta P-3).
- §16.6 localiza las reglas del §229.
- Ninguna decisión aprobada; todas listadas como pendientes del Responsable.

## Verificación (sobre `7955ae3`, árbol limpio)

- `uv run python -m tools.verification.run_checks`: format, lint, types,
  architecture y requirements PASSED; docs FAILED solo por «view out of
  date: doc/engineering/document-disposition.rst».
- Con la vista regenerada en el árbol
  (`tools.documentation.document_disposition --output`; 15 líneas cambian):
  los siete gates PASSED (docs incluye `sphinx-build -E -W`; tests 1142
  correctas, 16 deseleccionadas). Vista restaurada con `git checkout --`.
- `sphinx-build -E -W --keep-going -q -b html doc /tmp/w143-cont-html`:
  código 0 (salida borrada). `check_links`: 0 enlaces rotos.
- Guion: `ruff check` y `ruff format --check` sin errores.

## Frontera

- Hecho: §16.2 a §16.6 del plan; guion y resultados; propuestas.
- Pendiente (otros responsables): integración por la coordinación (vista
  generada: «view out of date» esperado); actualizar las filas B, C, D, G, K,
  Z, BA, BB–BG y las métricas al cierre con el mismo guion sobre la
  configuración de cierre (§209); propuestas de `proposals.md`.
- Restricciones vigentes: no editar CSV de disposición, su vista, índices,
  matriz de cumplimiento ni registro de ejecuciones.
- Cómo continuar: leer `assignment.md`, esta frontera y
  `git log 37adc62..ws/continuity-and-metrics`; para el cierre, ejecutar el
  guion con `--rev <cierre> --run-gates` y sustituir la columna `37adc62` del
  §16.3 (o añadir una columna de cierre).
