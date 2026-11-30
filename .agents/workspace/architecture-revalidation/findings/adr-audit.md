# Auditoría individual de los ADR (1.4.3, §144 a §152)

## Población

- Comprobada en el árbol de `698bae0`: 41 archivos
  `doc/architecture/decisions/adr-0001-*.rst` … `adr-0041-*.rst`, sin huecos
  ni duplicados (`ls doc/architecture/decisions/adr-*.rst | wc -l` = 41). La
  instrucción (§144) decía 40; ADR-0041 se creó en la propia 1.4.3.
- Método: lectura completa de cada ADR (metadatos, contexto, opciones,
  decisión, consecuencias y seguimientos), contraste con el índice de
  decisiones, la clasificación de la arquitectura y, donde el ADR afirma algo
  sobre el código, con el código de `ehangor/` y `pyproject.toml`. Evidencia:
  Inspeccionado salvo donde se indica otra.
- El texto de los ADR no se reescribe (§151). Las notas de una línea que
  añade esta actividad solo remiten a la auditoría del índice.

## Criterio de disposición (§151; mismo texto que el índice)

| Disposición | Criterio |
|---|---|
| RETAIN | Vigente en el ámbito que su propio texto declara; no requiere cambio |
| RESTRICT | Vigente, pero su texto o su lectura excede el ámbito que la evidencia sostiene; la auditoría delimita el ámbito sin reescribirlo |
| REVALIDATE | Un hecho posterior registrado contradice parte de su texto o de su estado, o su significado necesita una decisión del Responsable |
| SUPERSEDE | Debería sustituirse por una decisión nueva (propuesta) |
| DEFER | Propuesta cuya aceptación o realización depende de condiciones no cumplidas |
| RETIRE | Ya no aplica y no aporta antecedente vivo (propuesta) |
| HISTORICAL | Sustituida; se conserva como antecedente |

Las disposiciones son conclusiones de evaluación del agente. Aceptar,
sustituir o retirar un ADR es decisión reservada al Responsable (gobierno,
§2; rol `architecture`, §15).

## Conteo

| Disposición | N | ADR |
|---|---:|---|
| RETAIN | 24 | 0002, 0006, 0007, 0009, 0011, 0012, 0013, 0018, 0019, 0022, 0023, 0024, 0025, 0026, 0027, 0028, 0030, 0035, 0036, 0037, 0038, 0039, 0040, 0041 |
| RESTRICT | 9 | 0001, 0003, 0004, 0008, 0010, 0014, 0016, 0017, 0020 |
| REVALIDATE | 4 | 0021, 0029, 0032, 0034 |
| DEFER | 2 | 0031, 0033 |
| HISTORICAL | 2 | 0005, 0015 |
| SUPERSEDE, RETIRE | 0 | — |
| Total | 41 | |

## Fichas (17 puntos)

Abreviaturas: P = problema; Ctx = contexto; Sup = supuestos; Alc = alcance;
Alt = alternativas; Dec = decisión; Cons = consecuencias; Dep = dependencias;
Ev = evidencia; AplA = aplicabilidad actual; AplF = aplicabilidad futura;
Contr = contradicciones; Rev = necesidad de revalidación; Disp = disposición.
«Pred.» = predecesor `queued-media-downloader`.

### ADR-0001 — Alcance inicial: cola de descargas sin GUI
1. Identidad: ADR-0001. 2. Estado: Aceptada; notas de 0015/0037 y de 2026-11-26 (GUI diferida, SUP-I01); aclarada por 0032. 3. Origen: 2026-11-22, análisis de *yt-dlp-gui-clone* (pred.). 4. P: qué alcance construir primero. 5. Ctx: separación motor/interfaz en el análisis. 6. Sup: el producto es un descargador; una GUI futura consume el mismo motor. 7. Alc: alcance inicial del descargador. 8. Alt: descarga simple, cola, GUI completa. 9. Dec: cola con varias descargas sin GUI; yt-dlp como biblioteca, no ejecutable. 10. Cons: CLI; motor con eventos/estado por interfaces; deriva 0008, 0009, 0010. 11. Dep: base de 0008–0010 y, por el eje yt-dlp/Python, de 0002, 0003, 0016, 0017. 12. Ev: Declarado (decisión); realizado en el código (`ehangor/command_line`, `job_queue`). 13. AplA: vigente como alcance del descargador heredado y de la primera interfaz. 14. AplF: no es el alcance de ehangor (visión ampliada); «yt-dlp como biblioteca» es una realización, no un requisito, y su validez en iOS queda condicionada por la guía 5.2.3 y por la ausencia de procesos (§171). 15. Contr: ninguna textual; la lectura como alcance del producto contradice la visión. 16. Rev: no; delimitar ámbito. 17. Disp: **RESTRICT** — alcance del descargador heredado y de la CLI como primera interfaz.

### ADR-0002 — Versión de yt-dlp fijada
1. ADR-0002. 2. Aceptada; seguimiento 2026-11-26 (2026.11.23). 3. 2026-11-22 (pred.); seguimiento T42-D3. 4. P: estabilidad del contrato con una biblioteca sin semver. 5. Ctx: yt-dlp sin garantías de API entre versiones. 6. Sup: el producto integra yt-dlp como biblioteca (0001). 7. Alc: dependencia yt-dlp. 8. Alt: versión al día / fijada. 9. Dec: fijar; actualizar por procedimiento explícito. 10. Cons: contrato probado contra una versión; procedimiento documentado (`doc/engineering/yt-dlp-update-procedure`). 11. Dep: 0001, 0003. 12. Ev: Inspeccionado `pyproject.toml:9` (`yt-dlp[default,deno]==2026.11.23`); Cubierto por pruebas (`tests/media_extraction/test_yt_dlp_format_error_contract.py`, `test_yt_dlp_download_retry_contract.py`). 13. AplA: vigente. 14. AplF: el principio (fijar una dependencia externa inestable y actualizarla por procedimiento) es general; la dependencia concreta solo mientras se use yt-dlp. 15. Contr: ninguna. 16. Rev: no. 17. Disp: **RETAIN**.

