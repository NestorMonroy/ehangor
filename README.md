# ehangor

Descargador de contenidos con cola persistente, construido sobre la librería yt-dlp.

> **Estado:** fin de la fase de Inicio (RUP). Todavía no hay código; la siguiente iteración es E1 de Elaboración.

## Documentación

| Documento | Contenido |
|---|---|
| [docs/source/product/vision.md](docs/source/product/vision.md) | Visión: problema, posicionamiento, alcance y criterios de éxito |
| [docs/source/requirements/use-case-model.md](docs/source/requirements/use-case-model.md) | Modelo de casos de uso y especificaciones |
| [docs/source/requirements/supplementary-specification.md](docs/source/requirements/supplementary-specification.md) | Requisitos no funcionales (FURPS+) |
| [docs/source/project-management/risk-list.md](docs/source/project-management/risk-list.md) | Lista de riesgos |
| [docs/source/project-management/iteration-plan-e1.md](docs/source/project-management/iteration-plan-e1.md) | Plan de la iteración E1: slices, tareas y camino crítico |
| [docs/source/engineering/development-case.md](docs/source/engineering/development-case.md) | Caso de desarrollo: RUP con enfoque híbrido, slices, tareas y roles |
| [docs/source/architecture/decisions/index.md](docs/source/architecture/decisions/index.md) | Decisiones de arquitectura (ADR) |
| [docs/source/architecture/00-vocabulary.md](docs/source/architecture/00-vocabulary.md) | Vocabulario: una palabra por concepto |
| [docs/source/architecture/01-architecture.md](docs/source/architecture/01-architecture.md) | Paquetes por componente, API pública, grafo de dependencias comprobado, entidades y ciclo de vida de un job |
| [docs/source/architecture/02-flows-persistence-and-operations.md](docs/source/architecture/02-flows-persistence-and-operations.md) | Flujos, esquema SQLite, contrato del worker, línea de comandos y pruebas |
| [docs/source/knowledge-base/references/](docs/source/knowledge-base/references/clean-code-guidelines/README.md) | Guías de clean code y principios de nombres (referencia obligatoria, ADR-0011) |

## Estructura

```text
ehangor/
├── README.md
├── LICENSE            The Unlicense; ffmpeg se obtiene aparte y conserva su LGPL
├── .gitignore
└── docs/source/
    ├── business/            Modelo y caso de negocio
    ├── product/             Visión y hoja de ruta
    ├── requirements/        Casos de uso, reglas, especificación complementaria
    ├── architecture/        Vocabulario, diseño por partes y ADR (decisions/)
    ├── engineering/         Caso de desarrollo y procedimientos
    ├── project-management/  Gobierno, riesgos y planes de iteración
    ├── quality/             Experimentos y evidencia
    └── knowledge-base/      Material de referencia aportado (references/)
```

El paquete `ehangor/` y `tests/` siguen, según el [diseño](docs/source/architecture/01-architecture.md#2-estructura-de-paquetes).

## Licencia

[The Unlicense](LICENSE). La build de ffmpeg no está en el repositorio: se obtiene con `uv run python -m scripts.acquire_ffmpeg` y conserva su licencia LGPL ([ADR-0038](docs/source/architecture/decisions/adr-0038-ffmpeg-outside-the-repository.md)).
