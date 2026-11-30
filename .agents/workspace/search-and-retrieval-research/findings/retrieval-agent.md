# Hallazgos — agente retrieval (ehangor 1.4.2)

Worktree /tmp/w142-retrieval, rama ws/retrieval desde research/model-resources-and-native-integration (3a96c90).
Producto: doc/knowledge-base/research/search-and-retrieval-analysis.rst (único autor).
Alcance: §44–§46 (OGAM KB/embeddings/reconstrucción), §87 (SmolVectorDB), §91 (Document-QA,
Sentence-Embeddings; referencias visuales: aplicabilidad), §126 (búsqueda entre transcripciones), §97
(fila Embedding Index Lifecycle, propuesta).

## Estado
- [x] Contexto leído (common.md, research.md, instrucción §1–6, 12–16, 44–46, 87, 91, 97–99, 126, 145, 153, 158, 161–162).
- [x] Autoridad previa (1.4.1): local-ai-applications-analysis.rst §5.5 (PrismLocal), §6 (OGAM, SmolChat), H-11, H-12;
  on-device-inference-analysis.rst §2.2 (búsqueda exacta sin inferencia; búsqueda semántica sin UC);
  capabilities.rst CAP-AI-11 (diferida), CAP-AI-12 (Semantic Media Search → C17, F-06); traceability F-06 NEW_CANDIDATE;
  domain-model DC-26 Segmento, DC-27 Revisión (candidatos); R-42.
  Afirmación 1.4.1 a contrastar: «@offgrid/rag … no están en el repositorio» (local-ai-applications §9).
- [x] OGAM
- [x] SmolVectorDB
- [x] Document-QA / Sentence-Embeddings
- [x] Visuales (aplicabilidad)
- [x] Experimento §126 (FTS5)
- [x] Documento escrito (sin commit aún)
- [ ] Documento + gates + commit

## OGAM (25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90) — §44–§46 (hito 1, guardado)
Notación: Insp = Inspeccionado; Test = Cubierto por pruebas (NO ejecutadas: jest necesita ../shared, privado).
- O-01 Verificación §45 de antecedentes (Insp, src/services/rag/embedding.ts):
  :11 EMBEDDING_MODEL_FILENAME='all-MiniLM-L6-v2-Q8_0.gguf' OK; :12 DIMENSION=384 OK (por omisión; para modelo elegido se lee bert.embedding_length :220-224);
  :13 CTX=512 OK (min(512, bert.context_length) :225; mínimo 256 :19); :23 RESIDENT_MB=90 OK — es estimación declarada en comentario
  («~25MB Q8 weights + working set + 512-ctx KV»), no medida; para modelo descargado sizeMB=ceil(size/MiB)+128 :236;
  :25 LOAD_TIMEOUT_MS=30000 OK (withTimeout :33-46, libera el contexto huérfano :260); llama.rn initLlama embedding:true :246-256 OK;
  registro de residencia modelResidencyManager.register DENTRO de runExclusive('load:embedding') :233-286 OK, canEvict = !operationActive :237.
  Ejecutado (lectura de metadatos GGUF con lector propio /tmp/exp142/retrieval/scripts/gguf_meta.py): general.architecture=bert,
  name all-MiniLM-L6-v2, context_length 512, embedding_length 384, pooling_type 1 (media), file_type 7 (Q8_0), vocabulario 30522 (WordPiece BERT).
  Archivo: ios/all-MiniLM-L6-v2-Q8_0.gguf y android/app/src/main/assets/models/all-MiniLM-L6-v2-Q8_0.gguf, mismo blob c475049f…, 25 008 064 B,
  SHA-256 263215c3cadd6e16740741a7624ab4cbb6c8e777688bd5331ecfbf5681c2f8ed (en Git, sin LFS). Disposición: ALREADY_COVERED (1.4.1 citó :11-16) + EXTENDS (verificación).
- O-02 Identidad de embeddings (Insp): getModelId() :68-72 = id de la selección (p. ej. «org/repo@commit/archivo.gguf») o el nombre del archivo
  integrado; documentEmbedder.embedder = getModelId (documents/models.ts:120-122); cada documento guarda `embedder` y `schema_version`
  (documents/store.ts:40). Caché de vectores de herramientas: clave modelId:hash(texto) + comprobación de dimensión (toolEmbeddingRouter.ts:145-149).
  NO es un hash del archivo: el modelo integrado se identifica por su nombre (inferencia: un cambio del archivo integrado sin cambio de nombre
  no cambiaría la identidad). Contraste PrismLocal: SHA-256 del modelo + revisión + época por vector. EXTENDS_EXISTING (R-42, H-12).