### ADR-0003 — Empaquetado con uv y pyproject.toml
1. ADR-0003. 2. Aceptada. 3. 2026-11-22 (pred.). 4. P: instalación del usuario final en Windows con mínimos pasos. 5. Ctx: extras de yt-dlp; deno como rueda `win_amd64`. 6. Sup: el usuario final instala desde un clon con uv. 7. Alc: gestión de dependencias, entorno y distribución actual. 8. Alt: requirements+pip / pyproject+uv+lock. 9. Dec: `pyproject.toml` única fuente, uv, `uv.lock`, `[tool.uv] environments`. 10. Cons: el usuario no necesita Python; flujo clon→`uv sync`→`uv run`. 11. Dep: 0002, 0004; afectada por 0026 (Smart App Control bloquea `uv.exe`). 12. Ev: Inspeccionado `pyproject.toml` (`[tool.uv]`, `environments` win32 AMD64 y linux x86_64). 13. AplA: vigente para desarrollo y para la distribución por clon. 14. AplF: no decide la distribución a usuarios finales en ninguna plataforma (0026 la remite a Transición; SUP-C07, SUP-C12); en Android/iOS no hay uv. 15. Contr: el supuesto «el usuario final instala con uv» choca con ADR-0026 (uv sin firma bloqueado por Smart App Control). 16. Rev: no del mecanismo; sí del supuesto de distribución al planificar Transición (ya previsto en 0026). 17. Disp: **RESTRICT** — herramienta de construcción y dependencias, y canal de distribución actual por clon; no es la decisión de distribución del producto.

### ADR-0004 — Plataforma objetivo: Windows x64
1. ADR-0004. 2. Aceptada; nota de 0026; aclarada por 0032. 3. 2026-11-22 (pred.). 4. P: plataforma soportada. 5. Ctx: usuario Windows con recursos mínimos; deno sin rueda ARM64. 6. Sup: un solo SO objetivo. 7. Alc: plataforma de la primera realización. 8. Alt: no registra. 9. Dec: Windows 10/11 x64; ARM64 fuera por ahora. 10. Cons: particularidades de Windows (spawn, hijos, rutas, antivirus, cookies). 11. Dep: base de 0013, 0018, 0021, 0026, 0029, 0030, 0038, 0039. 12. Ev: Declarado; la causa ARM64 es un dato de PyPI de 2026-11 (multiplataforma §9.1 la marca para revisar). 13. AplA: vigente como primera plataforma. 14. AplF: no restringe las plataformas de ehangor (0032). 15. Contr: ninguna tras 0032. 16. Rev: la exclusión de ARM64 depende de un dato fechado; revisar si se reabre la plataforma. 17. Disp: **RESTRICT** — primera plataforma de la realización heredada.

### ADR-0005 — ffmpeg incluido en el repositorio
1. ADR-0005. 2. Reemplazada por 0038 en ehangor; vigente en el pred. 3. 2026-11-22 (pred.). 4. P: incluir ffmpeg/ffprobe controlando la versión. 5. Ctx: PyPI sin opción completa. 6. Sup: distribución por repositorio con LFS. 7. Alc: artefacto de ffmpeg para Windows. 8. Alt: A en repo / B usuario / C descarga con hash. 9. Dec: A (vendor/ con LFS). 10. Cons: obligaciones LGPL; crecimiento del clon. 11. Dep: 0007, 0018, 0020. 12. Ev: histórica. 13. AplA: no aplica a ehangor. 14. AplF: antecedente (rechazo de B, razones de LGPL compartida). 15. Contr: ninguna (marcada). 16. Rev: no. 17. Disp: **HISTORICAL**.

### ADR-0006 — Resolución y verificación de ffmpeg
1. ADR-0006. 2. Aceptada; notas de 0038, 0039, 0014. 3. 2026-11-22 (pred.). 4. P: localizar binarios ausentes, corruptos o punteros LFS. 5. Ctx: búsqueda anidada de yt-dlp-gui lenta y ambigua. 6. Sup: ffmpeg es un ejecutable externo. 7. Alc: escritorio con ffmpeg como programa. 8. Alt: implícita (búsqueda anidada descartada). 9. Dec: orden configurado→gestionado→PATH; verificación al arrancar; `diagnose`. 10. Cons: fallos al inicio. 11. Dep: 0005→0038, 0039. 12. Ev: Inspeccionado `ehangor/ffmpeg_discovery/file_system_ffmpeg_locator.py:1-30`; Cubierto por pruebas (`tests/ffmpeg_discovery`, 25 pruebas recogidas). 13. AplA: vigente. 14. AplF: solo donde ffmpeg sea un ejecutable; no en iOS (sin procesos) ni si se usan bibliotecas (§174). 15. Contr: ninguna (notas al día). 16. Rev: no. 17. Disp: **RETAIN** (ámbito: ejecutable externo).

### ADR-0007 — Licencia: The Unlicense
1. ADR-0007. 2. Aceptada; notas 0038, 0025. 3. 2026-11-22 (pred.). 4. P: licencia del código. 5. Ctx: yt-dlp Unlicense; ffmpeg LGPL. 6. Sup: ffmpeg se invoca como programa externo sin enlazar. 7. Alc: código propio y excepción ffmpeg. 8. Alt: no registra. 9. Dec: Unlicense; excepción LGPL. 10. Cons: separación por invocación externa. 11. Dep: 0005→0038. 12. Ev: Inspeccionado `pyproject.toml:6` (`license = "Unlicense"`). 13. AplA: vigente. 14. AplF: el argumento de separación depende de invocar ffmpeg como proceso; una realización que enlace bibliotecas (p. ej. donde no hay procesos) cambia el análisis de licencias (evaluación; no cualificado; adecuación comercial pendiente según 0038). 15. Contr: ninguna. 16. Rev: no ahora; condición de revalidación: enlazar bibliotecas FFmpeg o distribuir por tiendas. 17. Disp: **RETAIN**.

### ADR-0008 — Pool fijo de workers en procesos
1. ADR-0008. 2. «Aceptada (a validar en el prototipo)»; completada 0013; acotada 0032; revisada por 0034 (propuesta). 3. 2026-11-22 (pred.). 4. P: ejecutar varias descargas con cancelación y aislamiento. 5. Ctx: `YoutubeDL` sin seguridad de hilos; cancelación por hooks limitada. 6. Sup: escritorio con procesos; concurrencia útil 1–2. 7. Alc: ejecución de jobs. 8. Alt: hilos / proceso por job / pool. 9. Dec: pool fijo, 1 worker por defecto, gestor propio, cancelación en dos niveles, reciclado. 10. Cons: eventos serializables; un solo escritor. 11. Dep: 0001; 0010, 0013, 0029, 0034. 12. Ev: Inspeccionado `ehangor/workers/process_worker_pool.py:1-5,312-328`; Cubierto por pruebas (`tests/workers`, 29); Ejecutado en Linux (experimentos de alternativas, 0034); en Windows, pred. (T42 candidato 1). 13. AplA: vigente en escritorio. 14. AplF: el proceso es mecanismo de escritorio, no contrato (0032 decisión 5); iOS sin procesos. 15. Contr: el estado «a validar en el prototipo» no recoge las validaciones posteriores (0029, 0034). 16. Rev: la formaliza 0034 si se acepta. 17. Disp: **RESTRICT** — mecanismo de ejecución de escritorio.

