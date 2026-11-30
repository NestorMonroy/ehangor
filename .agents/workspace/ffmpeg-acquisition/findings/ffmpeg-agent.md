# Hallazgos — Execution Agent `ffmpeg` (ehangor 1.4.0, grupo V, §141–§148)

Worktree: /tmp/w140-ffmpeg, rama ws/ffmpeg, desde analysis/product-vision-and-domain
(7f88cfd). Hook commit-msg activado (core.hooksPath=.githooks).

## Hito 1 — Investigación (hechos verificados)

- Build interna: /tmp/ehangor/third_party/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared
  (clon de la coordinación, no del worktree). El worktree solo tiene SOURCE.md.
- No existe ningún zip de la build en el sistema (búsqueda `find /` por
  `ffmpeg*.zip` y `*win64-lgpl-shared*.zip`: vacía). Traslado = mover y
  verificar, no readquirir con --archive.
- Resolución actual: `composition_root.managed_ffmpeg_directory()` =
  project_root()/third_party/ffmpeg; build y manifiesto en la misma carpeta.
  `scripts/acquire_ffmpeg.py --directory` = carpeta con SOURCE.md y build.
- `FileSystemFfmpegLocator.locate()`: configurado → gestionada solo si
  `ffmpeg<sufijo>` está en el manifiesto (en Linux nunca: el manifiesto
  registra .exe) → PATH. En Linux el producto nunca usa la build gestionada
  (hecho del código, línea "La build gestionada es de Windows").
- `settings_loader._read_environment` rechaza toda variable `EHANGOR_*` que no
  sea una clave de configuración ("Unknown environment variable"): una
  variable de anulación con ese prefijo rompería la carga de configuración.
- PlantUML: `managed_jar()` = `PLANTUML_JAR` o `$XDG_CACHE_HOME/ehangor-tools/...`.
- Pruebas ffmpeg (verification-model §12.6): 12 dependientes; sin build
  6 passed / 2 skipped / 4 deselected; con build 8 / 0 / 4.

## Hito 2 — Mecanismo, traslado físico y pruebas (commit c2354f2)

- Línea base (worktree 7f88cfd, sin build): 1185 passed, 2 skipped, 16
  deselected; product 561 (544/0/0/2/15); (ffmpeg) 12 = 6/2/4. rc=0.
- Nueva ubicación: `composition_root.user_data_directory()` (Windows
  %LOCALAPPDATA% o ~/AppData/Local; otros $XDG_DATA_HOME absoluto o
  ~/.local/share; un valor relativo se ignora) + `ehangor/ffmpeg`.
  `ffmpeg_manifest_file()` = project_root()/third_party/ffmpeg/SOURCE.md.
  macOS: rama XDG (decisión: la build es win64, macOS no es plataforma objetivo).
- Sin variable de anulación propia: una `EHANGOR_*` no registrada como clave
  de configuración haría fallar la carga (hecho del código); XDG_DATA_HOME /
  LOCALAPPDATA ya permiten anularla; `ffmpeg_path` sigue siendo la vía del usuario.
- acquire_ffmpeg: `--manifest` (por omisión el versionado) y `--directory`
  (instalación, por omisión la nueva); rechaza destino que, resuelto, cae en
  el repo (exit 2); aviso (stderr) si queda build en la ubicación anterior,
  sin borrarla; el localizador nunca la busca.
- Mutación comprobada: guarda sin resolve() → falla
  test_link_that_resolves_into_the_repository_is_rejected (y escribió en el
  repo; restos borrados).
- Traslado (entorno Linux, HOME=/root, XDG_DATA_HOME sin definir):
  1. verify_build de /tmp/ehangor/third_party/ffmpeg/<build> contra el
     manifiesto: OK; build_name == MANAGED_BUILD_NAME; LICENSE.txt SHA-256
     da7eabb7…4768 (LGPL v3). SOURCE.md del clon idéntico al del worktree (cmp).
  2. cp -a a /root/.local/share/ehangor/ffmpeg/.staging-copy y mv al nombre de
     la build (rc 0); `diff -r` idéntico.
  3. `uv run python -m scripts.acquire_ffmpeg` dos veces: «already present and
     verified», rc 0 y 0.
  4. `pytest -m "ffmpeg and not windows and not network"`: 8 passed (con la
     antigua aún presente) → rm -rf de la carpeta interna (rc 0) → 8 passed de
     nuevo, rc 0; acquire otra vez «already present and verified».
  5. `git -C /tmp/ehangor status --ignored third_party`: vacío; ls-files: solo SOURCE.md.
- Observación: `pytest -m ffmpeg` sin exclusiones ejecuta las 3 `windows`
  (fallan en Linux: no se pueden ejecutar .exe) y la `network`, que pasó:
  descargó la URL fechada y verificó (reproducibilidad, 2026-11-28).
- run_checks sobre c2354f2 (árbol limpio): 7 PASSED, rc 0. product 569
  (554 passed, 0 skipped, 15 deselected): las 561 de antes + 8 nuevas de
  tests/command_line/test_ffmpeg_locations.py; tools 24 (19 + 5 nuevas);
  (ffmpeg) 12 = 8/0/4.
- Efecto para la coordinación: /tmp/ehangor (código anterior hasta integrar
  ws/ffmpeg) ya no encuentra la build: allí las 2 pruebas de build obtenida
  vuelven a omitirse, como en un árbol limpio.

## Hito 3 — Decisión y documentación (commits b85271c, 0015415)

