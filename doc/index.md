# ehangor

Documentación del producto ehangor: un descargador de contenidos con cola persistente construido sobre la librería yt-dlp, sucesor de `queued-media-downloader`.

Cada sección tiene una responsabilidad principal. Las secciones se ordenan desde el porqué (negocio y producto) hasta el cómo (arquitectura, ingeniería y calidad); la base de conocimiento reúne los fundamentos con los que se elaboran las demás.

| Sección | Responsabilidad | Autoridad |
|---|---|---|
| [Negocio](business/index.rst) | Objetivos de negocio, modelo de negocio, propuesta de valor y modelo comercial | Responsable |
| [Producto](product/index.rst) | Visión, alcance y hoja de ruta del producto | Responsable |
| [Análisis](analysis/index.rst) | Modelos de análisis: contexto, actores, procesos, capacidades, dominio, estados e interacciones | Analista, con aprobación del Responsable |
| [Requisitos](requirements/index.md) | Reglas de negocio, requisitos de negocio, casos de uso, requisitos funcionales y suplementarios, trazabilidad | Analista, con aprobación del Responsable |
| [Arquitectura](architecture/index.rst) | Diseño implementado, arquitectura objetivo y registro de decisiones (ADR) | Arquitecto |
| [Ingeniería](engineering/index.rst) | Caso de desarrollo y procedimientos técnicos | Arquitecto |
| [Gestión del proyecto](project-management/index.rst) | Gobernanza, riesgos, planes de iteración, sucesión desde el predecesor | Responsable |
| [Calidad](quality/index.rst) | Experimentos y evidencia de cualificación | Evaluador y Arquitecto |
| [Base de conocimiento](knowledge-base/index.rst) | Fundamentos conceptuales, metodología y material de referencia | Analista |

La documentación se construye con `uv run python -m tools.verification.run_checks` (verificación `docs`) o directamente con `uv run sphinx-build -W --keep-going -b html doc doc/_build/html`.

```{toctree}
:hidden:
:maxdepth: 2

business/index
product/index
analysis/index
requirements/index
architecture/index
engineering/index
project-management/index
quality/index
knowledge-base/index
standards/index
```
