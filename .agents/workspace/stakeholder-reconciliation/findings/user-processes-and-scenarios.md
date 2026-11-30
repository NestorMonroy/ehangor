# Procesos del usuario, escenarios y análisis de interacción

Instrucción 1.4.3: §55, §110, §115, §120, §159, §160. Clase de todo lo que
sigue: **escenario**, **hipótesis** o **evaluación heurística** hecha por un
agente sin usuarios. Nada de este archivo es validación con usuarios reales ni
interfaz aprobada. No se elige plataforma ni *framework*.

## 1. Fuentes

| Fuente | Ubicación | Clase |
|---|---|---|
| Escenario del curso universitario (20 pasos) | Instrucción 1.4.1, §4 | Declarado por el Responsable |
| Escenarios A–E de residencia; A–D repetibles; escenario de reproducción multilingüe (12 pasos) | Instrucción 1.4.2, §29, §86, §115 | Declarado por el Responsable (como escenarios de investigación) |
| Reproductor externo frente a pasos del §115 | `doc/knowledge-base/research/multimedia-playback-analysis.rst`, §5, §10, §14.4 | Inspeccionado / Ejecutado (sin usuarios) |
| Organización en referencias | `doc/business/stakeholders-and-needs.rst`, §8 | Inspeccionado (código de terceros) |
| Colección, proyecto, Library | `doc/analysis/domain-model.rst`, §2.3, §2.7, IN-07, RC-24 | Modelo conceptual (no aprobado) |
| UC-25 A7–A10, UC-40 | `doc/requirements/use-cases/` | Aceptados, ausentes |
| BABOK v3, 10.36 (Prototyping) | `/tmp/babok/babok.txt`, 15580–15690 | Técnica: prototipo *throw-away* para descubrir requisitos, no código mantenido |

Búsqueda negativa: «progreso de estudio» no aparece en `domain-model.rst` ni en
`capabilities.rst`; «notas de estudio» aparece solo como producto generado
candidato (`F-04`, capacidades, línea 786).

## 2. Procesos del usuario (§115)

Aplicado en `doc/analysis/processes.rst`, §5.1: ocho preguntas con lo
declarado, lo que muestran referencias y lo que se desconoce. Conclusión
factual: ninguna de las ocho tiene respuesta basada en usuarios; todas son
preguntas abiertas para una elicitación futura (BABOK v3, 4.2, no realizada).

## 3. Escenarios (§159) y perspectivas (§110)

Aplicado en `processes.rst`, §1.2 (cinco perspectivas) y §5.2 (ES-11 a ES-19).
Identificadores ES-11 a ES-19 nuevos, locales del documento de procesos;
ES-01 a ES-10 se conservan. Correspondencia con §159:

| §159 | Escenario |
|---|---|
| Estudiar conferencias | ES-11 (y ES-09 vigente) |
| Organizar material educativo | ES-12 |
| Consultar información técnica | ES-13 |
| Consumir contenido en diferentes idiomas | ES-14 |
| Recuperar una traducción | ES-15 |
| Revisar una transcripción | ES-16 |
| Reutilizar resultados | ES-17 |
| Continuar trabajos | ES-18 |
| Acceder desde dispositivos limitados | ES-19 (con ES-08 y ES-10) |

Ningún escenario pide repetir una secuencia salvo ES-17 en su variante por
lotes (coincide con ES-02 y la pregunta Q12). No se introduce *Workflow*
(§110: no introducir un motor por existir un proceso repetible).

## 4. Análisis UI/UX: estudiante que consulta una conferencia traducida (§55)

Clase: **escenario y evaluación heurística** (análisis de tareas sin usuarios).
Persona narrativa: no se crea (BABOK v3, 10.43.3.4: una *persona* se construye
con investigación, que no existe). Supuestos del escenario: la conferencia ya
está obtenida, transcrita y traducida (ES-09 cubre su producción).

| Paso del estudiante | Información requerida | Caso de uso o capacidad | Estado | Observación heurística |
|---|---|---|---|---|
| 1. Encontrar la conferencia 3 del curso | Colecciones, orden, título, qué resultados tiene cada conferencia | UC-40, UC-25 | Aceptados, ausentes | Mostrar el estado de los productos por conferencia evita abrir cada una (prototipo `collection-navigation`) |
| 2. Abrirla y elegir idiomas | Pistas de audio y subtítulos disponibles con su idioma | UC-36 A6; C19 | Candidata | Etiquetar idioma y origen de cada pista (§6 del análisis de reproducción: etiquetado por pista) |
| 3. Seguir el texto mientras escucha | Segmento actual, original y traducción alineados | C19 nivel C | Candidata; D141-01 | Resaltado en tiempo real exige controlar el reproductor (análisis, §5) |
| 4. Volver a un pasaje | Marcas de tiempo por segmento | UC-33 paso 6 (segmentos y marcas) | Aceptado, ausente | Navegación texto → medio alcanzable con nivel B (abrir en una posición) |
| 5. Buscar un término | Texto de transcripción y traducción indexado | F-06 de C17 (candidato) | Candidato | Ofrecer el ámbito (esta conferencia / el curso) |
| 6. Dudar de una traducción y corregirla | Segmento, audio del segmento, revisión | UC-34 A4, A7 (propuestos); DC-27 | Propuestos | Corregir no debe destruir lo generado (revisión) |
| 7. Pasar a la conferencia siguiente | Orden en la colección | RC-24 | Conceptual | Anterior/siguiente en la vista de estudio |
| 8. Retomar otro día | Posición, pistas elegidas, qué estudió | PB-07 (pregunta) | Sin decidir | El progreso de estudio no tiene concepto (hipótesis) |

