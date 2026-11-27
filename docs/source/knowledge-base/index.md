# Base de conocimiento

Fundamentos con los que se elaboran y se verifican los demás documentos de ehangor. No describe el producto: describe los conceptos (qué es un requisito, una regla, una relación de trazabilidad), los métodos (cómo se integran BABOK, PMBOK, RUP, UML y GRAPPLE en este proyecto) y el material de referencia.

## Organización

| Carpeta | Responsabilidad | Documentos |
|---|---|---|
| `foundations/` | Conceptos: requisito y su jerarquía, reglas de negocio, proceso, procedimiento y valor | [Jerarquía de requisitos](foundations/requirements-hierarchy.md), [Reglas de negocio](foundations/business-rules.md), [Proceso, procedimiento y valor](foundations/process-and-value.md) |
| `traceability/` | Relaciones semánticas entre artefactos y cómo se verifican | [Relaciones semánticas](traceability/semantic-relations.md) |
| `methodology/` | Cómo se aplica cada marco en ehangor y con qué fuente | [Integración de marcos](methodology/framework-integration.md), [GRAPPLE](methodology/grapple.md), [Modelo de productos de trabajo](methodology/work-product-model.md), [Metodología de investigación externa](methodology/external-research.md) |
| `research/` | Análisis de referencias externas y su reutilización | [Análisis de kaupamex-docs](research/kaupamex-analysis.md), [Inventario de kaupamex-docs](research/kaupamex-inventory.md), [Inventario de referencias](research/reference-inventory.md), [LibVLCSharp en Android y Android 17](research/libvlcsharp-android-17.md), [vlc-android y Android 17](research/vlc-android-android-17.md), [Análisis de Thyrox](research/thyrox-analysis.md), [Análisis de la documentación de Sphinx](research/sphinx-analysis.md), [Matriz canónica de aplicabilidad](research/applicability-matrix.md) |
| `references/` | Material de terceros distribuido con el proyecto | [Material de referencia](references/index.md) |

La estructura candidata de la instrucción (§21) incluía también `ontology/` y `templates/`. No se crean: la ontología del dominio es el [vocabulario](../architecture/00-vocabulary.md) y el [modelo conceptual](../analysis/domain-model.md), y las plantillas de cada artefacto ya están en el artefacto (por ejemplo, la estructura de una especificación de caso de uso en [ADR-0014](../architecture/decisions/adr-0014-use-case-structure-and-vocabulary.md)). Una carpeta sin contenido propio solo añadiría un índice vacío.

## Procedencia

Los fundamentos se adaptan, no se copian, de la base cognitiva de `kaupamex-docs` (rama `feature/vm-x2hokp-orm-root`, commit `8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f`), con sus inconsistencias resueltas y sus ejemplos sustituidos por los de ehangor; de los documentos del predecesor; y de las fuentes que cada documento declara. Cada documento distingue lo que es una definición de referencia de lo que es una decisión de este proyecto.

```{toctree}
:maxdepth: 1

foundations/requirements-hierarchy
foundations/business-rules
foundations/process-and-value
traceability/semantic-relations
methodology/framework-integration
methodology/grapple
methodology/work-product-model
methodology/external-research
research/kaupamex-analysis
research/kaupamex-inventory
research/reference-inventory
research/libvlcsharp-android-17
research/vlc-android-android-17
research/thyrox-analysis
research/sphinx-analysis
research/applicability-matrix
references/index
```