### ADR-0009 — Expansión de playlists en trabajos individuales
1. ADR-0009. 2. Aceptada; ajustada por 0012; términos 0014. 3. 2026-11-22 (pred.). 4. P: playlist como un trabajo o N. 5. Ctx: memoria de `extract_flat=False`. 6. Sup: yt-dlp como extractor. 7. Alc: adquisición desde URL con listas. 8. Alt: un trabajo / N trabajos. 9. Dec: dos tipos de job; `extract_flat='in_playlist'`; contexto en SQLite; sin `extra_info`. 10. Cons: casos límite (anidadas, multi_video, duplicados, lotes). 11. Dep: 0001, 0010, 0012, 0027, 0028. 12. Ev: Inspeccionado `ehangor/media_extraction/yt_dlp_expansion.py:29-55`; Cubierto por pruebas (`tests/media_extraction/test_yt_dlp_playlist_entries.py`). 13. AplA: vigente. 14. AplF: el principio (cada contenido visible, cancelable y reintentable) es general; la realización es de yt-dlp. 15. Contr: ninguna (0012 corrige `download_archive`). 16. Rev: no. 17. Disp: **RETAIN**.

### ADR-0010 — Cola persistente en SQLite
1. ADR-0010. 2. Aceptada; términos 0014; seguimientos T32, T44, T49. 3. 2026-11-22 (pred.). 4. P: no repetir descargas tras interrupciones. 5. Ctx: reanudación de yt-dlp por archivo. 6. Sup: un proceso principal que escribe; SQLite disponible. 7. Alc: persistencia de la cola. 8. Alt: no registra otras tecnologías. 9. Dec: SQLite; formato elegido guardado; un solo escritor; unicidad. 10. Cons: reencolar al arrancar; nombres deterministas. 11. Dep: 0008 (escritor), 0009, 0012, 0030, 0031, 0033. 12. Ev: Inspeccionado `ehangor/job_storage/sqlite_connection.py:8-31`, `sqlite_migrations.py:31-49`, 4 migraciones; Cubierto por pruebas (`tests/job_storage`, 52). 13. AplA: vigente. 14. AplF: el principio (cola persistente, dueño único del estado, migraciones atómicas) es general; «solo el proceso principal escribe» presupone la topología de procesos de 0008; SQLite en otras plataformas no está evaluado aquí. 15. Contr: ninguna. 16. Rev: no. 17. Disp: **RESTRICT** — realización SQLite y topología de un proceso principal; el principio se conserva.

### ADR-0011 — Convenciones de código
1. ADR-0011. 2. Aceptada; pendientes resueltos en 0017/0019. 3. 2026-11-22 (pred.). 4. P: idioma y calidad comunes. 5. Ctx: equipo en español, ecosistema en inglés. 6. Sup: un lenguaje (Python). 7. Alc: código del producto. 8. Alt: no registra. 9. Dec: identificadores, mensajes y logs en inglés; docstrings en español; referencias obligatorias; clean code y diseño modular. 10. Cons: nombres revisados antes de proponerse. 11. Dep: 0014, 0019, 0025, 0040. 12. Ev: Inspeccionado (código y `common.md` §3 coinciden). 13. AplA: vigente. 14. AplF: las reglas de idioma son independientes del lenguaje. 15. Contr: el nombre de archivo «`.md`» citado en Consecuencias es histórico (hoy `.rst`). 16. Rev: no. 17. Disp: **RETAIN**.

### ADR-0012 — Sin download_archive ni triggers
1. ADR-0012. 2. Aceptada; seguimientos T21, T23. 3. 2026-11-22 (pred.). 4. P: evitar duplicados sin dos fuentes de verdad. 5. Ctx: índice único ya existente. 6. Sup: SQLite y yt-dlp. 7. Alc: duplicados y reglas de negocio. 8. Alt: archivo, adaptador, triggers, nada. 9. Dec: ni `download_archive` ni triggers con reglas. 10. Cons: reglas solo en Python; extensión `import_download_archive` prevista. 11. Dep: 0009, 0010. 12. Ev: Inspeccionado `ehangor/job_storage/sqlite_job_store.py:66-72` (consulta con el criterio del índice), `ehangor/jobs/job_lifecycle.py`. 13. AplA: vigente. 14. AplF: «las reglas viven en el código, la base solo guarda» es general. 15. Contr: ninguna. 16. Rev: no. 17. Disp: **RETAIN**.

### ADR-0013 — Abstracción ProcessTreeTerminator
1. ADR-0013. 2. Aceptada; seguimiento T33 (ajustada por 0029). 3. 2026-11-22 (pred.). 4. P: terminar los descendientes de un worker. 5. Ctx: error de elegir implementación en vez de abstracción. 6. Sup: workers en procesos. 7. Alc: terminación del árbol. 8. Alt: Job Object / psutil (como implementaciones). 9. Dec: protocolo inyectado; implementación Windows. 10. Cons: dobles de prueba; implementaciones por plataforma. 11. Dep: 0008, 0029. 12. Ev: Inspeccionado `ehangor/workers/process_tree_terminator.py`, `composition_root.py:231-239`. 13. AplA: vigente (con `release()` y ubicación en `workers/`, 0029). 14. AplF: patrón de capacidad por responsabilidad que 0032 generaliza. 15. Contr: ninguna. 16. Rev: no. 17. Disp: **RETAIN**.

### ADR-0014 — Estructura por casos de uso y vocabulario
1. ADR-0014. 2. Aceptada; estructura reemplazada por 0016; vocabulario vigente; nota BABOK. 3. 2026-11-22 (pred.). 4. P: nombres y estructura contrarios a los principios de nombres. 5. Ctx: capas técnicas. 6. Sup: Clean Architecture como guía. 7. Alc: estructura y vocabulario. 8. Alt: implícitas. 9. Dec: estructura por casos de uso; vocabulario único. 10. Cons: tabla de equivalencias. 11. Dep: 0016, 0015. 12. Ev: Inspeccionado (`design-vocabulary.rst`). 13. AplA: solo el vocabulario. 14. AplF: vocabulario como fuente de nombres; el diccionario del dominio delimita conceptos (§140). 15. Contr: ninguna (marcada). 16. Rev: no. 17. Disp: **RESTRICT** — solo el vocabulario sigue vigente; la estructura es antecedente.

### ADR-0015 — Nombre queued_media_downloader
1. ADR-0015. 2. Reemplazada por 0037. 3. 2026-11-22 (pred.). 4–10. Nombre de paquete y carpeta. 11. Dep: 0016, 0037. 12. Ev: histórica. 13. AplA: no. 14. AplF: análisis de nombres como antecedente. 15. Contr: ninguna. 16. Rev: no. 17. Disp: **HISTORICAL**.

