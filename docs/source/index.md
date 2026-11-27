# ehangor

Documentación del producto ehangor: un descargador de contenidos con cola persistente construido sobre la librería yt-dlp, sucesor de `queued-media-downloader`.

Cada sección tiene una responsabilidad principal. Las secciones se ordenan desde el porqué (negocio y producto) hasta el cómo (arquitectura, ingeniería y calidad).

| Sección | Responsabilidad | Autoridad |
|---|---|---|
| [Negocio](business/index.md) | Modelo de negocio, propuesta de valor y modelo comercial | Responsable |
| [Producto](product/index.md) | Visión, alcance y hoja de ruta del producto | Responsable |
| [Requisitos](requirements/index.md) | Reglas de negocio, casos de uso, requisitos suplementarios | Analista, con aprobación del Responsable |
| [Arquitectura](architecture/index.md) | Diseño implementado, arquitectura objetivo y registro de decisiones (ADR) | Arquitecto |
| [Ingeniería](engineering/index.md) | Caso de desarrollo y procedimientos técnicos | Arquitecto |
| [Gestión del proyecto](project-management/index.md) | Gobierno, riesgos y planes de iteración | Responsable |
| [Calidad](quality/index.md) | Experimentos y evidencia de cualificación | Evaluador y Arquitecto |
| [Material de referencia](knowledge-base/references/index.md) | Guías de clean code y principios de nombres | Material de terceros |

La documentación se construye con `uv run python scripts/run_checks.py` (verificación `docs`) o directamente con `uv run sphinx-build -W --keep-going -b html docs/source docs/build/html`.

```{toctree}
:hidden:
:maxdepth: 2

business/index
product/index
requirements/index
architecture/index
engineering/index
project-management/index
quality/index
knowledge-base/references/index
```