- O-03 Compatibilidad (Insp): solo codificadores BERT con pooling media/CLS y ≥256 tokens (:212-219); dimensión entera ≥1; vector validado
  (longitud = dimensión, finitos, no todo cero) :339-343; normalización L2 para producto escalar (models.ts:108-113).
- O-04 withRebuildModel (Insp :75-89; llamador documents/embeddingModel.ts:79-86): espera carga en curso, DESCARGA el modelo actual,
  fija pendingModel, carga el nuevo, prueba un embedding («Embedding compatibility test.»), ejecuta rebuild(); en error descarga y relanza;
  finally limpia pendingModel. El «rebuild» real NO reconstruye: llama commitEmbeddingModel (store.ts:388-395) que en UNA transacción pone
  vector=NULL en todos los fragmentos, embedded_count=0, embedder='none', map=NULL y sustituye la selección. Reindexado PEREZOSO: «re-embeds each
  document the next time it is used; keyword search answers meanwhile» (store.ts:383-387, declarado en comentario; motor compartido no inspeccionable).
  Preserva ante fallo: selección almacenada y vectores (commit no ocurre) → SÍ; modelo cargado anterior → NO (se descargó; se recarga perezosamente);
  identidad de documentos (SHA-256 del archivo) → SÍ; fragmentos y texto → SÍ; resultados válidos (vectores anteriores) tras ÉXITO → NO, se borran
  todos (no hay índice paralelo; no hay doble índice ni publicación atómica de un índice nuevo completo); configuración → SÍ hasta el commit.
  Condición de publicación: el nuevo modelo carga y produce un vector válido + no cancelado (signal comprobado antes del commit :83).
  Cancelación: AbortSignal en descarga (stopDownload) y antes del commit; no cancela una operación nativa en curso.
  Test: searchModelChange.integration.test.ts:48-61 (fallo de carga → activeEmbeddingModel() null, mensaje «The previous model is still active»),
  :63-72 (XLM-R ctx 511 → n_ctx 511), :74-82 (ctx 128 rechazado antes de cargar); searchModelSwitch.integration.test.ts:109-139 (tras commit
  embeddedCount 0 y la consulta sigue encontrando el texto por palabra clave). Sin prueba de cancelación durante la reconstrucción.
- O-05 Persistencia (Insp): documents.db: attached_documents (state, chunk_count, embedded_count, embedder, schema_version, map),
  attached_document_pages, attached_document_chunks (document_id, position, page, label, heading, text, tokens, vector BLOB Float32),
  embedding_model (fila única), FTS5 attached_document_fts (unicode61, remove_diacritics 0, tokenchars índicos) store.ts:33-72.
  rag.db solo pertenencia proyecto↔documento (rag/database.ts:1-4, 42-53); tablas antiguas rag_chunks/rag_embeddings se eliminan (:93-101).
- O-06 Búsqueda (Insp): textual FTS5 con bm25, frases entre comillas y términos OR (store.ts:314-341) + vectorial (producto escalar de
  normalizados; ranking en @offgrid/rag NO inspeccionable). Sin reranker en el teléfono (models.ts:103). «Hybrid» = inferencia a partir de
  DocumentTurnService({keyword, embed}) (documents/index.ts:42-51).
