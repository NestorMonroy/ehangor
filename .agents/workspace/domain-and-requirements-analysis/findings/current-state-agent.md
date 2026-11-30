# Hallazgos — Research Agent `current-state` (ehangor 1.4.0, grupo C, §34–§36)

Estado: COMPLETO (2026-11-28). Repositorio: /tmp/ehangor, rama
`analysis/product-vision-and-domain` = `7f88cfd` (árbol limpio). Predecesor:
/tmp/queued-media-downloader `d40f2d1`. Solo lectura: sin worktree ni commits.

Etiquetas: **HECHO** (verificado en ruta/comando/prueba/commit), **DECLARADO**
(lo afirma un documento o el Responsable, sin evidencia empírica adicional),
**INFERENCIA** (de qué), **OPORTUNIDAD NO VALIDADA**, **PROPUESTA**.
Rutas relativas a /tmp/ehangor salvo indicación.

## 0. Bitácora de operaciones

- `uv run ehangor --help` y `--help` de los 8 subcomandos: rc=0.
  `uv run ehangor --version` → `ehangor 0.1.0`.
- `uv run pytest -q -p no:cacheprovider` (Linux x86_64) → **1187 passed,
  16 deselected**, rc=0, 270 s. Deseleccionadas: 15 `product`
  (marcas `windows`/`network`) + 1 `documentation` (URL de PlantUML).
- `uv run ehangor diagnose` (Linux): ffmpeg 6.1.1 del PATH "version not
  validated" [WARN], yt-dlp 2026.11.23 + yt-dlp-ejs 0.8.0, deno 2.9.8,
  esquema 4, "Environment ready". **Incidente:** creó `state/queue.sqlite3`
  (ignorado por Git); lo eliminé a las 21:46 UTC. El árbol versionado no
  cambió.

---

## 1. Producto predecesor queued-media-downloader

Fuentes: `doc/project-management/succession/*`, `doc/architecture/decisions/
adr-0001`, `adr-0037`, `adr-0038`, `doc/requirements/requirements-analysis.rst`
§1–§3, `doc/project-management/t42-results.rst`, `risk-list.rst`, y
`git -C /tmp/queued-media-downloader log` (114 commits, 2026-11-23 a
2026-11-26, etiqueta `t42-candidate-1`).

### 1.1 Propósito original (HECHO)

- Visión 1.0 del predecesor, commit `dfa449d` (2026-11-23),
  `doc/requirements/vision.md`: problema "descargar contenidos de sitios de
  video y audio de forma fiable, sobre todo playlists y canales completos";
  afecta a "usuarios de Windows, incluidos los que tienen equipos y conexiones
  modestos"; solución: "cola persistente que sobrevive a cierres, reanuda lo
  descargado, permite cancelar en cualquier momento y se instala con un solo
  flujo reproducible".
- ADR-0001 (2026-11-22): alcance = "cola con varias descargas, sin GUI", yt-dlp
  como librería; motor diseñado para que una GUI futura lo consuma sin cambios.
  Origen: el espacio de análisis "yt-dlp-gui-clone" (ADR-0001 §Contexto).

### 1.2 Problemas que pretendía resolver (DECLARADO por el Responsable)

Visión 1.0 §1 "cuyo impacto es": descargas perdidas al cerrar o fallar la red;
procesos colgados; configuración manual de ffmpeg y dependencias; CLI de yt-dlp
"con cientos de opciones". Posicionamiento: frente a yt-dlp CLI (sin cola
persistente ni cancelación por elemento) y yt-dlp-gui (ejecutables externos que
el usuario coloca). No hay entrevistas, encuestas ni datos de usuarios en `doc/`
(búsqueda `entrevista|encuesta|survey|interview`: 0 resultados).

### 1.3 Capacidades implementadas (HECHO)

