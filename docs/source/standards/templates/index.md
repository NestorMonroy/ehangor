# Plantillas metodológicas

- **Responsabilidad:** estructura documental de los productos de trabajo de ehangor que la necesitan, derivada de sus contratos semánticos. Cada plantilla nombra su contrato, sus campos obligatorios, un ejemplo real y cómo se comprueba que los productos la siguen.
- **Estado:** elaboradas en la instrucción ehangor 1.2.0 (§73 a §75) el 2026-11-27; **no aprobadas**. Revisadas en la 1.2.1 (§57 a §61): verificación repetida de las siete con siete clases de caso (§5 de cada plantilla), verificación parcial de la de requisito funcional, vocabulario de hallazgos ampliado con «Bloqueo» y ninguna plantilla adicional ([modelo, §23.2](../../knowledge-base/methodology/work-product-model.md#232-evaluación-de-las-dieciséis-candidatas)). Se derivan de los contratos del [modelo de productos de trabajo](../../knowledge-base/methodology/work-product-model.md#10-contratos-individuales-cómo-leerlos), no al revés: si una plantilla y su contrato difieren, gana el contrato.
- **Fuentes:** [modelo de productos de trabajo, §23](../../knowledge-base/methodology/work-product-model.md#23-plantillas) (evaluación de las dieciséis candidatas); [estrategia documental, §10](../../engineering/documentation-strategy.md#10-plantillas-111-47) (separación de plantillas de presentación y metodológicas).

## 1. Qué es y qué no es una plantilla

Una plantilla fija **qué campos** debe tener un producto y en qué orden. No fija su significado (lo fija el contrato), no garantiza que el contenido cumpla los criterios de calidad (§22 del modelo) y no aprueba nada. Un producto que sigue su plantilla puede seguir siendo incorrecto; los veredictos de la [cualificación con ejemplos](../../knowledge-base/methodology/work-product-model.md#20-cualificación-con-ejemplos-reales) lo muestran.

Estas plantillas son **metodológicas**. Las plantillas de presentación de Sphinx (Jinja o HTML de `_templates/`) son otra responsabilidad y no se guardan aquí.

Los marcadores entre ángulos (`UC-<nn>`, `BR-<nn>`, `<texto>`) se sustituyen al usar la plantilla; están escritos así para que el verificador de identificadores no los tome por citas de artefactos existentes.

## 2. Plantillas

| Plantilla | Contrato | Productos que la siguen | Verificación |
|---|---|---|---|
| [Caso de uso](use-case.md) | [§14.4](../../knowledge-base/methodology/work-product-model.md#144-caso-de-uso) | 41 especificaciones | Automática en parte y medición documentada |
| [Requisito funcional](functional-requirement.md) | [§14.5](../../knowledge-base/methodology/work-product-model.md#145-requisito-funcional) | Ninguno todavía (catálogo canónico futuro) | Parcial: estructura verificada con casos sintéticos aislados y FR existentes como contraejemplos (1.2.1); sin productos reales |
| [Regla de negocio](business-rule.md) | [§14.1](../../knowledge-base/methodology/work-product-model.md#141-regla-de-negocio) y [§14.2](../../knowledge-base/methodology/work-product-model.md#142-parámetro-de-regla) | Reglas y parámetros del catálogo | Automática en parte y medición documentada |
| [Requisito suplementario](supplementary-requirement.md) | [§14.6](../../knowledge-base/methodology/work-product-model.md#146-requisito-suplementario) y [§14.7](../../knowledge-base/methodology/work-product-model.md#147-requisito-no-funcional) | 76 SUP | Automática en parte y medición documentada |
| [Decisión](decision.md) | [§15.1](../../knowledge-base/methodology/work-product-model.md#151-decisión-de-análisis) | 28 decisiones de análisis | Automática en parte y medición documentada |
| [Hallazgo](finding.md) | [§15.5](../../knowledge-base/methodology/work-product-model.md#155-hallazgo) | Las filas `H-NN` del registro (42 en `982765d`; recuento con la orden del §5 de la plantilla) | Medición documentada |
| [Experimento](experiment.md) | [§16.4](../../knowledge-base/methodology/work-product-model.md#164-experimento) | 5 experimentos | Medición documentada |

Los tipos sin plantilla y el motivo están en el [§23.2 del modelo](../../knowledge-base/methodology/work-product-model.md#232-evaluación-de-las-dieciséis-candidatas).

## 3. Cómo se usa y cómo se cambia

1. Se lee primero el contrato del tipo; la plantilla solo ordena sus campos.
2. Se copia la estructura del §2 de la plantilla en el catálogo o el documento del producto y se rellenan todos los campos obligatorios; un campo sin valor conocido se escribe «pendiente» con su motivo, nunca se omite ni se inventa.
3. Una plantilla cambia cuando cambia su contrato, en el mismo cambio, y su medición de conformidad se repite.

```{toctree}
:maxdepth: 1

use-case
functional-requirement
business-rule
supplementary-requirement
decision
finding
experiment
```
