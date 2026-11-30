# ehangor

Descargador de contenidos multimedia con cola persistente, construido sobre la librería yt-dlp. Encola, ejecuta, cancela, reintenta y reanuda descargas desde la línea de comandos; la primera plataforma es Windows x64.

ehangor es el producto sucesor de `queued-media-downloader` (commit `d40f2d1b621c53b7fa1f45beb4294aeff5154e93`), con historia Git independiente. La procedencia está en la [sucesión](doc/project-management/succession/index.rst).

## Instalación

Requisitos: [uv](https://docs.astral.sh/uv/) y Git. No hace falta Python preinstalado ni Git LFS.

```shell
git clone https://github.com/NestorMonroy/ehangor.git
cd ehangor
uv sync
uv run python -m scripts.acquire_ffmpeg
```

Verificación del entorno (UC-01):

```shell
uv run ehangor diagnose
```

`scripts.acquire_ffmpeg` obtiene la build de ffmpeg fijada en [`third_party/ffmpeg/SOURCE.md`](third_party/ffmpeg/SOURCE.md) desde su URL fechada, comprueba el SHA-256 del zip y de cada archivo y la instala fuera del repositorio, en los datos del usuario: `%LOCALAPPDATA%\ehangor\ffmpeg\<build>\` en Windows y `$XDG_DATA_HOME/ehangor/ffmpeg/<build>/` (por omisión `~/.local/share/...`) en otros sistemas ([ADR-0038](doc/architecture/decisions/adr-0038-ffmpeg-outside-the-repository.rst), [ADR-0039](doc/architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory.rst)). Solo el manifiesto se versiona. Esa build es de Windows; en otro sistema se usa el ffmpeg del `PATH`, y también se puede configurar `ffmpeg_path`, que tiene prioridad sobre la build. Una build que quede en la ubicación anterior, `third_party/ffmpeg/<build>/`, ya no se usa: la obtención lo avisa y se puede borrar.

## Uso

```shell
uv run ehangor enqueue URL...      # añadir a la cola
uv run ehangor run                 # descargar lo encolado
uv run ehangor list                # ver la cola
uv run ehangor --help              # todos los comandos
```

## Desarrollo

```shell
uv run python -m tools.repository.git_hooks install   # una vez por clon
uv run python -m tools.verification.run_checks       # siete verificaciones con stop-on-error
```

Las verificaciones son: formato, lint, tipos, arquitectura (import-linter), modelo de requisitos, documentación (Sphinx con avisos como errores) y pruebas. El proceso está en el [caso de desarrollo](doc/engineering/development-case.rst).

El desarrollo mediante agentes de IA usa [`.agents/`](.agents/README.md): contexto común, roles, skills y el espacio de trabajo persistente con los hallazgos, la evidencia y los medios experimentales de cada actividad. No es documentación formal; las autoridades están en `doc/`.

## Documentación

La documentación está en [`doc/`](doc/index.rst) (solo reStructuredText) y se construye con Sphinx y Furo. El material de terceros que [ADR-0040](doc/architecture/decisions/adr-0040-reference-material-outside-the-documentation.rst) distribuye con el proyecto se conserva tal como se entregó en [`reference-material/`](reference-material/), fuera de la documentación:

```shell
uv run sphinx-build -W --keep-going -b html doc doc/_build/html
```

| Sección | Contenido |
|---|---|
| [Negocio](doc/business/index.rst) | Objetivos, modelo de negocio, propuesta de valor y modelo comercial |
| [Producto](doc/product/index.rst) | Visión y hoja de ruta |
| [Análisis](doc/analysis/index.rst) | Contexto, actores, procesos, capacidades, dominio y comportamiento |
| [Requisitos](doc/requirements/index.rst) | Reglas, requisitos de negocio, casos de uso, requisitos funcionales y suplementarios, trazabilidad |
| [Arquitectura](doc/architecture/index.rst) | Diseño, arquitectura objetivo y decisiones (ADR) |
| [Ingeniería](doc/engineering/index.rst) | Caso de desarrollo, dependencias y procedimientos |
| [Gestión del proyecto](doc/project-management/index.rst) | Gobierno, riesgos, planes, continuidad y sucesión |
| [Calidad](doc/quality/index.rst) | Experimentos y evidencia |
| [Base de conocimiento](doc/knowledge-base/index.rst) | Fundamentos, metodología y material de referencia |

## Licencia

[The Unlicense](LICENSE). La build de ffmpeg no está en el repositorio y conserva su licencia LGPL.
