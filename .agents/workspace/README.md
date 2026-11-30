# Persistent Agent Workspace — índice de actividades

Una carpeta por actividad o investigación, con identidad semántica (instrucción
1.4.3, §27). Cada carpeta tiene `README.md` y `manifest.json`; las autoridades
de destino de `doc/` prevalecen y el workspace no es una segunda base de
conocimiento (§26). La versión de la instrucción figura solo como procedencia
en cada manifiesto.

Estado de integración: columna «Integración», copiada del campo `integration`
de cada manifiesto (§19.5 de la coordinación de agentes). Las actividades de
la 1.4.3 figuran `INTEGRATED` con el commit *first-parent* de
`process/agent-development-reconciliation` que las integró; las carpetas
conservadas de ejecuciones anteriores, `PRESERVED_AS_EVIDENCE` con el commit
que introdujo la copia (`351a05d`, primera pasada; `4c7d65c`, segunda).
Disposiciones y cifras de la recuperación:
[`recovery-inventory/`](recovery-inventory/README.md).

Verificación, desde la raíz del repositorio:

- Manifiestos e identidad de todas las carpetas:
  `uv run python -m tools.governance.check_agent_workspace --git`
  (con `--baseline <commit>` detecta además carpetas o entradas perdidas).
- Identidad y registro en la evidencia citada de lo conservado:
  `python3 -I .agents/workspace/recovery-inventory/scripts/verify_preserved.py`.