Commits de implementación `951fca6`…`408accc` (2026-11-23 a 2026-11-26):
encolar (`40a2400`), expansión y descarga (`c57c548`, `a479faa`), pool de
procesos spawn (`561676d`), ffmpeg localizado/verificado (`a6bb041`,
`db391bc`), `diagnose` (`6e48bac`), playlists perezosas por lotes (`714b382`,
`77a7120`), recuperación (`ea03af5`, `a22f222`), terminadores de árbol de
procesos (`948b240`, `3e7169f`), `cancel` con buzón de peticiones (`4ccdbc4`),
`run --keep-waiting` (`86dc818`), `retry`, `list`/`show`, `purge` (`f170425`,
`a9b822f`, `ffed8aa`), reclamaciones de nombre final (`f0deeb8`), cola ocupada
(`7cfb360`, `408accc`). Resultado: UC-01 a UC-10 implementados (flujos
básicos), "todos los escenarios de UC-01 a UC-10 implementados y probados en
Linux" (`doc/project-management/iteration-plan-e2.rst:531`).

### 1.4 Limitaciones (HECHO)

- Validación Windows parcial: campaña T42 (`t42-results.rst`): paso 1 pasa,
  paso 2 `diagnose` no ejecutado, paso 3 falla (T42-D1, corregido), 5.1
  parcial, 5.2–13 no ejecutados en el candidato 1; ejecuciones posteriores
  confirman D1–D3 (`80b5439`) y registran el bloqueo de YouTube (`5c75251`).
- Sin reacción a condiciones externas: 8 jobs `FAILED` por `getaddrinfo` en
  segundos; YouTube "Sign in to confirm you're not a bot" consume intentos
  (requirements-analysis.rst:46-59; R-20, R-21).
- Defectos/divergencias abiertos: R-24 (0 reintentos HTTP/fragmentos en
  librería frente a 10/10 en CLI), R-25 (recuperación re-consulta al sitio),
  R-28 (yt-dlp oculta el `OSError`), R-06 (memoria con playlists grandes, no
  medida con sitio real), R-02 (memoria de ffmpeg/deno, sin medir), R-13
  (Smart App Control, detectado en T19).
- ffmpeg (~151 MiB) en `vendor/` con Git LFS (ADR-0038 §Contexto; R-08, R-09).

### 1.5 Decisiones, experimentos e investigaciones (HECHO)

- ADR-0001…0036 en el predecesor (28 D-n; final-report.rst §1).
- Experimentos: T33 terminación de árbol (`doc/quality/experiments/t33-*`),
  alternativas de ejecución, cualificación de requisitos, inventario de
  arquitectura.
- Investigaciones (commits `fd8cf17`…`d40f2d1`, 2026-11-26): identificación de
  UC con BABOK tras T42 (`83fe844`, `fd8cf17`), referencias (VoiceStudio,
  YTDownload-2026, VidBee, GreenTuber, Seal…), reconciliación de exclusiones
  (`7dc9842`), aceptación de 26 UC y D-1..D-21 (`b4ac64a`), arquitectura
  multiplataforma (`ff21776`), descubrimiento funcional 2.5.0 (`d076560`),
  alineación 2.6.0 (`ae87650`), consolidación 2.7.0 (`d40f2d1`).
- **HECHO:** el último commit de código funcional del predecesor es
  `408accc`; los 19 commits desde `83fe844` hasta `d40f2d1` son de análisis,
  requisitos o herramientas de proceso (`cc6660a`).

### 1.6 Riesgos y necesidades no satisfechas (HECHO)

Riesgos abiertos heredados: R-02, R-06, R-07 (materializado en T42-D3,
resuelto con yt-dlp 2026.11.23 en `636557a`, riesgo continuo), R-10, R-11,
R-13, R-20–R-22, R-24–R-42. Necesidades formalizadas pero no implementadas al
cierre: UC-11, UC-14…UC-40 (`use-case-model.rst` §4).

### 1.7 Razones de la evolución a ehangor

- **HECHO (DECLARADO):** ADR-0037 (2026-11-26): "El Responsable estableció
  `ehangor` como producto sucesor independiente, con repositorio propio e
  historia Git nueva"; autoridad: instrucción 1.0.0 §3 y §63. ADR-0038: el
  Responsable decidió que los binarios de ffmpeg no pasen por `vendor/` ni
  Git LFS.
- **No documentado:** ningún documento de `doc/` expone una razón de negocio
  explícita para el cambio de identidad (búsqueda en `succession/`, ADR-0037).