### ADR-0016 — Paquetes por componente y paquete en la raíz
1. ADR-0016. 2. Aceptada; completada por 0017. 3. 2026-11-22 (pred.). 4. P: estructura que revele intención. 5. Ctx: estructura de yt-dlp. 6. Sup: un paquete Python; no se publica en PyPI. 7. Alc: organización del código. 8. Alt: `use_cases/`, `src/`. 9. Dec: paquete por componente; reglas de importación; job events en `jobs/`; sin `src/`. 10. Cons: linter de importaciones. 11. Dep: 0014, 0017, 0005 (no PyPI). 12. Ev: Inspeccionado `pyproject.toml` (`module-root = ""`, contrato `layers`). 13. AplA: vigente. 14. AplF: los principios (separación por responsabilidad, contratos, sin ciclos) son generales; paquetes, `__init__.py` y `module-root` son realizaciones de Python (§147). 15. Contr: la consecuencia sobre `src/` se apoya en ADR-0005 (sustituida); la ausencia de publicación en PyPI no la reafirma ningún ADR vigente (hecho; sin impacto actual). 16. Rev: no. 17. Disp: **RESTRICT** — principios conservados; realizaciones válidas para la implementación Python.

### ADR-0017 — API pública, ensamblaje en el programa y grafo comprobado
1. ADR-0017. 2. Aceptada; A ampliada por 0032. 3. 2026-11-22 (pred.). 4. P: comprobar automáticamente la regla de dependencias. 5. Ctx: organización de FFmpeg. 6. Sup: un producto Python. 7. Alc: dependencias entre componentes. 8. Alt: librerías separadas, prefijos, `src/`. 9. Dec: ensamblaje en `command_line`; API en `__init__.py`; `import-linter`. 10. Cons: `lint-imports` en la verificación. 11. Dep: 0016, 0011, 0032. 12. Ev: Inspeccionado `pyproject.toml` (14 contratos); Ejecutado (gate `architecture` en `run_checks`); pruebas `tests/dependency_rules` (5). 13. AplA: vigente. 14. AplF: principios generales; `import-linter` y `__init__.py` son realizaciones Python (§147); el ensamblaje del producto separado de la CLI está propuesto (0032 decisión 3). 15. Contr: ninguna. 16. Rev: no. 17. Disp: **RESTRICT** — como 0016.

### ADR-0018 — Build de ffmpeg
1. ADR-0018. 2. Aceptada; ubicación ajustada por 0038 (y 0039). 3. 2026-11-23 (pred.), seguimiento T04. 4. P: fuente, versión y variante. 5. Ctx: BtbN vs yt-dlp/FFmpeg-Builds. 6. Sup: Windows x64; ejecutables. 7. Alc: build de Windows. 8. Alt: dos fuentes. 9. Dec: BtbN, 9.0, `win64-lgpl-shared`, fechada. 10. Cons: tamaño; política de conservación. 11. Dep: 0005, 0038, 0039. 12. Ev: Inspeccionado `ehangor/ffmpeg_discovery/file_system_ffmpeg_locator.py:23` (`MANAGED_BUILD_NAME`); manifiesto `third_party/ffmpeg/SOURCE.md`. 13. AplA: vigente (elección de build). 14. AplF: artefacto de Windows x64; no estrategia para otras plataformas (§174). 15. Contr: el apartado de `vendor/` y LFS está superado (nota presente). 16. Rev: no. 17. Disp: **RETAIN** (ámbito Windows x64).

### ADR-0019 — Herramientas de calidad
1. ADR-0019. 2. Aceptada. 3. 2026-11-23 (pred.). 4. P: herramientas e idioma de comentarios. 5. Ctx: madurez de verificadores de tipos. 6. Sup: Python. 7. Alc: código Python. 8. Alt: ty, mypy, pyright. 9. Dec: Ruff, mypy estricto, import-linter, pytest; comentarios en español. 10. Cons: dependencias `dev`. 11. Dep: 0011, 0017, 0021. 12. Ev: Inspeccionado `pyproject.toml` (`[dependency-groups] dev`, `[tool.mypy] strict = true`). 13. AplA: vigente. 14. AplF: vale para código Python; otro lenguaje necesitaría su propia decisión. 15. Contr: ninguna. 16. Rev: no. 17. Disp: **RETAIN**.

### ADR-0020 — Repositorio en GitHub, ramas y Git LFS
1. ADR-0020. 2. Aceptada; LFS retirado (0038); ramas sustituidas por el estándar Git (1.2.0). 3. 2026-11-23 (pred.). 4. P: alojamiento, ramas y binarios. 5. Ctx: cuota LFS. 6. Sup: binarios en el repo. 7. Alc: repositorio. 8. Alt: no registra. 9. Dec: GitHub sin Actions; trunk-based; LFS. 10. Cons: riesgo de cuota. 11. Dep: 0005, 0018, 0021. 12. Ev: nota del propio ADR. 13. AplA: solo el alojamiento sin servicios de la plataforma. 14. AplF: igual. 15. Contr: ninguna (nota presente). 16. Rev: no. 17. Disp: **RESTRICT** — solo el alojamiento sigue vigente.

### ADR-0021 — TDD y validación en Windows sin CI
1. ADR-0021. 2. Aceptada (sin notas). 3. 2026-11-23 (pred.). 4. P: validar Windows sin proveedor de CI. 5. Ctx: riesgos de Windows; rechazo de GitHub Actions. 6. Sup: entorno Windows disponible al cerrar cada iteración. 7. Alc: verificación. 8. Alt: GitHub Actions. 9. Dec: TDD, humble object, dos suites, pruebas `windows` **al cerrar cada iteración**, sin internet. 10. Cons: errores de Windows detectados con retraso. 11. Dep: 0013, 0019, 0024. 12. Ev: Inspeccionado `pyproject.toml` (marcadores `windows`, `network`; `addopts -m "not windows and not network"`). 13. AplA: TDD, humble object y suites vigentes. 14. AplF: general. 15. Contr: **la decisión 4 («al cerrar cada iteración») contradice el plan de E2, §7** («Se ejecuta una sola vez», campaña final T42) y la lectura que hacen de este ADR `capabilities.rst:294` y `stakeholders-and-needs.rst:89` («validación integral después de implementar»); el ADR no tiene nota. 16. Rev: **sí**: registrar el cambio a campaña única (decisión ya tomada según el plan de E2, §7). 17. Disp: **REVALIDATE**.

