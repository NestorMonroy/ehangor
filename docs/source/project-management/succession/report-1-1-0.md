# Informe de la instrucción 1.1.0

- **Responsabilidad:** informe cuantitativo, de cumplimiento y de aplicabilidad de la instrucción ehangor 1.1.0 (§76 a §78), respuestas a sus preguntas (§79) y estado de cierre (§80), con su evidencia.
- **Estado:** escrito el 2026-11-27 en la rama `instruction-1-1-0`; el §6 registra la publicación en `195d6fe` y su verificación desde un clon limpio.
- **Instrucción:** «Reconciliación y cualificación de fundamentos», sucesora de la 1.0.0. La arquitectura técnica futura queda fuera de su alcance.
- **Naturaleza:** registro histórico de una ejecución. Sus cifras valen para su fecha; el estado vigente está en las autoridades que cita. En la 1.1.1 solo se actualizó el destino de los enlaces a la matriz de cumplimiento, que cambió de ruta.

## 1. Informe cuantitativo (§76)

Cifras calculadas sobre poblaciones reales. «Examinada» significa leída o ejecutada; «cualificada», con un veredicto o una clasificación fundamentada; `NOT_AVAILABLE`, sin una métrica fundamentada.

| Elemento | Población total | Examinada | Cualificada | Pendiente | Fuente |
|---|---|---|---|---|---|
| Obligaciones de la 1.0.0 | 32 ámbitos (97 secciones) | 32 | 32 | 7 (6 `PARTIAL`, 1 `NONCOMPLIANT`) | [Cumplimiento](../compliance-matrix.md) |
| Documentos de la base cognitiva de Kaupamex | 224 | 14 (12 completos, 2 muestreados) | 224 clasificados por subdirectorio | 210 sin leer | [Análisis, §7](../../knowledge-base/research/kaupamex-analysis.md#7-referencia-y-cobertura-110) |
| Fundamentos | 11 (FND_00 a FND_10) | 11 | 11 | 0 | Ídem, §10 |
| Normas y estándares (`normativa/`) | 54 | 10 | 10 | 44 | Ídem, §7 y §8 |
| Plantillas | 16 | 3 | 3 | 13 | Ídem, §9 |
| Ejemplos reales de requisitos | 597 | 6 | 6 | `NOT_AVAILABLE` (no se pretende examinarlos todos) | Ídem, §9 |
| Técnicas (BABOK, capítulo 10) | 50 | 13 | 13 clasificadas | 37 | [Integración de marcos, §6 y §7](../../knowledge-base/methodology/framework-integration.md#6-clasificación-de-las-prácticas-100-18) |
| Procedimientos de Kaupamex | 12 | 0 (solo nombres) | 0 | 12 | Matriz de aplicabilidad, fila 15 |
| Mecanismos de Thyrox | 68 `check_*` de `src/verify/` y 2 de infraestructura (`paths/reach.py`, `install.sh`) | 16 leídos (15 de los 16 de prioridad, porque uno no existe en el commit, y `check_consumer_anchor.py`), de los cuales 13 son `check_*`; 2 de infraestructura; 6 suites ejecutadas | 16 clasificados | 55 `check_*` sin leer | [Análisis de Thyrox](../../knowledge-base/research/thyrox-analysis.md) |
| Verificadores propios | 10 | 10 | 10 (contrato de salida medido) | 1 incompatibilidad de terceros (`lint-imports`, H-22) | [Modelo de verificación](../../quality/verification-model.md) |
| Productos de trabajo | 29 | 29 | 29 con contrato | 4 (1 inexistente, 3 parciales) | [Modelo de productos](../../knowledge-base/methodology/work-product-model.md) |
| Relaciones semánticas | 12 (instrucción) | 12 | 12 reconciliadas | 1 (`refines`, diferida) | [Relaciones, §4](../../knowledge-base/traceability/semantic-relations.md#4-reconciliación-con-las-relaciones-de-la-instrucción-110) |
| Modelos de análisis | 6 documentos de `analysis/` | 6 por su estado | `NOT_AVAILABLE` (sin cualificación semántica en la 1.1.0) | 4 brechas (G-01 a G-04) | Modelo de productos, §2 |
| Requisitos | 305 (41 UC, 55 BR, 76 SUP, 133 FR) | 305 de forma estructural (verificador); 12 FR de forma semántica | 12 FR (2 cumplen todos los criterios) | 121 FR sin cualificar semánticamente | [FR, §4](../../requirements/functional-requirements.md#4-cualificación-preliminar-110) |
| Investigaciones | 4 (LibVLCSharp, vlc-android, `kaupamex-docs`, Thyrox) | 4 | 4 con clasificación del conocimiento | Experimentos dinámicos de las dos de Android | Base de conocimiento, `research/` |
| Pendientes | 17 | 17 | 17 con registro canónico | 15 (2 resueltos: H-17, H-18) | [Plan de continuidad, §8](../continuity-plan.md#8-pendientes-reconciliados-110-66) |

**Verificación:** 665 pruebas satisfactorias de 680 recogidas (15 deseleccionadas: 10 `windows`, 5 `network`), con código 0; 7 de 7 gates satisfactorios.

## 2. Informe de cumplimiento (§77)

| Estado | Ámbitos tras la 1.1.0 |
|---|---|
| `SATISFIED` | 25 |
| `PARTIAL` | 6: preservación funcional (Windows), fundamentos de Kaupamex (cobertura), modelos de análisis (G-01 a G-04), trazabilidad (`VERIFIES`), FFmpeg (equivalencia en Windows), condiciones de cierre (Windows) |
| `PENDING` | 0 |
| `DEFERRED` | 0 |
| `NOT_VERIFIED` | 0 |
| `NONCOMPLIANT` | 1: derivación de FR (§33 de la 1.0.0) |
| `NOT_APPLICABLE` | 0 |

**Continuidad prioritaria:** la derivación de FR, los modelos de estados y la trazabilidad de pruebas.

## 3. Informe de aplicabilidad (§78)

| Clasificación | Elementos | Cualificados |
|---|---|---|
| `REUSE` | 3 | 1 (sistema documental) |
| `INTEGRATE` | 0 | — |
| `ADAPT` | 13 | 1 (control de duplicados) |
| `PRESERVE` | 3 | 3 |
| `SUPERSEDE` | 0 | — |
| `DEFER` | 10 | 0 |
| `NOT_APPLICABLE` | 6 | — |
| `NOT_EVALUATED` | 4 | — |

Las clasificaciones son **preliminares** salvo las cinco cualificadas ([matriz](../../knowledge-base/research/applicability-matrix.md#4-resumen)).

## 4. Respuestas (§79)

1. **Estado inicial real:** `/tmp/ehangor`, remoto `NestorMonroy/ehangor`; HEAD, `main` y `origin/main` en `050afa5abbe77335b3bfa9c150f306782fbbbba3`; rama actual `analyze-libvlcsharp-android` en el mismo commit; sin commits posteriores, sin stashes, sin cambios preparados; hooks `commit-msg` y `pre-push` instalados en `.git/hooks`.
2. **Trabajo sin publicar:** dos documentos de investigación sin seguimiento (LibVLCSharp y vlc-android) y dos modificaciones (índice de la base de conocimiento e inventario de referencias), en esa rama.
3. **Investigaciones preservadas:** las dos de Android 17, cualificadas (§8 de la instrucción) con dos afirmaciones de ausencia corregidas (H-13), publicadas e integradas en `main` (`bb96157`).
4. **Obligaciones de la 1.0.0 pendientes:** la derivación semántica de FR (`NONCOMPLIANT`).
5. **Con cumplimiento parcial:** las seis del §2.
6. **Áreas de Kaupamex analizadas:** base cognitiva (inventario completo; fundamentos completos), normativa (estructura, principios y plantillas muestreados), requisitos (ejemplos reales), gestión (lecciones por su título) y la configuración documental.
7. **Documentos efectivamente inspeccionados:** 19 leídos completos y 14 muestreados de 6 907, más 51 títulos de lecciones ([análisis, §7](../../knowledge-base/research/kaupamex-analysis.md#7-referencia-y-cobertura-110)).
8. **Normas y estándares aplicables:** la separación de fundamentos, principios, estándares, procedimientos y restricciones (como referencia para un área normativa, diferida a la 1.2.0) y la regla «el principio prevalece sobre el estándar». No se adoptan políticas del dominio de Kaupamex.
9. **Plantillas reutilizables:** ninguna como plantilla suelta: sus productos se apartan de ellas sin que nada lo detecte (F-18). ehangor fija la estructura con su verificador.
10. **Inconsistencias en los ejemplos reales:** reglas que son decisiones de diseño (BR-013, BR-014), un BReq compuesto con un endpoint, una práctica del proyecto como RNF, un FR con seis validaciones y dos pasos, y un UC que no sigue su plantilla (F-17 a F-20).
11. **Fundamentos que deben adaptarse:** FND_01, 02, 04 a 10 (ya adaptados en la 1.0.0, con las contradicciones nuevas F-15 y F-16 resueltas a favor de «derivación» y de los objetivos fuera de la jerarquía).
12. **Fuentes no consultadas:** RUP, especificación de UML, Kruchten 4+1 y Rozanski y Woods (no disponibles); BPM CBOK y BPMN solo por la síntesis de la referencia.
13. **Mecanismos de Thyrox inspeccionados:** los 16 de prioridad (uno inexistente en el commit), `paths/reach.py`, `install.sh` y `check_consumer_anchor.py`.
14. **Consumibles mediante interfaz existente:** técnicamente, `check_identifier_language.py` (parametrizado por consumidor) y `commit_identity.py`; ninguno se integra hasta decidir si Thyrox será dependencia de verificación.
15. **Con dependencias de Kaupamex:** `check_rst_convenciones.py`, `check-ids-duplicados.sh`, `check_premise_drift.py`, y en menor grado los gates RST (raíz `source/`).
16. **Mecanismos propios que se preservan:** `run_checks.py`, `check_requirements_model.py`, los hooks, `check_commit_message.py`, `real_environment_guard.py` y la comparación de las tablas generadas.
17. **Productos de trabajo:** los 29 del [modelo](../../knowledge-base/methodology/work-product-model.md#2-población-reconciliada), de los cuales 28 existen (3 parciales) y 1 no se crea (requisito de stakeholder), más los 10 productos metodológicos.
18. **Relación semántica:** con el catálogo de [relaciones](../../knowledge-base/traceability/semantic-relations.md); `triggers` y `supports` se expresan con relaciones existentes, `conflicts_with` es un hallazgo y `refines` se difiere.
19. **Hallazgo frente a obligación funcional:** un hallazgo es conocimiento; solo se convierte en obligación a través del catálogo y la aprobación del artefacto correspondiente ([investigación externa, §1](../../knowledge-base/methodology/external-research.md#1-principio)).
20. **Afirmaciones de ausencia:** con población esperada, encontrada y examinada, exclusiones, patrones, resultados, código de salida y alcance del veredicto; sin truncar ([investigación externa, §5](../../knowledge-base/methodology/external-research.md#5-afirmaciones-de-ausencia)).
21. **Derivación posterior de FR:** con el procedimiento de cobertura semántica y los 12 criterios ([FR, §4.2 y §4.3](../../requirements/functional-requirements.md#4-cualificación-preliminar-110)).
22. **Limitaciones de los FR actuales:** de paso y no atómicos, con condiciones de calidad, términos vagos, identificadores inestables, una regla léxica de sujeto y sin cubrir 396 de 437 flujos (H-20).
23. **Condiciones para migrar a RST:** lector RST del verificador con poblaciones idénticas, detector de huérfanos y tabla de anclas; y, para retirar originales, identificadores, estados, relaciones, criterios y referencias preservados con las siete verificaciones y el clon limpio ([estrategia, §5](../../engineering/documentation-strategy.md#5-condiciones-para-migrar-y-para-retirar-originales)).
24. **Verificadores que requieren adaptación:** `check_requirements_model.py` (lector RST); la función de anclas de `conf.py`.
25. **Lecciones convertibles en controles:** códigos de salida conservados, población vacía, identificadores duplicados, gate que nadie corre y referencias rotas tras reorganizar; las de interpretación quedan como procedimientos ([verificación, §6](../../quality/verification-model.md#6-lecciones-aprendidas-y-controles)).
26. **Estado real de FFmpeg:** sin binarios, sin `vendor/`, sin Git LFS; resolución reproducible por manifiesto y script; pendientes la adecuación comercial, Windows y la firma ([registro, §4](../../engineering/dependency-register.md#4-estado-de-ffmpeg-110)).
27. **Pendientes que atender primero:** la decisión sobre Thyrox (desbloquea la 1.2.0) y las aprobaciones PR-06 y PR-07 (desbloquean la 1.4.0).
28. **Decisiones que requieren aprobación humana:** las cinco del [plan de continuidad, §8](../continuity-plan.md#8-pendientes-reconciliados-110-66).
29. **Propuesta para la siguiente fase:** la 1.2.0, empezando por la decisión sobre Thyrox, sin tocar el producto; no se ha iniciado.
30. **Pruebas y gates que respaldan el resultado:** 665 pruebas satisfactorias, 7 gates; 8 pruebas negativas nuevas con controles de anulación; la verificación del `pre-push` en cada publicación.
31. **HEAD publicado:** ver el §6.
32. **¿E3 sin iniciar?** Sí.
33. **¿Arquitectura técnica futura fuera del alcance?** Sí: no se seleccionó ningún framework, motor de reproducción ni dependencia, y LibVLC y LibVLCSharp no se adoptan.

## 5. Estado de cierre (§80)

Estados reales, no los objetivos de la instrucción:

```yaml
product:
  name: ehangor
  repository: NestorMonroy/ehangor
reconciliation:
  operational_instruction_1_0_0: RECONCILED      # 32 ámbitos clasificados
  historical_obligations: CLASSIFIED
  existing_research: PRESERVED                   # publicada e integrada
  existing_authorities: PRESERVED
knowledge:
  kaupamex_reference: PARTIALLY_QUALIFIED        # 5,4 % de la base leída completa
  methodology_foundations: RECONCILED
  external_research_methodology: ESTABLISHED     # propuesta aplicada a 2 casos; no cualificada por uso repetido
  work_product_model: ESTABLISHED
  semantic_relationships: RECONCILED             # refines diferida
  applicability_matrix: ESTABLISHED              # clasificaciones preliminares
provider:
  thyrox_mechanisms: EVALUATED                   # 13 de 68 check_* leídos, más 3 mecanismos de otro nombre
  consumer_applicability: ASSESSED               # pendiente la decisión de dependencia
  runtime_dependency: NOT_INTRODUCED
documentation:
  current_authorities: PRESERVED
  rst_transition_strategy: ESTABLISHED           # propuesta; pendiente de aprobación
  mass_conversion: NOT_STARTED
requirements:
  existing_identifiers: PRESERVED
  approval_states: PRESERVED
  semantic_derivation_method: PROPOSED           # aplicado a una muestra de 12 FR
  mass_reconciliation: NOT_STARTED
dependencies:
  ffmpeg_transition: RECONCILED
  unresolved_conditions: DOCUMENTED
architecture:
  existing_architecture: PRESERVED
  future_architecture: DEFERRED
development:
  e3: NOT_STARTED
  mobile_implementation: NOT_STARTED
  windows_final_campaign: NOT_STARTED
quality:
  verification_contracts: EVALUATED
  final_checks: VERIFIED                         # §6
  evidence: PRESERVED
publication:
  authorized_changes: PUBLISHED                  # §6
  working_tree: CLEAN                            # §6
  continuation: DOCUMENTED
```

Dos estados difieren del objetivo de la instrucción: `kaupamex_reference` es `PARTIALLY_QUALIFIED` (no `QUALIFIED`) porque solo se leyó completo el 5,4 % de su base cognitiva, y `semantic_derivation_method` es `PROPOSED` (no `QUALIFIED`) porque solo se aplicó a una muestra.

## 6. Publicación y clon limpio

**Publicación (2026-11-27).** Dos ramas, una por tarea, integradas en `main` con `--ff-only` y publicadas con `git push`, sin `--force` ni `--no-verify`. El hook `pre-push` ejecutó las siete verificaciones antes de cada publicación.

| Rama | Commits | Integración en `main` |
|---|---|---|
| `analyze-libvlcsharp-android` | `18a2de0` (preservación), `bb96157` (cualificación) | `050afa5` → `bb96157` |
| `instruction-1-1-0` | `80dd76f` (rechazo del verificador), `a33b961` (duplicados), `d0e4e4f` (metodología), `195d6fe` (reconciliación) | `bb96157` → `195d6fe` |

Después de `git fetch`:

| Referencia | SHA |
|---|---|
| HEAD local | `195d6feadf5c445ef22b40c2f9a64f130cd12886` |
| `main` local | `195d6feadf5c445ef22b40c2f9a64f130cd12886` |
| `origin/main` y `refs/heads/main` remoto (`git ls-remote`) | `195d6feadf5c445ef22b40c2f9a64f130cd12886` |
| Árbol de trabajo | Limpio |

Los seis commits tienen la autoría y el registro configurados para el proyecto y ningún remolque. Este §6 se publica en el commit siguiente, que solo lo añade.

**Clon limpio** (directorio nuevo y entorno virtual nuevo, sin acceso al clon de trabajo):

| Comprobación | Resultado |
|---|---|
| Obtención | `git clone` de GitHub en `195d6fe`; 410 archivos versionados; sin `.gitattributes` |
| Dependencias | `uv sync`: código 0 |
| Identidad | `ehangor --version` → `ehangor 0.1.0` |
| Hooks | `install` y `check`: código 0 |
| Verificaciones sin la build de ffmpeg | Las siete satisfactorias; 663 pruebas satisfactorias y 2 omitidas, porque necesitan la build gestionada, que un clon no trae |
| ffmpeg | `scripts.acquire_ffmpeg` descargó la build de su URL fechada y la verificó; la segunda ejecución la encontró «already present and verified»; el árbol siguió limpio |
| Verificaciones con la build | Las siete satisfactorias; **665 pruebas satisfactorias**, 15 deseleccionadas |
| Dependencia accidental | Ninguna referencia en el árbol a los clones locales de las referencias; la única ruta local es la descripción del directorio de trabajo en la respuesta 1 |

**Limitación:** las salidas completas de estas ejecuciones no se versionan; este informe recoge sus códigos de salida y sus resultados, y se reproducen repitiendo los comandos indicados. La evidencia que sí se versiona es la de las [búsquedas de ausencia](../../quality/experiments/android-17-absence-searches.md).