- ADR-0039 `doc/architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory.rst`
  (Aceptada, 2026-11-28; Autoridad: 1.4.0 grupo V §141–§148). Ajusta ADR-0038
  (solo «Ubicación») y ADR-0006 (dónde está la build del segundo paso),
  según la convención del índice: «ADR nuevo que ajusta una parte → nota en
  la anterior». ADR-0038 y ADR-0006 reciben `:Nota:`; su cuerpo no cambia.
  Índice actualizado (0006, 0038, 0039). Fila de disposición documental
  (PRESERVE, NONE) y vista regenerada: el gate docs la exige (falló sin ella
  sobre b85271c: «missing row … adr-0039»).
- Actualizados: README.md, third_party/ffmpeg/SOURCE.md (solo prosa; tablas
  intactas), dependency-register (§1 fila ffmpeg, :Estado:, §5 nuevo; §4 de
  la 1.1.0 sin reescribir), mechanism-inventory (S1 ×3, artefactos,
  exclusiones), verification-model §12.6 (párrafo 1.4.0), UC-01 pasos 3 y 6
  → FR-01.6 regenerado con `check_requirements_model --write` (identidad y
  estado aceptado/implementado intactos), SUP-C03 (+ADR-0039), R-03,
  01-architecture (árbol y etiqueta del diagrama Mermaid existente; no se
  creó Mermaid nuevo), architecture-classification, development-case,
  windows-validation-campaign paso 10 (ruta de ffprobe →
  `$env:LOCALAPPDATA\ehangor\ffmpeg\<build>\bin\ffprobe.exe`).
- No modificados a propósito (registros fechados): FR §4.4 y §5.4 (muestras
  de análisis que citan la ruta anterior), dependency-register §4,
  verification-model tabla 1.2.1, final-report, test-equivalence,
  predecessor-inventory, ADR-0038 cuerpo, nota antigua de ADR-0006.
- Preexistente, no corregido: SOURCE.md enlaza ADR-0018/0038 con extensión
  `.md` (rotos; SOURCE.md está fuera de check_links).

## Verificación final

- HEAD 00154153aaecaed3b60dc81bdb1d25ef7a16e83d, árbol limpio.
- `uv run python -m tools.verification.run_checks` rc 0: format, lint, types,
  architecture, requirements, docs, tests PASSED.
  product 569 = 554 passed / 0 skipped / 15 deselected; TOTAL 1216 =
  1200 / 16 deselected; (ffmpeg) 12 = 8 / 0 / 4.
- Acotadas sobre el árbol documental: check_links 0 rotos (11 de terceros);
  check_requirements_model OK; check_compliance OK (689);
  sphinx-build -E -W rc 0.
- Commits: c2354f2 Install the ffmpeg build outside the repository;
  b85271c Record ADR-0039 for the ffmpeg build location;
  0015415 Add ADR-0039 to the document disposition. Autor/committer
  conforme; sin trailers; hook commit-msg activo (sin --no-verify).

## Limitaciones

- Sin verificación nativa en Windows: la rama %LOCALAPPDATA% se prueba con
  entradas simuladas; las 3 pruebas `windows` (arranque de ffmpeg.exe y
  ffprobe.exe desde la nueva ubicación, localizador con la build) no se
  ejecutaron. No comprobados: perfiles itinerantes, rutas no ASCII,
  LOCALAPPDATA ausente en Windows real.
- macOS sigue la regla XDG (no `~/Library/Application Support`): decisión
  justificada en ADR-0039, no verificada en macOS.
- El clon de la coordinación /tmp/ehangor (código anterior) ya no encuentra
  la build hasta integrar ws/ffmpeg: allí 2 pruebas vuelven a «skipped».
- Riesgo de integración: otros agentes del grupo V pueden crear también un
  ADR-0039 o filas en document-disposition.csv / index.rst → conflicto de
  número; la coordinación debe renumerar si hace falta (el número aparece en
  código: docstrings de composition_root, acquire_ffmpeg, managed_build,
  file_system_ffmpeg_locator, .gitignore, pruebas, y en la documentación).

## Propuestas (sin autoridad para editar)

- doc/product/vision.rst: línea 149 «ffmpeg 9.0 LGPL incluido (ADR-0018)»
  es inexacta desde ADR-0038 → «ffmpeg 9.0 LGPL fijado, obtenido y
  verificado contra su manifiesto, instalado fuera del repositorio en los
  datos del usuario (ADR-0018, ADR-0038, ADR-0039)». Líneas 74 y 151: añadir
  ADR-0039 junto a ADR-0038.
- doc/project-management/continuity-plan.rst §12.1: añadir «Resolución
  (1.4.0, grupo V): ADR-0039; build en <datos del usuario>/ehangor/ffmpeg;
  traslado verificado y carpeta interna retirada (2026-11-28, ws/ffmpeg
  c2354f2..0015415); pendiente solo la verificación en Windows». En §12.2,
  fila «Decisiones del Responsable»: retirar «ubicación de la build de FFmpeg
  fuera del árbol (§12.1)» o marcarla resuelta por ADR-0039; la «regla de
  transición que use la ubicación antigua» recomendada en §12.1 NO se
  adoptó (la instrucción prohíbe búsqueda permanente en el repo): se
  sustituyó por un aviso en la obtención.
- doc/project-management/compliance-matrix.rst: nuevas filas I140-141…148
  (o las que fije la coordinación) con evidencia: ubicación externa
  (test_ffmpeg_locations, ADR-0039), contrato preservado (pruebas del
  localizador sin cambios), traslado (dependency-register §5), pruebas
  (569/554/15; ffmpeg 8/0/4), decisión (ADR-0039), limitación Windows
  (PARTIAL o equivalente para la parte nativa). I130-117 no se reescribe
  (registro de la 1.3.0); como mucho, nota «resuelta en la 1.4.0 por ADR-0039».

## Memoria (para la sesión principal)
- Nada nuevo sobre el usuario.