- **INFERENCIA** (de la secuencia de commits y versiones de la visión 1.2→1.7):
  el alcance pasó de "cola de descargas" (10 UC) a un motor multiplataforma
  con procesamiento IA y modelo comercial (38 UC); el nombre
  `queued-media-downloader` describía solo lo primero. No hay fuente que lo
  afirme: no presentarlo como motivo.

---

## 2. Estado actual de ehangor

### 2.1 Hechos de base

- `pyproject.toml`: `ehangor` 0.1.0, `yt-dlp[default,deno]==2026.11.23`,
  Python ≥3.11, entornos win32-AMD64 y linux-x86_64.
- Código de producto modificado en ehangor solo en 2 commits:
  `89319a2` (identidad) y `ead4e1f` (ffmpeg por URL fechada)
  (`git log -- ehangor/`). Ninguna capacidad funcional nueva tras la sucesión.
- CLI (`uv run ehangor --help`): `enqueue [--format] [--audio-only]
  [--playlist] [--download-directory]`, `run [--worker-count] [--keep-waiting]`,
  `cancel JOB_ID...`, `retry [--all-failed] [JOB_ID...]`, `list [--status]
  [--parent]`, `show JOB_ID`, `purge [--completed] [--cancelled]`, `diagnose`.
  Sin `--json`, sin `pause/resume/stop`, `inspect`, `report`, `config`,
  `profile`, `access`, etc.
- Obtención de ffmpeg: `uv run python -m scripts.acquire_ffmpeg` (script, no
  subcomando); manifiesto `third_party/ffmpeg/SOURCE.md` (build
  `n9.0.2-39-g7adfbe40dc-win64-lgpl-shared`).
- Configuración: `ehangor/configuration/settings.py` (10 campos:
  download/state directory, worker_count, intervalos, max_jobs_per_worker,
  format selector, plantilla, longitud de nombre, ffmpeg_path) y
  `settings_loader.py` (argumentos > `EHANGOR_*` > `config.toml` > defecto).
- Modelo: `JobStatus` PENDING, RUNNING, CANCELLATION_REQUESTED, COMPLETED,
  FAILED, CANCELLED, SKIPPED (sin estado diferido); `JobKind` EXPANSION,
  DOWNLOAD; `FailureReason` 9 motivos por job (sin condición de entorno).
  `yt_dlp_parameters.py` solo fija `file_access_retries` (coherente con R-24).
- Pruebas: 85 archivos `test_*.py`; 1203 recogidas; población `product`
  ejecutada solo en Linux. Traceability: verificación de UC-01..UC-10 =
  "prueba en desarrollo" (`doc/requirements/traceability.rst:126-235`);
  "18 de los 62 archivos de prueba citan un UC" (H-07, línea 619).
- UC: 38 aceptados, 3 candidatos (UC-41..43), 2 retirados (UC-12, UC-13).
  FR: 133 (43 aceptado/implementado = UC-01..10; 86 aceptado/pendiente;
  4 candidato/pendiente) — cálculo sobre
  `doc/requirements/functional-requirements.rst`.
  SUP: 76; "Aceptado, sin implementar" aparece 29 veces; SUP-P10 propuesto.
- ADR: 38 (0001–0038); ADR-0035 y ADR-0036 con orientación aceptada y detalles
  pendientes (governance.rst:755-772).
- Hoja de ruta: sin fechas; H1 (U1–U16 de E3) "planificada; ejecución no
  autorizada"; H2–H9 futuros (`doc/product/product-roadmap.rst:75-110`).
  Primera entrega (§4): **propuesta no aprobada**.

### 2.2 Clasificación de capacidades

Leyenda: Doc = documentada; Apr = aprobada (UC aceptado); Impl =
implementada; Ver = verificada con prueba (Linux; Windows no salvo
indicación); Parc = parcialmente implementada; Cand = candidata;
Fut = futura (horizonte de la hoja de ruta).

