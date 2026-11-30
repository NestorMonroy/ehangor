# Hallazgos del agente inventory (ehangor 1.4.1)

Worktree /tmp/w141-inventory, rama ws/inventory desde bafdf53. Autoridad única: doc/knowledge-base/research/reference-inventory.rst.

## Hito 1 — inspección de /tmp (2026-11-29)
- Script de solo lectura: /tmp/ctx141/inv-scripts/scan.sh -> scan.tsv (81 .git hasta profundidad 5, excluido scratch de ehangor build*/venv*/ev*/tmp*/w141-*/b1*).
- Repositorios de referencia externos: 13 de §13 presentes (VoiceBlueprintPro, Electron-Cash, electrum, libvlcsharp, vlc-android, Seal, VidBee, Ghost-Downloader-3, GreenTuber-example [sin Git, 3 APK], YTDownload-2026, ytdlp-new [sdist sin Git], queued-media-downloader, yt-dlp-gui-clone [sin Git propio; contiene 3 clones + sandbox ffmpeg vacío]).
- Adicionales existentes: VoiceStudio, gt-ref/NewPipe, gt-ref/NewPipeExtractor, ref-new/{Parabolic,VidBee(duplicado superficial),YoutubeDL,youtube-dl-gui,ytdlnis}, ref-history/{Edge0,janas,kimi-k3-in-c} (clones completos) y ref-history/{GD3,Parabolic-docs,VoiceStudio} (copias de documentos borrados), VidBee-d483045 (copia de apps/{cli,docs,extension} en d483045), kaupamex-docs, thyrox (+ thyrox-dev, thyrox-pcr copias src/tests sin Git), sphinx, babok, pmbok8, uml24-src.
- ref141 (adquiridas en 1.4.1): 46 repositorios (incl. qual-exp/whisper-src) + qual-sites/qual-scripts/clone-playback.log.
- Material experimental/histórico: exp141-playback, lvs-aar (AAR LibVLCSharp), ffdl (build FFmpeg), qmd-research (historiales JSON, APK), qmd-dist (wheel), outputs (tar.gz predecesor), dltest, dt, plantuml-dl-*.
- ls-remote (2026-11-29): sin deriva VBP, Electron-Cash, Seal, VidBee, YTDownload, YoutubeDL, Parabolic, libvlcsharp 3.x, OVD, vlc-android, NewPipeExtractor, sphinx, thyrox, kaupamex-docs, qmd, kimi. Deriva (no se actualiza: ninguna pregunta lo requiere): electrum 5cda0bf3, Edge0 64d30fd4, NewPipe 437228f9, VoiceStudio 4aa2cd27, ytdlnis 16f5c91a, janas 7675e51e, Ghost-Downloader-3 8f8de490.
- Ninguna referencia existente se reclonó ni actualizó en 1.4.1 (reflog: solo «clone» de 2026-11-26/27).

## Hito 2 — disponibilidad y artefactos (2026-11-29)
- avail.sh -> avail.tsv: archivos en el árbol, rutas de prueba y de documentación (heurística por nombre de ruta, no ejecución), archivos materializados (sparse).
- SHA-256: yt_dlp-2026.11.23.tar.gz 1db83772a8de7855a2dab551a94d7f617c88629dfdf506531c06b369b47f88a4; APK GreenTuber 0.2.0.3 07c43a78…, 0.2.0.4 f5670fc2…, greentuber.apk f72b9f1b…; BABOK 66109762…; PMBOK8 7bdfd123…; UML24 e0bf0633…; lvs-aar legacy.aar = modern.aar fb48473d… (duplicado, AAR de LibVLCSharp); ffdl/build.zip e907b01f… (build BtbN n9.0.2-39 win64 lgpl-shared); pesos ggml-tiny.en 921e4cf8…, ggml-base.en a03779c8… (experimento de cualificación).
- Duplicados de commit: VidBee y ref-new/VidBee (587f0d0, superficial); whisper.cpp y qual-exp/whisper-src (79b11911; el primero sparse sin src/ggml).
- thyrox-dev y thyrox-pcr: copias src/tests sin Git; procedencia por fechas (inferencia): develop 59dfd02 y provider-consolidation-recovery 5bc5c6b.