### ADR-0022 — Enfoque híbrido y slices
1. ADR-0022. 2. Aceptada; notas 0025, 0023 y 0041. 3. 2026-11-23 (pred.). 4. P: combinar predictivo y ágil; descomponer E1. 5. Ctx: RUP; *task decomposition*. 6. Sup: fijar pronto lo caro. 7. Alc: proceso. 8. Alt: capas, componentes, MVP. 9. Dec: híbrido; 4 niveles; *slice*; sin capas. 10. Cons: plan E1 por slices. 11. Dep: 0016, 0023, 0041. 12. Ev: Inspeccionado. 13. AplA: decisiones 2–4 vigentes; la 1 ajustada por 0041. 14. AplF: igual. 15. Contr: **coherencia con 0041 verificada**: la nota de 0022 remite a 0041 para la decisión 1 y declara vigentes 2–4; 0041 «Ajusta» la decisión 1 y da la lectura del primer nivel; el índice dice «regla de equilibrio revalidada y ajustada por 0041». Sin contradicción. 16. Rev: hecha (0041). 17. Disp: **RETAIN** (con el ajuste de 0041).

### ADR-0023 — Roles e iteraciones por alcance
1. ADR-0023. 2. Aceptada; corregida por 0024 y 0025. 3. 2026-11-23 (pred.). 4. P: duración de tareas e iteraciones con implementación por agente. 5. Ctx: intervención humana en decidir, revisar, evaluar. 6. Sup: un agente de implementación. 7. Alc: roles y tamaño. 8. Alt: no registra. 9. Dec: tres roles; iteraciones por alcance; tamaño de tarea. 10. Cons: plan E1 con roles. 11. Dep: 0022, 0024. 12. Ev: `agent-coordination.rst:453` («los roles de proyecto … no cambian: el catálogo los subdivide»). 13. AplA: vigente. 14. AplF: el catálogo de Agent Roles subdivide «Agente de implementación» sin sustituirlo. 15. Contr: ninguna. 16. Rev: no. 17. Disp: **RETAIN**.

### ADR-0024 — Verificación por TDD y revisión centrada en las pruebas
1. ADR-0024. 2. Aceptada. 3. 2026-11-23 (pred.). 4–10. La corrección la verifican pruebas y herramientas; la revisión humana mira la intención. 11. Dep: 0019, 0021, 0023. 12. Ev: Declarado. 13–14. Vigente; aplicable a cualquier realización. 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0025 — Distribución del material de referencia
1. ADR-0025. 2. Aceptada; ubicación ajustada por 0040. 3. 2026-11-23 (pred.). 4–10. El material se distribuye con el proyecto. 11. Dep: 0011, 0040. 12. Ev: Declarado (confirmación del Responsable). 13–14. Vigente. 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0026 — Smart App Control como precondición de E1
1. ADR-0026. 2. Aceptada. 3. 2026-11-23 (pred.), evaluación T19. 4. P: Windows bloquea binarios sin firma. 5. Ctx: diagnóstico Code Integrity. 6. Sup: distribución con uv. 7. Alc: E1 y evaluación en Windows. 8. Alt: exigir, soportar, híbrido. 9. Dec: híbrido; R-13; firma evaluada en Transición. 10. Cons: flujo alternativo de UC-01. 11. Dep: 0003, 0004, 0005→0038. 12. Ev: Ejecutado en el equipo del Evaluador (pred.). 13. AplA: vigente para las campañas de validación. 14. AplF: la decisión de distribución firmada sigue diferida a Transición por su propio texto. 15. Contr: ninguna. 16. Rev: no (ya diferida). 17. Disp: **RETAIN**.

### ADR-0027 — Enlace a video dentro de una lista
1. ADR-0027. 2. Aceptada (D2 de E2). 3. 2026-11-23 (pred.). 4–9. Solo el video por defecto; `--playlist` para la lista. 10. Cons: jobs antiguos sin `whole_playlist`. 11. Dep: 0009. 12. Ev: Inspeccionado `ehangor/media_extraction/yt_dlp_parameters.py:85-87`. 13–14. Vigente; comportamiento de adquisición. 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0028 — Plantilla de salida de los hijos de una playlist
1. ADR-0028. 2. Aceptada (D3 de E2). 3. 2026-11-23 (pred.). 4–9. Plantilla de yt-dlp con contexto guardado; recorte por límites de Windows. 10. Cons: carpetas compartidas por título. 11. Dep: 0009. 12. Ev: Inspeccionado `ehangor/media_extraction/playlist_output_template.py`, `yt_dlp_parameters.py:111-123`. 13. Vigente. 14. AplF: ligada a rutas de archivos; en almacenamiento por URI (Android/iOS, 0033) no aplica tal cual. 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0029 — Implementación de ProcessTreeTerminator (D1)
1. ADR-0029. 2. «Aceptada (D1 aprobada 2026-11-25)»; tabla de estado: validación en Windows y aceptación final **PENDIENTE**. 3. 2026-11-25 (pred.), T33–T35, T49. 4. P: implementar el contrato de 0013. 5. Ctx: inventario de procesos verificado. 6. Sup: workers en procesos (0008). 7. Alc: Windows y POSIX. 8. Alt: psutil, taskkill. 9. Dec: Job Object por worker; grupos POSIX; `release()`. 10. Cons: comportamiento del pool en cada momento. 11. Dep: 0008, 0013, 0034. 12. Ev: Inspeccionado `ehangor/workers/windows_process_tree_terminator.py`, `posix_process_tree_terminator.py`; Cubierto por pruebas (`tests/workers`); **Ejecutado en Windows en el pred.**: `t42-results.rst` (candidato `5f30151`, 2026-11-25: «`pytest -m windows`: 16 pasadas»; experimento T33, escenarios `job_object` «ninguno vivo») y `t33-process-tree-termination.rst` (segunda ejecución `f3e041a`, 13 filas como se esperaba). 13. AplA: vigente. 14. AplF: escritorio. 15. Contr: **la tabla de estado del ADR («Validación en ejecución sobre Windows: PENDIENTE») no recoge las ejecuciones de T42/T33 en el pred.; ADR-0034 afirma «validada en Windows por T33»; la clasificación dice «Windows parcial (T33)»**. La campaña quedó incompleta (pasos 5.2 a 13 no ejecutados en el candidato 1) y es del pred., no de ehangor. 16. Rev: **sí, del estado de validación** (no de la decisión): decidir si la evidencia del pred. cuenta para ehangor y qué falta. 17. Disp: **REVALIDATE** (estado y evidencia).

