# Manifiesto de la build de ffmpeg

Build de terceros que ehangor usa en Windows según [ADR-0018](../../doc/architecture/decisions/adr-0018-ffmpeg-build-selection.rst) y [ADR-0038](../../doc/architecture/decisions/adr-0038-ffmpeg-outside-the-repository.rst). El repositorio solo guarda este manifiesto: los binarios se obtienen con `uv run python -m scripts.acquire_ffmpeg`, que tras comprobar cada SHA-256 los instala fuera del repositorio, en los datos del usuario (`%LOCALAPPDATA%\ehangor\ffmpeg\<build>\` en Windows; `$XDG_DATA_HOME/ehangor/ffmpeg/<build>/`, por omisión `~/.local/share/...`, en otros sistemas), según ADR-0039 (`doc/architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory.rst`). La build se distribuye bajo la licencia de su `LICENSE.txt` (GNU LGPL, versión 3 o posterior), no bajo la licencia del proyecto.

Procedencia: este manifiesto conserva los datos de `vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/SOURCE.md` del predecesor `queued-media-downloader` (commit `d40f2d1b621c53b7fa1f45beb4294aeff5154e93`), donde los mismos binarios estaban en Git LFS.

## Build

| Dato | Valor |
|---|---|
| Nombre de la build | `n9.0.2-39-g7adfbe40dc-win64-lgpl-shared` |
| Versión | `n9.0.2-39-g7adfbe40dc` (rama `release/9.0` de FFmpeg) |
| Variante | `win64-lgpl-shared` (Windows x64, bibliotecas compartidas) |
| Fuente | BtbN/FFmpeg-Builds (el repositorio se movió a FFmpeg-Builds/FFmpeg-Builds; GitHub redirige la URL antigua) |
| Release | `autobuild-2026-10-31-12-59`, una etiqueta fechada, no `latest` |
| URL | https://github.com/BtbN/FFmpeg-Builds/releases/download/autobuild-2026-10-31-12-59/ffmpeg-n9.0.2-39-g7adfbe40dc-win64-lgpl-shared-9.0.zip |
| SHA-256 del zip | `e907b01fa4783913151237e37df2a10fa97d99a1598a021bf59d4ae62ffed4c0` |
| Carpeta raíz del zip | `ffmpeg-n9.0.2-39-g7adfbe40dc-win64-lgpl-shared-9.0` |
| SHA-256 de LICENSE.txt | `da7eabb7bafdf7d3ae5e9f223aa5bdc1eece45ac569dc21b3b037520b4464768` |

El SHA-256 del zip se comprobó contra el `checksums.sha256` de la misma release al incorporarla (2026-11-23). El 2026-11-27 se volvió a descargar desde la URL y coincidieron el SHA-256 del zip y el de cada archivo de las tablas. BtbN declara conservar dos años la última build de cada mes; si la URL dejara de responder, `--archive` acepta un zip obtenido por otra vía, que se verifica igual.

## Contenido que se obtiene

Del zip solo se extraen `bin/` (sin `ffplay.exe`, que yt-dlp no usa) y `LICENSE.txt`. No se extraen `doc/`, `include/`, `lib/` ni `presets/`.

| Archivo de `bin/` | SHA-256 |
|---|---|
| `avcodec-63.dll` | `c20d1a5b282a83b5bc586b65b23cf4837d83c2caa3b4dd4863ede2dd0f1858b5` |
| `avdevice-63.dll` | `a806e0c109646c3dacdfadbf2a9bb33b1e8e4fa8b1d49b6e27c025e27f12ee60` |
| `avfilter-12.dll` | `a56c3f9b6becf4809ee63f85fe1120bbbece56dd2ad700cf2403f8c36499ed4a` |
| `avformat-63.dll` | `7c13073a52f7ad76cfc1c7e76d782e89d88c1155cf2500c3320d034b507605f6` |
| `avutil-61.dll` | `cb50cdee16a5031090330997b51c016fe7788487150cd07fa20ddbda4d108d09` |
| `ffmpeg.exe` | `ac68fc6b9c30b7378b54afccc7e9eff84b318ba1e876d9ab85c8b8cc1dd7e4ea` |
| `ffprobe.exe` | `d339923de7cd0827f634fe4faba661bdbf384dab1e36c2224c51673193537a44` |
| `swresample-7.dll` | `12b907ddfff765e10c3b7da1a7985513dc9282c08953259f337f952f7b8a9f2a` |
| `swscale-10.dll` | `40c20c66f9bdf08a79453056bd40293ff234927e8c4a1bae5fafdcf97da3be42` |

## Licencia y configuración comprobadas

Lectura estática de los binarios del zip, sin ejecutarlos (2026-11-27):

- `avutil-61.dll`, `avcodec-63.dll` y `avformat-63.dll` contienen la cadena de licencia `LGPL version 3 or later`.
- La línea de configuración incluida en los binarios contiene `--enable-version3` y no contiene `--enable-gpl` ni `--enable-nonfree`. Activa, entre otras, `libmp3lame`, `libopus`, `libvpx`, `libdav1d`, `libaom`, `libopenh264` y `schannel`; desactiva `libx264`, `libx265`, `libxvid` y `libfdk-aac`.

Esto acredita la variante de licencia declarada por el nombre de la build. **No** acredita su adecuación comercial: las licencias de cada biblioteca enlazada y los posibles derechos sobre códecs no se han cualificado (ver el registro de dependencias).

## Código fuente

La LGPL exige ofrecer el código fuente de los binarios que se distribuyen:

- **FFmpeg**, commit `7adfbe40dcde598f93a6963d2f7b22cd75202ccc` (2026-10-30) de la rama `release/9.0`: https://github.com/FFmpeg/FFmpeg/tree/7adfbe40dcde598f93a6963d2f7b22cd75202ccc, réplica de https://git.ffmpeg.org/ffmpeg.git
- **Scripts de compilación** con los que se generó la build, incluidas las dependencias LGPL enlazadas y su configuración, en el commit `5031c6f1082414e53688d39e521849905071070d` de la etiqueta `autobuild-2026-10-31-12-59`: https://github.com/BtbN/FFmpeg-Builds/tree/autobuild-2026-10-31-12-59

Las DLL son compartidas: se pueden sustituir por otras compiladas desde ese código sin cambiar el proyecto.
