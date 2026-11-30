# Tabla de disposiciones — `preservation-corrections`

Fuentes: `independent-audit/findings/audit-preservation-97b50c5.md` (AP) y
`clean-configuration-recovery/findings/proposals.md` (P). Detalle, causa y
evidencia de cada fila: `findings/preservation-corrections.md`. Verificación
común a todas: `check_agent_workspace --git` 0 problemas y 0 no declarados;
`verify_preserved.py` 0 problemas; siete gates PASSED con la vista de
disposición regenerada solo en el árbol; `sphinx-build -E -W` 0.

| Hallazgo | Disposición | Commit | Verificación específica |
|---|---|---|---|
| AP-01 órdenes de compilación smolchat | CORRECTED | `4b21a58` | SHA-256 origen = copia (7 archivos); `CMakeCache.txt`, `build.ninja:102-108,120`, `build-host.log:1,41,166,170` leídos; sin credenciales; `inventory.tsv:509` `NOT_RECOVERED` → `PRESERVED_AS_EVIDENCE` |
| AP-02 guiones de la primera pasada y descarte por nombre | CORRECTED | `4316068`, `2beb7b1` | 12 guiones + 7 entradas copiados con SHA-256 igual; 221 = 158 + 63 filas por nombre; muestra de 30 directorios: 217/225 blobs, 8 accesorios de prueba, 0 contenido propio perdido |
| AP-03 hashes de `outputs` | CORRECTED (por `workspace-integrity`); extensión a manifiestos anidados REJECTED | `1dbabac` | Sin clave `outputs`; 688 SHA-256 recalculados en 47 `manifest.json`, 0 discrepancias; los 3 anidados son manifiestos APK |
| AP-04 filas `PENDING_INTEGRATION` de la segunda pasada | CORRECTED | `70f1998` | 8 SHA-256 iguales en `thyrox-evaluation/`; 0 `PENDING_INTEGRATION`; todos los destinos existen |
| AP-05 miembros de las filas de grupo | CORRECTED | `2beb7b1` | 73 926 miembros de 205 filas; 180/180 grupos con recuento igual; 400/400 en muestra contra `/tmp`; guiones ruff-limpios con salida idéntica a la ejecutada |
| AP-06 citas de `/tmp` en `doc/` | PARTIALLY_CORRECTED (archivos del coordinador como propuesta PC-1 a PC-3) | `758cfd6`, `750a173` | 32 citas anotadas en 6 autoridades; `-march` en 7 objetivos comprobado en `compile_commands.json`; `run-smollm.log` contiene la llamada, la señal y el marco |
| AP-07 borradores de mensajes de commit | CORRECTED (propuesta `DISCARDED` rechazada con evidencia) | `ee1b487` | `bd5d02a` = `t23-guide` (diff) y contiene los cambios de los otros 4; `t23-progress` conservado |
| AP-08 cifras de líneas integradas | CORRECTED | `ee1b487` | `contained.py` reproduce 8 filas en `478bb1d`; bajas atribuidas a `7c245b4` y `d3ba212`; destino de `licenses.rst` corregido |
| AP-09 elementos de `/tmp` sin fila | CORRECTED | `2beb7b1` | 33 filas nuevas (1196–1228) + 1229 (AP-07) + 1230–1231 (AP-06); 588 + 567 archivos de `recovery-tools`/`kr2-work` cubiertos |
| AP-10 cuenta local en evidencia | NOT_CORRECTED (causa: decisión reservada al Responsable) | — | Registro conservado sin cambios (SHA-256 del manifiesto verificado) |
| AP-11 archivos sin manifiesto | CORRECTED (por `workspace-integrity`) | `1dbabac` | 10 hallazgos declarados; 3 `assignment.md` estructurales; «0 undeclared files» |
| P4 camino evidencia → medios | CORRECTED | `750a173` | Tabla en `verification-model.rst` §9 (no índice); Sphinx `-W` 0 |
| P7 `transcript-full-text-search` | CORRECTED | `3d9970e` | `fts.py` regenera el JSON publicado (`cmp` idéntico) |
| P8 `multilingual-muxing` | CORRECTED | `3d9970e` | `mux.py:8`, `:94-99`; `mux-baseline-run.err` |
| P9 clasificación §205 | CORRECTED | `3d9970e` | Campo `reproduction_class` en la skill y en 2 manifiestos |
| P10 ruff y `.agents/workspace` | CORRECTED | `3d9970e` | Coincide con `common.md` §6 y `pyproject.toml` |