### ADR-0030 — Propiedad de los archivos finales mediante reclamaciones
1. ADR-0030. 2. Aceptada; Windows pendiente (T42 paso 11). 3. 2026-11-26 (pred.), T49–T50. 4. P: colisiones de nombre final. 5. Ctx: yt-dlp toma archivos ajenos como descargados. 6. Sup: sistemas de archivos locales con `O_EXCL`. 7. Alc: escritorio. 8. Alt: índice tardío, bloqueo de Windows, otras ubicaciones. 9. Dec: reclamación `before_dl` con owner token. 10. Cons: cambio de comportamiento al reencolar. 11. Dep: 0010, 0033. 12. Ev: Inspeccionado `ehangor/media_extraction/output_claims.py`, `yt_dlp_media_source.py:87-110`; Cubierto por pruebas (`tests/command_line/test_output_ownership.py`, `tests/media_extraction/test_output_claims.py`). 13. AplA: vigente. 14. AplF: sus propias «Restricciones» delimitan el ámbito; móvil por 0033. 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0031 — Aplazar jobs ante condiciones externas
1. ADR-0031. 2. Propuesta; pendiente de D-1 a D-7; revisiones de la 2.2.0 y de la consolidación. 3. 2026-11-26 (pred.), campaña T42. 4. P: bloqueos y cortes que agotan la cola. 5. Ctx: yt-dlp sin excepción de bloqueo. 6. Sup: esperas dentro de `run`. 7. Alc: UC-11, UC-14. 8. Alt: PO Token, cookies, motivo nuevo, `sleep_interval`, reintento propio, cambio de cliente. 9. Dec propuesta: `JobDeferred`, `site_key`, `site_waits`, planificación en `run`. 10. Cons: migración 0005. 11. Dep: 0010, 0004. 12. Ev: Inspeccionado: no existen `JobDeferred` ni migración 0005 en `ehangor/` (4 migraciones). 13. AplA: no realizada. 14. AplF: la parte «sin PO Tokens ni evasión» (BR-12) es una restricción del Responsable, no de esta propuesta. 15. Contr: valores fijos sustituidos por resoluciones funcionales (nota del propio ADR). 16. Rev: en Analysis and Design, como dice su nota. 17. Disp: **DEFER**.

### ADR-0032 — Motor reutilizable y capacidades de plataforma
1. ADR-0032. 2. Aceptada (orientación del Responsable; diseño propuesto). 3. 2026-11-26 (pred., instrucción 2.3.0). 4. P: GUI, Android e iOS sin duplicar reglas. 5. Ctx: A-1, A-2, A-3, A-6; Python embebido en móvil; sin procesos en iOS. 6. Sup: el «motor» es reutilizable entre interfaces y plataformas; población de 26 casos de uso. 7. Alc: interfaces y plataformas. 8. Alt: tres productos, capas genéricas, cliente-servidor, separar lo que impide reutilizar. 9. Dec: un modelo funcional; contratos públicos; un ensamblaje; capacidades por responsabilidad; proceso como mecanismo; identidades sin rutas; ejecución local en Windows; sin tecnología. 10. Cons: contratos de imports activados; iOS de UC-03, 04, 15, 21, 24, 26 *no demostrado*. 11. Dep: aclara 0001, 0004; amplía 0017; acota 0008; 0033, 0034, 0036. 12. Ev: Inspeccionado `pyproject.toml` (contratos «Only command_line imports argparse» y «jobs does not import variable mechanisms»); acoplamiento A-2 vigente: `ehangor/job_queue/run_queue.py:19-24` importa `WorkerMessage`, `POOL_WORKER_ID`. 13. AplA: orientación vigente. 14. AplF: ver §148 (abajo): el ADR fija modelo conceptual y contratos funcionales comunes; no fija código, runtime, binario ni servicio comunes; el contexto («sin reescribir el motor») admite lecturas distintas. 15. Contr: «Los 26 casos de uso» (decisión 1) es la población de la 2.3.0; hoy 43 identificadores, 38 aceptados (`target-architecture-and-evolution.rst`, nota de reclasificación). 16. Rev: **sí, del significado de «motor reutilizable»** (decisión reservada R-A1); no se revoca ni se amplía. 17. Disp: **REVALIDATE**.

### ADR-0033 — Identidad de los outputs separada de su ubicación
1. ADR-0033. 2. Propuesta cualificada; separación aceptada conceptualmente. 3. 2026-11-26 (pred., 2.3.0–2.5.0). 4. P: N outputs e identidad no ligada a rutas. 5. Ctx: D-15, D-16; SAF, bookmarks. 6. Sup: E3 autorizada para realizarla. 7. Alc: outputs y propiedad. 8. Alt: implícitas. 9. Dec propuesta: identidad (job, clave); referencia de almacenamiento; transición. 10. Cons: export/import por output. 11. Dep: 0030, 0035. 12. Ev: Inspeccionado: `Job.output_path` único (`ehangor/jobs/job.py:53`); `JobOutput` no existe. 13. AplA: no realizada. 14. AplF: necesaria para plataformas sin rutas. 15. Ninguna. 16. Pendiente: reclamación móvil. 17. Disp: **DEFER** (aceptación con la autorización de su realización).

### ADR-0034 — Coordinación única con ejecución intercambiable
1. ADR-0034. 2. Propuesta, recomendada con evidencia; «se acepta con la autorización de E3». 3. 2026-11-26 (pred., 2.4.0, aclaración 2.5.0). 4. P: reevaluar el pool sin inercia. 5. Ctx: experimentos en Linux; referencias. 6. Sup: un coordinador local por instalación; población de 26 casos de uso. 7. Alc: ejecución de jobs (descargas). 8. Alt: A–F. 9. Dec propuesta: E con A en escritorio; Preserve/Specialize/Separate/Generalize; sin asyncio; cancelación en tres pasos; móvil diferido. 10. Cons: cambios de firma en E3. 11. Dep: 0008, 0013, 0029, 0032. 12. Ev: Ejecutado en Linux (experimentos); Inspeccionado `ehangor/job_queue/run_queue.py:64-260`; contrato AR-08 «job_queue does not import execution mechanisms» en `pyproject.toml`. 13. AplA: la estructura E es la vigente; A es el mecanismo. 14. AplF: ver §149 (abajo): no está evaluada para operaciones que no son descargas (UC-33 a UC-40), ni para ejecución en otro dispositivo o en servidor (§112), ni la topología con varias instalaciones. 15. Contr: «se aceptaron 26 casos de uso» (población de la 2.3.0); «validada en Windows por T33» frente a la tabla de 0029 (ver 0029); la decisión 4 («`COMPLETED` lo decide siempre el coordinador») no es la realización actual: el worker verifica el archivo y publica `JobCompleted` (`yt_dlp_media_source.py:149-155`) y el coordinador puede convertirlo en `FAILED` (`run_queue.py:130-147`). 16. Rev: **sí, antes de su aceptación** (decisión reservada R-A2). 17. Disp: **REVALIDATE**.

