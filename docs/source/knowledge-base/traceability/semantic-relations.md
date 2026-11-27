# Relaciones semánticas

- **Responsabilidad:** definir las relaciones entre artefactos, su dirección, su cardinalidad y cómo se declaran y verifican en ehangor.
- **Estado:** vigente desde la instrucción ehangor 1.0.0 (§54); reconciliado con las relaciones de la instrucción 1.1.0 (§40) en el §4.
- **Procedencia:** FND_04 de `kaupamex-docs` (enlaces *influye*, *genera*, *deriva*, *implementa*, *verifica*, *satisface*), ampliado con las relaciones de la instrucción.

## 1. Catálogo

| Relación | Origen → destino | Significado | Cardinalidad | Dónde se declara en ehangor |
|---|---|---|---|---|
| `INFLUENCES` | BR → BReq; BR → objetivo | La regla condiciona lo que el negocio puede pretender, sin generarlo | N : N | [Requisitos de negocio](../../requirements/business-requirements.md), columna «Influido por» |
| `CONSTRAINS` | BR, SUP, ADR → UC, flujo, FR | La regla o la restricción limita un comportamiento | N : N | Especificación de cada UC, §«Reglas, requisitos y restricciones asociados»; columna «Usada en» del catálogo de BR |
| `JUSTIFIES` | Objetivo → BReq; BReq → UC | El artefacto superior explica por qué existe el inferior | N : N | [Requisitos de negocio](../../requirements/business-requirements.md) |
| `GENERATES` | BReq → UC; BR (desencadenador) → UC o flujo | El artefacto origina un comportamiento completo | 1 : N | [Clasificación de requisitos](../../requirements/requirements-classification.md) (BR desencadenadoras) y requisitos de negocio |
| `DERIVES_FROM` | FR → paso de UC; FR → BR (cálculo) | El FR explicita una capacidad contenida en su origen | N : 1 | [Requisitos funcionales](../../requirements/functional-requirements.md), generado |
| `SATISFIES` | UC → BReq; capacidad → objetivo | El comportamiento contribuye a cumplir el requisito superior | N : N | [Requisitos de negocio](../../requirements/business-requirements.md); [modelo de capacidades](../../analysis/capabilities.md) |
| `REALIZES` | Componente, contrato, código → UC, FR | El diseño o el código hace posible el comportamiento | N : N | [Diseño, Parte 3, §12](../../architecture/03-target-architecture-and-evolution.md#12-realización-de-los-26-casos-de-uso) (tabla `uc-realization`); estado `[estado: …]` de cada flujo |
| `VERIFIES` | Prueba → FR, flujo, criterio | La prueba comprueba el comportamiento | N : N | §«Escenarios de prueba» de cada UC; nombres de las pruebas |
| `EVIDENCES` | Experimento, resultado de campaña → decisión, flujo, riesgo | El registro aporta evidencia (con su fecha y su entorno) | N : N | [Experimentos](../../quality/index.md); [resultados de T42](../../project-management/t42-results.md) |
| `DEPENDS_ON` | UC → UC; unidad → unidad; decisión → decisión | Uno no puede completarse sin el otro | N : N | §«Dependencias» de cada UC; tabla `e3-dependencies` del [plan de E3](../../project-management/iteration-plan-e3.md) |
| `SUPERSEDES` | ADR, regla, flujo, decisión → su versión anterior | Sustituye a otro artefacto, que conserva su identificador | 1 : 1 | «Reemplaza» en los ADR; §4 del catálogo de BR (reglas retiradas); estado «Sustituida» de las decisiones |

## 2. Reglas de uso

1. La trazabilidad se **declara**; no se deduce de la ubicación de un archivo.
2. Toda relación nombra los dos extremos por su identificador estable.
3. Una relación no convierte un artefacto en otro: una regla que restringe un FR sigue siendo una regla.
4. `REALIZES` y `VERIFIES` no se confunden con `EVIDENCES`: un experimento aporta evidencia en una fecha y un entorno, pero no es la prueba automática que protege el comportamiento.
5. Una prueba en Linux verifica el comportamiento en Linux; no es evidencia de Windows, Android ni iOS.

## 3. Verificación automática

| Comprobación | Relación que protege | Mecanismo |
|---|---|---|
| Identificadores citados que existen en su artefacto canónico | Todas (extremo inexistente) | `scripts/check_requirements_model.py` |
| Cobertura de la realización y de la aplicabilidad por plataforma | `REALIZES` | Idem (tablas `uc-realization` y `platform-applicability`) |
| Cada flujo pendiente con una sola unidad, grafo sin ciclos | `DEPENDS_ON` (unidades) | Idem (tablas `e3-coverage` y `e3-dependencies`) |
| FR generados que coinciden con los pasos de los UC | `DERIVES_FROM` | Idem (catálogo de FR entre marcas) |
| Enlaces y anclas | Navegación entre extremos | Idem y la construcción de Sphinx con `-W` |

Lo que no se comprueba automáticamente se revisa al cambiar el artefacto, y se registra como limitación en la [trazabilidad](../../requirements/traceability.md#7-limitaciones).

## 4. Reconciliación con las relaciones de la instrucción 1.1.0

La instrucción 1.1.0 (§40) enumera doce relaciones. Se reconcilian con el catálogo del §1 **sin crear sinónimos**: donde una relación ya existe con otro nombre, se conserva el nombre existente.

| Relación de la instrucción | Equivalente en ehangor | Decisión | Fundamento |
|---|---|---|---|
| `influences` | `INFLUENCES` | Se conserva | Misma semántica |
| `justifies` | `JUSTIFIES` | Se conserva | Misma semántica |
| `constrains` | `CONSTRAINS` | Se conserva | Misma semántica |
| `triggers` | `GENERATES` (de una BR desencadenadora) | Se conserva `GENERATES` | Una BR desencadenadora origina un comportamiento completo; un evento del dominio que dispara un flujo se describe en el flujo, no como relación entre artefactos. Añadir `TRIGGERS` duplicaría `GENERATES` |
| `derives_from` | `DERIVES_FROM` | Se conserva | Misma semántica. **No** se usa para la transformación ni para la influencia ([jerarquía, §5](../foundations/requirements-hierarchy.md#5-derivar-no-transformar)) |
| `refines` | **No existe** | No se añade todavía | Ningún artefacto actual refina a otro del mismo nivel sin derivarlo: la atomización de FR (PR-05) es el primer caso posible. Se añadirá con su verificador cuando esa atomización produzca FR hijos de un FR de paso |
| `realizes` | `REALIZES` | Se conserva | Misma semántica |
| `verifies` | `VERIFIES` | Se conserva | Misma semántica; no se comprueba por prueba (H-07) |
| `supersedes` | `SUPERSEDES` | Se conserva | Misma semántica |
| `depends_on` | `DEPENDS_ON` | Se conserva | Misma semántica |
| `conflicts_with` | **No existe como relación** | Se registra como hallazgo, no como relación | Una contradicción entre artefactos (por ejemplo, BR-13 frente a D-16) es un defecto por resolver, no una relación estable. Se registra en el [registro de hallazgos](../../requirements/traceability.md#6-solicitudes-de-cambio-y-hallazgos) y desaparece al resolverse |
| `supports` | `SATISFIES` (contribución a un requisito superior) y `EVIDENCES` (aporte de evidencia) | Se conservan los dos | `supports` mezcla dos sentidos que ehangor ya separa: contribuir a un objetivo y aportar evidencia a una decisión |

**Reglas que añade la reconciliación:**

1. Derivación, transformación, influencia y realización no se confunden: solo `DERIVES_FROM` hace explícito lo implícito de su origen; `INFLUENCES` condiciona sin originar; `REALIZES` va del diseño o el código al requisito.
2. Ninguna relación es exclusivamente 1 : 1 salvo `SUPERSEDES`. Una obligación puede tener varios orígenes y un origen puede no producir ninguno.
3. Una referencia textual («ver UC-03») no es una relación verificada: lo es cuando aparece en el lugar de declaración del §1 y el verificador la comprueba.
