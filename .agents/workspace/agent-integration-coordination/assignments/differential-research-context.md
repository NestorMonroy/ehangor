# Contexto específico — investigación diferencial ehangor 1.4.2

Instrucción completa: /mnt/user-data/uploads/ddf5c8a8-INSTRUCCI_N_OPERATIVA___ehangor_1.4.2
(lee las Partes que te asignan y además §1–§6, §15–§16, §145, §153, §158, §161–§162).
Rama de integración: `research/model-resources-and-native-integration` (desde develop = 3a96c90,
publicación de la 1.4.1). Contexto común obligatorio (Git, identidad, commits, prohibiciones):
/tmp/ctx142/common.md.

## Naturaleza
Investigación diferencial, evaluación, experimentación aislada y documentación. NO implementar
nada del producto, no seleccionar definitivamente lenguaje/runtime/modelo, no diseñar APIs ni
componentes, no añadir dependencias, no copiar código externo, no convertir alternativas en
decisiones, no crear repositorios ni ADR obligatorias, no iniciar 1.5.0. Los experimentos viven
fuera del repositorio (/tmp/exp142/<nombre>) y solo su evidencia estructurada (JSON pequeño) entra
en doc/quality/experiments/ si la coordinación lo autoriza en tu tarea.

## Método diferencial (§15) — para cada hallazgo
1) ¿ya investigado en la 1.4.1? (lee primero la autoridad: doc/knowledge-base/research/*.rst y
/tmp/ctx141/findings/*.md); 2) evidencia existente; 3) ¿corresponde a la revisión actual?;
4) ¿interpretación correcta?; 5) conocimiento adicional; 6) ¿requiere corroboración dinámica?;
7) autoridad a actualizar; 8) disposición respecto de ehangor. No repitas lo ya investigado:
cítalo y amplía solo donde aportes algo demostrable. Si la evidencia nueva contradice una
disposición anterior, conserva disposición anterior, evidencia nueva, fundamento, impacto y
nueva disposición (§162).

## Referencias locales (no reclonar si sirven)
- OGAM: /tmp/ref141/OGAM, commit 25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90 (= HEAD remoto actual;
  OJO: la instrucción lo llama «árbol»; es un COMMIT; su árbol es 4a7b299efe5490a8c035403dfba3bc413be1c423;
  4038 entradas = 3561 blobs + 476 árboles + 1 submódulo `pro` → mobile-pro, privado: ls-remote pide
  credenciales). Clon superficial completo (sin sparse). Escritorio: https://github.com/off-grid-ai/desktop
  accesible (HEAD fe1b086f7cb9855928287dd056614c59d5c9537d), no clonado todavía.
- SmolChat-Android: /tmp/ref141/SmolChat-Android, commit af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3
  (= HEAD remoto; árbol b7d2e3c1db51c22fdcdbe0675530d83228cc2494; 333 entradas = 234 blobs + 97 árboles
  + 2 submódulos llama.cpp y external/cpu_features, NO inicializados).
- Otras en /tmp/ref141: llama.cpp 918fe46, llama.rn, whisper.cpp 79b1191, sherpa-onnx 4ef1e51, MNN,
  LiteRT-LM, executorch, mlx, mlx-swift, pocketpal-ai, pocketpal-device-rules, xebench, edge-llm-bench,
  google-ai-edge-gallery, AIPaca, PrismLocal, mpv, vlc, vlc-ios, jellyfin, xbmc, FFmpeg, opal-mediaplayer,
  briefcase, chaquopy, qual-exp (experimento whisper 1.4.1), qual-scripts. Y /tmp/VoiceBlueprintPro
  (e9a2a637), /tmp/Electron-Cash (eb43136), /tmp/libvlcsharp, /tmp/vlc-android.
- Adquiere solo lo asignado, en /tmp/ref142/<nombre> (`--depth 1` o `--filter=blob:none`).
  Disco libre ≈ 12 GB compartido: presupuesto ≈ 1 GB por agente salvo indicación. Pesos de
  modelos: solo los que tu tarea autorice, con procedencia, licencia y SHA-256 registrados.
  No ejecutes scripts externos sin leerlos. GitHub web/API devuelven 403 desde el entorno;
  `git clone`/`ls-remote` funcionan; Hugging Face puede funcionar (compruébalo y registra).

## Niveles de evidencia (§16) — etiqueta CADA hallazgo
Declarado | Inspeccionado (ruta:línea, símbolo) | Cubierto por pruebas (prueba identificada, NO
ejecutada) | Ejecutado | Evaluado | Cualificado | Propuesto | Restringido. Más «inferencia del
investigador» cuando lo sea. Un README no demuestra funcionalidad; una prueba no demuestra
cualificación; una biblioteca presente no demuestra aceleración utilizada. Inspecciona aserciones
de las pruebas, no solo sus nombres. No inventes rutas, símbolos ni cadenas de llamada.

## Disposición (§162)
ALREADY_COVERED | EXTENDS_EXISTING | NEW_CANDIDATE | CONFLICT | NOT_APPLICABLE | DEFERRED | UNVERIFIED,
con la autoridad de ehangor afectada (NEED, C, UC, BR, SUP, R, D, concepto DC/RC/IN, Q). Cobertura
(§98): Cubierta | Parcialmente cubierta | No cubierta | No aplicable | No necesaria bajo las
condiciones actuales | Requiere ampliación conceptual | Diferida | No verificada. Nunca cobertura por
similitud de nombres: la cola controla trabajos, no memoria residente; cancelar un job no demuestra
cancelación segura de operaciones nativas.

## Documentación y AUTORIDADES COMPARTIDAS (regla preventiva de I141-124b — obligatoria)
- RST en doc/, nombres semánticos sin versión. Cada documento nuevo con cabecera :Responsabilidad:,
  :Estado:, :Fuentes:.
- PROHIBIDO en tus commits: doc/engineering/document-disposition.csv, doc/engineering/document-disposition.rst,
  doc/knowledge-base/index.rst (o cualquier índice compartido), reference-inventory.rst,
  compliance-matrix.rst, execution-register.rst, continuity-plan.rst, risk-list.rst y cualquier
  autoridad no asignada. Entrega en tus hallazgos, en una sección «PROPUESTAS INTEGRABLES», el texto
  exacto: fila CSV de disposición de cada documento nuevo, entrada de índice, filas de inventario
  (los campos del §14), riesgos, cambios a otras autoridades.
- Para verificar con gates: aplica esas propuestas SOLO en el árbol de trabajo (sin commit), corre
  los gates, y después restaura esos archivos con `git checkout -- <archivo>` antes de cada commit.
  Comprueba con `git show --stat HEAD` que ningún commit tuyo toca archivos prohibidos. NUNCA
  ejecutes document_disposition --output en un commit. La coordinación integra y regenera UNA vez
  por punto de integración.

## Persistencia (obligatoria, progresiva — §150, §161)
/tmp/ctx142/findings/<agente>.md: actualiza tras cada sub-tema (no al final). Por hallazgo:
referencia, revisión, ubicación, símbolo, descripción, comportamiento, evidencia (nivel),
restricción, alternativas, aplicabilidad, necesidad relacionada, cobertura, disposición, autoridad.
Señala explícitamente lo NO aplicable. Entrega final breve: commits, documentos, referencias
(identidad), hallazgos clave con evidencia y disposición, propuestas integrables, limitaciones,
investigación pendiente, métricas (hallazgos nuevos / reutilizados / corroborados / no verificados /
no aplicables).