| Capacidad | Clasificación | Evidencia |
|---|---|---|
| Instalar y verificar entorno (UC-01) | Apr, Impl, Ver (Linux); A9–A11 sin impl.; Windows de ehangor sin validar | `diagnose_command.py`, `tests/diagnostics/`, `tests/command_line/test_diagnose_command.py`; use-case-model.rst:219-224 |
| Obtención reproducible de ffmpeg (ADR-0038) | Impl, Ver (prueba de red deseleccionada) | `scripts/acquire_ffmpeg.py`, `tests/scripts/`, `tests/ffmpeg_discovery/test_managed_ffmpeg_build.py` (4 con marca) |
| Encolar (UC-02) | Apr, Parc (básico impl.; A5–A14 no) | `enqueue_command.py`, `tests/job_queue/test_enqueue_media.py`; :225-230 |
| Descargar (UC-03) | Apr, Parc (A1 divergente, A2 defecto R-28, A15 divergente R-24) | `yt_dlp_media_source.py`, `tests/command_line/test_run_command.py`; :231-236 |
| Expandir playlist (UC-04) | Apr, Parc (A6 parcial, A8 no) | `yt_dlp_expansion.py`, `test_large_channel_is_expanded_lazily_page_by_page` (network, deseleccionada) |
| Cancelar (UC-05) | Apr, Impl, Ver (A9 no) | `cancel_job.py`, `tests/job_queue/test_cancellation_with_real_workers.py`; T33 Windows (predecesor) |
| Recuperar y reanudar (UC-06) | Apr, Parc (A4 defecto R-25; A10–A12 no) | `recover_interrupted_jobs.py`, `test_real_interruption_recovery.py` |
| Reintentar (UC-07) | Apr, Impl, Ver (A8 no) | `retry_job.py`, `test_retry_job.py` |
| Listar / ver (UC-08, UC-09) | Apr, Impl, Ver (A4–A6 no; UC-09 A2 parcial) | `list_jobs.py`, `job_presenter.py`, `test_list_command.py` |
| Purgar registros (UC-10) | Apr, Impl, Ver (A5–A6 no) | `purge_finished_jobs.py`, `test_purge_finished_jobs.py` |
| Configuración por precedencia (UC-20, SUP-F03) | Apr, Parc (sin comando `config`) | `settings_loader.py`, `tests/configuration/test_settings_loader.py` |
| Resultados (UC-25) | Apr, Parc (`output_path`) | use-case-model.rst:363-368 |
| Respaldo (UC-23) | Apr, Parc (UC-06 A8) | :351-356 |
| Cola ocupada / BD retenida (UC-03 A10) | Impl, Ver | `busy_queue_waiting.py`, `test_run_busy_queue.py`, `test_enqueue_locked_database.py` |
| Abrir cola del predecesor | Impl, Ver (uso simultáneo no verificado) | `tests/job_storage/test_predecessor_queue_database.py`; ADR-0037 §65 |
| Condiciones externas (UC-11), almacenamiento (UC-17) | Apr, no impl. | Sin estado diferido en `job_status.py` |
| UC-14..UC-19, UC-21, UC-22, UC-24, UC-26..UC-28 | Apr, no impl. | use-case-model.rst §4 |
| UC-29..UC-32 (modificar, suscripciones, actualizar) | Apr (2.6.0), no impl.; H1 (U13–U16) | :387-410 |
| Interoperabilidad (SUP-I01..I06) | Apr, no impl. (sin `--json`) | supplementary-specification.rst:260+ ; CLI |
| Procesamiento UC-33..UC-39 | Apr (objetivo y flujo básico); flujos alt. propuestos; no impl.; Fut (H5, H6) | :411-452; roadmap H5/H6 |
| Colecciones UC-40 | Apr, no impl.; Fut (H7) | :453-458 |
| Acceso comercial UC-41 | Cand; Fut (H9) | :477-482 |
| Proyectos UC-42, voces UC-43 | Cand; Fut (H6) | :483-494 |
| GUI Windows, Android, iOS | Doc, Fut (H2–H4), viabilidad móvil por cualificar | roadmap:79-90; ADR-0032 |
| Reproducción integrada | Doc, "por cualificar" (H8); sin UC | roadmap:103-106 |

Recordatorios: UC aceptado ≠ implementado; código con prueba en Linux ≠
necesidad satisfecha en Windows (campaña integral posterior a E3, ADR-0021).

---

## 3. Problemas del estado actual

