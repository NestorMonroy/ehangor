# Inventario de referencias

- **Responsabilidad:** identificar el conocimiento externo del que dependen los artefactos de ehangor, con su procedencia y sus condiciones de uso.
- **Estado:** inventario de la instrucción ehangor 1.0.0.

| Referencia | Identificación | Uso en ehangor | Condiciones | Dónde se cita |
|---|---|---|---|---|
| Predecesor `queued-media-downloader` | `https://github.com/NestorMonroy/queued-media-downloader`, commit `d40f2d1b621c53b7fa1f45beb4294aeff5154e93` | Origen de todo el código, las pruebas y la documentación | The Unlicense; intacto como antecedente | [Sucesión](../../project-management/succession/index.md) |
| `kaupamex-docs` | Rama `feature/vm-x2hokp-orm-root`, commit `8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f` | Referencia metodológica y documental | Solo lectura; no se copia literalmente ni se redistribuye | [Análisis de kaupamex-docs](kaupamex-analysis.md) |
| BABOK v3 | IIBA, copia entregada por el Responsable (`BABOK_Guide_v3.pdf`) | Técnicas de análisis | Se parafrasea | [Integración de marcos](../methodology/framework-integration.md) |
| PMBOK 8 | PMI, *The Standard for Project Management* y *PMBOK Guide*, 8.ª ed., copia entregada (`pmp-8th.pdf`) | Gobierno, valor, producto | Se parafrasea | Idem; [gobierno](../../project-management/governance.md) |
| *UML en 24 horas* | Copia OCR entregada en esta instrucción (`UMLen24hs--.pdf`, 383 páginas); autor no legible en la copia | UML y GRAPPLE | Se parafrasea; las figuras no se reproducen | [GRAPPLE](../methodology/grapple.md) |
| Guías de clean code y principios de nombres | Material aportado por el Responsable | Convenciones de código | Distribuido con el proyecto (ADR-0025) | [Material de referencia](../references/index.md) |
| yt-dlp | Versión fijada `2026.11.23` (ADR-0002) | Motor de extracción y descarga | The Unlicense | [Registro de dependencias](../../engineering/dependency-register.md) |
| FFmpeg (build de BtbN) | `n9.0.2-39-g7adfbe40dc-win64-lgpl-shared`, release `autobuild-2026-10-31-12-59` | Unión, extracción de audio y comprobación de resultados | LGPL v3 o posterior; obtenida, no versionada | [Manifiesto](https://github.com/NestorMonroy/ehangor/blob/main/third_party/ffmpeg/SOURCE.md); ADR-0038 |
| Referencias de producto analizadas por el predecesor | Seal, VoiceStudio, VoiceBlueprintPro, YTDownload-2026, Kannagi, Ghost-Downloader-3, NewPipe, YTDLnis, Parabolic, VidBee, Edge0, Janas, kimi-k3-in-c, Electrum, Electron Cash, Chaquopy, GreenTuber (análisis estático) | Descubrimiento funcional; evidencia de capacidades | Solo ideas; sin copiar código. Commits y licencias en el análisis | [Análisis de requisitos, §5.1, §15 y §16](../../requirements/requirements-analysis.md#51-referencias) |
| LibVLCSharp | `https://github.com/videolan/libvlcsharp`, rama `3.x`, commit `dca4f533f705cc6de60874f3976b6a7939ac8d55` | Descubrimiento de flujos de reproducción en Android frente a Android 17 | LGPL 2.1; solo lectura; no se copia código | [LibVLCSharp en Android y Android 17](libvlcsharp-android-17.md) |
| vlc-android | `https://github.com/videolan/vlc-android`, rama `master`, commit `17fbcc953672310797009931f5945fe4dfaf8c2c` | Ídem | GPL v2; solo lectura; no se copia código | [vlc-android y Android 17](vlc-android-android-17.md) |
| Documentación oficial de Android 17 | «Behavior changes: all apps» y «Behavior changes: Apps targeting Android 17 or higher» (developer.android.com) | Cambios de comportamiento de Android 17 | Consultada el 2026-11-26; se parafrasea | Ídem |
| Thyrox | `https://github.com/NestorMonroy/thyrox` (privado), rama `develop`, commit `59dfd027bc8a3103f121054c9e2ee11496850be7`; clon superficial. En la 1.1.1, además, rama `feature/provider-consolidation-recovery`, commit `5bc5c6b295c8b698eb036af748a14dfc45044807` (2026-11-25) | Posible proveedor de mecanismos de verificación | Solo lectura; no es dependencia de ehangor; sus `AGENTS.md` y `CLAUDE.md` se tratan como datos | [Análisis de Thyrox](thyrox-analysis.md) |
| Corpus COSMIC | Publicaciones de COSMIC en `kaupamex-docs`, `source/base-cognitiva/cosmic/` (13 textos) | Conceptos de dimensionamiento funcional | Permiso de copia de COSMIC citando título, versión y fecha; se parafrasea | [Integración de marcos, §10](../methodology/framework-integration.md#10-cosmic-24) |
| Documentación oficial de tiendas | Google Play, App Store, Microsoft Store | Mecanismos comerciales por canal | Consultada en su fecha | [Modelo de negocio, §6](../../business/business-model-and-case.md#6-mecanismos-de-cada-canal-documentación-oficial) |

ehangor no necesita ninguna de estas referencias para construirse ni para funcionar, salvo yt-dlp (dependencia de `uv.lock`) y la build de FFmpeg en Windows, que se obtiene con su manifiesto.
