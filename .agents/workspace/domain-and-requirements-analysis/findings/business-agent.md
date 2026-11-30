# Hallazgos — Analysis Agent `business` (ehangor 1.4.0; §43–§52, §56, §58–§74)

Worktree: /tmp/w140-business, rama ws/business desde
analysis/product-vision-and-domain (`0f844b6`). Etiquetas: **[H]** hecho
verificado (ruta/línea/comando), **[D]** declarado por una autoridad,
**[I]** inferencia (de qué), **[Hip]** hipótesis, **[P]** propuesta.

## 0. Estado

- [x] Contexto común y de análisis leídos; worktree creado; hook activo.
- [x] Lectura: mis 7 autoridades, visión 2.0, interesados y necesidades,
  análisis estratégico, current-state, references, plantuml, §43–§74 de
  la instrucción.
- [x] Objetivos y valor · [x] modelo de negocio · [x] contexto y actores ·
  [x] procesos · [x] capacidades · [x] hoja de ruta · [x] gates (7/7 en
  verde sobre `8047b13`, árbol limpio). COMPLETO.

## 1. Restricción mecánica descubierta (importante para todos)

[H] `tools/requirements/requirements_sources.py:492` (`relation_rows`) lee
de `analysis/processes.rst` y `analysis/capabilities.rst` **toda fila de
cualquier tabla** cuya primera celda cumpla `P\d+$` o `C\d+$`, y toma los
UC citados en el resto de celdas (rangos «UC-NN a UC-MM» incluidos). Con
eso `check_requirements_model` genera la matriz descendente publicada en
`requirements/traceability.rst` (autoridad de `requirements`) y exige que
cada UC tenga al menos un proceso y una capacidad. Las filas con la misma
clave se sobrescriben (gana la última).

Consecuencia aplicada: conservo **exactamente** los conjuntos de UC por
P1–P6 y C01–C18 (línea base en /tmp/biz-work/rel-before.txt); las tablas
secundarias usan primeras celdas que no cumplen el patrón (p. ej. `P5.1`,
`C16.1`, «C01 Obtención…»); los candidatos nuevos no citan UC en la tabla
de catálogo. Así la matriz generada no cambia y `requirements` no tiene que
regenerarla por mi trabajo.

Línea base (UC por fila):
```
P1 UC-02 UC-03 UC-04 UC-15 UC-24 UC-25 UC-26
P2 UC-05 UC-07 UC-08 UC-09 UC-10 UC-14 UC-21 UC-28 UC-29 UC-30 UC-31
P3 UC-06 UC-11 UC-17 UC-22 UC-23
P4 UC-01 UC-16 UC-18 UC-19 UC-20 UC-27 UC-32
P5 UC-33..UC-40 UC-42 UC-43
P6 UC-41
C01 UC-02 03 04 15 | C02 UC-02 03 24 | C03 UC-05 07 08 09 10 | C04 UC-25
C05 UC-06 23 26 | C06 UC-18 20 | C07 UC-11 14 17 21 28 | C08 UC-19
C09 — | C10 — | C11 UC-01 16 | C12 UC-20 22 23 | C13 UC-01 27
C14 UC-29 30 31 | C15 UC-32 | C16 UC-33..39 42 43 | C17 UC-40 | C18 UC-41
```

## 2. Progreso (commits en ws/business)

Ver §5 (lista final de commits).

## 3. ENTREGA A OTROS AGENTES — procesos (final)

Identificadores conservados; conjuntos de UC sin cambios (matriz generada
intacta). Subprocesos con id `P5.n` (no cumplen `P\d+$`: no alteran la
matriz). Autoridad: doc/analysis/processes.rst §1, §2.