| Actividad | Tipo | Contenido | Artefactos | Disposición | Integración | Autoridades de destino |
|---|---|---|---:|---|---|---|
| [`asr-cpu-comparison/`](asr-cpu-comparison/README.md) | Experimento | Comparación de ASR en CPU (whisper.cpp, Moonshine, sherpa-onnx) | 14 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `speech-processing-analysis.rst`, `inference-qualification-analysis.rst` |
| [`model2vec-batch-order/`](model2vec-batch-order/README.md) | Experimento | Orden de lotes en StaticModel::encode (Model2Vec, Sentence-Embeddings-Android) | 11 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `search-and-retrieval-analysis.rst` |
| [`multilingual-muxing/`](multilingual-muxing/README.md) | Experimento | Multiplexación multilingüe con FFmpeg (pistas de audio y subtítulos) | 8 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `multimedia-playback-analysis.rst` |
| [`qwen3-asr-transcription/`](qwen3-asr-transcription/README.md) | Experimento | Transcripción con Qwen3-ASR 0.6B en llama.cpp (CPU) | 9 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `speech-processing-analysis.rst` |
| [`transcript-full-text-search/`](transcript-full-text-search/README.md) | Experimento | Búsqueda de texto completo en segmentos de transcripción (SQLite FTS5) | 4 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `search-and-retrieval-analysis.rst` |
| [`whisper-cpp-cpu-transcription/`](whisper-cpp-cpu-transcription/README.md) | Experimento | Transcripción con whisper.cpp en CPU (tiny.en, base.en) | 6 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `inference-qualification-analysis.rst` |
| [`documentation-root-migration/`](documentation-root-migration/README.md) | Investigación con medios propios | Traslado de la documentación a doc/ y conversión de Markdown a RST | 137 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `documentation-strategy.rst`, `document-disposition.rst`, `rst-representation.rst` |
| [`inference-qualification-research/`](inference-qualification-research/README.md) | Investigación con medios propios | Cualificación de inferencia (metodología, corpus de referencia, análisis pareado) | 5 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `inference-qualification-analysis.rst` |
| [`search-and-retrieval-research/`](search-and-retrieval-research/README.md) | Investigación con medios propios | Búsqueda y recuperación: metadatos GGUF del modelo integrado y SmolVectorDB | 8 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `search-and-retrieval-analysis.rst` |
| [`smolchat-android-research/`](smolchat-android-research/README.md) | Investigación con medios propios | SmolChat-Android: lector GGUF, variantes de CPU y ciclo de vida nativo | 8 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `smolchat-android-analysis.rst`, `model-residency-and-memory-analysis.rst` |
| [`windows-validation-campaign/`](windows-validation-campaign/README.md) | Evidencia | Campaña de validación en Windows del predecesor (T42 y T33) | 117 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `4c7d65c` | `t42-results.rst`, `t33-process-tree-termination.rst` |
| [`engineering-mechanism-verification/`](engineering-mechanism-verification/README.md) | Investigación con medios propios | Verificación de mecanismos de ingeniería (1.1.0 a 1.2.1) | 36 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `4c7d65c` | `verification-model.rst`, `mechanism-inventory.rst`, `execution-register.rst` |
| [`work-product-model-measurement/`](work-product-model-measurement/README.md) | Investigación con medios propios | Medición del modelo de productos de trabajo | 2 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `4c7d65c` | `work-product-model.rst` |
| [`kaupamex-docs-inventory/`](kaupamex-docs-inventory/README.md) | Investigación con medios propios | Inspección por archivo de kaupamex-docs | 3 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `4c7d65c` | `kaupamex-inventory.rst` |
| [`reference-apk-static-analysis/`](reference-apk-static-analysis/README.md) | Investigación con medios propios | Análisis estático de APK de referencia e historial de documentos borrados | 27 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `4c7d65c` | `requirements-analysis.rst`, `reference-inventory.rst` |
| [`predecessor-analysis-space/`](predecessor-analysis-space/README.md) | Hallazgos | Espacio de análisis del predecesor (yt-dlp-gui-clone) | 45 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `4c7d65c` | `provenance-baseline.rst`, `reference-inventory.rst`, `supplementary-specification.rst` |
| [`agent-integration-coordination/`](agent-integration-coordination/README.md) | Hallazgos de agentes | Coordinación e integración de frentes | 7 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `execution-register.rst`, `agent-coordination.rst` |
| [`compliance-reconciliation/`](compliance-reconciliation/README.md) | Hallazgos de agentes | Reconciliación de obligaciones (matriz de cumplimiento) | 20 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `compliance-matrix.rst` |
| [`continuity-decisions/`](continuity-decisions/README.md) | Hallazgos de agentes | Preparación de las decisiones del Responsable (plan de continuidad) | 1 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `continuity-plan.rst` |
| [`documentation-format-migration/`](documentation-format-migration/README.md) | Hallazgos de agentes | Migración de la documentación a RST y diagramas PlantUML | 57 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `rst-representation.rst`, `documentation-strategy.rst`, `index.rst` |
| [`domain-and-requirements-analysis/`](domain-and-requirements-analysis/README.md) | Hallazgos de agentes | Análisis de negocio, dominio y requisitos | 11 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `domain-model.rst`, `domain-dictionary.rst`, `capabilities.rst` … |
| [`ffmpeg-acquisition/`](ffmpeg-acquisition/README.md) | Hallazgos de agentes | Obtención y verificación de ffmpeg | 2 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `adr-0039-ffmpeg-build-in-user-data-directory.rst`, `dependency-register.rst` |
| [`independent-audit/`](independent-audit/README.md) | Hallazgos de agentes | Auditorías independientes y sus correcciones | 20 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `execution-register.rst`, `compliance-matrix.rst` |
| [`linked-device-execution-research/`](linked-device-execution-research/README.md) | Hallazgos de agentes | Ejecución en dispositivos vinculados (OGAM Personal Mesh, servidor de SmolChat) | 1 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `linked-device-execution-analysis.rst` |
| [`model-artifact-acquisition-research/`](model-artifact-acquisition-research/README.md) | Hallazgos de agentes | Adquisición de artefactos de modelos | 1 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `model-artifact-acquisition-analysis.rst` |
| [`multimedia-and-multiplatform-research/`](multimedia-and-multiplatform-research/README.md) | Hallazgos de agentes | Reproducción multimedia y organización multiplataforma | 3 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `multimedia-playback-analysis.rst`, `multiplatform-organization-analysis.rst` |
| [`off-grid-ai-research/`](off-grid-ai-research/README.md) | Hallazgos de agentes | Off Grid AI (OGAM): plataforma y recursos de modelos | 2 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `off-grid-ai-analysis.rst`, `model-residency-and-memory-analysis.rst` |
| [`on-device-inference-research/`](on-device-inference-research/README.md) | Hallazgos de agentes | Inferencia local y aplicaciones de IA local | 7 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `on-device-inference-analysis.rst`, `local-ai-applications-analysis.rst`, `voiceblueprintpro-analysis.rst` |
| [`reference-inventory/`](reference-inventory/README.md) | Hallazgos de agentes | Inventario de referencias | 10 | `PRESERVED_AS_EVIDENCE` | `PRESERVED_AS_EVIDENCE` `351a05d` | `reference-inventory.rst` |
| [`recovery-inventory/`](recovery-inventory/README.md) | Inventario | Inventario de recuperación del conocimiento | 12 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `351a05d` | `agent-coordination.rst`, `execution-register.rst`, `continuity-plan.rst` |
| [`agent-roles-and-skills/`](agent-roles-and-skills/README.md) | Hallazgos de agentes | Establecer el catálogo persistente de Agent Roles, las Skills necesarias, el contrato de asignación, la … | 29 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `387782a` | `agent-coordination.rst` |
| [`thyrox-evaluation/`](thyrox-evaluation/README.md) | Hallazgos de agentes | Evaluación diferencial de los mecanismos de Thyrox por responsabilidad y comportamiento, sin dependencia … | 11 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `b59875f` | `thyrox-analysis.rst` |
| [`semantic-document-identity/`](semantic-document-identity/README.md) | Hallazgos de agentes | Identidad semántica de documentos y diagramas de doc/ sin ordinales (§133–§141) | 5 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `2d0082b` | `architecture`, `configuration-management.rst`, `document-disposition.csv` |
| [`domain-and-requirements-independence/`](domain-and-requirements-independence/README.md) | Hallazgos de agentes | Reconciliar el dominio con independencia tecnológica, inventariar requisitos condicionados por tecnología, … | 6 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `065758e` | `domain-model.rst`, `domain-dictionary.rst`, `requirements-classification.rst` … |
| [`stakeholder-reconciliation/`](stakeholder-reconciliation/README.md) | Hallazgos de agentes | Reconcile stakeholders, actors, project and agent roles, declared needs and user processes; prepare … | 14 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `7368367` | `stakeholders-and-needs.rst`, `business-objectives.rst`, `actors.rst` … |
| [`methodological-reconciliation/`](methodological-reconciliation/README.md) | Hallazgos de agentes | Revalidar ADR-0022, distinguir fases y disciplinas de RUP, revalidar el caso de desarrollo y aplicar UML … | 3 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `698bae0` | `adr-0041-early-investigation-and-evidence-based-approval.rst`, `development-case.rst`, `governance.rst` … |
| [`integration-consistency/`](integration-consistency/README.md) | Hallazgos de agentes | Discriminating evidence for the I141-124b preventive measure | 3 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `8a9befc` | `compliance-matrix.rst`, `execution-register.rst` |
| [`architecture-revalidation/`](architecture-revalidation/README.md) | Hallazgos de agentes | Auditar la población efectiva de ADR (§144), revisar la clasificación y las perspectivas (§142, §143), … | 5 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `3d1a272` | `index.rst`, `architecture-classification.rst`, `target-architecture-and-evolution.rst` … |
| [`cross-authority-reconciliation/`](cross-authority-reconciliation/README.md) | Hallazgos de agentes | Integrar las PROPUESTAS que los frentes ya integrados dejaron para autoridades fuera de su alcance, … | 3 | `PRESERVED_AS_EVIDENCE` | `INTEGRATED` `37adc62` | `vision.rst`, `strategy-analysis.rst`, `actors.rst` … |
| [`workspace-integrity/`](workspace-integrity/README.md) | Hallazgos de agentes | Integridad del workspace: manifiestos al §19.5, verificador, ruff, asignaciones | 3 | `PENDING_INTEGRATION` | `PENDING_INTEGRATION` `—` | `agent-coordination.rst`, `execution-register.rst` |