| Problema | Calificación | Evidencia / origen |
|---|---|---|
| Recuperación de trabajos ante red/sitio | **OBSERVADO** | T42 2026-11-25: 8 jobs FAILED (NETWORK) y bloqueo YouTube (requirements-analysis.rst:46-59); R-20, R-21; código sin estado diferido |
| Recuperación tras archivo final con sitio caído | **OBSERVADO** | R-25 "ocurrió en la campaña"; UC-06 A4 defecto |
| Reintentos HTTP nulos en librería | **OBSERVADO** (experimento) | R-24, experimento `retries` como prueba de contrato |
| Intervención manual (reintentar tras corte) | **OBSERVADO** | R-21 "obliga a reintentar a mano"; `retry --all-failed` es el único remedio |
| Intervención manual en la validación (proyecto, no producto) | **OBSERVADO** | 51 % espera, VSM requirements-analysis.rst:63-111; R-23 |
| Dependencias que se rompen por cambios del sitio | **OBSERVADO** | T42-D3 (yt-dlp-ejs/deno), resuelto en `636557a`; R-07 continuo |
| Dependencias: paso extra para ffmpeg | **OBSERVADO** | README (4 comandos incl. `acquire_ffmpeg`); OBJ-02 exige comprobarlo en Windows |
| Ejecutables no firmados (Smart App Control) | **OBSERVADO** (T19) | R-13; ADR-0026 |
| Preservación de datos: BD retenida por otro programa | **OBSERVADO**, corregido | T42-D12 (requirements-analysis.rst:53) |
| Preservación: pruebas que tocaban datos reales | **OBSERVADO** (T45/T46), cerrado en Linux | R-15; `tests/real_environment_guard.py` |
| Preservación: vencimiento comercial no debe borrar datos | **OPORTUNIDAD/requisito**, no problema observado | BR-54 |
| Fragmentación de herramientas (yt-dlp + ffmpeg + CLI de muchas opciones) | **DECLARADO** por el Responsable (visión 1.0 §1); sin evidencia de usuarios | `dfa449d` |
| Recursos (memoria de ffmpeg/deno, playlists grandes) | **INFERIDO / sin medir** | R-02 "medición trasladada"; R-06 probado con servidor local |
| Portabilidad de plataforma (iOS sin procesos, Android limitado) | **INFERIDO** de documentación externa | R-31 "evidencia documental, sin experimento propio"; R-33 |
| Portabilidad de datos (exportar/importar) | **OPORTUNIDAD NO VALIDADA** | UC-22 procede de reconciliación de exclusiones/referencias |
| Interoperabilidad (otros programas) | **INFERIDO** de referencias (YTDownload-2026) | SUP-I01 origen; no implementado |
| Organización del contenido (colecciones, resultados) | **OPORTUNIDAD NO VALIDADA** | UC-40, UC-25; origen en referencias §15 |
| Procesamiento IA (transcribir, traducir, voz…) | **OPORTUNIDAD NO VALIDADA** (objetivos aceptados por el Responsable, sin evidencia de demanda) | requirements-analysis.rst §16 (VoiceStudio, Edge0); OBJ-05 sin medida |
| Experiencia de usuario (CLI, mensajes) | **DECLARADO** (visión §1); defectos de salida observados y corregidos (`dd7ff88`) | SUP-U04/U05 sin implementar |
| Limitaciones operativas: validación Windows de ehangor | **OBSERVADO**: no existe evidencia Windows de ehangor; solo del predecesor (parcial) | traceability.rst:601, 715 |

---

## 4. Decisiones comerciales y fuentes de necesidades

### 4.1 Aprobadas (HECHO, `doc/business/business-model-and-case.rst` §3)

Ratificadas en la instrucción 2.7.0 (predecesor `d40f2d1`, 2026-11-26):
15 días iniciales sin publicidad en todas las plataformas; Android/iOS después
con publicidad o modalidad sin publicidad adquirida; Windows CLI y GUI sin
publicidad, también con periodo de 15 días; modo privado ≠ sin publicidad
(BR-49); preservación (BR-54); separación (ADR-0036, orientación).
D-23 y D-24 aprobadas (governance.rst:636-643).

### 4.2 Pendientes (HECHO, governance.rst:644-659, 683-718)