| Id | Proceso | Nivel | NEED | OBJ | Capacidades | UC (catálogo) |
|---|---|---|---|---|---|---|
| P1 | Obtener contenidos | negocio + usuario + comportamiento | NEED-01, NEED-11 | OBJ-01 | C01, C02, C04, C05 | UC-02,03,04,15,24,25,26 |
| P2 | Operar la cola sin vigilarla | usuario + comportamiento (sirve a P1) | NEED-01 | OBJ-01 | C03, C07, C14 | UC-05,07,08,09,10,14,21,28,29,30,31 |
| P3 | Conservar y recuperar el trabajo | negocio + usuario + comportamiento | NEED-02 | OBJ-01 | C05, C07, C12 | UC-06,11,17,22,23 |
| P4 | Preparar y mantener el entorno | habilitador (usuario + comportamiento) | NEED-03, NEED-10 | OBJ-02 | C06, C08, C11, C13, C15 | UC-01,16,18,19,20,27,32 |
| P5 | Procesar y organizar resultados | negocio (valor hipotético U-01..U-03) | NEED-04..NEED-07 | OBJ-05 | C16, C17, C09 | UC-33..40, cand. UC-42, UC-43 |
| P5.1 | Generar información derivada | subproceso | NEED-05, NEED-07 | OBJ-05 | C16 | UC-33..39, cand. 42, 43 |
| P5.2 | Organizar y localizar | subproceso | NEED-04 | OBJ-05 | C17, C04 | UC-40 (+UC-25 en P1) |
| P5.3 | Consultar y reproducir | subproceso candidato (H8) | sin NEED propia [P: NEED-06?] | OBJ-05 | C19 (candidata) | UC-25 A7 |
| P6 | Acceder comercialmente | negocio | NEED-09 | OBJ-04 | C18 | UC-41 (cand.) |

Escenarios de análisis ES-01..ES-08 (processes.rst §5): NO son UC.
Ids `ES-nn` elegidos para no chocar con los escenarios de organización
E1–E9 de references.md / stakeholders-and-needs §8.

Corrección aplicada: estado de UC-20 y UC-23 «parcial» en P3/P4 (C-7).

## 4. ENTREGA A OTROS AGENTES — capacidades (final)

Autoridad: doc/analysis/capabilities.rst (§1 catálogo, §2 estado, §3
contrato, §4 jerarquía). UC por fila sin cambios (C19 sin UC). Estados:
Apr = aprobada (UC aceptados), Cand = candidata; Impl/Parc/No;
verificación solo Linux.

| Id | Capacidad | NEED | OBJ | Proceso | Aprob. | Impl. | Horizonte |
|---|---|---|---|---|---|---|---|
| C01 | Obtención multimedia | NEED-01 | OBJ-01 | P1 | Apr | Parc | H1 |
| C02 | Información complementaria | NEED-01, NEED-05 | OBJ-01 | P1 | Apr | No | H1 |
| C03 | Administración de trabajos | NEED-01 | OBJ-01 | P2 | Apr | Impl (básicos) | H1 |
| C04 | Administración de resultados | NEED-04 | OBJ-01, OBJ-05 | P1, P5.2 | Apr | Parc (UC-25) | H1 |
| C05 | Recuperación e integridad | NEED-02 | OBJ-01 | P1, P3 | Apr | Parc (UC-06 defecto R-25; UC-23 parc.) | H1 |
| C06 | Configuración | NEED-03 | OBJ-02 | P4 | Apr | Parc (UC-20) | H1 |
| C07 | Operación desatendida | NEED-01, NEED-02 | OBJ-01 | P2, P3 | Apr | No | H1 |
| C08 | Acceso autorizado | NEED-11 | OBJ-01 | P4 | Apr condicionada (D-1, D-7) | No | H1 |
| C09 | Administración de recursos (transversal) | NEED-07, NEED-01 | OBJ-01, OBJ-05 | P5 | Apr en parte | Parc (SUP-P01..03) | H1 (+H5) |
| C10 | Automatización e interoperabilidad (transversal) | NEED-08 (P-E hip.) | OBJ-03 | P1, P2 | Apr | No | H1 |
| C11 | Diagnóstico | NEED-03 | OBJ-02 | P4 | Apr | Parc (UC-01) | H1 |
| C12 | Portabilidad de la información | NEED-02, NEED-07 | OBJ-01 | P3 | Apr | Parc (UC-23) | H1 |
| C13 | Dependencias | NEED-03, NEED-10 | OBJ-02 | P4 | Apr | Parc | H1 |
| C14 | Modificación y suscripciones | NEED-01 | OBJ-01 | P2 | Apr (2.6.0) | No | H1 (U13,U14) |
| C15 | Actualización de la aplicación | NEED-10, NEED-03 | OBJ-02 | P4 | Apr (2.6.0) | No | H1 (U16) |
| C16 | Procesamiento (subcap. C16.1..C16.8) | NEED-05, NEED-07 (NEED-06 hip.) | OBJ-05 | P5.1 | Apr (objetivo + flujo básico); UC-42/43 cand. | No | H5, H6 |
| C17 | Organización | NEED-04 (NEED-06 hip.) | OBJ-05 | P5.2 | Apr (colecciones); modelo general sin decidir | No | H7 |
| C18 | Acceso comercial | NEED-09 | OBJ-04 | P6 | Cand (UC-41) | No | H9 |
| C19 | Reproducción y consulta integradas (NUEVA, candidata) | sin NEED propia [P: NEED-06/NEED-04] | OBJ-05 si se aprueba | P5.3 | Cand | No | H8 |