Hallazgos (inferencias del investigador, marcadas):

- H-UX-01 (*inferencia*): los pasos 3, 5 y 6 son los que distinguen el estudio
  de «reproducir un video»; coinciden con los pasos que un reproductor externo
  no satisface (análisis de reproducción, §14.4: 7, 8, 10, 11). Disposición:
  `EXTENDS_EXISTING` (C19).
- H-UX-02 (*hipótesis*): el progreso de estudio y la anotación propia del
  Usuario no tienen necesidad, concepto ni caso de uso; la única fuente cercana
  es la anotación en referencias (Electrum, VoiceStudio, vlc-android).
  Disposición: `UNVERIFIED`; propuesta al modelo conceptual como pregunta, no
  como concepto.
- H-UX-03: la acción «quitar de la colección» debe distinguirse de
  «eliminar»: lo exige IN-07 y lo muestra el problema de YTDLnis (borrar del
  historial borró la carpeta; interesados, §8). Disposición: `ALREADY_COVERED`
  por IN-07 y BR-18; es criterio de interacción.
- H-UX-04: ¿se puede borrar el medio y conservar la transcripción? Ninguna
  regla examinada lo dice. Disposición: `UNVERIFIED`; pregunta al modelo
  conceptual.

### Accesibilidad (§120)

Evaluación heurística de criterios generales, **sin fuente normativa
examinada** en esta actividad (no se citan pautas que no se leyeron):

- La transcripción es una alternativa textual del audio; su disponibilidad
  favorece a usuarios con discapacidad auditiva (*inferencia*).
- Estados expresados como texto y no solo con color (aplicado en los
  prototipos).
- Toda acción de los prototipos es un control nombrado; el orden de lectura
  sigue el del proceso (navegación → medio → texto).
- Pendiente: tamaño de texto ajustable, uso solo con teclado, lectores de
  pantalla en tablas de segmentos; requieren una fuente normativa y, después,
  evaluación con usuarios.

## 5. Prototipos de baja fidelidad (§120)

BABOK v3, 10.36.3.1: prototipo *throw-away*, para descubrir y aclarar
requisitos; no se convierte en código ni se mantiene como entregable.

| Archivo | Escenarios | Aspectos de §120 |
|---|---|---|
| `prototypes/lecture-study-view.puml` | ES-11, ES-14 | Navegación, acceso al contenido, selección de idioma, consulta de transcripciones, referencias temporales |
| `prototypes/collection-navigation.puml` | ES-12, ES-15, ES-17 | Organización, navegación, recuperación |
| `prototypes/translation-review.puml` | ES-16 | Revisión de traducciones, referencias temporales, progreso de la revisión |
| `prototypes/work-progress-and-recovery.puml` | ES-18, ES-19 | Progreso, recuperación, dispositivos limitados |

Cada prototipo lleva en su leyenda: «Escenario e hipótesis de interacción…
No es una interfaz aprobada ni resultado de una prueba con usuarios».

**Restricción de herramienta (comprobada):** con PlantUML 1.2026.10 (el JAR
fijado), `salt` dentro de `@startuml … @enduml` termina con «Error line N»
(línea de `@enduml`), también en la forma incrustada `{{ salt … }}`;
`@startsalt` sí funciona, pero el verificador del repositorio
(`tools/documentation/diagrams/plantuml.py`, `read_source`) exige exactamente un
`@startuml … @enduml`. Los prototipos se dibujaron por eso como *wireframes*
con rectángulos y tablas Creole dentro de `@startuml`, con
`!pragma layout smetana`, y se renderizaron con
`tools.documentation.diagrams.render_diagrams` (0 problemas en
`check_diagrams`). Propuesta a la coordinación en `proposals.md`.

Restricciones de distribución (§120): los contextos de destino (línea de
comandos, escritorio, Android, iOS) tienen límites distintos (contexto del
sistema, §6); los prototipos no asumen ninguno salvo el de
`work-progress-and-recovery` («Este dispositivo: teléfono»), que ilustra ES-19.
