# ehangor

Descargador de contenidos multimedia con cola persistente, construido sobre la librería yt-dlp. Encola, ejecuta, cancela, reintenta y reanuda descargas desde la línea de comandos; la primera plataforma es Windows x64.

ehangor es el producto sucesor de `queued-media-downloader` (commit `d40f2d1b621c53b7fa1f45beb4294aeff5154e93`), con historia Git independiente. La procedencia está en la [sucesión](docs/source/project-management/succession/index.md).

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

`scripts.acquire_ffmpeg` obtiene la build de ffmpeg fijada en [`third_party/ffmpeg/SOURCE.md`](third_party/ffmpeg/SOURCE.md) desde su URL fechada, comprueba el SHA-256 del zip y de cada archivo y la deja en `third_party/ffmpeg/<build>/`, fuera del control de versiones ([ADR-0038](docs/source/architecture/decisions/adr-0038-ffmpeg-outside-the-repository.md)). Esa build es de Windows; en otro sistema se usa el ffmpeg del `PATH`, y también se puede configurar `ffmpeg_path`.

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

Las verificaciones son: formato, lint, tipos, arquitectura (import-linter), modelo de requisitos, documentación (Sphinx con avisos como errores) y pruebas. El proceso está en el [caso de desarrollo](docs/source/engineering/development-case.md).

## Documentación

La documentación está en [`docs/source/`](docs/source/index.md) (Markdown con MyST) y se construye con Sphinx y Furo:

```shell
uv run sphinx-build -W --keep-going -b html docs/source docs/build/html
```

| Sección | Contenido |
|---|---|
| [Negocio](docs/source/business/index.md) | Objetivos, modelo de negocio, propuesta de valor y modelo comercial |
| [Producto](docs/source/product/index.md) | Visión y hoja de ruta |
| [Análisis](docs/source/analysis/index.md) | Contexto, actores, procesos, capacidades, dominio y comportamiento |
| [Requisitos](docs/source/requirements/index.md) | Reglas, requisitos de negocio, casos de uso, requisitos funcionales y suplementarios, trazabilidad |
| [Arquitectura](docs/source/architecture/index.md) | Diseño, arquitectura objetivo y decisiones (ADR) |
| [Ingeniería](docs/source/engineering/index.md) | Caso de desarrollo, dependencias y procedimientos |
| [Gestión del proyecto](docs/source/project-management/index.md) | Gobierno, riesgos, planes, continuidad y sucesión |
| [Calidad](docs/source/quality/index.md) | Experimentos y evidencia |
| [Base de conocimiento](docs/source/knowledge-base/index.md) | Fundamentos, metodología y material de referencia |

## Licencia

[The Unlicense](LICENSE). La build de ffmpeg no está en el repositorio y conserva su licencia LGPL.