- D-25 periodo inicial (evento, cómputo, persistencia, reinstalación, sin
  conexión, transición) — duración resuelta.
- D-26 adquisición (precio, modalidad, alcance, restauración, capacidades).
- D-27 Windows tras el periodo y distribución (5 responsabilidades).
- D-28 IA y modelo comercial (6 responsabilidades).
- OBJ-01..OBJ-05 y BReq-01..07: todos **candidatos** (business-objectives.rst:8).
- Caso de negocio: sin cifras, "Recomendación: ninguna todavía" (§8).

### 4.3 Fuentes primarias de necesidades (decisiones del Responsable)

| Decisión | Fecha / commit | Fuente |
|---|---|---|
| Alcance cola sin GUI | 2026-11-22 | ADR-0001 |
| Visión 1.0 (problema, criterios) | 2026-11-23, `dfa449d` | predecesor `doc/requirements/vision.md` |
| Validación Windows al final | 2026-11-25, `8356a59` | ADR-0021 |
| No depender de PO Tokens / no evadir controles | 2026-11-26 | requirements-analysis.rst:34; vision.rst:163 |
| Exclusión de clonación de voz | `7dc9842` | vision.rst:159 |
| 26 UC aceptados; D-1..D-21 | 2026-11-26, `b4ac64a` | vision.rst:104 |
| Orientación multiplataforma | 2026-11-26 (instr. 2.3.0), `ff21776` | ADR-0032 |
| UC-29..32 aceptados; D-22..24 | instr. 2.6.0, `ae87650` | governance.rst:454-468 |
| UC-33..40 aceptados; modelo comercial ratificado | instr. 2.7.0, `d40f2d1` | governance.rst:469-489 |
| Identidad ehangor; ffmpeg fuera del repo | instr. 1.0.0 (2026-11-26/27) | ADR-0037, ADR-0038 |

**Frente a inferencias:** toda necesidad del User procede de (a) declaraciones
del Responsable, (b) una única campaña en un equipo Windows con el Responsable
como Evaluador (T42), y (c) análisis de proyectos de referencia. No hay
evidencia de usuarios finales distintos del Responsable (HECHO por ausencia).

---

## 5. Contradicciones y tensiones

