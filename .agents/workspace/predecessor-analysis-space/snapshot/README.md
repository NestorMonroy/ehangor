# yt-dlp-gui-clone — espacio de análisis

Directorio único de trabajo para la etapa de análisis. Todo lo descargado o generado vive aquí.

> **Documentación vigente:** desde el 2026-11-22 el proyecto vive en `/tmp/queued-media-downloader/` ([ADR-0015](/tmp/queued-media-downloader/doc/notes/adr-0015-project-and-package-name.md), [ADR-0016](/tmp/queued-media-downloader/doc/notes/adr-0016-component-packages-and-flat-layout.md)). La carpeta `doc/` de este espacio es una **instantánea congelada** del análisis: no se edita. Cualquier cambio se hace en el proyecto.

## Estructura

```
yt-dlp-gui-clone/
├── README.md                  Este archivo
├── doc/
│   ├── design/                Documentos de diseño (por partes)
│   └── notes/                 Registro de decisiones de arquitectura (ADR)
├── reference/                 Material de referencia aportado (guías de clean code, principios de nombres)
├── scripts/                   Scripts propios de inspección y medición
│   ├── measure_footprint.py   Mide RSS y tiempo de carga de yt-dlp por proceso
│   └── check_commit_message.py  Valida mensajes de commit con las reglas de Tim Pope
├── sandbox/                   Entornos virtuales y pruebas
│   ├── venv-2026.10.26/       venv con yt-dlp 2026.10.26 (sin extras)
│   └── mermaid-check/         Render de validación de los diagramas Mermaid
└── upstream/                  Material de terceros (solo lectura, no se modifica)
    ├── source/
    │   └── yt-dlp-2026.10.26/ Código fuente, git clone del tag 2026.10.26
    └── dist/
        └── yt_dlp-2026.10.26-py3-none-any.whl   Wheel de PyPI (para leer METADATA: extras y dependencias)
```

## Convenciones

- `upstream/` contiene solo código de terceros, agrupado por versión. Se lee, no se ejecuta ni se modifica.
- `scripts/` contiene solo código propio, separado del de terceros.
- `sandbox/` contiene entornos desechables; se pueden borrar y recrear.
- `doc/notes/` contiene las decisiones de arquitectura (ADR); su índice está en `doc/notes/README.md`.
- `doc/design/` contiene el diseño, numerado por partes; `00-vocabulary.md` fija una palabra por concepto.
- `reference/` contiene las guías de clean code y los principios de nombres, referencia obligatoria según ADR-0011.
- Versión de referencia: yt-dlp **2026.10.26** (la que se fijará en el proyecto).