### ADR-0035 — Resultados derivados y composición
1. ADR-0035. 2. Orientación aceptada (2.7.0); realización pendiente. 3. 2026-11-26 (pred.). 4. P: resultados de resultados con modelos no deterministas. 5. Ctx: UC-33 a UC-38; VoiceStudio. 6. Sup: varias identidades. 7. Alc: procesamiento. 8. Alt: identidad por job, motor de flujos, secuencia fija. 9. Dec: representar entradas, operaciones, ejecuciones, resultados, dependencias, configuración efectiva y modelos sin marco de flujos; identidades independientes. 10. Cons: U3 no supone descargas. 11. Dep: 0033, 0030, 0034. 12. Ev: Declarado; ningún elemento realizado en `ehangor/`. 13. AplA: orientación. 14. AplF: ver §150 (abajo). 15. Ninguna. 16. No del principio; la cualificación pendiente es la suya. 17. Disp: **RETAIN** (orientación).

### ADR-0036 — Frontera comercial
1. ADR-0036. 2. Orientación aceptada (2.7.0). 3. 2026-11-26 (pred.). 4–10. Lo comercial fuera del núcleo; contrato de acceso y entrada de elegibilidad. 11. Dep: 0032. 12. Ev: Declarado; Inspeccionado: ningún componente comercial en `ehangor/`. 13–14. Vigente; independiente de la plataforma. 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0037 — Identidad del producto: ehangor
1. ADR-0037. 2. Aceptada. 3. 2026-11-26 (ehangor 1.0.0, §3, §63). 4–10. Renombrar lo activo, conservar lo histórico. 11. Dep: 0015, 0016. 12. Ev: Inspeccionado `pyproject.toml:2`; prueba `tests/job_storage/test_predecessor_queue_database.py`. 13–14. Vigente. 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0038 — ffmpeg fuera del repositorio
1. ADR-0038. 2. Aceptada; ubicación ajustada por 0039. 3. 2026-11-27 (ehangor 1.0.0, §66–§73). 4. P: sacar binarios del repositorio sin perder capacidades. 5. Ctx: build del pred. verificada. 6. Sup: build Windows x64 ejecutable. 7. Alc: artefacto de distribución de ffmpeg para Windows. 8. Alt: ffmpeg propio, asset de release, manifiesto, gestor general. 9. Dec: manifiesto versionado; obtención verificada; Git LFS retirado. 10. Cons: adecuación comercial no cualificada. 11. Dep: 0005, 0006, 0007, 0018, 0020, 0039. 12. Ev: Inspeccionado `scripts/acquire_ffmpeg.py`, `third_party/ffmpeg/SOURCE.md`; prueba `network`. 13. AplA: vigente. 14. AplF: Windows x64; no estrategia para otras plataformas (§174). 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0039 — Build gestionada en los datos del usuario
1. ADR-0039. 2. Aceptada. 3. 2026-11-28 (ehangor 1.4.0, grupo V). 4. P: binarios dentro del árbol del repositorio. 5. Ctx: medición de la 1.3.0. 6. Sup: datos del usuario por convención de la plataforma. 7. Alc: ubicación de la build. 8. Alt: mantener, otra carpeta, caché, datos del usuario. 9. Dec: `<datos>/ehangor/ffmpeg/<build>/`. 10. Cons: una build por usuario y máquina; Windows no verificado. 11. Dep: 0038, 0006. 12. Ev: Inspeccionado `ehangor/command_line/composition_root.py:71-113`; Ejecutado en Linux (2026-11-28, según el ADR). 13. Vigente. 14. AplF: su texto excluye macOS y otras plataformas (la build es `win64`). 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0040 — Material de referencia fuera de la documentación activa
1. ADR-0040. 2. Aceptada. 3. 2026-11-28 (ehangor 1.4.0, §125–§131). 4–10. `reference-material/` con página RST propia. 11. Dep: 0025, 0011. 12. Ev: Inspeccionado (`reference-material/` en la raíz; `:download:` en ADR-0011). 13–14. Vigente; no depende de plataforma. 15. Ninguna. 16. No. 17. **RETAIN**.

### ADR-0041 — Investigación temprana y aprobación proporcional
1. ADR-0041. 2. Orientación aceptada (§93); criterios 3 y 4 propuestos. 3. 2026-11-30 (1.4.3). 4. P: la regla de 0022 invita a aprobar pronto lo costoso. 5. Ctx: aclaraciones y sustituciones posteriores de 0001, 0004, 0005, 0008. 6. Sup: separar investigar y aprobar. 7. Alc: proceso. 8. Alt: conservar, decidir tarde, separar. 9. Dec: principio y tabla de orientación. 10. Cons: caso de desarrollo; lectura del primer nivel; auditoría de ADR como otra actividad. 11. Dep: 0022. 12. Ev: Declarado (instrucción). 13–14. Vigente. 15. Ninguna (coherente con 0022, ver arriba). 16. Pendiente su propia revisión de los criterios 3 y 4 por el Responsable. 17. **RETAIN**.

## §146 — ADR-0001 y decisiones derivadas por eje

| Eje | ADR que dependen | Ámbito de validez evaluado |
|---|---|---|
| Descarga | 0008, 0009, 0010, 0012, 0027, 0028, 0030, 0031, 0033 | Adquisición de contenido desde URL; no cubren importación, procesamiento ni consumo |
| Expansión de URLs | 0009, 0012, 0027, 0028 | Fuentes con listas que yt-dlp expande |
| yt-dlp | 0002, 0003, 0008 (hallazgos de hilos y cancelación), 0009, 0012, 0027, 0028, 0030, 0031; regla de 0016/0017 «solo `media_extraction` importa `yt_dlp`» | Mientras la adquisición use yt-dlp como biblioteca; en iOS condicionada por 5.2.3 y por la ausencia de procesos |
| Python | 0003, 0011 (parcial), 0013 (`Protocol`), 0016, 0017, 0019, 0008 (`multiprocessing`) | Implementación Python; los principios se separan en §147 |
| Windows | 0004, 0013, 0018, 0021, 0026, 0028 (límites de ruta), 0029, 0030 (NTFS), 0038, 0039 | Primera plataforma (0032) |
| Procesos | 0006 (ffmpeg como programa), 0007 (separación de licencia por invocación externa), 0008, 0013, 0029, 0034 | Escritorio; iOS no admite procesos (CPython, documental; multiplataforma §9.5) |
| SQLite | 0009, 0010, 0012, 0030 (índice de respaldo), 0031 (tabla propuesta), 0033 (migración propuesta) | Realización de la persistencia actual |

Ninguna se invalida en bloque: las RETAIN se conservan en el ámbito de su
texto; las RESTRICT delimitan el ámbito que su lectura habitual excedía.

## §147 — Principios frente a realizaciones (ADR-0016, ADR-0017)

