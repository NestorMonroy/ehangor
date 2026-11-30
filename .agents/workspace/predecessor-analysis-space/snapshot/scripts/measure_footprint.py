"""Mide el coste en memoria (RSS) y tiempo de cargar yt-dlp en un proceso.

Uso: <venv>/bin/python measure_footprint.py
Cada etapa reporta la RSS actual del proceso (Linux, /proc/self/status).
"""
import time


def rss_mb():
    with open('/proc/self/status') as f:
        for line in f:
            if line.startswith('VmRSS:'):
                return int(line.split()[1]) / 1024
    return float('nan')


def stage(name, t0):
    print(f'{name:<42} RSS={rss_mb():7.1f} MB   t={time.perf_counter() - t0:6.2f} s')


t0 = time.perf_counter()
stage('1. Intérprete Python vacío', t0)

import yt_dlp  # noqa: E402
stage('2. import yt_dlp', t0)

ydl = yt_dlp.YoutubeDL({'quiet': True, 'noprogress': True})
stage('3. YoutubeDL() instanciado', t0)

# Fuerza la carga de todas las clases de extractores (lo que ocurre al
# resolver una URL que no coincide pronto, p. ej. la búsqueda del genérico).
from yt_dlp.extractor import gen_extractor_classes  # noqa: E402
n = len(list(gen_extractor_classes()))
stage(f'4. {n} clases de extractores cargadas', t0)

ie = ydl.get_info_extractor('Youtube')
stage('5. Extractor de YouTube instanciado', t0)

ydl.close()
