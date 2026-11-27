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
| Documentación oficial de tiendas | Google Play, App Store, Microsoft Store | Mecanismos comerciales por canal | Consultada en su fecha | [Modelo de negocio, §6](../../business/business-model-and-case.md#6-mecanismos-de-cada-canal-documentación-oficial) |

ehangor no necesita ninguna de estas referencias para construirse ni para funcionar, salvo yt-dlp (dependencia de `uv.lock`) y la build de FFmpeg en Windows, que se obtiene con su manifiesto.
