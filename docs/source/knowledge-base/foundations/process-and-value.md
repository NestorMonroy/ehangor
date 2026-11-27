# Proceso, procedimiento y entrega de valor

- **Responsabilidad:** distinguir proceso de procedimiento y ubicar los objetivos de negocio respecto de la entrega de valor.
- **Estado:** vigente desde la instrucción ehangor 1.0.0.
- **Procedencia:** FND_09 y FND_10 de `kaupamex-docs`, adaptados. La referencia atribuye la distinción proceso/procedimiento a ISO 9000 y a la 6.ª edición de PMBOK, y declara que PMBOK 7 no la define; esa atribución es de la referencia y no se verificó contra las normas en esta instrucción.

## 1. Proceso y procedimiento

| Eje | Proceso | Procedimiento |
|---|---|---|
| Pregunta | ¿Qué transforma entradas en un resultado con valor? | ¿Cómo se ejecuta, paso a paso? |
| Salida | Un resultado con valor | La ejecución consistente del proceso |
| Dueño | Responde por el resultado | Mantiene los pasos |
| Estabilidad | Estable | Puede haber varios para un proceso y cambian más |
| Medición | Por su resultado | Por su cumplimiento |

Un procedimiento siempre sirve a un proceso; documentar pasos sin nombrar el proceso al que sirven (su propósito y su dueño) produce un procedimiento huérfano.

**En ehangor:**

| Procedimiento (cómo) | Proceso al que sirve (qué) | Dueño |
|---|---|---|
| [Caso de desarrollo, §Commit y publicación](../../engineering/development-case.md) | Integrar un cambio verificado en `main` | Arquitecto |
| [Actualización de yt-dlp](../../engineering/yt-dlp-update-procedure.md) | Mantener el producto compatible con los sitios | Arquitecto (mantenedor) |
| [Campaña de validación en Windows](../../project-management/windows-validation-campaign.md) | Aceptar el alcance implementado en la plataforma objetivo | Evaluador |
| `scripts/acquire_ffmpeg.py` ([ADR-0038](../../architecture/decisions/adr-0038-ffmpeg-outside-the-repository.md)) | Preparar un entorno reproducible | Arquitecto |

Los **procesos de negocio que el producto soporta** (obtener contenidos, administrar la cola, recuperar el trabajo, mantener el entorno) se modelan en el [modelo de procesos](../../analysis/processes.md); los casos de uso son la parte de esos procesos que el sistema automatiza.

## 2. Objetivos y entrega de valor

La cadena de entrega de valor que la referencia toma de PMBOK es: estrategia → caso de negocio → proyecto o programa → entregables → resultados → beneficios → valor. El **caso de negocio** justifica el trabajo; los **beneficios** se miden después para saber si el caso se cumplió.

En ehangor:

| Eslabón | Dónde vive |
|---|---|
| Estrategia y modelo de negocio | [Modelo de negocio y caso de negocio](../../business/business-model-and-case.md) |
| Objetivos de negocio | [Objetivos de negocio](../../business/business-objectives.md) (candidatos) |
| Caso de negocio | [Modelo de negocio, §8](../../business/business-model-and-case.md#8-caso-de-negocio) |
| Vehículos de ejecución | [Hoja de ruta](../../product/product-roadmap.md) (horizontes H1 a H9) e iteraciones ([plan de E3](../../project-management/iteration-plan-e3.md)) |
| Entregables y resultados | Casos de uso implementados, con su evidencia |

**Regla de ubicación:** si un documento se volvería obsoleto al cerrar una iteración, pertenece a gestión del proyecto; si sobrevive a ella, pertenece a negocio o a producto.

La referencia registró que, en su extracción de texto, ni PMBOK 7 ni su material de BPM mencionan OKR, y que contar términos sobre el binario de un PDF da cifras falsas. En la copia de PMBOK 8 entregada a ehangor, el texto extraído menciona los OKR una vez, entre los parámetros para comprobar que un proyecto contribuye a los objetivos de negocio (junto con ROI, VAN, TIR y KPI). ehangor no adopta OKR como metodología; si un objetivo se redacta como enunciado con medida, es solo un formato.