- O-07 Recuperación y generación (Insp): los pasajes solo se consumen por el LLM: prepareTurnDocuments (prompt con [S#]) y la herramienta
  search_knowledge_base (chatTurn.ts:141-178; tools/handlers.ts:88). No se localizó pantalla de búsqueda de pasajes para el usuario sin LLM
  (consumidores: handlers.ts, chatTurn.ts, useChatGenerationActions.ts). Ámbito por proyecto: retrievalBudgetAndScope.test.ts:42-72 (Test).
- O-08 Proyectos, importación, identidad, eliminación, actualización (Insp rag/index.ts): addFile copia el archivo, document_id = SHA-256
  (database.ts:20), duplicado por nombre/ruta/documentId rechazado (:59-71); nota pegada → .txt (:96-118); delete → borra fila, copia
  conservada y entradas del índice no referenciadas (collectGarbage) (:120-128, 262-273); toggle enabled; sync_id UUID para Sync
  (knowledgeDocumentIdentity.integration.test.ts:7-49). Actualización de contenido: no hay «actualizar documento»; un archivo cambiado
  tiene otro SHA-256 → otro documento (inferencia). Ingesta reanudable (resumeReading :246-260).
- O-09 Privacidad (Insp/Decl): todo local en SQLite; Sync entre equipos emparejados emite mutaciones (emitKnowledgeDocumentMutation).
- O-10 CONFLICTO documental (Insp vs Decl): docs/ARCHITECTURE.md:236-258 cita chunking.ts, retrieval.ts, vectorMath.ts, ragService y «vector
  JSON column»: no existen en 25ed01f (rag/ tiene database, embedding, index, pastedNote); el código usa BLOB y el motor compartido.
  Documento obsoleto → no usar como evidencia.
- O-11 Restricción: @offgrid/rag (y /documents) = file:../shared/packages/rag; repositorio off-grid-ai/shared se clona en CI con token
  privado (.github/actions/setup-mobile/action.yml:53-60); ls-remote anónimo pide credenciales (2026-11-29). Fragmentación, ranking,
  re-embedding perezoso y comparación de `embedder`: UNVERIFIED en código. Corrige/precisa la 1.4.1 («no están en el repositorio»: correcto;
  ahora además: repositorio privado identificado). Escritorio (/tmp/ref142/ogam-desktop fe1b086, clonado por otro agente) también depende de ../shared.
- O-12 Pruebas nativas (Insp): EmbeddingModelAssetTest.kt (Robolectric sdk 33): asset existe, >1 MB, magia «GGUF», legible tras noCompress
  (android/app/build.gradle:163-164 noCompress 'gguf','pte'). EmbeddingModelBundleTests.swift: existe en bundle, >1 MB, magia GGUF, se copia
  a Documents con el mismo tamaño. Solo empaquetado: NO prueban dimensión, carga, embeddings ni índice. unit/services/rag/embedding.test.ts
  (201 líneas): carga idempotente y serializada, registro/liberación de residencia, timeout sin registro, longitud 384 con mock, descarga
  ante error ggml.

## SmolChat-Android SmolVectorDB (af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3) — §87 (hito 2, guardado)
- S-01 Contrato (Insp SmolVectorDB.kt:16-34): insertRecord(text, FloatArray), nearestNeighbor(query, k): List<String>, close(); handle
  nativo Long creado en init; System.loadLibrary("smolvectordb"). Sin identificadores de registro, sin puntuaciones, sin metadatos;
  devuelve solo textos. clear() existe en C++ (VectorDB.cpp:75-78) pero no se expone por JNI.
- S-02 Dimensión (Insp VectorDB.cpp:12): `#define EMBEDDING_DIM 328` fija en compilación (no 384 de MiniLM ni otra dimensión conocida;
  el valor 328 no se explica en el código). El JNI copia EMBEDDING_DIM floats sin consultar GetArrayLength (smolvectordb.cpp:97-100,
  114-117): un vector más corto produce lectura fuera de límites; uno más largo se trunca en silencio.
- S-03 Métrica (Insp :43-73): coseno por fuerza bruta (producto escalar / magnitudes; magnitud del registro precalculada) con montículo
  de k mejores; O(N·D) por consulta; sin índice ANN. Vector nulo → NaN (sin control).
- S-04 Persistencia: ninguna (std::vector en memoria); close() hace delete del handle (smolvectordb.cpp:136-140); sin protección contra
  uso tras close ni doble close (Kotlin no anula el handle); sin sincronización entre hilos.
- S-05 Construcción (Insp CMakeLists.txt:26-37): biblioteca SHARED con VectorDB.cpp y smolvectordb.cpp (este incluye al primero), enlaza
  android y log; build.gradle.kts: NDK 27.2.12479018, minSdk 24, 16 KB page sizes, Release.
- S-06 Pruebas (Insp SmolVectorDBTests.kt:26-45): una prueba instrumentada inserta vectores de 3 floats y espera «one» como vecino de
  (0.8,0.1,0.1). Con EMBEDDING_DIM=328 el escenario lee fuera de límites. Ejecutado en host (/tmp/exp142/retrieval/smolvectordb,
  evidencia smolvectordb-evidence.json): ASan heap-buffer-overflow al copiar como el JNI; con vectores rellenos a 328 el ranking es el
  esperado. La prueba no demuestra el contrato (su resultado en dispositivo dependería de memoria adyacente).
- S-07 Integración (Insp): app/build.gradle.kts:95-96 depende solo de :smollm y :hf-model-hub-api; ninguna referencia a smolvectordb
  fuera del módulo; ni app ni smollm producen embeddings (búsqueda «embedding» sin resultados en app/ y smollm/). Módulo huérfano:
  NO hay RAG ni búsqueda semántica en SmolChat. Corrobora la 1.4.1 («no aparece referenciado desde app/»), ahora con build.gradle.
- Disposición SmolVectorDB: NOT_APPLICABLE como mecanismo (sin persistencia, sin identidad, dimensión fija, contrato inseguro);
  EXTENDS_EXISTING solo como contraejemplo para la matriz §97 (una biblioteca vectorial no es RAG ni índice con ciclo de vida).

## Android-Document-QA (https://github.com/shubham0204/Android-Document-QA, e9d340357fae749134fd9443a5921e1a1add305a,
## árbol fbe2ecb12434093b3c10b8e75879aa15e8259a39, main, 2026-01-03, Apache-2.0, sin submódulos; /tmp/ref142/Android-Document-QA, 193 MB) — §91 (hito 3)
- DQ-01 Pipeline (Insp DocsViewModel.kt:157-195): lector por tipo (PDF/DOCX/MD/TXT) → Document(docText completo) → WhiteSpaceSplitter
  (chunkSize 500 caracteres, solapamiento 50) → embedding por fragmento (all-MiniLM-L6-V2.onnx en assets, 90 430 986 B, con
  sentence_embeddings.aar + onnxruntime-android 1.17.0, app/build.gradle.kts:89-90) → ObjectBox Chunk.
- DQ-02 Índice (Insp DataModels.kt:8-15): ObjectBox 4.2.0 con @HnswIndex(dimensions = 384) sobre chunkEmbedding (ANN HNSW); no
  declara distanceType (métrica por omisión de ObjectBox no verificada aquí). ChunksDB.getSimilarChunks pide 25 vecinos y toma
  subList(0, n=5) (ChunksDB.kt:41-58): con menos de 5 fragmentos lanza IndexOutOfBoundsException (semántica de Kotlin; inferencia, no ejecutado).
- DQ-03 Identidad: Chunk sin posición, sin identidad del modelo ni dimensión registrada; Document sin hash (docId autoincremental).
  Los fragmentos de solapamiento se AÑADEN al final de la lista del párrafo (WhiteSpaceSplitter.kt:42-56), no intercalados: el orden
  no refleja la posición en el texto. Sin referencia a página ni a instante.
- DQ-04 Atomicidad: documento insertado antes de los fragmentos y cada fragmento con put individual (sin transacción): un fallo
  intermedio deja un índice parcial; eliminar = dos operaciones separadas (DocsViewModel.kt:150-153). Contraste: PrismLocal (ingesta
  atómica) y OGAM (transacciones en clearChunks/appendChunks/putVectors/commitEmbeddingModel).
- DQ-05 Generación (Insp ChatViewModel.kt:169-205): la consulta exige LLM (Gemini en la nube con clave, o modelo local MediaPipe
  tasks-genai 0.10.29 LlmInference); los 5 fragmentos se concatenan en $CONTEXT; el usuario ve los fragmentos recuperados junto a la
  respuesta (RetrievedContext). No hay búsqueda sin generación. Con Gemini, los fragmentos salen del dispositivo (privacidad).
- DQ-06 Defecto lateral (Insp DocsViewModel.kt:117-130): la ruta por URL copia el InputStream a un archivo y después pasa el MISMO
  stream ya consumido a addChunksFromInputStream (inferencia: se leería vacío). Irrelevante para ehangor salvo como ejemplo.
- Disposición: EXTENDS_EXISTING como contraejemplo (RAG mínimo sin identidad del codificador, sin atomicidad, sin posición) frente a
  H-12; NOT_APPLICABLE como mecanismo. Pruebas: ninguna en el repositorio (git ls-files sin src/test ni androidTest).

## Sentence-Embeddings-Android (https://github.com/shubham0204/Sentence-Embeddings-Android, 3945171c033e9369f340bed1b82aa118ac4f0dda,
## árbol d6cee867e799bbb62bddbbf951f5387e2c6e94f8, main, 2025-09-28, Apache-2.0, sin submódulos; /tmp/ref142/Sentence-Embeddings-Android, 89 MB)
- SE-01 SentenceEmbedding (Insp SentenceEmbedding.kt:23-131): ONNX Runtime + tokenizador HF en Rust (rs-hf-tokenizer, JNI);
  entradas input_ids, attention_mask y opcional token_type_ids; salida 3D → mean pooling con máscara (:96-117) → normalización L2
  opcional (:120-125); NNAPI FP16 o XNNPACK opcionales. Sin truncado explícito a la longitud máxima del modelo en el código Kotlin
  (depende de tokenizer.json; no verificado). Modelos de la demo: all-minilm-l6-v2, bge-small-en-v1.5, snowflake-arctic-embed-s
  (Config.kt:12-49), todos con normalizeEmbeddings=true; Document-QA usa normalizeEmbeddings=false.
- SE-02 Model2Vec (Insp rs-model2vec/src/static_model.rs:20-102; model2vec/…/Model2Vec.kt): embeddings ESTÁTICOS (tabla
  safetensors «embeddings» + media de los vectores de los tokens), sin red neuronal en consulta; demo con potion-base-8M (256 dim,
  Model2VecTest.kt:21; embeddings.safetensors 30 236 760 B). Observaciones de código: (a) encode() recorre las secuencias con rayon
  par_iter y hace push en un Vec protegido por Mutex en orden de terminación (:68-86): para lotes >1 el orden de salida NO está
  garantizado respecto de la entrada (inferencia del investigador a partir del código; no ejecutado); (b) asume f32 sin comprobar
  dtype; (c) secuencia sin tokens → división por cero; (d) mmap y luego to_vec copia la tabla completa a memoria (:33-36);
  (e) Model2Vec.kt libera en finalize() (no determinista). Prueba Model2VecTest.kt:24-30 solo afirma tamaño 1 y 256 dimensiones de
  una frase; la llamada con 2 frases no se verifica.
- SE-03 download_models.sh descarga con wget --no-check-certificate (desactiva la verificación TLS): NO ejecutado (§13).
- SE-04 Metadatos HF (API accesible 2026-11-29): sentence-transformers/all-MiniLM-L6-v2 sha 1110a243…, apache-2.0, language en;
  minishlab/potion-base-8M bf8b0566…, mit, sin idioma declarado; minishlab/potion-multilingual-128M 73908c34…, mit, 102 entradas de
  idioma; paraphrase-multilingual-MiniLM-L12-v2 e8f8c211… (ya en la 1.4.1), apache-2.0, multilingual.
- Aporte diferencial: (1) separación codificador/índice como biblioteca (útil conceptualmente: el codificador es un artefacto con
  identidad propia); (2) existencia de embeddings estáticos baratos (Model2Vec) como alternativa intermedia entre búsqueda textual y
  embeddings neuronales (hipótesis a cualificar: calidad multilingüe no evaluada); (3) configuración del codificador (pooling,
  normalización, token_type_ids, tensor de salida) forma parte de la identidad del espacio vectorial: Document-QA y la demo usan el
  mismo MiniLM con normalización distinta. Disposición: EXTENDS_EXISTING (R-42, H-12; on-device §3 familia «Embeddings»); DEFERRED la
  selección de modelo.

## Referencias visuales (§91) — aplicabilidad, NO adquiridas (solo identidad por ls-remote y README por raw en commit fijo)
- CLIP-Android 34f81394847d1fd2fcb9ed5367d48005f5bdddfd: README declara clasificación zero-shot y búsqueda texto-imagen con clip.cpp
  (ggml). Relación: «localizar contenido por lo que muestra» = CAP-AI-11 (diferida, sin necesidad). Disposición: DEFERRED (condicionada a
  que el Responsable amplíe NEED-04 a lo visual); Gallery Video Moment Finder (1.4.1, H-11) ya cubre el precedente de ventanas temporales.
- Segment-Anything-Android 5efe3b59b5478c5f3bcd62cda062e95554c53936: segmentación SAM/SAM2 con onnxruntime, sin texto como prompt,
  inferencia «quite high» (README). Ninguna necesidad de ehangor (no hay edición de imagen/vídeo). NOT_APPLICABLE.
- Depth-Anything-Android f4adf9918b13db754fcf83fd7d8553f8f6d55b58: estimación de profundidad monocular. NOT_APPLICABLE.

## §126 Búsqueda entre transcripciones — experimento aislado (hito 4)
- X-01 (Ejecutado; /tmp/exp142/retrieval/fts, fts-evidence.json; script sha256 50347edd…): SQLite 3.53.1 FTS5 (stdlib Python 3.13.18)
  sobre 10 segmentos sintéticos temporizados (es/ru/zh/en). Un término exacto devuelve el segmento con transcript_id, start_s y end_s
  → navegación al instante SIN LLM ni embeddings. Frase entre comillas y filtro por idioma (columna de metadatos) funcionan.
  Límites observados: diacríticos (solo remove_diacritics 2 iguala «anadimos»/«Añadimos»); flexión rusa («рецепта» no encuentra
  «рецепт» con ningún tokenizador; el prefijo «рецеп*» sí); chino: unicode61 trata una cláusula sin espacios como un token (palabra de 2
  caracteres no encontrada), trigram encuentra subcadenas ≥3 caracteres, no de 2; concepto en otro idioma («oven») no se encuentra.
  Conclusión (inferencia acotada al experimento): la búsqueda textual cubre localizar términos exactos con su instante; la semántica o la
  traducción de la consulta solo añaden valor para sinónimos, flexión y consultas en otro idioma; ninguna exige generación (RAG).
- X-02 Contraste OGAM: su FTS5 usa unicode61 remove_diacritics 0 + tokenchars índicos (store.ts:61-65): mismo límite de diacríticos y
  CJK que X-01 (inferencia por igualdad de configuración del tokenizador; OGAM no ejecutado).

## PROPUESTAS INTEGRABLES (texto exacto; no aplicadas en commits del frente)

### 1. Fila CSV — doc/engineering/document-disposition.csv
knowledge-base/research/search-and-retrieval-analysis.rst,"Conocimiento investigado sobre búsqueda textual, búsqueda semántica, recuperación de fragmentos y RAG en las referencias, ciclo de vida de embeddings e índices y su relación con la búsqueda entre transcripciones de ehangor, con evidencia y disposición por hallazgo",Canónica,"Nuevo en la instrucción ehangor 1.4.2 (§44–§46, §87, §91, §126): análisis estático y dos experimentos aislados fuera del repositorio",PRESERVE,doc/knowledge-base/research/search-and-retrieval-analysis.rst,NONE,"Investigación especializada (1.4.2): búsqueda, recuperación e índices de embeddings no tienen autoridad con este detalle; las propuestas para la matriz §97, el dominio (F-06), R-42 y el inventario quedan en su §12","Referencias externas en `/tmp/ref141` y `/tmp/ref142` y evidencias en `/tmp/exp142/retrieval` no persistentes: la evidencia queda en rutas, líneas, commits y SHA-256",Construcción con `-W`; enlaces del verificador

### 2. Índice — doc/knowledge-base/index.rst
- Tabla «research/» (línea 30): añadir al final de la lista:
  , :doc:`Búsqueda, recuperación e índices de embeddings </knowledge-base/research/search-and-retrieval-analysis>`
- toctree (tras `research/multiplatform-organization-analysis`, línea 66):
     research/search-and-retrieval-analysis

### 3. Inventario — doc/knowledge-base/research/reference-inventory.rst
Tabla «Identidad, revisión y disponibilidad (campos 1 a 13)» de la sección de aplicaciones de IA local (tras SmolChat):
   * - **Android-Document-QA**. shubham0204, app Android de preguntas sobre documentos con RAG
     - ``https://github.com/shubham0204/Android-Document-QA``
     - ``/tmp/ref142/Android-Document-QA``
     - ``main`` en ``e9d340357fae749134fd9443a5921e1a1add305a`` (árbol ``fbe2ecb12434093b3c10b8e75879aa15e8259a39``)
     - 2026-01-03
     - limpio; superficial (1 commit); sin filtro; sin submódulos
     - Copia de trabajo completa (193 MB, incluye ``all-MiniLM-L6-V2.onnx`` de 90 MB y ``sentence_embeddings.aar``); pruebas: 0 rutas
     - Apache-2.0
   * - **Sentence-Embeddings-Android**. shubham0204, bibliotecas Android de embeddings (ONNX y Model2Vec)
     - ``https://github.com/shubham0204/Sentence-Embeddings-Android``
     - ``/tmp/ref142/Sentence-Embeddings-Android``
     - ``main`` en ``3945171c033e9369f340bed1b82aa118ac4f0dda`` (árbol ``d6cee867e799bbb62bddbbf951f5387e2c6e94f8``)
     - 2025-09-28
     - limpio; superficial (1 commit); sin filtro; sin submódulos
     - Copia de trabajo completa (89 MB); pruebas: 1 ruta (``Model2VecTest.kt``, no ejecutada)
     - Apache-2.0
   * - **CLIP-Android**. shubham0204
     - ``https://github.com/shubham0204/CLIP-Android``
     - Sin copia (solo ``git ls-remote`` y ``README.md`` en el commit)
     - ``HEAD`` en ``34f81394847d1fd2fcb9ed5367d48005f5bdddfd``
     - 2026-11-29 (consulta)
     - —
     - Solo README
     - No verificada
   * - **Segment-Anything-Android**. shubham0204
     - ``https://github.com/shubham0204/Segment-Anything-Android``
     - Sin copia (solo ``git ls-remote`` y ``README.md`` en el commit)
     - ``HEAD`` en ``5efe3b59b5478c5f3bcd62cda062e95554c53936``
     - 2026-11-29 (consulta)
     - —
     - Solo README
     - No verificada
   * - **Depth-Anything-Android**. shubham0204
     - ``https://github.com/shubham0204/Depth-Anything-Android``
     - Sin copia (solo ``git ls-remote`` y ``README.md`` en el commit)
     - ``HEAD`` en ``f4adf9918b13db754fcf83fd7d8553f8f6d55b58``
     - 2026-11-29 (consulta)
     - —
     - Solo README
     - No verificada
Tabla «Conocimiento y disposición (campos 14 a 20)»:
   * - Android-Document-QA
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §7.1
     - SR-09
     - Contraejemplo de índice sin identidad, atomicidad ni posición
     - Consulta siempre con LLM (Gemini en la nube o local)
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING`` (contraejemplo), ``NOT_APPLICABLE`` como mecanismo
     - Ninguna
     - Profunda (1.4.2)
   * - Sentence-Embeddings-Android
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §7.2
     - SR-10, SR-11, SR-12
     - Configuración del codificador como identidad; embeddings estáticos
     - ``download_models.sh`` desactiva TLS; orden de lotes de Model2Vec sin verificar
     - Permisiva: copiable o adaptable con aviso y atribución; ``EXTENDS_EXISTING``; ``DEFERRED`` (modelos)
     - Ejecutar Model2Vec con lotes (SR-12); cualificar codificadores multilingües si entra la búsqueda semántica
     - Profunda (1.4.2)
   * - CLIP-Android
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §8
     - SR-16
     - Solo si NEED-04 se amplía a lo visual (CAP-AI-11)
     - Sin copia
     - ``DEFERRED``
     - Ninguna sin necesidad
     - Solo aplicabilidad (1.4.2)
   * - Segment-Anything-Android
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §8
     - SR-17
     - Ninguna
     - Sin copia
     - ``NOT_APPLICABLE``
     - Ninguna
     - Solo aplicabilidad (1.4.2)
   * - Depth-Anything-Android
     - :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §8
     - SR-17
     - Ninguna
     - Sin copia
     - ``NOT_APPLICABLE``
     - Ninguna
     - Solo aplicabilidad (1.4.2)
Cambios a filas existentes (preservando lo anterior, §162):
- Off Grid AI, campo «Licencia»/restricciones: añadir «``@offgrid/rag`` = ``file:../shared/packages/rag``; repositorio ``off-grid-ai/shared`` privado (CI con token, ``.github/actions/setup-mobile/action.yml:53-60``; ``ls-remote`` anónimo pide credenciales, 2026-11-29)». Hallazgos: añadir SR-01 a SR-07 (búsqueda y recuperación). Nota: la fila dice «filtro blob:limit=5242880» pero el GGUF de 25 MB está en la copia de trabajo (blob c475049f leído); la coordinación debe comprobar la descripción de la copia.
- SmolChat, hallazgos: «Sin hallazgo propio (§6)» → añadir «SR-08 (búsqueda y recuperación, §6): smolvectordb no integrado (app/build.gradle.kts:95-96), dimensión fija 328, prueba instrumentada fuera de límites (Ejecutado en host)». Disposición anterior EXTENDS_EXISTING se conserva para R-39; SmolVectorDB: NOT_APPLICABLE.

### 4. Matriz §97 — fila «Embedding Index Lifecycle» (para la autoridad que construya la matriz)
| Responsabilidad | Necesidad | Contrato esperado | Implementación existente | Evidencia | Pruebas | Cobertura | Restricciones | Disposición | Relación funcional | Trabajo futuro |
| Embedding Index Lifecycle | Buscar por significado entre transcripciones y derivados sin mezclar vectores incompatibles (NEED-04, CAP-AI-12) | Cada vector solo se compara con vectores de la misma identidad (codificador por contenido + configuración + revisión de la entrada + unidad); cambiar de codificador o crear una revisión no deja un índice mezclado; el índice anterior sigue válido hasta publicar el nuevo completo, o se declara la degradación a búsqueda textual | Ninguna en ehangor | OGAM: vaciado transaccional + re-embedding perezoso (store.ts:383-395; embedding.ts:74-89); PrismLocal: identidad por vector (1.4.1); contraejemplos SmolVectorDB y Document-QA | OGAM searchModelChange/searchModelSwitch.integration.test.ts (no ejecutadas) | No cubierta | Motor @offgrid/rag privado; ningún codificador multilingüe cualificado | DEFERRED (sin caso de uso de búsqueda semántica) | C17, F-06, CAP-AI-12, R-42, DC-26, DC-27, RC-38, IN-14 | Decidir si la búsqueda semántica entra en el alcance; si entra, identidad del índice en el modelo del dominio |
Nota §98/§99: la búsqueda textual (sin índice de embeddings) NO necesita esta responsabilidad; no justifica un segundo sistema de trabajos: un reindexado sería un trabajo más de la cola existente (inferencia).

### 5. Propuestas para el agente de dominio sobre F-06
(a) F-06 se satisface sin inferencia con búsqueda textual sobre segmentos con intervalo (SR-13, Ejecutado); semántica = ampliación opcional (CAP-AI-12).
(b) Resultado de búsqueda = segmento (DC-26) de una revisión (DC-27) con su intervalo; segmento sin tiempos (IN-16) se encuentra pero no permite navegar al instante.
(c) Preguntas nuevas para Q-list: ¿un índice de búsqueda es resultado derivado con procedencia (RC-38) o representación interna sin identidad de dominio? ¿se busca en la revisión vigente, en todas o en una elegida?
(d) Búsqueda por idioma: la tokenización por idioma condiciona el resultado (diacríticos, flexión rusa, escrituras sin espacios; §9.2); condición, no tecnología.
(e) RAG = generación de información, no búsqueda; sin caso de uso; no fundir con F-06.

### 6. Riesgos — R-42 (ampliación, no riesgo nuevo)
Añadir a la respuesta/evidencia de R-42: «La compatibilidad de un vector depende también de la configuración del codificador y de la revisión de su entrada; un índice que se vacía al cambiar de codificador degrada la búsqueda hasta reindexar (búsqueda y recuperación, SR-03, SR-10, SR-15)».

## Verificación y commit (hito final)
- Gates (árbol de trabajo con propuestas 1 y 2 aplicadas y vista regenerada SOLO en el árbol): format, lint, types, architecture,
  requirements, docs (check_links 0 rotos, disposición 293/293 sin problemas, report identity 0, diagramas 0, sphinx -E -W OK), tests:
  los siete PASSED. Registro: /tmp/exp142/retrieval/run_checks-worktree.log.
- Archivos compartidos restaurados con git checkout antes del commit. Commit a798003 (ws/retrieval) «Add the search and retrieval
  analysis»: 1 archivo (doc/knowledge-base/research/search-and-retrieval-analysis.rst, +669). git show --stat confirma que no toca
  archivos prohibidos. Hook commit-msg activo; sin --no-verify; sin push.
- Sobre el commit limpio: check_links 0 rotos; report identity OK; document_disposition informa «missing row» (1 problema) y Sphinx
  -W fallaría por documento fuera de toctree: ESPERADO hasta que la coordinación integre las propuestas 1 y 2.
- Métricas: hallazgos nuevos 13 (SR-02, SR-03, SR-04, SR-05, SR-06, SR-08…SR-15 salvo reutilizados), reutilizados 2 (PrismLocal identidad
  por vector; búsqueda exacta sin inferencia de on-device §2.2), corroborados 3 (SR-01 datos §45; SR-08 SmolVectorDB no integrado;
  @offgrid/rag ausente), no verificados 2 (SR-06, SR-12), no aplicables 3 (SmolVectorDB, Document-QA como mecanismo, SAM/Depth).
  Experimentos ejecutados: 3 (lector GGUF, arnés ASan SmolVectorDB, FTS5 segmentos), todos fuera del repositorio.
- Pendiente: integrar propuestas (coordinación); SR-12 por ejecución; cualificación de codificadores multilingües si entra la búsqueda
  semántica; tokenizadores ICU/lematización para ru/zh.
- Memoria (para la sesión principal; no escrito): ninguna preferencia nueva del usuario observada en esta tarea.
