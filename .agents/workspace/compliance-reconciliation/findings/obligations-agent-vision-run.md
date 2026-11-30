# Hallazgos — agente obligations (1.4.0)

Worktree /tmp/w140-obligations, rama ws/obligations desde 261d966.
Autoridad propia: doc/project-management/compliance-matrix.rst.

## Hito 0 — arranque
- Worktree creado; hooks instalados (core.hooksPath=.githooks).
- Instrucción 1.4.0 leída completa (233 §, 5014 líneas).
- Modelo I130: 163 filas I130 + correspondencias §4.1 (contexto/criterio/reiterada).

## Hito 1 — contexto leído
- Hallazgos leídos: current-state, ffmpeg, markdown, plantuml, business, domain, requirements, references.
- Verificador: cada sección 1..N de cada instrucción debe tener fila o entrada en §4.1; población
  declarada en compliance-population (añadir 1.4.0 = 233).

## Hito 2 — plan de filas (borrador)
- Mapeo §1..§233 → filas I140 o correspondencia; criterios §206–§217, §231, §233 como
  «criterio que reitera»; contexto §1, §3–§5, §68, §75, §111, §142, §154, §197–§205.
- Filas anteriores a actualizar: I100-23/28/29/44 (→SATISFIED via criterios), I100-38/42/43/45
  (evidencia y pendiente), I100-46 (PENDING→PARTIAL), I100-49/50/66, I130-80/91/92/117, I121-94.
- Cambios autorizados nuevos previstos: AC-07 (Mermaid, sustitución), AC-08 (RST único y MyST,
  modificación), AC-09 (material de referencia fuera de doc/, modificación) — por confirmar filas.

## Hito 3 — línea base medida (261d966, árbol limpio, run_checks rc=0)
- product 569 (554/15 deselected); TOTAL 1180 (1164 passed, 16 deselected); ffmpeg 12 = 8/4.
- check_requirements_model: 43 UC, 41/396 flujos, 213 pasos, 133 FR, 137 criterios, 55 BR, 76 SUP, 28 D, 42 R.
- doc: 185 .rst, 0 .md, 0 mermaid, 32 .puml/.svg; third_party/ffmpeg solo SOURCE.md.
- Generador de filas: /tmp/ctx140/obl-gen/rows140.py (157 filas I140, 84 correspondencias).
- Hallazgo: colisión ADR-0039 (ws/ffmpeg y ws/markdown) → I140-158 NONCOMPLIANT con registro «Abierto»
  hasta que la coordinación añada la regla preventiva (propuesta).

## Hito 4 — commit c593449 (Record the 1.4.0 obligations)
- check_compliance --write: OK (846 obligaciones). check_links 0 rotos; sphinx -E -W sin avisos.
- Pendiente: siete verificaciones sobre c593449 (en curso).

## Resultado (sobre c593449)
- Filas I140: 157 (149 apartados con fila, 7 subdivididos); correspondencias: 84 (18 contexto,
  18 criterios, 1 reiterada, 47 reiteradas con cambio de alcance). Población declarada 1.4.0 = 233.
- Estados I140: 127 SATISFIED, 11 PARTIAL, 14 PENDING, 4 NOT_VERIFIED, 1 NONCOMPLIANT.
  - PENDING (Pendiente de la instrucción actual): I140-08c, 179b, 180, 181b, 182, 186b, 188, 190,
    191, 194, 195, 218, 223, 230.
  - PARTIAL: I140-10 (estado inicial en RUN-1.4.0), 12 (confusión de poblaciones: solo búsqueda),
    112 (trazabilidad §8 desfasada), 117 (E5 sin búsqueda de equivalentes; pruebas de referencia),
    130 (lector Markdown permanente en lectores/verificadores), 133 (inventario de 22 diagramas solo
    en /tmp), 147b (Windows nativo; clase «Bloqueo real»), 166 (verificación independiente),
    173 (WPM §2, §5, §21, §23, §24, §26 desfasados sobre StReq), 196 (evidencia de cierre; hallazgos
    solo en /tmp), 232a (determinación de la 1.5.0).
  - NOT_VERIFIED: I140-08a, 149b, 163, 168.
  - NONCOMPLIANT: I140-158 (colisión ADR-0039 entre ws/ffmpeg y ws/markdown; registro §5.3 «Abierto»).