| Principio | Realización actual | Evidencia | Se conserva el principio | La realización obliga a futuras |
|---|---|---|---|---|
| Encapsulamiento | API en `__init__.py`; 9 contratos `protected` | `pyproject.toml`, contratos «… only used through its public API» | Sí | No |
| Control de dependencias | `import-linter` (14 contratos), gate `architecture` | `pyproject.toml`; `tests/dependency_rules` (5 pruebas) | Sí | No |
| Separación de responsabilidades | Paquetes Python por componente | `ehangor/` (9 componentes) | Sí | No |
| Presentación independiente | `command_line`; contrato «Only command_line imports argparse» | `pyproject.toml` | Sí | No |
| Ausencia de ciclos | Contrato `layers` | `pyproject.toml` («Components only depend on lower components») | Sí | No |
| Ensamblaje en el programa | `command_line/composition_root.py` | `composition_root.py:1-5` | Sí (0032 lo amplía a un ensamblaje del producto, propuesto) | No |

## §148 — Significados de «motor reutilizable» (ADR-0032)

| Posibilidad | Qué fija ADR-0032 | Fundamento en el texto |
|---|---|---|
| Modelo conceptual común | Fijado | Decisión 1 («un modelo funcional») |
| Contratos funcionales comunes | Fijado como orientación; diseño propuesto | Decisión 2; estado del ADR |
| Formatos compatibles | Parcial: vistas versionadas, errores con código; intercambio en 0033 (propuesto) | Decisión 2; 0033 |
| Código fuente compartido | No fijado explícitamente; el contexto dice «sin duplicar reglas ni reescribir el motor» | Contexto; decisiones 7 y 8 no eligen ejecución móvil ni tecnología |
| Componentes compartidos | Para Windows (CLI y GUI): un ensamblaje y capacidades seleccionadas en él; móvil no decidido | Decisiones 3, 4, 7 |
| Runtime común | No fijado | Decisión 8; consecuencia sobre iOS *no demostrado* |
| Binario común | No fijado ni sugerido | — |
| Servicio común | Rechazado por ahora | Opción 3; decisión 7 («No se construye un servidor») |

Conclusión (evaluación): la interoperabilidad que el ADR exige (modelo y
contratos) no exige compartir todo el código. Si «sin reescribir el motor»
obliga a compartir código fuente o componentes en móvil es la decisión
reservada R-A1. Antecedente: `multiplatform-organization-analysis.rst` §6.2 y
§16.2 (nueve interpretaciones).

## §149 — Alcance de ADR-0034

| Dimensión | Realización actual | Evidencia | Alcance evaluado |
|---|---|---|---|
| Responsabilidad de coordinación | `RunQueue` + `JobEventApplier`, únicos que aplican eventos al estado | `ehangor/job_queue/run_queue.py:64-147` | Una cola por instalación |
| Exclusión mutua | El job pasa a `RUNNING` antes de enviarse; un worker por job; reclamaciones `O_EXCL`; índices únicos | `run_queue.py:245-260`; `output_claims.py`; `sqlite_job_store.py:66-72` | Una carpeta de descargas con una sola autoridad (0030, «Restricciones») |
| Consistencia | Un solo escritor; migraciones atómicas; WAL con `busy_timeout` | `sqlite_migrations.py:31-49`; `sqlite_connection.py:8-17` | Local |
| Administración de recursos | `worker_count`, `max_jobs_per_worker`, `count_idle_workers` | `settings_loader.py:75-80`; `worker_pool.py:55-57` | Sin admisión por memoria ni CPU (U8 propuesta) |
| Topología | Un proceso coordinador por `run`, local | `composition_root.py:191-223` | No evaluada para otro dispositivo ni servidor (§112) |
| Proceso | Workers `spawn`, pool fijo | `process_worker_pool.py:1-5` | Escritorio |
| Implementación | `multiprocessing`, Job Objects, `killpg` | `workers/` | Windows y POSIX |

No se asume que un coordinador como `RunQueue` sea apropiado para todas las
plataformas ni para operaciones de procesamiento.

## §150 — Fundamentos de ADR-0035

| Elemento | En ADR-0035 | Observación |
|---|---|---|
| Entrada | Sí (decisión 1) | — |
| Operación | Sí | — |
| Resultado | Sí (outputs, intermedios, invalidados) | — |
| Revisión | No explícita | Un resultado regenerado frente al anterior no tiene término propio |
| Configuración | Sí (configuración efectiva) | — |
| Procedencia | Implícita en dependencias e identidades | No nombrada |
| Dependencia | Sí | — |
| Reutilización | Sí (BR-55) | — |
| Validez | Parcial (resultados invalidados, ciclo de vida, diseño §18.3) | — |
| Regeneración | No decidida | Solo como ejemplo de VoiceStudio en el contexto |

El ADR ya excluye un marco general de flujos y crear identificadores donde
los existentes bastan; nada de lo anterior se convierte en tabla, clase o
componente.

## §152 — Decisiones reservadas

| Id | Decisión que se necesita | Alternativas | Consecuencias | Evidencia |
|---|---|---|---|---|
| R-A1 | Qué niveles de reutilización (§148) compromete la disposición «sin duplicar reglas ni reescribir el motor» de ADR-0032 | a) solo modelo y contratos comunes; b) además código fuente compartido del núcleo; c) además componentes y runtime comunes | a) deja libre la tecnología móvil; b) y c) condicionan la tecnología móvil a ejecutar el núcleo (Python embebido en iOS no cualificado) | ADR-0032; multiplataforma §6.2, §16.2; §148 |
| R-A2 | Si ADR-0034 se acepta con E3 tal como está o se revalida antes su alcance (operaciones de procesamiento, ejecución en otro dispositivo o servidor) | a) aceptar con E3; b) aceptar limitada a la ejecución de descargas en escritorio; c) revalidar antes | a) fija un coordinador único sin evaluar §112; b) conserva la evidencia y delimita; c) retrasa E3 | §149; ADR-0034 «Alcance de la evidencia» |
| R-A3 | Registrar en ADR-0021 la campaña única de validación en Windows | a) nota que remite al plan de E2, §7; b) ADR nuevo que sustituya la decisión 4 | a) mínima; b) explícita | Plan de E2, §7 («Se ejecuta una sola vez») |
| R-A4 | Si la evidencia de Windows del predecesor (T42 candidato 1, T33 `f3e041a`) cuenta para ADR-0029 en ehangor y qué falta para la aceptación final | a) cuenta como Ejecutado en el pred., pendiente de repetirse en ehangor; b) no cuenta | a) actualiza la tabla de estado; b) mantiene «PENDIENTE» pero contradice 0034 y la clasificación | `t42-results.rst`; `t33-process-tree-termination.rst` |

Las cuatro son independientes; ninguna bloquea las demás actividades.
