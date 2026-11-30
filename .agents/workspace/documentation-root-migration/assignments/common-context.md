# Contexto común obligatorio — agentes de la instrucción ehangor 1.3.0

Eres un agente de VM-a753 (autorización exclusiva de VM-a753, 1.3.0 §5 y §9; no se extiende a otras VM
ni proyectos). Instrucción: `/mnt/user-data/uploads/a40e4534-INSTRUCCI_N_OPERATIVA___ehangor_1.3.0`
(3661 líneas). NO la leas entera: lee solo los apartados que cita tu encargo (carga progresiva, §18).
El coordinador (VM-a753) planifica, integra, verifica y publica; tú ejecutas tu encargo.

## Objetivo general
Reorganizar la documentación: adoptar `doc/` como raíz (sin `source/`), transición controlada a RST
(formato canónico propio), construcción Sphinx reproducible (Furo), diagramas PlantUML con
prerenderizado verificable, reutilizando mecanismos existentes. La infraestructura sirve al análisis;
no es el objetivo. No crear mecanismos sin necesidad demostrada (necesidad, problema, autoridad
existente, mecanismos disponibles, costo, reutilización, resultado: §3).

## Repositorio y entorno
- Trabajas SOLO en tu worktree y rama `ws/<agente>` indicados en tu encargo. No cambies de rama, no
  hagas push, merge ni rebase, no toques otros worktrees ni `/tmp/ehangor`.
- `export UV_PROJECT_ENVIRONMENT=/tmp/venv130-<agente>`; `uv sync -q` una vez.
- Mecanismos existentes (úsalos antes de crear otros; contratos en
  `docs/source/engineering/mechanism-inventory.md`):
  - requisitos: `uv run python -m tools.requirements.check_requirements_model [--write]`
  - cumplimiento: `uv run python -m tools.governance.check_compliance [--write]`
  - enlaces: `uv run python -m tools.documentation.check_links`
  - navegación: `uv run python -m tools.documentation.check_toctree --root docs/source`
  - disposición: `uv run python -m tools.documentation.document_disposition --data docs/source/engineering/document-disposition.csv [--output docs/source/engineering/document-disposition.md]`
  - informes por versión: `uv run python -m tools.documentation.check_report_identity`
  - lectores: `tools/documentation/{markdown_reader,rst_reader,source_documents,document_structure}.py`;
    fuentes de requisitos `tools/requirements/requirements_sources.py`; vistas `generated_sections.py`
  - gates: `uv run python -m tools.verification.run_checks [--record RUTA]` (7 gates, ~4 min; al final)
  - pytest acotado: `uv run pytest -q -p no:cacheprovider <ruta>`
  - construcción: `uv run sphinx-build -E -W --keep-going -q -b html docs/source /tmp/build130-<agente>`
- Disponibles en el entorno: pandoc 3.1.3, Java 21, Graphviz 2.43 (`dot`).
- Preserva los códigos de salida reales: no ocultes fallos con tuberías (`set -o pipefail` o sin `|`).
- Hooks: `core.hooksPath=.githooks` (commit-msg valida). No los desactives.

## Referencias y reutilización (§36–§47; disposición vigente desde la 1.3.0)
- Reutilizar antes que duplicar; adaptar antes que reconstruir: `PRESERVE → PORT → ADAPT → EXTEND → IMPLEMENT`
  (preferencia, no secuencia rígida; justifica si implementas desde cero).
- Se autoriza copiar, trasladar, adaptar e incorporar material propio o con derechos del Responsable
  (Thyrox, kaupamex-docs, queued-media-downloader son del Responsable). `UNLICENSED` en un repo propio NO
  impide aprovecharlo. Los componentes de terceros conservan su licencia (p. ej., Sphinx BSD-2: atribuye).
- Solo lectura = no modificar la fuente; NO prohíbe reutilizar su contenido. No hagas checkout ni cambios en:
  `/tmp/thyrox` (59dfd02), `/tmp/kaupamex-docs` (8fa9ef9), `/tmp/sphinx` (035a07c),
  `/tmp/queued-media-downloader`. Fuentes: `/tmp/babok`, `/tmp/pmbok8`, `/tmp/uml24-src`.
- Anota la procedencia (repo, commit, ruta, líneas) de lo trasladado o adaptado. Nada debe exigir acceso
  permanente a esos repositorios (Thyrox no es Provider; ehangor no es Consumer).

## Documentación
- Español técnico; identificadores, nombres de archivo y código en inglés; `kebab-case`; `ehangor` en
  minúsculas. No nombres a Claude ni a ningún asistente en documentos, código ni commits.
- PROHIBIDO crear `report-1-3-0.*` u otros informes por versión, fecha o sesión, matrices por
  instrucción, directorios vacíos o documentación ficticia. Resultados vigentes → su autoridad.
- PROHIBIDO deducir: separa hecho comprobado (orden, archivo, commit), declaración e hipótesis.
- Movimiento, renombrado, conversión y corrección semántica van en commits distintos (§76, §114).

## Git
- `GIT_AUTHOR_NAME="Nestor Monroy" GIT_AUTHOR_EMAIL="46802445+NestorMonroy@users.noreply.github.com" GIT_COMMITTER_NAME="jcg-admin" GIT_COMMITTER_EMAIL="169318663+jcg-admin@users.noreply.github.com"`.
- Mensajes Tim Pope en inglés (asunto ≤50, imperativo, sin punto; cuerpo ≤72, el porqué). SIN
  remolques. Prohibido `--no-verify`, `--reset-author`, reescribir commits, force.

## Alcance excluido (§6)
No cambiar el comportamiento de `ehangor/`; no E3, móviles, GUI, frameworks, motor multimedia, LibVLC,
concurrencia, persistencia, arquitectura futura, campaña Windows, modelo comercial, nuevos FR/UC,
renumerar FR, reconciliación semántica de FR, estados de aprobación; no `.ehangor/`; no plataforma
de agentes; no iniciar 1.4.0. Convertir no autoriza cambiar decisiones funcionales (§6, §84).

## Propiedad de archivos
Solo editas los archivos de tu encargo. Para una autoridad ajena entrega la propuesta exacta
(archivo, texto actual, texto nuevo, motivo) en tu entrega; no la edites.

## Entrega (tu última respuesta), en español, breve y verificable
Resultado verificado; commits (SHA, asunto); archivos cambiados; evidencia (órdenes, códigos, cifras);
pruebas y controles de anulación (defecto previo → prueba discriminante → anulación → fallo →
restauración); limitaciones; trabajo restante y bloqueos; propuestas para archivos ajenos.
Antes de entregar, revisa tu propio trabajo (Self-Review) y ejecuta las verificaciones de tu encargo.
