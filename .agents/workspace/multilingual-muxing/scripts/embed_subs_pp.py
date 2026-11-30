"""Ejecuta FFmpegEmbedSubtitlePP de yt-dlp sobre un archivo local (sin red).

Uso: python -I embed_subs_pp.py <medio.mkv> <subtitulo.en.srt>
Imprime la lista de archivos que el postprocesador pide borrar.
"""

import shutil
import sys

from yt_dlp import YoutubeDL
from yt_dlp.postprocessor.ffmpeg import FFmpegEmbedSubtitlePP

media_path, subtitle_path = sys.argv[1], sys.argv[2]
downloader = YoutubeDL({"quiet": True, "ffmpeg_location": shutil.which("ffmpeg")})
postprocessor = FFmpegEmbedSubtitlePP(downloader=downloader, already_have_subtitle=False)
info = {
    "filepath": media_path,
    "ext": "mkv",
    "requested_subtitles": {"en": {"ext": "srt", "filepath": subtitle_path}},
}
files_to_delete, _ = postprocessor.run(info)
print("files_to_delete=", files_to_delete)