## Hito 3 — inventario escrito y verificado (2026-11-29)
Commits en ws/inventory (desde bafdf53):
- b762cf2 Record every research reference in classes (recuperación de /tmp §13, leyenda de 20 campos §14, 7 clases con dos tablas cada una, inaccesibles, deriva).
- 4b971c4 Add reference metrics to the inventory (§146).
- a3059b9 Regenerate the document disposition view (vista generada: cambian solo recuentos medidos de referencias/dependencias porque el inventario ahora enlaza las autoridades; ningún campo humano del CSV cambia). Necesario para el gate docs.
Siete gates verdes sobre a3059b9 (árbol limpio): format, lint, types, architecture, requirements, docs, tests (1142 passed, 16 deselected). Log: /tmp/ctx141/inv-scripts/gates.log.
Secciones y etiquetas existentes intactas (solo se amplió :Estado: al final, conservando el prefijo que refleja el CSV). Ningún documento cita etiquetas de sección del inventario; solo la del documento.
Generador reproducible: /tmp/ctx141/inv-scripts/{scan.sh,avail.sh,data_common.py,data_refs.py,gen.py,assemble.py}; métricas en metrics.json.

## Métricas §146 (inicial = inventario en 37c76d4; final = a3059b9)
| Población | Inicial | Final |
|---|---|---|
| Referencias registradas | 37 | 87 (+42 adquiridas por repositorio, +8 sin repositorio) |
| Con material en /tmp | 33 | 80 |
| Recuperadas (comprobadas en su ubicación) | — | 33 (incluye las 13 del §13) |
| Reutilizadas (copias anteriores usadas sin reclonar) | — | 9 (VBP, VoiceStudio, yt-dlp, FFmpeg build, vlc-android, LibVLCSharp, Seal, Electron Cash, Electrum); 8 clones ref141 compartidos entre agentes |
| Adquiridas | — | 48 referencias (44 por repositorio = 45 repos con 1 duplicado; 4 páginas HTML) |
| Actualizadas justificadamente | — | 3 (FFmpeg fd87ea0c, Chaquopy repo docs, docs de plataformas); 0 clones actualizados in situ; 7 con deriva no actualizadas |
| Inaccesibles | 1 (RUP) | 7 (RUP, ONNX Runtime, Layla, Locally AI, Private LLM, Local AI Studio, Layla Benchmarks) + Opal no verificada |
| Investigadas profundamente | 6 | 15 acumuladas (9 en la 1.4.1) |
| Especializadas | — | 15 acumuladas (17 en la 1.4.1) |
| Comparativas | 24 | 44 acumuladas (40 en la 1.4.1) |
| Con restricciones | 18 | 38 |
| Pendientes | no registrado | 36 |
| Repositorios Git de referencia | 28 | 73 |
| Revisiones | 25 (23 commits, solo 7 completos; 2 versiones) | 76 commits completos + versiones sin Git |
| Productos | 23 | 65 |
Por clase (inicial→final): metodología 13→13; multimedia/obtención 18→24; IA apps 0→21; runtimes 3→15; cualificación 0→7; multiplataforma 3→5; catálogos 0→2.

## Deriva upstream (ls-remote 2026-11-29; no actualizadas)
electrum 5cda0bf3…, Edge0 64d30fd4…, NewPipe 437228f9…, VoiceStudio 4aa2cd27…, ytdlnis 16f5c91a…, janas 7675e51e…, Ghost-Downloader-3 8f8de490….

## Propuestas incorporadas (de findings/*)
vbp (fila VBP con licencias por componente y atribución VoiceStudio), playback (VLC, vlc-ios, mpv, FFmpeg, Kodi, Jellyfin, Opal candidato; vlc-android/LibVLCSharp actualizados), ai-apps (22 apps + llama.rn a8b691b), inference (11 runtimes + omnivoice.cpp; ONNX Runtime inaccesible), multiplatform (Chaquopy, Briefcase, CPython docs), qualification (Device Rules sin licencia, XeBench Apache-2.0, Edge LLM Bench MIT, 4 páginas).

## Limitaciones
- Disponibilidad de pruebas/documentación por nombre de ruta (heurística), no ejecución.
- Procedencia de thyrox-dev/thyrox-pcr inferida por fechas.
- Hallazgos por referencia resumidos con ids de las autoridades; no se re-verificó cada hallazgo.
- Clasificación inicial por profundidad y restricciones aplicada retrospectivamente con criterios actuales.
- a3059b9 toca doc/engineering/document-disposition.rst (vista generada): posible conflicto de integración; se resuelve regenerando.

## Pendiente
- ONNX Runtime: clonar desde entorno con acceso. Opal: decisión de identidad. Identificar autor de UML en 24 horas.
