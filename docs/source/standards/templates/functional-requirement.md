# Plantilla: requisito funcional

- **Responsabilidad:** estructura de una entrada del catálogo canónico de requisitos funcionales que la atomización creará.
- **Estado:** elaborada en la instrucción ehangor 1.2.0 (§74) el 2026-11-27; no aprobada y **no verificada**: todavía no existe ningún producto que la siga, porque los FR del [catálogo actual](../../requirements/functional-requirements.md#3-catálogo) son una vista generada. No cambia ningún FR existente.
- **Contrato:** [requisito funcional, §14.5 del modelo de productos de trabajo](../../knowledge-base/methodology/work-product-model.md#145-requisito-funcional); identidad y autoridad en [FR, §6.1 y §7.1](../../requirements/functional-requirements.md#61-criterios-para-el-identificador); procedimiento en [FR, §5](../../requirements/functional-requirements.md#5-procedimiento-de-derivación-cualificado-111).

## 1. Campos obligatorios

| Campo | Obligatorio | Regla | Campo del contrato o paso del procedimiento |
|---|---|---|---|
| Identificador | Sí | Asignado, no posicional, único, nunca reutilizado; forma distinta de `FR-NN.S` (FR, §6.1). El formato lo fija la atomización | 8; paso 18 |
| Obligación | Sí | «El sistema <verbo> <objeto>», una sola obligación verificable, con el vocabulario canónico, sin componentes, rutas ni bibliotecas | 1, 13, 14; pasos 3, 4 y 11 |
| Condición | Si la tiene | Estado previo o disparador comprobable | Paso 6 |
| Fuentes (`DERIVES_FROM`) | Sí, al menos una | «UC-<nn> paso <s>», «UC-<nn> A<n>», «UC-<nn> E<n>» o «BR-<nn>» (cálculo); todas las fuentes, sin una preferente | 12; pasos 5 y 10 |
| Restricciones (`CONSTRAINS` recibidas) | Si las hay | BR de restricción, SUP y ADR por identificador; nunca copiadas en el texto | 11; pasos 8 y 9 |
| Transición de estado | Si la provoca | Estado de origen y de destino del modelo de estados | Paso 16 |
| Criterio de verificación (`VERIFIES`) | Sí | Criterio de aceptación del UC o prueba que fallaría sin la obligación | 16; paso 12 |
| Estado de requisito | Sí | `propuesto` o `aprobado`; aprobado solo si todas sus fuentes lo están (la derivación no aprueba) | 9 y 15; paso 14 |
| Estado de implementación | Sí | `implementado`, `parcial`, `ausente`, con el mismo vocabulario que los flujos | 9; paso 14 |
| Identificadores históricos | Sí, si sustituye a alguno | `FR-NN.S` que sustituye y su disposición (conservado, dividido, fusionado) | 18; paso 13 |
| Procedencia | Sí | Instrucción y fecha de la derivación | Paso 13 |

## 2. Estructura

El catálogo canónico tendrá una fila por FR. Columnas en este orden:

```text
| Id | Obligación | Condición | Fuentes | Restricciones | Transición | Verificación | Requisito | Implementación | Históricos | Procedencia |
|---|---|---|---|---|---|---|---|---|---|---|
| <id asignado> | El sistema <verbo> <objeto>. | <condición o —> | UC-<nn> paso <s>; BR-<nn> | SUP-<c><nn>; BR-<nn> | <origen> → <destino> o — | UC-<nn>, criterio <n> | <propuesto | aprobado> | <ausente | parcial | implementado> | FR-<nn>.<s> (dividido) | <instrucción, fecha> |
```

## 3. Ejemplo real (ejercicio metodológico, no aprobado)

Aplicación de la plantilla al caso 2 del [procedimiento](../../requirements/functional-requirements.md#54-casos-de-cualificación-71), **sin crear ningún FR**: FR-01.8 («El sistema verifica que deno está disponible y que la base de datos se abre y tiene las migraciones aplicadas (las aplica si faltan)») daría tres filas con la misma fuente, «UC-01 paso 8», el histórico FR-01.8 con disposición «dividido», estado de requisito «aprobado» por heredarlo de UC-01 aceptado y estado de implementación «implementado»:

| Obligación | Fuentes | Históricos |
|---|---|---|
| El sistema verifica que deno está disponible. | UC-01 paso 8 | FR-01.8 (dividido) |
| El sistema verifica que la base de datos se abre. | UC-01 paso 8 | FR-01.8 (dividido) |
| El sistema aplica las migraciones que faltan. | UC-01 paso 8 | FR-01.8 (dividido) |

La columna de identificador queda vacía a propósito: el formato no está decidido.

## 4. Lo que esta plantilla no garantiza

Que la obligación sea atómica, necesaria y sin solución: lo deciden los [criterios de FR, §4.3](../../requirements/functional-requirements.md#43-criterios-de-cualificación-de-un-fr-44) y los generales del [§22 del modelo](../../knowledge-base/methodology/work-product-model.md#22-criterios-de-calidad-de-los-requisitos).

## 5. Verificación

**No verificada.** No hay productos. Se verificará cuando exista el catálogo canónico, con el verificador de disposición de la fase 3 de [FR, §7.1](../../requirements/functional-requirements.md#71-evolución-hacia-una-autoridad-propia): identificadores únicos con forma distinta de `FR-NN.S`, fuentes existentes, cada histórico con disposición y estado de requisito coherente con el de sus fuentes.
