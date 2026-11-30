# Contexto específico — investigación ehangor 1.4.1

Instrucción completa: /mnt/user-data/uploads/e598fb5b-INSTRUCCI_N_OPERATIVA___ehangor_1.4.1
(lee solo las Partes que te asignan más §5, §16–§22, §106–§108, §129–§136).
Rama de integración de esta ejecución: `research/multimedia-and-local-inference` (desde develop = 37c76d4).
Contexto común obligatorio (Git, identidad, commits, prohibiciones): /tmp/ctx141/common.md
(sustituye en él «1.4.0» por «1.4.1», la rama base por la de arriba y /tmp/ctx140 por /tmp/ctx141).

## Naturaleza
Investigación, evaluación y documentación. NO: implementar funcionalidades, crear apps,
seleccionar definitivamente lenguaje/runtime/modelos, diseñar APIs/clases/componentes,
añadir dependencias al producto, copiar código de referencias, convertir alternativas en
decisiones, ADR obligatorias, iniciar 1.5.0. No arquitectura técnica de ehangor.

## Referencias y adquisición
- Comprueba antes /tmp (ya existen: VoiceBlueprintPro e9a2a63, VoiceStudio, Electron-Cash,
  electrum, libvlcsharp, vlc-android, Seal, VidBee, Ghost-Downloader-3, GreenTuber-example,
  YTDownload-2026, ytdlp-new, queued-media-downloader, yt-dlp-gui-clone, ref-new/*, kaupamex-docs,
  thyrox, sphinx). Investigaciones previas: doc/knowledge-base/research/*.rst (incl.
  reference-inventory.rst, libvlcsharp-android-17.rst, vlc-android-android-17.rst),
  doc/requirements/requirements-analysis.rst §15–§17, doc/business/stakeholders-and-needs.rst §8.
- Adquiere SOLO las referencias asignadas a ti, en /tmp/ref141/<nombre> (clon `--depth 1` o
  `--filter=blob:none`; historial solo si la pregunta lo requiere). Espacio libre ~16 GB compartido:
  presupuesto ~2 GB por agente. No descargues pesos de modelos salvo un experimento justificado
  (≤ 600 MB en total, procedencia/licencia/SHA-256 registrados). No ejecutes scripts de
  instalación sin leerlos. No modifiques referencias.
- Para cada referencia registra: nombre, URL, ubicación local, rama/ref, commit COMPLETO,
  fecha/versión, profundidad del clon, código/doc/pruebas disponibles, licencia (por componente),
  hallazgos, aplicabilidad, restricciones, disposición, investigación pendiente.

## Clasificación de evidencia (§21) — úsala en cada hallazgo
afirmación del proyecto | observación documental | observación de código (ruta:línea, símbolo) |
comportamiento cubierto por pruebas existentes (prueba no ejecutada) | prueba ejecutada |
resultado experimental | inferencia del investigador | evaluación de aplicabilidad | propuesta candidata.
README ≠ funcionalidad cualificada; compilar ≠ comportamiento. No inventes rutas, símbolos ni
cadenas de llamadas: cita lo que leíste.

## Disposición de hallazgos (§134)
ALREADY_COVERED | EXTENDS_EXISTING | NEW_CANDIDATE | CONFLICT | NOT_APPLICABLE | DEFERRED | UNVERIFIED,
con la autoridad de ehangor afectada (NEED-xx, Cxx, UC-xx, BR-xx, R-xx, concepto del modelo
conceptual). Aplicabilidad (§22): problema, actor, capacidad, mecanismo, evidencia, alternativas,
ventajas, restricciones, aplicabilidad, cobertura, disposición, trazabilidad.

## Documentación
- RST en doc/ (estándar doc/standards/rst-representation.rst); PlantUML solo si un diagrama
  responde una pregunta; nada de Markdown, Mermaid, SVG en data-URI. Nombres semánticos sin
  versión (nada de *-1-4-1*). Cada documento nuevo: cabecera :Responsabilidad:, :Estado:, :Fuentes:;
  toctree en doc/knowledge-base/research/index si existe o en doc/knowledge-base/index.rst
  (sección de investigación) y fila en doc/engineering/document-disposition.csv (vista regenerada
  con `uv run python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst`).
- Autoridades compartidas (visión, interesados y necesidades, capacidades, modelo conceptual,
  diccionario, trazabilidad, riesgos, reference-inventory, compliance-matrix, execution-register,
  continuity-plan): NO las modifiques; deja propuestas concretas en tus hallazgos.
- Licencias: GPL/LGPL/AGPL/sin licencia NO detienen la investigación; distingue licencia de
  aplicación, runtime, dependencias, modelos/pesos, datos, voces, binarios.

## Persistencia (obligatoria, progresiva)
/tmp/ctx141/findings/<agente>.md: actualiza tras cada referencia investigada.
Entrega final breve: commits, documento, referencias (identidad), hallazgos clave con evidencia
y disposición, propuestas para autoridades compartidas, limitaciones, investigación pendiente.