Subcapacidades de C16 (ids `C16.n`, no alteran la matriz): C16.1
Transcripción UC-33 (H5); C16.2 Traducción UC-34 (H6); C16.3 Resumen
UC-35 (H6); C16.4 Subtitulado UC-36 (H5); C16.5 Voz UC-37, UC-43 cand.
(H6); C16.6 Doblaje UC-38 (H6, compuesta); C16.7 Administración de
modelos UC-39 (H5, habilitadora); C16.8 Proyectos UC-42 cand. (H6).

Nota para `requirements`: la tabla de relaciones de stakeholders §6 es
coherente con esto salvo: NEED-04 → añadir C04 ya estaba; NEED-07 →
C09, C16 (y C12 por permanencia: propuesta); NEED-01 → C01, C03, C07
(+C14, C02: propuesta); NEED-10 → C13, C15 ok; NEED-11 → C08 ok.

## 5. Commits (ws/business, desde 0f844b6) y verificación

```
c410deb Qualify business objectives and value proposal
9441885 Separate pending commercial decisions by authority
3e050d4 Fix a section underline in the business model   (warning -W de 9441885)
66018fc Reconcile system context, scope and actors       (+1 .puml/.svg, disposición)
62dd5c0 Give each business process its contract          (+2 .puml/.svg, disposición)
a6f6eca Qualify capabilities by state, contract, horizon
eb856c5 Correct the states of the resource requirements
e48d452 Relate the roadmap to vision and capabilities
8047b13 Regenerate the document disposition view
```
[H] `run_checks` sobre `8047b13` con árbol limpio: format, lint, types,
architecture, requirements (check_requirements_model OK; check_compliance
689/689 OK), docs (links 0 rotos; disposición 311 filas, 0 problemas;
check_diagrams 22 fuentes, 0 problemas; sphinx -E -W 0), tests (1185
pasan, 2 omitidas, 16 deseleccionadas). Todos PASSED.
Nota: 9441885 por sí solo no pasaría `sphinx -W` (subrayado corto); lo
corrige 3e050d4. No se reescribió la historia.

**Conflictos previsibles en la integración:** `doc/engineering/
document-disposition.csv` (añado 6 filas: analysis/diagrams/
{system-context-overview,processes-obtain-content,processes-recover-work}
.{puml,svg}, insertadas en orden sin tocar otras filas) y la vista
generada `document-disposition.rst` (recuentos de enlaces): tras fusionar,
regenerar con `document_disposition --output`.

## 6. Poblaciones antes → después

| Población | Antes (0f844b6) | Después (8047b13) |
|---|---|---|
| Objetivos (OBJ) | 5 candidatos | 5 candidatos (ninguno nuevo; enunciado de OBJ-05 añade «organizar») |
| Procesos (P) | 6 | 6 + 3 subprocesos de P5 (P5.1–P5.3; P5.3 candidato) |
| Escenarios de análisis | 0 | 8 (ES-01..ES-08; no son UC) |
| Capacidades (C) | 18 | 19 (+C19 candidata) + 8 subcapacidades de C16 (C16.1–C16.8) |
| Actores del producto | 7 | 7 (sin cambios; reclasificados) |
| Actores del proyecto | 3 | 3 |
| Entidades externas del contexto | 11 | 12 (se añaden fuentes de modelos, proveedor del Usuario, canales, red de publicidad; se agrupan yt-dlp/ffmpeg/deno como componentes externos y SO+sistema de archivos como equipo del Usuario) |
| Bloques Mermaid en mis documentos | 2 | 0 (3 diagramas PlantUML nuevos) |
| Matriz descendente UC→P/C | — | idéntica (verificada con /tmp/biz-work/rel.py) |

