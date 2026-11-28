.. _architecture-decisions-adr-0018-ffmpeg-build-selection:

====================================================
ADR-0018: Build de ffmpeg incluida en el repositorio
====================================================

:Estado: Aceptada
:Fecha: 2026-11-23
:Nota: en ehangor la misma build se obtiene de su URL fechada y se verifica contra ``third_party/ffmpeg/SOURCE.md``; no se versiona ni usa Git LFS (:doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`).
:Resuelve: el pendiente de :doc:`ADR-0005 </architecture/decisions/adr-0005-vendored-ffmpeg-lgpl-shared>` (versión concreta y límite por archivo)

Contexto
--------

ADR-0005 decidió incluir ffmpeg y ffprobe en ``vendor/ffmpeg/``, en variante LGPL compartida, sin ``ffplay.exe``, con Git LFS. Faltaba elegir fuente, versión y build.

Fuentes evaluadas:

- **yt-dlp/FFmpeg-Builds:** su última release es del 22 de agosto de 2026, y su propio README indica que sus builds ya son equivalentes a las de FFmpeg sin parches.
- **BtbN/FFmpeg-Builds:** el proyecto del que deriva el anterior. Publica builds de ``master`` y de la rama 9.0, en variantes GPL y LGPL, estáticas y compartidas.

Medición de ``ffmpeg-n9.0-latest-win64-lgpl-shared-9.0.zip`` (BtbN, descargada el 2026-11-23):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Contenido
     - Tamaño
   * - ``bin/`` sin ``ffplay.exe``
     - 150,7 MiB
   * - Archivo más grande: ``avcodec-63.dll``
     - 89,7 MiB (límite de GitHub: 100 MiB)
   * - ``ffmpeg.exe`` / ``ffprobe.exe``
     - 0,5 MiB / 0,3 MiB
   * - Licencia
     - ``LICENSE.txt`` incluido

Decisión
--------

- **Fuente:** BtbN/FFmpeg-Builds.
- **Versión:** rama de release **9.0** (más estable que ``master`` para un binario versionado).
- **Variante:** ``win64-lgpl-shared``.
- **Contenido de** ``vendor/ffmpeg/<version>-win64-lgpl-shared/``: ``bin/`` sin ``ffplay.exe``, ``LICENSE.txt`` y ``SOURCE.md``. No se incluyen ``doc/``, ``include/`` ni ``lib/``.
- **Fijación:** se usa una build con fecha (no ``latest``), preferiblemente la última de un mes. ``SOURCE.md`` registra la URL exacta, la fecha, el SHA-256 del zip y el enlace al código fuente de esa versión (obligación de la LGPL, :doc:`ADR-0007 </architecture/decisions/adr-0007-project-license-unlicense>`).

Consecuencias
-------------

- El repositorio crece unos 151 MiB por cada versión de ffmpeg incluida (almacenados en Git LFS, :doc:`ADR-0020 </architecture/decisions/adr-0020-repository-branching-and-lfs>`).
- ``avcodec-63.dll`` queda a 10 MiB del límite por archivo; una versión futura podría superarlo. Git LFS lo evita, pero hay que comprobarlo en cada actualización.
- Pendiente de verificar al incluir la build: la política de conservación de builds con fecha de BtbN (en sus forks, la última build de cada mes se conserva dos años).

Seguimiento (T04, 2026-11-23)
-----------------------------

- **Build incluida:** ``n9.0.2-39-g7adfbe40dc-win64-lgpl-shared``, de la release ``autobuild-2026-10-31-12-59`` (la última de octubre de 2026). Su origen y su SHA-256 están en ``vendor/ffmpeg/n9.0.2-39-g7adfbe40dc-win64-lgpl-shared/SOURCE.md``.
- **Tamaño real:** ``bin/`` sin ``ffplay.exe`` ocupa 148,4 MiB; ``avcodec-63.dll``, 87,6 MiB.
- **Conservación verificada:** BtbN conserva dos años la última build de cada mes y las 14 últimas builds diarias.
- **El repositorio de BtbN se movió** a la organización FFmpeg-Builds; GitHub redirige las URL antiguas.
- **Git LFS solo para** ``bin/``: ``.gitattributes`` se limita a ``vendor/ffmpeg/*/bin/**``, para que ``LICENSE.txt`` y ``SOURCE.md`` se lean también en un clon sin Git LFS.