| # | Contradicción | Evidencia | Tipo |
|---|---|---|---|
| C-1 | Visión §2 posicionamiento: "ehangor es un descargador con cola persistente… Para usuarios de Windows" frente a formulación del producto (motor multiplataforma), propuesta de valor aprobada (obtener, organizar, administrar y procesar con IA), OBJ-03 y OBJ-05, y UC-33..40 aceptados | vision.rst:38, 65-78; business-model:53; business-objectives.rst:36-49 | HECHO |
| C-2 | §1 Problema, §2 tabla, §3 interesados, §5 restricciones y §7 criterios de éxito son **textualmente los de la visión 1.0 del predecesor** (`dfa449d`, 2026-11-23); no reflejan procesamiento, organización, multiplataforma ni modelo comercial | comparar vision.rst:24-31, 65-97, 145-186 con `git show dfa449d:doc/requirements/vision.md` | HECHO |
| C-3 | Visión §4 dice que UC-33..40 están **aceptados** (línea 141) y en el párrafo siguiente que UC-33..41 son "candidatos con horizonte futuro, pendientes de aprobación" (línea 143) | vision.rst:141, 143; use-case-model.rst:411-458 | HECHO |
| C-4 | Visión §5 "ffmpeg 9.0 LGPL **incluido** (ADR-0018)" e instalación "`git clone` → `uv sync` → `uv run`" frente a ADR-0038 (fuera del repo) y README (paso `acquire_ffmpeg`) | vision.rst:149-150; README.md:12-17; ADR-0038 | HECHO |
| C-5 | Alcance de E3: visión "26 en el alcance de E3" y objetivo del plan E3 "Implementar los 26 casos de uso" frente a §11 del plan (U13–U16 con UC-29..32 en el alcance aceptado de E3) y hoja de ruta H1 "U1 a U16" | vision.rst:47; iteration-plan-e3.rst:25, 1326; roadmap:76 | HECHO |
| C-6 | UC-41: hoja de ruta "Pendiente de reconciliación" frente a modelo de UC y modelo de negocio "reconciliado en la 2.7.0" | product-roadmap.rst:53-54; use-case-model.rst:481; business-model:7 | HECHO |
| C-7 | Estado de UC-20, UC-23, UC-25: "parcial" en el modelo de UC frente a "sin implementar" en el modelo de capacidades (C04, C05, C06) | use-case-model.rst:333-368; analysis/capabilities.rst C04-C06 | HECHO |
| C-8 | Criterios de éxito de la visión: solo 4, todos del flujo de descarga; ninguno para procesamiento, organización, multiplataforma ni comercial; OBJ-03..05 "medida pendiente". Ningún criterio está verificado en Windows para ehangor (criterio 4 depende de R-06, abierto) | vision.rst:183-186; business-objectives.rst:37-49; risk-list R-06 | HECHO |
| C-9 | "Fuera del dominio: clonación de voz" frente a UC-37 (generar voz), UC-38 (doblar) aceptados y UC-43 (voces) candidato; la propia visión lo deja como "cuestión abierta" | vision.rst:159; use-case-model.rst:435-446, 489-494 | HECHO (tensión reconocida) |
| C-10 | Interesados de la visión: solo "Usuario final (instala con uv, CLI)" y "Autor"; faltan Evaluador, canales/tiendas, proveedores de inferencia, usuarios de Android/iOS que el modelo de negocio declara | vision.rst:89-97; business-model §2; analysis/actors.rst (7+3 actores) | HECHO |
| C-11 | Restricción "Plataforma: Windows 10/11 x64 en esta versión" convive con segmentos Android/iOS y objetivo OBJ-03; la visión lo matiza con ADR-0032, pero los §1/§2 siguen centrados en Windows | vision.rst:148; business-model:56 | HECHO (matizado) |
| C-12 | Periodo inicial de 15 días aprobado para Windows CLI, distribuida por `git clone` bajo The Unlicense (ADR-0007); ningún documento analiza esa compatibilidad (búsqueda conjunta de Unlicense y periodo: sin análisis) | business-model §3 punto 3; README; ADR-0007 | INFERENCIA (tensión no tratada; no es defecto declarado) |
| C-13 | Versionado: la visión dice "ehangor 1.0.0" (versión de instrucción) y el producto es 0.1.0 (`pyproject.toml`, `--version`) | vision.rst:9; pyproject.toml | HECHO (ambigüedad terminológica) |
| C-14 | `third_party/ffmpeg/SOURCE.md` enlaza `adr-0018…​.md` y `adr-0038…​.md`, que no existen (los ADR son `.rst`) | `ls doc/architecture/decisions/adr-0018-ffmpeg-build-selection.md` → no existe | HECHO (defecto menor, fuera de doc/) |
| C-15 | Estándar "solo PlantUML" frente a diagrama Mermaid existente en requirements-analysis.rst:121 (espina de pescado) y `sphinxcontrib-mermaid` en `pyproject.toml` | requirements-analysis.rst:121-154; common.md | HECHO (preexistente; no crear Mermaid nuevo) |

---

## 6. Propuestas para el coordinador (no aplicadas)

- P-1: Reescribir visión §1–§3, §5 y §7 desde el predecesor 1.0 (C-2) separando
  lo aprobado (38 UC, modelo comercial) de lo candidato (OBJ, UC-41..43).
- P-2: Corregir C-3, C-4, C-5, C-6 (consistencia documental, no alcance).
- P-3: Criterios de éxito por objetivo aprobado, con medida "pendiente" donde
  no exista (no inventar cifras); señalar que ninguno está verificado en Windows.
- P-4: Registrar C-12 como cuestión abierta para D-27 (no como restricción).
- P-5: Reconciliar C-7 entre modelo de UC y modelo de capacidades.

## 7. Limitaciones

- No ejecuté los gates completos (`run_checks`) ni Sphinx; no necesarios para
  el objetivo de solo lectura.
- No leí cada especificación de UC ni el inventario completo del predecesor
  (`predecessor-inventory.md`); los estados se toman de `use-case-model.rst`.
- No verifiqué en Windows (no disponible).
- La razón de negocio de la sucesión no está documentada (§1.7).