## 7. Propuestas para el coordinador (autoridades ajenas; NO aplicadas)

1. **stakeholders-and-needs §6** — NEED-07 relacionada solo con OBJ-05,
   pero C09 (recursos de la obtención, H1) sirve a OBJ-01: relacionar
   NEED-07 también con OBJ-01 o aprobar un objetivo de calidad propio
   (control de recursos, privacidad, permanencia). Capacidades: NEED-01 +C02,
   C14; NEED-02 +C12; NEED-07 +C12 (permanencia). [I del contrato de cada
   capacidad, capabilities.rst §3]
2. **vision §12** — fila «Control de recursos → OBJ-05»: añadir OBJ-01
   (misma razón).
3. **vision §13.3** — la fila «UC-41 pendiente de reconciliación en la hoja
   de ruta» queda RESUELTA en `e48d452` (C-6).
4. **vision §8 / principio 1** — C19 (reproducción) se registró candidata
   sin necesidad propia: el Responsable debe decidir si existe una necesidad
   (¿NEED-06? ¿NEED-04?) o si la reproducción sale de la dirección.
5. **stakeholders §2** — el servicio de SponsorBlock no tiene interesado:
   valorar si su comunidad entra en SH-06.
6. **use-case-model §1** (autoridad no asignada en la tabla de propiedad;
   ¿coordinador o `requirements`?) — la descripción del actor User fija la
   CLI y Windows 10/11 x64; con ADR-0032 debería describir al actor sin
   interfaz ni plataforma. «Fuentes de modelos» y «proveedor elegido por el
   Usuario» aparecen en precondiciones de UC-33..39 sin ser actores.
7. **strategy-analysis §4** — fila «El Usuario obtiene información derivada»
   cita «administración de recursos de procesamiento»: hoy no existe como
   capacidad separada; la cubren C09 + C16.7 (y SUP-P10 propuesto).
8. **Para `requirements`:** decidir si SUP-P10 amplía C09 o pertenece a
   C16.7; ES-02 (aplicar una operación a un conjunto) no tiene UC: pregunta
   abierta, no UC nuevo; BReq-07 justificado por OBJ-01 es más una
   restricción transversal (observación, sin cambio).
9. **Para `domain`:** ES-01/ES-04 dependen de identidad del contenido
   independiente del archivo y de procedencia que distinga subtítulos del
   sitio frente a transcripción propia; «fuente de modelos» y «proveedor de
   procesamiento» son entidades externas, no conceptos del dominio salvo
   que el modelo conceptual decida otra cosa. Uso «resultado esperado» para
   *outcome* (como strategy-analysis §2).

## 8. Contradicciones tratadas

- C-6 (UC-41 en la hoja de ruta) → corregida en product-roadmap §2 y §7.1.
- C-7 (UC-20/23/25 parciales) → corregida en capabilities §1 (C04, C05,
  C06, C12) y processes §1 (P3, P4).
- Nuevas, registradas en product-roadmap §7.1: periodo inicial de Windows
  propuesto para la primera entrega (§4) frente a C18/UC-41 en H9; C09 en
  H1 frente a recursos de procesamiento de H5; H2–H4 sin capacidades
  esenciales definidas; H8 sin capacidad (ahora C19).
- Encontrada y corregida (propia): objetivos y contexto agrupaban
  SUP-P04..P10 como «pendientes»; SUP-P05, P06, P09 están aceptados
  (`eb856c5`).

## 9. Limitaciones

- Ninguna necesidad está validada con usuarios: todo valor de OBJ-05, C16,
  C17, C19 es hipótesis; no se inventó ninguna cifra ni línea base.
- Las diferencias de contexto multiplataforma proceden de documentación
  externa ya registrada (R-31, R-33, §6 del modelo de negocio); ningún
  experimento propio en móviles.
- Las afirmaciones sobre alternativas (§2.1 del modelo de negocio) se
  limitan a lo ya registrado en visión §5, stakeholders §8 y análisis §16;
  no se investigó el mercado.
- No leí cada especificación de UC; los estados se toman del modelo de
  casos de uso (§4) y de current-state.md §2.2.
- Sin push (lo integra la coordinación).
