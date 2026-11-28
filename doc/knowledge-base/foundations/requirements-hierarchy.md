# Jerarquía de requisitos

- **Responsabilidad:** definir qué es un requisito en ehangor, sus niveles, cómo se relacionan y cómo se identifican.
- **Estado:** vigente desde la instrucción ehangor 1.0.0 (2026-11-27). Corregido en la 1.2.0 (§69): el §2 distingue el eje de abstracción de la clasificación (contradicción C1 y hallazgo H-29 del [modelo de productos de trabajo](../methodology/work-product-model.md#8-diferenciación-de-conceptos-111-66)), y la regla 1 del §5 admite pasos sin obligación propia (C9). En la 1.2.1 se añaden el requisito de stakeholder (§2) y las decisiones pendientes sobre la identidad de FR y BR (§6).
- **Procedencia:** adaptación de FND_01, FND_05, FND_06, FND_07, FND_08 y FND_10 de `kaupamex-docs` (commit `8fa9ef9`), con la inconsistencia de orden resuelta en el §3; BABOK v3 (técnicas citadas por número, como en el predecesor); IEEE 830 e INCOSE, según las cita la referencia.

## 1. Requisito

Un **requisito** es una declaración verificable de algo que el sistema debe hacer o de una cualidad que debe tener, con un origen identificable. Tres pruebas lo separan de lo que no lo es:

| Prueba | Requisito | No es requisito |
|---|---|---|
| Obligación | Se incumple o se cumple | Un deseo: «sería bueno que…» |
| Nivel | Dice **qué** | Una especificación de diseño dice **cómo** (una clase, una tabla, un comando concreto) |
| Verificación | Tiene un criterio que lo comprueba | «Rápido», «fácil», «seguro» sin medida |

Un buen requisito es preciso, verificable, atómico y está en su nivel de abstracción. En ehangor, los valores numéricos no van dentro de las reglas: son **parámetros** con su evidencia ([reglas de negocio, §3](../../requirements/business-rules.md#3-parámetros)).

## 2. Niveles

| Nivel de abstracción | Artefacto | Pregunta | Autoridad en ehangor | Identificador |
|---|---|---|---|---|
| Fuera de la jerarquía | Objetivo de negocio | ¿Qué apuesta el negocio y cómo sabremos si se logró? | [Objetivos de negocio](../../business/business-objectives.md) | `OBJ-NN` |
| 1 | Regla de negocio (BR) | ¿Qué restricción o definición rige, con independencia del sistema? | [Reglas de negocio](../../requirements/business-rules.md) | `BR-NN` |
| 2 | Requisito de negocio (BReq) | ¿Por qué existe este producto y qué debe lograr, medible? | [Requisitos de negocio](../../requirements/business-requirements.md) | `BReq-NN` |
| 3 | Caso de uso (UC) | ¿Qué logra un actor con el sistema? | [Modelo de casos de uso](../../requirements/use-case-model.md) y sus especificaciones | `UC-NN`, flujos `A<n>` y `E<n>` |
| 4 | Requisito funcional (FR) | ¿Qué capacidad atómica debe tener el sistema para cada paso? | [Requisitos funcionales](../../requirements/functional-requirements.md) | `FR-NN.S` |
| Transversal | Requisito suplementario (SUP) | ¿Con qué calidad y bajo qué restricciones? | [Especificación complementaria](../../requirements/supplementary-specification.md) | `SUP-<categoría>NN` |

**Nivel no es clase ni descomposición.** La columna «Nivel de abstracción» ordena los artefactos de más estable y general a más concreto; no dice que uno se descomponga en el siguiente ni que cada uno produzca artefactos del siguiente. BR, FR, RNF y restricción son además **clases** de una clasificación (tipo de regla de BABOK, FURPS+), y una clase no tiene posición en este eje: una regla de restricción y un SUP de restricción son de la misma clase y de distinto origen. El UC no es una clase de requisito sino un **modelo** que contiene obligaciones. La descomposición la expresan las relaciones del §3 ([relaciones semánticas](../traceability/semantic-relations.md)); las diferencias entre las nociones están en el [modelo de productos de trabajo, §19](../methodology/work-product-model.md#19-diferencias-semánticas).

Los **requisitos no funcionales (RNF)** son la parte de los SUP que expresa atributos de calidad (fiabilidad, rendimiento, usabilidad, seguridad, mantenibilidad…). El resto de los SUP son restricciones de diseño, de licencias o funciones transversales; su clasificación está en [clasificación de requisitos](../../requirements/requirements-classification.md#3-requisitos-suplementarios). Un SUP no deriva de un caso de uso: **restringe** casos de uso y requisitos funcionales.

**Requisito de stakeholder (BABOK v3, 2.3).** Entre el BReq y los requisitos de la solución cabe el requisito de un interesado concreto. ehangor no tiene ninguno: su contrato está en el [modelo de productos de trabajo, §12.3](../methodology/work-product-model.md#123-requisito-de-stakeholder) y crear su catálogo es una decisión del Responsable ([§27.3](../methodology/work-product-model.md#273-catálogo-de-requisitos-de-stakeholder)); mientras no exista, no se le asigna posición en el eje de abstracción.

Otros artefactos con identificador que no son niveles de la jerarquía: decisiones `D-NN` (análisis), riesgos `R-NN`, condiciones de fallo (catálogo), criterios de aceptación (dentro de cada caso de uso), decisiones de arquitectura `ADR-NNNN` y unidades de planificación `U<n>` y horizontes `H<n>`.

## 3. Orden de los niveles: influencia, no derivación

La referencia contenía dos órdenes incompatibles: su índice y FND_05 ponen BR antes que BReq (BR → BReq → UC → FR), y FND_00 pone BReq antes que BR (BReq → BR → UC → FR → código). La incompatibilidad desaparece si se separan dos ideas que la cadena mezclaba:

- **Nivel de abstracción:** de más estable y general a más concreto y cambiante. En ese eje, la BR (que existe sin el sistema) está por encima del BReq (que justifica este producto).
- **Relación entre artefactos:** no hay una cadena única de derivación. Una BR no *deriva* en un BReq: lo **influye** (INFLUENCES). Un BReq **genera** casos de uso (GENERATES); una BR de tipo desencadenador también genera casos de uso; una BR de tipo restricción **restringe** casos de uso y requisitos funcionales (CONSTRAINS). Los FR **derivan** de los pasos de un caso de uso (DERIVES_FROM).

ehangor adopta la numeración 1-indexada (BR = 1, BReq = 2, UC = 3, FR = 4) para el eje de abstracción, y las relaciones de [relaciones semánticas](../traceability/semantic-relations.md) para todo lo demás. Ningún artefacto se ubica por su nivel numérico: se enlaza por relaciones declaradas.

## 4. Objetivos de negocio: por encima de la jerarquía

Un objetivo de negocio es una apuesta con medida que **puede fallar**, y ese fallo es información. Sobrevive a varios proyectos e iteraciones. Una BR, en cambio, se cumple o se viola; un BReq justifica un vehículo concreto. Si un objetivo se guardara como BReq, quedaría ligado a un proyecto y desaparecería con él (FND_10). El objetivo se conecta hacia abajo por referencias (JUSTIFIES hacia BReq), nunca por contención; la relación es de muchos a muchos.

## 5. Derivar, no transformar

Un FR no es «otra cosa» que el caso de uso: es la explicitación de una capacidad que el paso ya contiene. Derivar es descubrir y descomponer en partes atómicas sin cambiar la esencia; transformar sugiere convertir algo en otra cosa de distinta naturaleza (FND_06). Mezclar niveles en un mismo texto (pasos que contienen SQL, clases o comandos) rompe la responsabilidad única de cada nivel.

Reglas de derivación en ehangor:

1. Un paso de un flujo en el que **el sistema** actúa puede contener cero, una o varias obligaciones; cada FR conserva la trazabilidad al caso de uso y al paso. Un paso cuyo contenido ya fija otra autoridad no origina un FR: «El sistema termina con código `0`. La cola no cambia.» (UC-15, paso 5) repite el código de SUP-F02 y una garantía del caso de uso ([FR, §5.7](../../requirements/functional-requirements.md#57-casos-de-cualificación-añadidos)).
2. El FR no inventa capacidades que ningún paso o regla contenga («FR-99: integrarse con…» sin origen es un error).
3. Un FR con varias acciones se divide.
4. El texto de un FR no repite a mano el paso: el catálogo se genera desde las especificaciones ([requisitos funcionales](../../requirements/functional-requirements.md)), para que no haya copias divergentes.

**Dirección.** ehangor no es *greenfield*: hay código y pruebas. La reconciliación es en dos sentidos: descendente (objetivo → BReq → UC → FR → implementación → evidencia) y ascendente (evidencia → implementación → FR → UC → BReq). Ambos están en [trazabilidad](../../requirements/traceability.md).

## 6. Identificadores

| Artefacto | Formato | Regla |
|---|---|---|
| Objetivo de negocio | `OBJ-NN` | Candidato hasta que el Responsable lo apruebe |
| Requisito de negocio | `BReq-NN` | Idem |
| Regla de negocio | `BR-NN` | Existente; no se renumera; una regla retirada conserva su identificador. Hoy una regla que cambia de significado también lo conserva (BR-07, BR-08, BR-09); el tratamiento futuro es una decisión pendiente ([modelo de productos, §27.2](../methodology/work-product-model.md#272-identidad-de-una-regla-de-negocio-cuando-cambia-su-significado)) |
| Caso de uso | `UC-NN` | Existente; los retirados (UC-12, UC-13) conservan su identificador |
| Flujo | `UC-NN A<n>`, `UC-NN E<n>` | Existente, con estado `[estado: …]` |
| Requisito funcional | `FR-NN.S` | `NN` es el caso de uso; `S`, el paso del flujo básico en el que el sistema actúa. Se genera y depende de la posición: queda como **identificador histórico** cuando la atomización asigne identificadores independientes de la posición ([FR, §6](../../requirements/functional-requirements.md#6-identidad-de-los-requisitos-111)); el formato del nuevo es una decisión pendiente con alternativas ([FR, §6.2](../../requirements/functional-requirements.md#62-decisión-pendiente-formato-del-identificador-canónico)) |
| Suplementario | `SUP-<categoría>NN` | Existente; categorías FURPS+ |

Ningún identificador existente se renumera en la transición a ehangor.

## 7. Requisito, solicitud y requerimiento de subsanación

La referencia distingue el **requisito** (concepto de análisis) de la **solicitud** (petición que entra al proyecto) y del **requerimiento de subsanación** (respuesta formal que pide completar una solicitud incompleta, FND_08). En ehangor:

- La *solicitud* se llama **solicitud de cambio** para no chocar con el vocabulario del producto, donde «petición» y «solicitud externa» son conceptos del dominio (BR-46, BR-48). Las solicitudes de cambio actuales son las instrucciones operativas del Responsable y los hallazgos registrados.
- Una solicitud no produce necesariamente un requisito, y un requisito puede responder a varias solicitudes. El registro de solicitudes y hallazgos está en [trazabilidad, §6](../../requirements/traceability.md#6-solicitudes-de-cambio-y-hallazgos).
