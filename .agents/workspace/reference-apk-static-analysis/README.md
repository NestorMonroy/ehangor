# Análisis estático de APK de referencia e historial de documentos borrados

Actividad `reference-apk-static-analysis` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales en la segunda pasada de recuperación; **no es una
autoridad**. La evidencia canónica y el conocimiento consolidado están en las
autoridades de destino.

## Objetivo

Conservar los medios y resultados del análisis estático de los APK de GreenTuber y Aptoide y del historial de rutas borradas de las referencias, citados en el análisis de requisitos.

## Autoridades de destino

- `doc/requirements/requirements-analysis.rst`
- `doc/knowledge-base/research/reference-inventory.rst`

## Evidencia publicada

- (ninguna)

## Procedencia

- /tmp/qmd-research

## Artefactos conservados

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `scripts/apk_inventory.py` | script | `e73e65d71414…` | `qmd-research/apk_inventory.py` |
| `scripts/removed_paths.py` | script | `c2fbfebd58dc…` | `qmd-research/removed_paths.py` |
| `scripts/apk_diff.py` | script | `b75dd9ffd83d…` | `qmd-research/apk_diff.py` |
| `results/removed-documents/YoutubeDL.json` | result | `8afb289b6499…` | `qmd-research/history/YoutubeDL.json` |
| `results/removed-documents/VidBee.json` | result | `2ee26509eb4b…` | `qmd-research/history/VidBee.json` |
| `results/removed-documents/NewPipe.json` | result | `27b9bac51438…` | `qmd-research/history/NewPipe.json` |
| `results/removed-documents/YTDownload-2026.json` | result | `94c1d9bd813d…` | `qmd-research/history/YTDownload-2026.json` |
| `results/removed-documents/ytdlnis.json` | result | `afef93b2885b…` | `qmd-research/history/ytdlnis.json` |
| `results/removed-documents/Parabolic.json` | result | `35a7679fc78c…` | `qmd-research/history/Parabolic.json` |
| `results/removed-documents/youtube-dl-gui.json` | result | `820e13856381…` | `qmd-research/history/youtube-dl-gui.json` |
| `results/removed-documents/NewPipeExtractor.json` | result | `b6211f24a8da…` | `qmd-research/history/NewPipeExtractor.json` |
| `results/removed-documents/VoiceBlueprintPro.json` | result | `94c1d9bd813d…` | `qmd-research/history/VoiceBlueprintPro.json` |
| `results/removed-documents/Seal.json` | result | `16daa63d5377…` | `qmd-research/history/Seal.json` |
| `results/removed-documents/VoiceStudio.json` | result | `dcfd1b3f2053…` | `qmd-research/history/VoiceStudio.json` |
| `results/removed-documents/Ghost-Downloader-3.json` | result | `f691947e2d46…` | `qmd-research/history/Ghost-Downloader-3.json` |
| `results/gt-preferences.md` | result | `5def654aa8f2…` | `qmd-research/out/gt-preferences.md` |
| `results/gt-diff.json` | result | `c0bad86941ea…` | `qmd-research/out/gt-diff.json` |
| `results/flows.txt` | result | `044771b3115e…` | `qmd-research/out/flows.txt` |
| `results/aptoide-10.0.3/assets.json` | result | `27e01f24715e…` | `qmd-research/out/aptoide-10.0.3/assets.json` |
| `results/aptoide-10.0.3/source.json` | result | `fba69ee7452f…` | `qmd-research/out/aptoide-10.0.3/source.json` |
| `results/aptoide-10.0.3/manifest.json` | result | `79674b84c5e1…` | `qmd-research/out/aptoide-10.0.3/manifest.json` |
| `results/gt-0.2.0.3/assets.json` | result | `bb56f3ff5647…` | `qmd-research/out/gt-0.2.0.3/assets.json` |
| `results/gt-0.2.0.3/source.json` | result | `85445c6ce0d7…` | `qmd-research/out/gt-0.2.0.3/source.json` |
| `results/gt-0.2.0.3/manifest.json` | result | `436551fd22d9…` | `qmd-research/out/gt-0.2.0.3/manifest.json` |
| `results/gt-0.2.0.4/assets.json` | result | `4c7149c6b742…` | `qmd-research/out/gt-0.2.0.4/assets.json` |
| `results/gt-0.2.0.4/source.json` | result | `718c397904aa…` | `qmd-research/out/gt-0.2.0.4/source.json` |
| `results/gt-0.2.0.4/manifest.json` | result | `4a5f5f2c027f…` | `qmd-research/out/gt-0.2.0.4/manifest.json` |

Los nombres de origen se conservan (identidad por nombre y SHA-256), aunque no
sigan *kebab-case*.

## Cómo reproducir

- scripts/apk_inventory.py APK SALIDA regenera manifest, assets, xml, dex y strings; scripts/apk_diff.py DIR_A DIR_B SALIDA.json regenera gt-diff.json; scripts/removed_paths.py REPO SALIDA.json regenera results/removed-documents/.

## Limitaciones

- dex.json, strings.json y xml.json (extracción bruta de binarios de terceros) no se conservan; regenerarlos requiere los APK del archivo del Responsable.

## No conservado (con disposición)

- Disposición archivo por archivo, agregada por directorio de origen y regla:
  `recovery-inventory/inventory.tsv` (filas de los directorios de procedencia).

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
