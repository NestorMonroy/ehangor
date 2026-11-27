# Integración de marcos

- **Responsabilidad:** decir qué aporta cada marco a ehangor, dónde se aplica, con qué fuente y con qué límites.
- **Estado:** vigente desde la instrucción ehangor 1.0.0 (§18).
- **Relación:** reparte la autoridad metodológica igual que el [gobierno, §1](../../project-management/governance.md#1-fuentes-y-división-de-responsabilidades-metodológicas); este documento añade la fuente concreta de cada marco y su aplicación.

## 1. Marcos y aplicación

| Marco | Aporta | Se aplica en | Fuente disponible en esta instrucción |
|---|---|---|---|
| **BABOK v3** | Técnicas de análisis: reglas de negocio (10.9), casos de uso y escenarios (10.47), análisis de decisiones (10.16), modelado de decisiones (10.17), descomposición funcional (10.22), criterios de aceptación (10.1), priorización (10.33), mapa de flujo de valor (10.34), causa raíz (10.40), verificación de requisitos (7.2) | Catálogo de reglas, especificaciones de UC, análisis de requisitos, [clasificación de requisitos](../../requirements/requirements-classification.md) | Copia entregada por el Responsable (`BABOK_Guide_v3.pdf`). En esta instrucción se comprobó el texto de 10.9: una regla es una directiva específica y comprobable, declarativa y atómica, separada del proceso que restringe |
| **PMBOK 8** | Sistema de entrega de valor (Estándar, sección 2), dominios de desempeño, adaptación (*tailoring*), consideraciones de gestión del producto (Guía, 2.3) | [Gobierno](../../project-management/governance.md), [riesgos](../../project-management/risk-list.md), [modelo de negocio](../../business/business-model-and-case.md), [plan de continuidad](../../project-management/continuity-plan.md) | Copia entregada (`pmp-8th.pdf`, texto extraído). Se comprobó que contiene la sección «A System for Value Delivery», la 2.3 «Product Management Considerations» y una mención de los OKR como parámetro para comprobar la contribución a los objetivos de negocio |
| **RUP** | Fases e iteraciones, disciplinas (requisitos, análisis y diseño, implementación, pruebas, despliegue), caso de desarrollo, casos de uso como hilo conductor | [Caso de desarrollo](../../engineering/development-case.md), planes de iteración, diseño | Sin texto fuente en el entorno. La adaptación es la del caso de desarrollo del predecesor, que ehangor conserva |
| **UML** | Notación de los modelos: casos de uso, clases, estados, secuencias, actividades, componentes, despliegue | Diagramas de [arquitectura](../../architecture/index.md) y del [análisis](../../analysis/index.md) | Copia OCR de *UML en 24 horas* (383 páginas, entregada en esta instrucción). El nombre del autor no es legible en la copia; `kaupamex-docs` la atribuye a Schmuller (declaración de la referencia, no comprobada) |
| **GRAPPLE** | Proceso de desarrollo guiado por UML en cinco segmentos | [GRAPPLE](grapple.md) y la organización de los modelos de análisis | La misma copia, Hora 15 |
| **Clean Code** | Principios, prácticas y nombres | Código (Ruff, mypy, import-linter), [diseño, Parte 3, §3](../../architecture/03-target-architecture-and-evolution.md#3-cualificación-de-clean-code-y-naming-principles) | [Material de referencia](../references/index.md), obligatorio por ADR-0011 y distribuido por ADR-0025 |
| **Kruchten 4+1** | Vistas lógica, de proceso, de desarrollo y física, unidas por los escenarios | Organización de la [clasificación de la arquitectura](../../architecture/architecture-classification.md) | Sin texto fuente. Se usa solo el nombre de las vistas, que es conocimiento general; ninguna afirmación depende de detalles del libro |
| **Rozanski y Woods** | Perspectivas transversales a las vistas (seguridad, rendimiento, disponibilidad, evolución…) | Correspondencia de los SUP con perspectivas en la [clasificación de requisitos](../../requirements/requirements-classification.md#3-requisitos-suplementarios) | Sin texto fuente; igual que Kruchten |

## 2. Cómo se combinan

- **Negocio y producto (PMBOK, gestión del producto):** objetivos, caso de negocio y hoja de ruta sobreviven a las iteraciones.
- **Requisitos (BABOK con la jerarquía de la [base de conocimiento](../foundations/requirements-hierarchy.md)):** BR, BReq, UC, FR y SUP, con las [relaciones semánticas](../traceability/semantic-relations.md).
- **Análisis y diseño (RUP, UML, GRAPPLE):** los modelos de análisis (contexto, actores, procesos, dominio, estados, interacciones) alimentan el diseño. El diseño implementado y el objetivo se separan.
- **Construcción (Clean Code, caso de desarrollo):** TDD, verificaciones con stop-on-error, hooks.
- **Arquitectura (Kruchten, Rozanski y Woods):** los escenarios son los casos de uso; las perspectivas se expresan como SUP y se verifican como cualquier requisito.

## 3. Decisiones de adaptación

- **No se crea un metamodelo nuevo.** Los artefactos existentes (catálogos, especificaciones, ADR, matrices) ya tienen identificadores y verificadores; la integración añade relaciones y clasificaciones, no formatos paralelos.
- **Las vistas de Kruchten no se reorganizan en carpetas.** `kaupamex-docs` organiza su arquitectura en siete «vistas» bajo el título 4+1, mezclando niveles C4 (contexto, sistema) con las vistas de Kruchten. ehangor no copia esa organización: clasifica el conocimiento arquitectónico por estado (implementado, propuesto…) y declara a qué vista corresponde cada parte.
- **PMBOK 7 frente a PMBOK 8.** La síntesis de `kaupamex-docs` es de PMBOK 7; ehangor usa PMBOK 8, que es la copia entregada. Donde la referencia dice que PMBOK no define la distinción entre proceso y procedimiento, la afirmación es sobre PMBOK 7 y no se trasladó a PMBOK 8 sin comprobarla.

## 4. Límites de las fuentes

| Fuente | Límite | Consecuencia |
|---|---|---|
| RUP | Sin texto en el entorno | No se citan secciones de RUP; se usa la adaptación ya aprobada del caso de desarrollo |
| Kruchten 4+1, Rozanski y Woods | Sin texto en el entorno | Solo se usan como vocabulario de organización |
| *UML en 24 horas* | Copia OCR con autor ilegible | Se cita por título y por la copia entregada; las figuras no se reproducen |
| BABOK v3 y PMBOK 8 | Copias entregadas, en inglés | Se parafrasean; los conteos de términos se hacen sobre texto extraído, nunca sobre el binario del PDF |