- Filas anteriores: I100-23, I100-28, I100-29, I100-44 → SATISFIED (criterios .2/.3 actualizados);
  I100-46 PENDING → PARTIAL; I100-38, I100-42, I100-43, I100-45 evidencia/pendiente reducidos
  (criterios I100-38.3, I100-43.2 SATISFIED; I100-43.3 PARTIAL); evidencia en I100-03a, I100-27,
  I100-49, I100-50, I100-66, I110-38, I121-43, I121-94, I130-54, I130-80, I130-91, I130-92, I130-117;
  procedencia §7 añadida a I100-03a/b, I110-03a/b, I111-04.
- Cambios autorizados nuevos: AC-07 (Sustitución, I130-92, Mermaid); AC-08 (Modificación, I100-49 e
  I130-80, RST único, material fuera de doc/, MyST). AC-02..AC-05: procedencia con la 1.4.0.
- Incumplimientos: históricos preservados; aplicabilidad actualizada (I100-33, I111-89b, I121-30,
  I130-07b); nuevo I140-158.

## Propuestas para otras autoridades (no aplicadas)
1. agent-coordination.rst §5 (coordinador): regla preventiva de I140-158 — el coordinador reserva en
   la asignación los identificadores nuevos de registros compartidos (ADR, D-n, hallazgos) y el
   registro de decisiones figura en la tabla de propietarios. Al aplicarla, I140-158 pasa a
   «Resuelto» en §5.3 (sigue NONCOMPLIANT por ser conducta de la ejecución).
2. requirements/traceability.rst §8 (propietario requirements/coordinador): filas «Capacidades y
   procesos» y «Procesos y conceptos» dicen «No declarada»; tras la integración las declaran
   processes.rst §2 (columna Capacidades) y los contratos de concepto (campo Contexto). Resuelve
   I140-112.
3. engineering/documentation-strategy.rst §24: asentar el inventario de los 22 diagramas (ubicación,
   propósito, tipo, nivel, consumidores, disposición) y las divergencias no corregidas (#4 y #5 Parte 1
   frente al código; #21 análisis §13.13), hoy solo en findings/plantuml.md. Resuelve I140-133.
4. knowledge-base/methodology/work-product-model.rst §2 (l.~132 «No existe»), §5 (l.~403), §21, §23,
   §24, §26 (ejemplo sintético): actualizar con el catálogo StReq de la 1.4.0. Resuelve I140-173.
5. Lectores comunes / verificadores (tools/documentation/source_documents.py, markdown_reader.py,
   check_requirements_model, check_compliance y sus pruebas Markdown): retirar la lectura Markdown o
   justificar su responsabilidad vigente (1.4.0 §130). Resuelve I140-130. (check_compliance admite
   aún .md: tocarlo es de herramientas, no de esta autoridad.)
6. engineering/mechanism-inventory.rst (E5): registrar la búsqueda de equivalentes propios o de
   referencia y la justificación de technical_literals.py (§117/§122). Resuelve I140-117.
7. execution-register.rst RUN-1.4.0 (I140-179b, I140-10), continuity-plan.rst frontera 1.4.0 y
   determinación de la 1.5.0 (I140-180, I140-232a), y asentar en autoridades lo que solo consta en
   /tmp/ctx140/findings (I140-196).
8. framework-integration.rst §7 (opcional): correspondencia BACCM aplicada en strategy-analysis §1.
9. Cuando se cierren: recomprobar en la configuración publicada las filas evaluadas sobre 261d966
   (I140-02, 06, 179a, 181a, 185, 232b) e I140-195.

## Limitaciones
- No auditadas las 689 filas: solo las relacionadas (§176). I140-12 y I140-121 se apoyan en búsquedas
  grep acotadas. Las conductas sin rastro quedan NOT_VERIFIED.
- I140-158 como NONCOMPLIANT es un juicio sobre hechos de Git (b85271c, 4ebff10) y los hallazgos; los
  textos de los encargos no están en el repositorio. La coordinación puede revisarlo.

## Hito 5 — cierre del frente (ebeac98)
- c593449 Record the 1.4.0 obligations; ebeac98 Regenerate the document disposition view (vista
  generada: el gate docs fallaba en c593449 porque las filas nuevas cambian enlaces entrantes; CSV intacto).
- run_checks sobre ebeac98, árbol limpio: 7 PASSED, rc=0; TOTAL 1180 (1164/16 desel.), product 569.
- check_compliance OK: 846 obligaciones. Sin push. Conflicto previsible al integrar:
  document-disposition.rst (vista generada: regenerar tras fusionar).
