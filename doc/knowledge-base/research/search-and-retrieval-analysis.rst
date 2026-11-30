.. _knowledge-base-research-search-and-retrieval-analysis:

=====================================================
Búsqueda, recuperación e índices de embeddings
=====================================================

:Responsabilidad: conocimiento investigado sobre búsqueda textual, búsqueda semántica, recuperación de fragmentos y generación aumentada por recuperación (RAG) en las referencias asignadas, sobre el ciclo de vida de los embeddings y de sus índices y sobre su relación con la necesidad de ehangor de buscar entre transcripciones y navegar al instante; con la evidencia y la disposición de cada hallazgo.
:Estado: investigación diferencial del 2026-11-29 (instrucción ehangor 1.4.2, §44 a §46, §87, §91 y el lado de investigación del §126). Análisis estático de código más dos experimentos aislados fuera del repositorio (§9.2 y §6) y, en la ola 3 de la 1.4.2 (§188), la ejecución aislada del código de Model2Vec de Sentence-Embeddings-Android (§7.3). No se compiló ni se ejecutó ninguna aplicación de referencia ni se ejecutó ninguna de sus pruebas. No es una decisión ni una selección de tecnología, modelo, base de datos vectorial ni arquitectura.
:Fuentes: OGAM ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90`` (``/tmp/ref141/OGAM``); SmolChat-Android ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3`` (``/tmp/ref141/SmolChat-Android``); Android-Document-QA ``e9d340357fae749134fd9443a5921e1a1add305a`` y Sentence-Embeddings-Android ``3945171c033e9369f340bed1b82aa118ac4f0dda``, adquiridas con ``--depth 1`` en ``/tmp/ref142/``; README de CLIP-Android, Segment-Anything-Android y Depth-Anything-Android en commits fijos (§8); metadatos de la API de Hugging Face (§7.2); la investigación de la 1.4.1 en :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>` (PrismLocal, Off Grid AI, SmolChat, H-11 y H-12) y en :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>` (§2.2 y §3). Solo se citan rutas, líneas, símbolos y commits; no se copia código.
:Relación con ehangor: insumo para NEED-04, C17 y el candidato ``F-06`` (:doc:`trazabilidad </requirements/traceability>`), para CAP-AI-11 y CAP-AI-12 del :doc:`modelo de capacidades </analysis/capabilities>`, para DC-26 (Segmento), DC-27 (Revisión), RC-37, RC-38, IN-14 e IN-16 del :doc:`modelo del dominio </analysis/domain-model>`, para R-42 de la :doc:`lista de riesgos </project-management/risk-list>` y para la responsabilidad *Embedding Index Lifecycle* de la matriz diferencial del §97 de la instrucción.

1. Propósito, alcance y método
------------------------------

**Propósito.** La 1.4.1 registró que Off Grid AI hace RAG con un MiniLM dedicado, que PrismLocal etiqueta cada vector con la identidad del codificador y que el módulo ``smolvectordb`` de SmolChat no aparece referenciado desde la aplicación. La 1.4.2 pide verificar esos datos, inspeccionar el ciclo de vida de los embeddings y la reconstrucción de índices de OGAM, determinar si SmolVectorDB está integrado, investigar dos referencias nuevas y contrastar todo con la necesidad de ehangor. Un documento propio se justifica porque ninguna autoridad existente describe la búsqueda y la recuperación con este detalle: el análisis de aplicaciones de IA local las trata en una ficha por aplicación y el de inferencia local las trata como una actividad más (§2.2).

**Pregunta central (§126).** ¿Puede localizarse un fragmento relevante de una transcripción, con su instante, sin generar una respuesta con un LLM? ¿Qué añaden la búsqueda semántica y el RAG, y qué exigen?

**Niveles de evidencia (§16).** Cada hallazgo lleva uno: *Declarado* (documentación o comentario del proyecto), *Inspeccionado* (código localizado, con ruta y líneas), *Cubierto por pruebas* (prueba identificada y sus aserciones leídas, **no ejecutada**), *Ejecutado* (comportamiento reproducido en un experimento aislado), *Propuesto*, *Restringido*. «Inferencia» marca una conclusión del investigador que el código sugiere pero no demuestra.

**Límites.** ehangor no es una aplicación de chat ni de preguntas y respuestas sobre documentos (instrucción, §4). Interesan los mecanismos (identidad, persistencia, compatibilidad, reconstrucción, atomicidad, granularidad temporal), no los productos. No se elige base de datos vectorial (§46).

2. Recuperación diferencial (§15)
---------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema
     - Estado tras la 1.4.1
     - Aportación de la 1.4.2
   * - OGAM, RAG
     - MiniLM dedicado (``embedding.ts:11-16``), documento identificado por SHA-256 (``database.ts:2``); ``@offgrid/rag`` fuera del repositorio
     - Verificación de los siete datos del §45, lectura de los metadatos GGUF del modelo, ciclo de vida completo, ``withRebuildModel`` y ``commitEmbeddingModel``, búsqueda textual FTS5, pruebas; el paquete compartido está en un repositorio privado (§3.6)
   * - PrismLocal
     - Identidad del codificador por vector, ingesta atómica, coseno sin índice (H-12)
     - Se reutiliza como contraste; no se reinspecciona
   * - SmolChat, ``smolvectordb``
     - «No aparece referenciado desde ``app/`` en las búsquedas realizadas»
     - Corroborado con ``app/build.gradle.kts``; contrato, dimensión fija y prueba instrumentada inspeccionados; defecto de dimensión reproducido en un experimento aislado (§6)
   * - Búsqueda exacta sin inferencia
     - Declarada como actividad sin IA (inferencia local, §2.2)
     - Experimento aislado que localiza segmentos con su instante y mide dónde termina la búsqueda textual (§9.2)
   * - Document-QA, Sentence-Embeddings, referencias visuales
     - No investigadas
     - Investigadas (§7) o evaluadas por aplicabilidad (§8)

3. OGAM: Project Knowledge Base (§44)
-------------------------------------

La base de conocimiento por proyecto de OGAM tiene dos almacenes: ``rag.db`` guarda solo la pertenencia de cada archivo a un proyecto (``src/services/rag/database.ts:1-4``, ``:42-53``) y ``documents.db`` guarda el documento leído, sus páginas, fragmentos, vectores y el índice textual, compartido con los documentos adjuntos a un chat (``src/services/documents/store.ts:1-4``, ``:33-72``). La lectura, la fragmentación, el ranking y el re-embedding los hace el motor compartido ``@offgrid/rag/documents`` (``src/services/documents/index.ts:1-3``, ``:33-51``), que no está en el repositorio (§3.6).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto (§44)
     - Hallazgo
     - Evidencia
   * - Organización por proyectos
     - Fila ``rag_documents`` con ``project_id``, ``enabled`` y ``sync_id`` (UUID); índice por ``(project_id, enabled)``
     - Inspeccionado: ``rag/database.ts:42-84``. Cubierto por pruebas: ``__tests__/integration/knowledge-base/knowledgeDocumentIdentity.integration.test.ts:7-49``
   * - Importación
     - ``addFile`` conserva una copia del archivo y la registra; el texto pegado se escribe como ``.txt`` y entra por el mismo camino; la lectura continúa en segundo plano y se reanuda si se interrumpió
     - Inspeccionado: ``rag/index.ts:55-118``, ``:246-260``
   * - Segmentación
     - En el motor compartido; un comentario declara ``CHUNK_CHARS`` de unos 220 tokens dimensionado para los 256 de MiniLM. El fragmento guarda página, etiqueta, encabezado, texto, tokens y posición
     - Declarado: ``rag/embedding.ts:14-18``. Inspeccionado (esquema): ``documents/store.ts:45-48``. Algoritmo: no verificable (§3.6)
   * - Identidad de documentos
     - ``document_id`` = SHA-256 del archivo; duplicado rechazado por nombre, ruta o identidad
     - Inspeccionado: ``rag/database.ts:20-21``; ``rag/index.ts:59-71``
   * - Embeddings
     - Modelo dedicado integrado (MiniLM) o uno descargado elegido por el usuario; vectores normalizados L2 para comparar por producto escalar
     - Inspeccionado: ``documents/models.ts:108-131``; detalle en el §4
   * - Persistencia
     - SQLite (op-sqlite): ``attached_documents`` (estado, recuentos, ``embedder``, ``schema_version``), ``attached_document_pages``, ``attached_document_chunks`` (vector BLOB Float32), ``embedding_model`` (fila única), tabla FTS5. Las tablas del motor anterior (``rag_chunks``, ``rag_embeddings``) se eliminan una vez
     - Inspeccionado: ``documents/store.ts:33-72``, ``:257-279``; ``rag/database.ts:93-101``
   * - Búsqueda
     - Textual FTS5 con bm25, frases entre comillas y términos unidos con OR, tokenizador ``unicode61 remove_diacritics 0`` con caracteres índicos; vectorial por producto escalar. Sin reranker en el teléfono. La combinación de ambas la hace el motor compartido (inferencia a partir de ``DocumentTurnService({keyword, embed})``)
     - Inspeccionado: ``documents/store.ts:60-69``, ``:314-341``; ``documents/models.ts:101-103``; ``documents/index.ts:42-51``
   * - Recuperación
     - Pasajes con documento, página, posición y fragmento citables como ``[S#]``; ámbito limitado al proyecto del chat
     - Inspeccionado: ``documents/chatTurn.ts:26-52``. Cubierto por pruebas: ``__tests__/integration/rag/retrievalBudgetAndScope.test.ts:42-72``
   * - Generación de respuestas
     - Los pasajes solo se consumen por el LLM: en el prompt del turno (``prepareTurnDocuments``) o mediante la herramienta ``search_knowledge_base`` que el modelo invoca. No se localizó una pantalla de búsqueda de pasajes para el usuario sin LLM
     - Inspeccionado: ``documents/chatTurn.ts:141-178``; ``services/tools/handlers.ts:88``; consumidores: ``handlers.ts``, ``chatTurn.ts``, ``screens/ChatScreen/useChatGenerationActions.ts`` (búsqueda de ``searchDocumentsForTool`` y ``prepareTurnDocuments``)
   * - Eliminación
     - Borra la fila, la copia conservada si nadie más la usa y, mediante recolección, las entradas del índice no referenciadas
     - Inspeccionado: ``rag/index.ts:120-128``, ``:262-273``; ``documents/index.ts:58-66``
   * - Actualización
     - No hay operación «actualizar documento»: un archivo modificado tiene otro SHA-256 y entraría como documento distinto (inferencia); activar o desactivar es la única modificación
     - Inspeccionado: ``rag/index.ts:142-153``
   * - Privacidad
     - Almacenamiento local; la sincronización con equipos emparejados emite mutaciones de pertenencia
     - Inspeccionado: ``rag/index.ts:83-88``, ``:126``, ``:190-228``

3.1 Declarado frente a código
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``docs/ARCHITECTURE.md:227-258`` describe ``chunking.ts``, ``retrieval.ts``, ``vectorMath.ts``, un singleton ``ragService`` y vectores en una «columna JSON». Ninguno existe en ``25ed01f``: ``src/services/rag/`` contiene ``database.ts``, ``embedding.ts``, ``index.ts`` y ``pastedNote.ts``, y el vector es un BLOB. El documento describe el motor anterior (cuyas tablas ``database.ts:93-101`` elimina). **Conclusión:** ``ARCHITECTURE.md`` no sirve como evidencia de la base de conocimiento actual. El ``README.md:98`` declara recuperación «via cosine similarity»; el código normaliza y usa producto escalar, que es equivalente para vectores unitarios.

3.2 Restricción: el motor compartido
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``@offgrid/rag`` es ``file:../shared/packages/rag`` (``package.json:51``). La integración continua clona ``off-grid-ai/shared`` con un token privado (``.github/actions/setup-mobile/action.yml:53-60``) y un ``git ls-remote`` anónimo pide credenciales (2026-11-29). La aplicación de escritorio (``off-grid-ai/desktop`` ``fe1b086``, clonada por otro frente) depende del mismo paquete. **Restringido:** la fragmentación, el ranking híbrido, el re-embedding perezoso y la comparación de la identidad ``embedder`` no son verificables en código. Las pruebas de integración de OGAM ejecutan ese motor real (``__tests__/harness/documentEngine.ts:5-6``) y por eso no pueden ejecutarse sin él. La 1.4.1 ya registró la ausencia; la 1.4.2 identifica el repositorio y su carácter privado.

4. OGAM: ciclo de vida de los embeddings (§45)
----------------------------------------------

4.1 Verificación de los antecedentes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dato
     - Resultado
     - Evidencia
   * - ``all-MiniLM-L6-v2-Q8_0.gguf``
     - Correcto. Está en Git dos veces con el mismo blob ``c475049f…`` (``ios/`` y ``android/app/src/main/assets/models/``), 25 008 064 B, SHA-256 ``263215c3cadd6e16740741a7624ab4cbb6c8e777688bd5331ecfbf5681c2f8ed``
     - Inspeccionado: ``src/services/rag/embedding.ts:11``; ``git ls-files -s``
   * - Dimensión 384
     - Correcto para el modelo integrado; para un modelo elegido se lee ``bert.embedding_length``
     - Inspeccionado: ``embedding.ts:12``, ``:220-224``. Ejecutado: metadatos GGUF (``bert.embedding_length`` 384)
   * - Contexto 512
     - Correcto como máximo: ``n_ctx = min(512, bert.context_length)``, con un mínimo de 256 para que quepa un fragmento
     - Inspeccionado: ``embedding.ts:13``, ``:19``, ``:225``. Ejecutado: ``bert.context_length`` 512
   * - Memoria residente de 90 MB
     - Es una **estimación declarada en un comentario** («~25MB Q8 weights + working set + 512-ctx KV»), no una medida; para un modelo descargado se reserva el tamaño del archivo más 128 MB
     - Declarado: ``embedding.ts:22-23``. Inspeccionado: ``:236``
   * - Tiempo límite de 30 s
     - Correcto: carrera con un temporizador que libera el bloqueo global y libera después el contexto huérfano si la carga termina tarde
     - Inspeccionado: ``embedding.ts:24-46``, ``:257-261``. Cubierto por pruebas: ``__tests__/unit/services/rag/embedding.test.ts:85-95``
   * - Integración mediante llama.rn
     - Correcto: ``initLlama`` con ``embedding: true``, ``use_mmap``, 2 hilos, GPU según el ajuste «Fastest» con caída a CPU
     - Inspeccionado: ``embedding.ts:246-268``
   * - Registro de residencia
     - Correcto y atómico: se registra **dentro** del bloqueo global de carga; expulsable solo si no hay operación activa
     - Inspeccionado: ``embedding.ts:233-286``, ``:237``. Cubierto por pruebas: ``embedding.test.ts:77-83``, ``:133-138``

**Metadatos del modelo integrado (Ejecutado).** Un lector GGUF propio (``/tmp/exp142/retrieval/scripts/gguf_meta.py``, salida ``minilm-gguf-meta.json``; ambos conservados en ``.agents/workspace/search-and-retrieval-research/``, ``scripts/`` y ``results/``) leyó: ``general.architecture`` ``bert``, ``general.name`` ``all-MiniLM-L6-v2``, 6 bloques, ``bert.pooling_type`` 1 (media), ``general.file_type`` 7 (Q8_0), vocabulario WordPiece de 30 522 entradas. La ficha de Hugging Face de ``sentence-transformers/all-MiniLM-L6-v2`` (``1110a243…``) declara ``language: en`` y apache-2.0 (API consultada el 2026-11-29). **Consecuencia para ehangor (inferencia):** el codificador integrado de OGAM es monolingüe inglés; no sirve tal cual para transcripciones en ruso o chino ni para consultas en otro idioma (§9).

4.2 Ciclo de vida
~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto (§45)
     - Hallazgo
     - Evidencia
   * - Carga
     - Perezosa y única (``load`` reutiliza la promesa en curso); el modelo integrado se copia de los recursos al directorio de documentos; el elegido se valida antes de cargar: solo codificadores BERT con *pooling* media o CLS y al menos 256 tokens
     - Inspeccionado: ``embedding.ts:190-226``, ``:317-330``. Cubierto por pruebas: ``embedding.test.ts:35-75``; ``__tests__/integration/documents/searchModelChange.integration.test.ts:74-82``
   * - Identidad de embeddings
     - ``getModelId()``: el identificador de la selección (en las pruebas, ``org/repo@commit/archivo.gguf``) o el nombre del archivo integrado. Cada documento guarda ``embedder`` y ``schema_version``; la caché de vectores de herramientas usa ``modelId:hash(texto)`` y comprueba la dimensión. **No** es un hash del archivo del modelo: un cambio del archivo integrado sin cambio de nombre no cambiaría la identidad (inferencia)
     - Inspeccionado: ``embedding.ts:67-72``; ``documents/models.ts:120-122``; ``documents/store.ts:40``; ``services/toolEmbeddingRouter.ts:145-149``. Cubierto por pruebas: ``__tests__/integration/chat/toolEmbeddingStaleDim.redflow.test.ts:30-73``
   * - Compatibilidad de índices
     - Garantizada por **vaciado**, no por comparación: al cambiar de modelo se borran todos los vectores en la misma transacción que la nueva selección, de modo que nunca se ordenan vectores de dos modelos juntos
     - Inspeccionado: ``documents/store.ts:383-395``
   * - Generación
     - Secuencial por fragmento; cada vector se valida (longitud igual a la dimensión, valores finitos, no todo cero) y se normaliza
     - Inspeccionado: ``embedding.ts:332-365``; ``documents/models.ts:108-113``
   * - Persistencia
     - BLOB Float32 por fragmento, escrito en transacción; lectura copiando los bytes de la vista
     - Inspeccionado: ``documents/store.ts:128-141``, ``:257-279``
   * - Liberación
     - ``unload`` libera el contexto y el registro de residencia; tolera un puente ya destruido
     - Inspeccionado: ``embedding.ts:367-381``. Cubierto por pruebas: ``embedding.test.ts:124-143``, ``:192-199``
   * - Reconstrucción
     - Ver el §5
     - —
   * - Cancelación
     - ``AbortSignal`` en la descarga (detiene la transferencia y borra el parcial) y comprobación antes de confirmar el cambio; **no** cancela una operación nativa de embedding en curso
     - Inspeccionado: ``embedding.ts:134-188``; ``documents/embeddingModel.ts:45-47``, ``:79-86``. Sin prueba de cancelación identificada
   * - Recuperación
     - Ante errores nativos reconocibles (``ggml``, ``abort``, ``alloc``, ``OOM``) descarga el modelo «por seguridad» y relanza; un documento cuyo embedding falla conserva el archivo y sigue encontrándose por palabra clave
     - Inspeccionado: ``embedding.ts:345-356``. Cubierto por pruebas: ``embedding.test.ts:166-189``; ``__tests__/integration/knowledge-base/kbIndexEmbedFailKeepsFile.rendered.test.tsx:19-40``

4.3 Pruebas nativas de empaquetado
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``android/app/src/test/java/ai/offgridmobile/rag/EmbeddingModelAssetTest.kt`` (Robolectric, SDK 33) afirma que el recurso existe (``:24-29``), pesa más de 1 MB (``:32-38``), empieza por la marca ``GGUF`` (``:41-52``) y sigue legible sin compresión (``:55-72``, ligado a ``noCompress 'gguf', 'pte'`` de ``android/app/build.gradle:163-164``). ``ios/OffgridMobileTests/EmbeddingModelBundleTests.swift`` afirma lo mismo en el *bundle* (``:89-131``) y que se copia al directorio de documentos con el mismo tamaño (``:135-166``). **Cubierto por pruebas, no ejecutado.** Solo prueban el empaquetado: ninguna afirma dimensión, carga, embeddings ni índice. Que existan no demuestra que el modelo produzca vectores útiles.

5. OGAM: reconstrucción de índices (§46)
----------------------------------------

**Mecanismo (Inspeccionado).** ``EmbeddingModelChanger.install`` (``src/services/documents/embeddingModel.ts:65-97``) descarga el candidato, toma el bloqueo de operaciones (``runExclusive``) y llama ``withRebuildModel(model, rebuild)`` (``src/services/rag/embedding.ts:74-89``), que: espera una carga en curso; **descarga el modelo cargado**; fija ``pendingModel``; carga el nuevo; produce un vector de prueba (``'Embedding compatibility test.'``); ejecuta ``rebuild``; ante error descarga y relanza; al final limpia ``pendingModel``. El ``rebuild`` real no reconstruye nada: llama ``commitEmbeddingModel`` (``documents/store.ts:388-395``), que en una transacción pone ``vector = NULL`` en todos los fragmentos, ``embedded_count = 0``, ``embedder = 'none'``, ``map = NULL`` y sustituye la selección. El re-embedding es **perezoso**: cada documento se vuelve a vectorizar cuando se usa y, mientras tanto, responde la búsqueda textual (declarado en ``store.ts:383-387`` y ``embeddingModel.ts:1-2``; el código del motor que lo hace es restringido, §3.2).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - ¿Preserva…? (§46)
     - Ante un fallo de carga, de prueba o una cancelación
     - Tras un cambio confirmado
     - Evidencia
   * - Modelo anterior (selección almacenada)
     - Sí: la confirmación no ocurre
     - No: queda sustituido (la vuelta al integrado es otro cambio)
     - Cubierto por pruebas: ``searchModelChange.integration.test.ts:48-61`` (``activeEmbeddingModel()`` sigue ``null`` y el mensaje dice «The previous model is still active»)
   * - Modelo anterior (cargado en memoria)
     - No: se descargó al empezar; se recarga de forma perezosa en el siguiente uso
     - No
     - Inspeccionado: ``embedding.ts:76-77``, ``:83-85``
   * - Índice anterior (vectores)
     - Sí
     - **No**: se borran todos; no hay índice paralelo ni publicación de un índice nuevo completo
     - Inspeccionado: ``store.ts:388-395``. Cubierto por pruebas: ``searchModelSwitch.integration.test.ts:109-139`` (``embeddedCount`` pasa a 0)
   * - Identidad de documentos
     - Sí
     - Sí (SHA-256 del archivo; páginas y fragmentos se conservan)
     - Inspeccionado: ``store.ts:388-395`` solo toca vectores y recuentos
   * - Resultados válidos
     - Sí
     - Parcialmente: la búsqueda textual sigue respondiendo; los resultados semánticos desaparecen hasta el re-embedding
     - Cubierto por pruebas: ``searchModelSwitch.integration.test.ts:125-134``
   * - Configuración
     - Sí
     - Se sustituye en la misma transacción
     - Inspeccionado: ``store.ts:392-393``
   * - Estado ante errores
     - Coherente: selección y vectores intactos; modelo descargado; mensaje persistente hasta reintentar o descartar
     - —
     - Inspeccionado: ``embeddingModel.ts:88-93``

**Condiciones de publicación del nuevo modelo (Inspeccionado).** (1) El archivo llega completo, con el tamaño esperado y, si el catálogo la da, la suma SHA-256 (``embedding.ts:174-179``); (2) cabe en el presupuesto de memoria (``:239-241``); (3) su cabecera GGUF cumple el contrato BERT (``:210-224``); (4) carga dentro del tiempo límite; (5) produce un vector válido; (6) no se canceló antes de confirmar (``embeddingModel.ts:80``, ``:83``). Lo que se publica es la **selección**, no un índice: el índice nuevo se construye después, documento a documento.

**Relación con el modelo conceptual de ehangor (Evaluado frente a DC-26, DC-27, RC-37, RC-38, IN-14).**

- *Procedencia.* OGAM registra de qué modelo procede un vector solo a nivel de documento (``embedder``) y con un identificador que no es el contenido del modelo. Un índice de ehangor derivado de transcripciones es un resultado derivado más (inferencia): su procedencia incluiría la revisión de la transcripción (RC-38), el codificador con identidad de contenido y su configuración (*pooling*, normalización, prefijos), y la unidad indexada (segmento o ventana de segmentos).
- *Revisión.* OGAM no tiene revisiones: el documento cambia de identidad si cambia el archivo. En ehangor, corregir una transcripción crea una revisión (DC-27) que no modifica la anterior ni sus derivados (IN-14); el índice de la revisión anterior dejaría de ser reutilizable para la nueva sin borrarse. El vaciado global de OGAM contradice esa preservación si se aplicara a ehangor (inferencia).
- *Validez.* OGAM decide la validez de un vector por igualdad de ``embedder`` y por el vaciado al cambiar de modelo; PrismLocal la decide por igualdad de la identidad del codificador por vector (SHA-256 del modelo, revisión y época; :doc:`aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>`, §5.5). Las dos son compatibles con IN-14 solo si la identidad incluye también la revisión de la entrada.
- *Regeneración selectiva.* El re-embedding perezoso por documento de OGAM es una forma de regeneración selectiva por unidad (documento), disparada por el uso. Para ehangor la unidad natural sería el segmento (DC-26) o la transcripción, y el disparador una nueva revisión o un cambio de codificador (propuesta).

**Disposición.** ``EXTENDS_EXISTING`` sobre R-42 y H-12: aporta la diferencia entre «publicar una selección y reindexar perezosamente» y «construir el índice nuevo aparte y publicarlo cuando está completo», y la carencia de identidad de contenido del codificador. No se elige mecanismo ni base de datos.

6. SmolChat-Android: SmolVectorDB (§87)
---------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto (§87)
     - Hallazgo
     - Evidencia
   * - Contrato
     - ``insertRecord(text, FloatArray)``, ``nearestNeighbor(query, k): List<String>``, ``close()``; *handle* nativo creado en el constructor. Sin identificadores, puntuaciones ni metadatos: devuelve solo textos. ``clear()`` existe en C++ pero no se expone
     - Inspeccionado: ``smolvectordb/src/main/java/io/shubham0204/smolvectordb/SmolVectorDB.kt:16-34``; ``smolvectordb/src/main/cpp/VectorDB.cpp:75-78``
   * - Identidad de datos
     - Ninguna: ni del registro ni del codificador
     - Inspeccionado: ``VectorDB.cpp:14-32``
   * - Persistencia
     - Ninguna: ``std::vector`` en memoria
     - Inspeccionado: ``VectorDB.cpp:34-35``
   * - Dimensiones
     - ``#define EMBEDDING_DIM 328`` fija en compilación (no 384 de MiniLM; el valor no se explica). El JNI copia ``EMBEDDING_DIM`` valores sin consultar la longitud del arreglo: un vector más corto provoca lectura fuera de límites y uno más largo se trunca en silencio
     - Inspeccionado: ``VectorDB.cpp:12``; ``smolvectordb.cpp:97-100``, ``:114-117``
   * - Métrica
     - Coseno por fuerza bruta con montículo de los *k* mejores, O(N·D) por consulta; vector nulo → NaN sin control
     - Inspeccionado: ``VectorDB.cpp:43-73``
   * - Compatibilidad
     - Biblioteca compartida (``VectorDB.cpp`` y ``smolvectordb.cpp``) enlazada con ``android`` y ``log``; NDK 27.2.12479018, ``minSdk`` 24, páginas de 16 KB
     - Inspeccionado: ``smolvectordb/src/main/cpp/CMakeLists.txt:26-37``; ``smolvectordb/build.gradle.kts:7-23``
   * - Carga y liberación
     - ``System.loadLibrary`` en el objeto compañero; ``close()`` hace ``delete`` del *handle*; nada impide usarlo tras ``close`` ni cerrar dos veces; sin sincronización
     - Inspeccionado: ``SmolVectorDB.kt:4-14``, ``:24-26``; ``smolvectordb.cpp:136-140``
   * - Pruebas
     - Una prueba instrumentada inserta vectores de **3** valores y espera «one» como vecino de (0,8; 0,1; 0,1). Con ``EMBEDDING_DIM`` 328 ese escenario lee fuera de límites: la prueba no demuestra el contrato
     - Inspeccionado: ``smolvectordb/src/androidTest/java/io/shubham0204/SmolVectorDBTests.kt:61-80``. Ejecutado (abajo)
   * - Integración en la aplicación
     - **No integrado**: ``app/build.gradle.kts:95-96`` depende solo de ``:smollm`` y ``:hf-model-hub-api``; ninguna referencia a ``smolvectordb`` fuera del módulo; ni ``app/`` ni ``smollm/`` producen embeddings. SmolChat no tiene RAG ni búsqueda semántica
     - Inspeccionado (búsqueda de ``smolvectordb`` y ``embedding`` en ``*.kt`` y ``*.kts``)

**Experimento aislado (Ejecutado).** En ``/tmp/exp142/retrieval/smolvectordb/`` un arnés propio incluye ``VectorDB.cpp`` por ruta (SHA-256 ``0cc46a30…``; sin copiarlo) y copia ``EMBEDDING_DIM`` valores desde un búfer de 3, como hace el JNI. Compilado con ``g++ -fsanitize=address``: *heap-buffer-overflow* en la primera lectura tras los 12 bytes (código de salida 1). Con vectores rellenados a 328 el orden es el esperado y un vector nulo no detiene la ejecución pero produce NaN. Evidencia: ``smolvectordb-evidence.json``. Arnés, registros y evidencia conservados por contenido en ``.agents/workspace/search-and-retrieval-research/`` (``scripts/smolvectordb/`` y ``results/``, 1.4.3). **Límite:** no se ejecutó en Android ni en la JVM; se reprodujo el bucle de copia, no ``GetFloatArrayElements``.

**Disposición.** ``NOT_APPLICABLE`` como mecanismo (sin persistencia, sin identidad, dimensión fija, contrato inseguro). Corrobora la 1.4.1 y sirve de contraejemplo para el §97: **una biblioteca vectorial no es RAG ni un índice con ciclo de vida.**

7. Referencias de recuperación adicionales (§91)
------------------------------------------------

7.1 Android-Document-QA
~~~~~~~~~~~~~~~~~~~~~~~

Aplicación de preguntas y respuestas sobre documentos con RAG (``README.md:1-4``); ``main`` en ``e9d340357fae749134fd9443a5921e1a1add305a`` (2026-01-03), Apache-2.0, sin pruebas en el repositorio.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Hallazgo
     - Evidencia
   * - Pipeline
     - Lector por tipo (PDF, DOCX, Markdown, texto) → documento con el texto completo → fragmentos de 500 caracteres con solapamiento de 50 → un embedding por fragmento (``all-MiniLM-L6-V2.onnx`` en los recursos, 90 430 986 B, con ``sentence_embeddings.aar`` y onnxruntime-android 1.17.0) → ObjectBox
     - Inspeccionado: ``app/src/main/java/com/ml/shubham0204/docqa/ui/screens/docs/DocsViewModel.kt:157-195``; ``app/build.gradle.kts:89-90``
   * - Índice
     - ObjectBox 4.2.0 con ``@HnswIndex(dimensions = 384)`` (vecinos aproximados HNSW); no declara el tipo de distancia (la métrica por omisión de ObjectBox no se verificó). Pide 25 vecinos y toma ``subList(0, 5)``: con menos de 5 fragmentos lanzaría ``IndexOutOfBoundsException`` (inferencia por la semántica de Kotlin; no ejecutado)
     - Inspeccionado: ``…/docqa/data/DataModels.kt:8-15``; ``…/docqa/data/ChunksDB.kt:41-58``
   * - Identidad y posición
     - El fragmento no guarda posición, modelo ni dimensión; el documento no tiene hash. Los fragmentos de solapamiento se añaden al final de la lista de cada párrafo: el orden no refleja la posición en el texto. Sin página ni instante
     - Inspeccionado: ``DataModels.kt:8-23``; ``…/docqa/domain/WhiteSpaceSplitter.kt:42-56``
   * - Atomicidad
     - El documento se inserta antes que sus fragmentos y cada fragmento con una escritura individual: un fallo intermedio deja un índice parcial; eliminar son dos operaciones separadas
     - Inspeccionado: ``DocsViewModel.kt:150-153``, ``:165-189``
   * - Generación
     - Toda consulta exige un LLM (Gemini en la nube con clave, o modelo local con MediaPipe ``tasks-genai`` 0.10.29); los 5 fragmentos se concatenan en el prompt y se muestran junto a la respuesta. No hay búsqueda sin generación. Con Gemini, los fragmentos salen del dispositivo
     - Inspeccionado: ``…/docqa/ui/screens/chat/ChatViewModel.kt:120-133``, ``:169-205``
   * - Defecto lateral
     - La ruta por URL copia el flujo de entrada a un archivo y después pasa el mismo flujo, ya consumido, a la ingesta (inferencia: se leería vacío)
     - Inspeccionado: ``DocsViewModel.kt:117-130``

**Disposición.** ``EXTENDS_EXISTING`` como contraejemplo de H-12 (RAG mínimo sin identidad del codificador, sin atomicidad, sin posición); ``NOT_APPLICABLE`` como mecanismo.

7.2 Sentence-Embeddings-Android
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Bibliotecas Android de embeddings de frases; ``main`` en ``3945171c033e9369f340bed1b82aa118ac4f0dda`` (2025-09-28), Apache-2.0. Document-QA consume su AAR.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Hallazgo
     - Evidencia
   * - Codificador neuronal
     - ONNX Runtime y tokenizador de Hugging Face en Rust (JNI); entradas ``input_ids``, ``attention_mask`` y opcionalmente ``token_type_ids``; *mean pooling* con máscara y normalización L2 opcional; NNAPI FP16 o XNNPACK opcionales. Sin truncado explícito en el código Kotlin ni en ``rs-hf-tokenizer/src/lib.rs`` (depende de ``tokenizer.json``; no verificado)
     - Inspeccionado: ``sentence_embeddings/src/main/java/com/ml/shubham0204/sentence_embeddings/SentenceEmbedding.kt:23-131``
   * - Configuración como parte de la identidad
     - La demo configura tres modelos (all-MiniLM-L6-v2, bge-small-en-v1.5, snowflake-arctic-embed-s) con ``normalizeEmbeddings = true``; Document-QA usa el mismo MiniLM con ``normalizeEmbeddings = false`` y sin ``token_type_ids``. El mismo modelo con otra configuración produce otro espacio de vectores
     - Inspeccionado: ``app/src/main/java/com/projects/shubham0204/demo/Config.kt:18-49``; Document-QA ``…/domain/SentenceEmbeddingProvider.kt:21-28``
   * - Embeddings estáticos (Model2Vec)
     - Tabla ``embeddings`` en safetensors y media de los vectores de los tokens: sin red neuronal al consultar; la demo incluye una tabla de 256 dimensiones (30 236 760 B). **Corregido en el §7.3:** esa tabla no es potion-base-8M en ninguna revisión publicada; su identidad no está declarada ni verificada
     - Inspeccionado: ``rs-model2vec/src/static_model.rs:20-102``; ``model2vec/src/androidTest/java/com/ml/shubham0204/model2vec/Model2VecTest.kt:21``; Ejecutado (comparación de la tabla, §7.3)
   * - Observaciones de código de Model2Vec
     - (a) ``encode`` recorre las secuencias con ``par_iter`` y añade cada resultado a un ``Vec`` protegido por ``Mutex`` en orden de terminación: para lotes de más de una frase el orden de salida no está garantizado respecto de la entrada (inferencia del investigador; **confirmada por ejecución en el §7.3**); (b) asume ``f32`` sin comprobar el tipo; (c) una secuencia sin tokens divide por cero (**ejecutado en el §7.3:** 256 valores NaN); (d) proyecta el archivo en memoria y luego copia la tabla completa; (e) libera en ``finalize()``. La prueba solo afirma tamaño 1 y 256 dimensiones de una frase; la llamada con dos frases no se verifica
     - Inspeccionado: ``static_model.rs:30-36``, ``:58-88``; ``model2vec/src/main/java/com/ml/shubham0204/model2vec/Model2Vec.kt:27-29``; ``Model2VecTest.kt:24-30``
   * - Seguridad del guion de descarga
     - ``download_models.sh`` usa ``wget --no-check-certificate`` (desactiva la verificación TLS); no se ejecutó
     - Inspeccionado: ``download_models.sh``, función ``download_file``

**Metadatos de Hugging Face (API, 2026-11-29).** ``minishlab/potion-base-8M`` ``bf8b0566…``, MIT, sin idioma declarado; ``minishlab/potion-multilingual-128M`` ``73908c34…``, MIT, 102 entradas de idioma; ``sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`` ``e8f8c211…`` (ya en la 1.4.1), apache-2.0, multilingüe. Datos publicados, no evaluados.

**Aportación diferencial.** (1) El codificador es un artefacto con identidad propia separable del índice; (2) los embeddings estáticos son una alternativa intermedia entre la búsqueda textual y los embeddings neuronales, sin inferencia neuronal en la consulta (hipótesis por cualificar: calidad multilingüe sobre transcripciones no evaluada); (3) la configuración del codificador (*pooling*, normalización, entradas, tensor de salida) forma parte de la identidad del espacio de vectores. **Disposición:** ``EXTENDS_EXISTING`` (R-42, H-12; familia «Embeddings» de la :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §3); la selección de modelo queda ``DEFERRED``.

7.3 Verificación por ejecución del orden de los lotes de Model2Vec (§188)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

:Evidencia: :download:`model2vec-batch-order.json </quality/experiments/model2vec-batch-order.json>` (clase durable)
:Fecha: 2026-11-29, 23:13 UTC
:Aislamiento: arnés propio en ``/tmp/exp142/experiments/m2v-harness`` (fuera de Git; conservado por contenido en ``.agents/workspace/model2vec-batch-order/scripts/harness/``) que compila **sin modificar** ``rs-model2vec/src/static_model.rs`` del commit ``3945171c…`` mediante ``#[path]``, con el ``Cargo.lock`` de la referencia (tokenizers 0.19.1, rayon 1.10.0, safetensors 0.5.3); rustc 1.97.0. No se compiló la biblioteca JNI ni la aplicación Android
:Modelo: ``minishlab/potion-base-8M`` en ``bf8b056651a2c21b8d2565580b8569da283cab23`` (MIT), descargado por ``resolve/<revisión>`` con verificación TLS normal; ``download_models.sh`` no se ejecutó. SHA-256 en el JSON; pesos borrados después

**Método.** El vector de referencia de cada frase es ``encode`` con un lote de una sola frase (orden trivial). Cada fila de una llamada por lotes se empareja bit a bit con esos vectores para recuperar la permutación. Dos casos: dos frases, larga (3931 palabras) y corta (2), la forma de ``MainActivity.kt``, línea 183, y de ``Model2VecTest.kt``, línea 27; y 32 frases de 1 a 3931 palabras. 200 llamadas por caso y un proceso por número de hilos, porque ``StaticModel::new`` fija el grupo global de rayon una sola vez (``static_model.rs``, líneas 26 a 28). Máquina de 2 vCPU compartida (carga media 3,7 a 3,8 durante las ejecuciones).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hilos de rayon
     - Dos frases: llamadas desordenadas
     - 32 frases: llamadas desordenadas
     - 32 frases: permutaciones distintas; filas desplazadas (media)
   * - 1
     - 0 de 200
     - 0 de 200
     - 1; 0
   * - 2
     - 10 de 200 (permutación ``[1, 0]``)
     - 97 de 200
     - 34; 19,1
   * - 4
     - 23 de 200
     - 62 de 200
     - 32; 18,2

**Resultados (Ejecutado).** (1) Con dos o más hilos, ``encode`` devuelve en algunas llamadas los vectores en un orden distinto del de la entrada, de forma no determinista; con un hilo no se observó ningún desorden en 400 llamadas. (2) Los valores no se alteran: todas las filas coinciden bit a bit con algún vector de referencia y la longitud de la salida es siempre la de la entrada; solo cambia la posición. (3) Una cadena vacía produce 256 valores NaN (división por ``ids.len()`` igual a cero). (4) Las frecuencias dependen de la planificación y de la carga de la máquina: **no** son una tasa característica de la biblioteca.

**Alcance hacia Android (Inspeccionado, no ejecutado).** La función JNI copia las filas en el orden del ``Vec`` (``rs-model2vec/src/lib.rs``, líneas 60 a 93), así que el desorden llega a ``Model2Vec.encode`` en Kotlin (``Model2Vec.kt``, líneas 20 a 25). La demo usa dos hilos (``MainActivity.kt``, línea 52) y solo calcula el coseno entre los dos vectores (líneas 183 y 184); el coseno es simétrico, por lo que su resultado no cambia. Cualquier uso que asocie vector y texto por posición, como indexar fragmentos, sí recibiría vectores cambiados de fragmento sin error. Observación lateral: ``Model2Vec.kt``, línea 22, pasa a ``encode`` un número de hilos que la función JNI no declara (``lib.rs``, líneas 61 a 65); el número efectivo es el de ``create``.

**Identidad de la tabla de la demo (Ejecutado).** ``rs-model2vec/embeddings.safetensors`` y ``app-model2vec/src/main/assets/embeddings.safetensors`` (SHA-256 ``7b92697b…b73b3f``, forma ``[29528, 256]`` F32) no coinciden con el ``model.safetensors`` de ninguna de las 17 revisiones de potion-base-8M que lo contienen (todas con el mismo oid LFS ``f65d0f32…``): ninguna fila es igual y el coseno mediano por fila es 0,44. El ``tokenizer.json`` sí es idéntico. El repositorio no declara qué modelo es.

**Trazabilidad del cambio de disposición (§162).**

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Hallazgo
     - Disposición anterior
     - Evidencia nueva
     - Fundamento
     - Impacto
     - Disposición nueva
   * - SR-12
     - ``UNVERIFIED`` (inferencia por inspección; requería ejecución)
     - Ejecución aislada del código sin modificar: desorden en 10 a 97 de 200 llamadas con 2 y 4 hilos; ninguno con 1 hilo
     - La inferencia queda confirmada para la revisión ``3945171c…``; el defecto es de la referencia, no de Model2Vec como técnica
     - Para ehangor: la asociación entre un vector y su fragmento no puede depender de la posición en la salida de un lote sin una garantía verificada del componente; amplía R-42 (compatibilidad e identidad de cada vector)
     - ``EXTENDS_EXISTING`` (R-42); cobertura: No cubierta (ninguna autoridad de ehangor lo exige; propuesta en el §12)
   * - Atribución «demo con potion-base-8M» (fila de embeddings estáticos de este apartado)
     - Dato de referencia, sin disposición propia
     - La tabla versionada no es potion-base-8M en ninguna revisión publicada
     - Comparación de SHA-256 y del tensor contra todas las revisiones del repositorio de Hugging Face
     - El tamaño y la forma no identifican un modelo: un artefacto se identifica por contenido (SR-10)
     - Corregida en la fila; identidad de la tabla ``UNVERIFIED``

8. Referencias visuales: aplicabilidad (§91)
--------------------------------------------

Criterio: necesidades reales de comprensión multimedia de ehangor. CAP-AI-11 (*Multimodal Content Understanding*) está diferida por falta de necesidad, y la inferencia local (§2.2) registra la comprensión visual «sin caso de uso». No se adquirieron: se registró su identidad con ``git ls-remote`` y su propósito con el ``README.md`` del commit indicado.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia y commit
     - Propósito declarado
     - Necesidad de ehangor
     - Disposición
   * - CLIP-Android ``34f81394847d1fd2fcb9ed5367d48005f5bdddfd``
     - Clasificación sin ejemplos y búsqueda texto-imagen en el dispositivo con clip.cpp (ggml)
     - «Localizar contenido por lo que muestra» (CAP-AI-11); el precedente de ventanas temporales de vídeo ya está en H-11 (Video Moment Finder de Gallery)
     - ``DEFERRED``: solo si el Responsable amplía NEED-04 a lo visual
   * - Segment-Anything-Android ``5efe3b59b5478c5f3bcd62cda062e95554c53936``
     - Segmentación SAM y SAM2 con onnxruntime, sin texto como entrada; inferencia «quite high»
     - Ninguna: ehangor no edita imagen ni vídeo
     - ``NOT_APPLICABLE``
   * - Depth-Anything-Android ``f4adf9918b13db754fcf83fd7d8553f8f6d55b58``
     - Estimación de profundidad monocular
     - Ninguna
     - ``NOT_APPLICABLE``

9. Búsqueda entre transcripciones (§126)
----------------------------------------

9.1 Capacidades distintas
~~~~~~~~~~~~~~~~~~~~~~~~~

La necesidad (NEED-04: localizar y recuperar; escenario multilingüe del §115, pasos 8 y 9: buscar terminología y navegar al instante) se satisface con un **segmento localizado y su intervalo**, no con un texto generado. Las capacidades siguientes son distintas y no deben fundirse en una sola (§44):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capacidad
     - Qué resuelve
     - ¿Necesita inferencia?
     - Evidencia en las referencias
     - Relación con ehangor
   * - Búsqueda textual
     - Términos exactos, frases, prefijos; devuelve el segmento
     - No
     - OGAM FTS5 con bm25 (``documents/store.ts:314-341``); experimento §9.2
     - Cubre la búsqueda de terminología y la navegación (C17, ``F-06``)
   * - Búsqueda por metadatos
     - Filtrar por contenido, colección, fecha, origen, revisión
     - No
     - OGAM: ámbito por proyecto y documento (``retrievalBudgetAndScope.test.ts``); experimento §9.2 (columna de idioma)
     - UC-40 (colecciones), procedencia
   * - Búsqueda por idioma
     - Restringir a transcripciones o traducciones de un idioma; tokenización adecuada al idioma
     - No para filtrar; el tokenizador sí condiciona el resultado
     - Experimento §9.2: diacríticos, flexión rusa y chino
     - Transcripción en el idioma original y traducciones coexistentes (IN-15)
   * - Búsqueda semántica
     - Sinónimos, paráfrasis, flexión; consultas en otro idioma si el codificador es multilingüe
     - Sí (codificador de embeddings)
     - OGAM (MiniLM, monolingüe inglés, §4.1); PrismLocal; Document-QA
     - CAP-AI-12, complemento de la textual
   * - Embeddings
     - Representación vectorial de una unidad; insumo de la semántica
     - Sí
     - §4, §7.2
     - Resultado derivado con identidad y procedencia (§10)
   * - Recuperación de fragmentos con referencia temporal
     - Devolver la unidad con su intervalo para navegar al medio
     - No (depende de que el segmento tenga tiempos, IN-16)
     - Ninguna referencia asignada lo hace sobre transcripciones: OGAM y Document-QA recuperan páginas o fragmentos sin tiempo; Gallery (1.4.1, H-11) lo hace por ventanas de fotogramas y audio
     - DC-26 (Segmento) con su intervalo es la unidad natural
   * - RAG
     - Generar una respuesta redactada a partir de fragmentos recuperados
     - Sí (LLM)
     - OGAM y Document-QA: la recuperación solo se consume a través del LLM
     - Generación de información, no búsqueda; sin caso de uso en ehangor

9.2 Experimento aislado: localizar un segmento sin LLM
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Ejecutado.** ``/tmp/exp142/retrieval/scripts/fts_segments.py`` (SHA-256 ``50347edd…``; conservado en ``.agents/workspace/transcript-full-text-search/scripts/``), SQLite 3.53.1 de la biblioteca estándar de Python 3.13.18, FTS5 sobre 10 segmentos sintéticos temporizados escritos para el experimento (español, ruso, chino e inglés), con tres tokenizadores. Evidencia: :download:`transcript-full-text-search.json </quality/experiments/transcript-full-text-search.json>` (clase durable: corpus, consultas, matriz de resultados por tokenizador y procedencia, transcrita de ``/tmp/exp142/retrieval/fts/fts-result.json`` y ``fts-evidence.json``, desechables en su origen y conservados por contenido en ``.agents/workspace/transcript-full-text-search/results/``; QA142-S-06).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Caso
     - ``unicode61``, ``remove_diacritics 0``
     - ``unicode61``, ``remove_diacritics 2``
     - ``trigram``
   * - Término exacto («canela»)
     - Segmento con transcripción, inicio y fin
     - Igual
     - Igual
   * - Sin tilde («anadimos» frente a «Añadimos»)
     - No encontrado
     - Encontrado
     - No encontrado
   * - Frase («"learning rate"»)
     - Encontrado
     - Encontrado
     - Encontrado
   * - Flexión rusa («рецепта» frente a «рецепт»)
     - No encontrado (prefijo «рецеп*»: sí)
     - Igual
     - Igual
   * - Chino, palabra de 2 caracteres
     - No encontrado (la cláusula sin espacios es un solo token)
     - Igual
     - No encontrado (exige 3 caracteres o más)
   * - Chino, 3 caracteres
     - No encontrado
     - No encontrado
     - Encontrado
   * - Filtro por idioma (MATCH y columna ``language``)
     - Encontrado
     - Encontrado
     - Encontrado
   * - Concepto en otro idioma («oven»)
     - No encontrado
     - No encontrado
     - No encontrado

**Conclusión, acotada al experimento.** Sí se localiza un segmento relevante con su instante sin LLM ni embeddings, siempre que la consulta comparta la forma de los términos. Los límites observados son de **tokenización y de idioma** (diacríticos, flexión, escrituras sin espacios), no de falta de generación; la búsqueda semántica o la traducción de la consulta solo añaden valor para sinónimos, flexión y consultas en otro idioma, y ninguna de ellas exige RAG. La configuración de OGAM (``unicode61 remove_diacritics 0``, ``store.ts:61-65``) coincide con la primera columna, por lo que tendría los mismos límites (inferencia; OGAM no se ejecutó). **Límites:** corpus de juguete, no es una evaluación de calidad; no se probaron tokenizadores ICU ni lematización; no se ejecutó ningún embedding.

9.3 Búsqueda frente a generación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Buscar devuelve evidencia existente (un segmento de una revisión concreta, con su intervalo); generar produce información nueva que necesitaría su propia procedencia, su revisión y su verificación. En las dos referencias con RAG la recuperación no se ofrece al usuario por separado: en OGAM la consume el LLM (§3) y en Document-QA la consulta exige un LLM (§7.1). Para la necesidad registrada de ehangor esa dependencia es innecesaria (inferencia del investigador, coherente con la :doc:`inferencia local </knowledge-base/research/on-device-inference-analysis>`, §2.2).

10. Identidad de embeddings e índices frente a procedencia y revisión
---------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento de identidad
     - OGAM
     - PrismLocal (1.4.1)
     - Document-QA
     - SmolVectorDB
   * - Codificador
     - Identificador de selección o nombre del archivo, por documento
     - SHA-256 del modelo, revisión y época, por vector
     - Ninguno
     - Ninguno
   * - Configuración del codificador
     - Implícita (normalización fija; contexto según el modelo)
     - Revisión del algoritmo
     - Implícita
     - —
   * - Dimensión
     - Validada al generar
     - Guardada por vector
     - Fijada en el índice HNSW (384)
     - Fijada en compilación (328), sin validar
   * - Unidad indexada
     - Fragmento con documento, página y posición
     - Fragmento con documento
     - Fragmento sin posición
     - Texto suelto
   * - Entrada
     - SHA-256 del archivo
     - Documento
     - Identificador autoincremental
     - —
   * - Atomicidad al indexar
     - Transacciones por lote y en el cambio de modelo
     - Ingesta todo o nada por documento
     - Ninguna
     - —
   * - Cambio de codificador
     - Vaciado global y re-embedding perezoso
     - Índices anteriores incompatibles por identidad
     - No previsto
     - —

**Lectura (inferencia del investigador).** Ninguna referencia asignada liga el vector a la **revisión** de su entrada; en ehangor esa relación sería necesaria para respetar IN-14 (una corrección no invalida en silencio lo anterior) y para que la búsqueda devuelva el segmento de la revisión vigente. La identidad completa de un vector de transcripción incluiría: revisión de la transcripción (RC-38), segmento o ventana (DC-26), codificador por contenido y su configuración. Propuesta para el dominio en el §12, no un concepto nuevo.

11. Disposición de los hallazgos
--------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Evidencia
     - Necesidad o autoridad
     - Cobertura (§98)
     - Disposición
   * - SR-01
     - Los siete datos del §45 son correctos; los 90 MB son una estimación declarada; el MiniLM integrado es BERT inglés de 384 dimensiones y 512 tokens
     - Inspeccionado; Ejecutado (GGUF)
     - R-42; inferencia local §3
     - No aplicable (dato de referencia)
     - ``ALREADY_COVERED`` (verificado)
   * - SR-02
     - La identidad del codificador de OGAM es un identificador, no el contenido del modelo, y se guarda por documento
     - Inspeccionado
     - R-42, H-12
     - Requiere ampliación conceptual
     - ``EXTENDS_EXISTING``
   * - SR-03
     - ``withRebuildModel`` publica una selección validada y vacía todos los vectores; el índice se reconstruye perezosamente; ante fallo se preservan selección e índice, no el modelo cargado
     - Inspeccionado; Cubierto por pruebas
     - *Embedding Index Lifecycle* (§97); IN-14
     - Requiere ampliación conceptual
     - ``EXTENDS_EXISTING``
   * - SR-04
     - En OGAM la recuperación solo se consume por el LLM; sin búsqueda de pasajes para el usuario
     - Inspeccionado
     - C17, ``F-06``
     - No aplicable
     - ``EXTENDS_EXISTING`` (contraste)
   * - SR-05
     - ``docs/ARCHITECTURE.md`` de OGAM describe un motor RAG que ya no existe
     - Inspeccionado frente a Declarado
     - Método (§16)
     - No aplicable
     - ``CONFLICT`` (documento de la referencia frente a su código; no afecta a ehangor)
   * - SR-06
     - ``@offgrid/rag`` está en el repositorio privado ``off-grid-ai/shared``
     - Inspeccionado; Restringido
     - Inventario de referencias
     - No verificada
     - ``UNVERIFIED`` (motor compartido)
   * - SR-07
     - Las pruebas nativas de MiniLM solo prueban el empaquetado
     - Cubierto por pruebas
     - Método (§16)
     - No aplicable
     - ``ALREADY_COVERED`` (lección de método)
   * - SR-08
     - SmolVectorDB no está integrado; dimensión fija 328 sin validación; la prueba lee fuera de límites
     - Inspeccionado; Ejecutado
     - §97 (contraejemplo)
     - No aplicable
     - ``NOT_APPLICABLE``
   * - SR-09
     - Document-QA: RAG sin identidad, sin atomicidad y sin posición; consulta siempre con LLM
     - Inspeccionado
     - H-12
     - No aplicable
     - ``EXTENDS_EXISTING`` (contraejemplo)
   * - SR-10
     - La configuración del codificador forma parte de la identidad del espacio de vectores
     - Inspeccionado
     - R-42; DC-27, RC-38
     - Requiere ampliación conceptual
     - ``EXTENDS_EXISTING``
   * - SR-11
     - Los embeddings estáticos (Model2Vec) son una alternativa sin inferencia neuronal en la consulta
     - Inspeccionado; Declarado (Hugging Face)
     - CAP-AI-12
     - Diferida
     - ``DEFERRED``
   * - SR-12
     - Model2Vec (Sentence-Embeddings-Android ``3945171c…``) devuelve los vectores de un lote en otro orden que la entrada cuando usa más de un hilo
     - Ejecutado (§7.3); antes Inspeccionado (inferencia)
     - R-42
     - No cubierta
     - ``EXTENDS_EXISTING`` (antes ``UNVERIFIED``; trazabilidad en el §7.3)
   * - SR-13
     - Se localiza un segmento con su instante sin LLM; los límites son de tokenización e idioma
     - Ejecutado
     - NEED-04, C17, ``F-06``; §115 pasos 8 y 9
     - Parcialmente cubierta (la búsqueda textual está en el análisis; ningún caso de uso la contiene)
     - ``EXTENDS_EXISTING``
   * - SR-14
     - Búsqueda textual, por metadatos, por idioma, semántica, recuperación temporal y RAG son capacidades distintas; RAG es generación
     - Evaluado
     - CAP-AI-12; C17
     - Requiere ampliación conceptual
     - ``EXTENDS_EXISTING``
   * - SR-15
     - Ninguna referencia liga el vector a la revisión de su entrada
     - Inspeccionado; Evaluado
     - DC-26, DC-27, RC-38, IN-14
     - Requiere ampliación conceptual
     - ``NEW_CANDIDATE`` (propuesta para el dominio, §12)
   * - SR-16
     - CLIP-Android
     - Declarado (README)
     - CAP-AI-11
     - Diferida
     - ``DEFERRED``
   * - SR-17
     - Segment-Anything-Android y Depth-Anything-Android
     - Declarado (README)
     - Ninguna
     - No aplicable
     - ``NOT_APPLICABLE``

**No aplicable de forma explícita.** SmolVectorDB como mecanismo; Document-QA como mecanismo; Segment-Anything y Depth-Anything; el RAG como forma de satisfacer la búsqueda entre transcripciones; el uso de un modelo de chat como codificador (ya descartado en la 1.4.1); el MiniLM inglés integrado de OGAM como codificador de transcripciones multilingües.

12. Propuestas para otras autoridades
-------------------------------------

Propuestas, no decisiones; la coordinación las integra en sus autoridades.

#. **Matriz diferencial del §97, fila *Embedding Index Lifecycle*.** Necesidad: buscar por significado entre transcripciones y productos derivados sin mezclar vectores incompatibles (NEED-04, CAP-AI-12). Contrato esperado: cada vector se compara solo con vectores de la misma identidad (codificador por contenido, configuración y revisión de la entrada); un cambio de codificador o una nueva revisión no deja un índice mezclado; el índice anterior sigue válido hasta que el nuevo esté completo o se declara la degradación a búsqueda textual. Implementación existente en ehangor: ninguna. Evidencia en referencias: OGAM (vaciado y re-embedding perezoso, §5), PrismLocal (identidad por vector), contraejemplos SmolVectorDB y Document-QA. Pruebas en referencias: ``searchModelChange`` y ``searchModelSwitch`` de OGAM (no ejecutadas). Cobertura: **No cubierta**. Restricciones: motor compartido de OGAM restringido; ningún codificador multilingüe cualificado. Disposición: ``DEFERRED`` hasta que exista caso de uso de búsqueda semántica. Relación funcional: C17, ``F-06``, CAP-AI-12, R-42. Trabajo futuro: decidir si la búsqueda semántica entra en el alcance; si entra, definir la identidad del índice en el modelo del dominio.
#. **Agente de dominio, candidato ``F-06``.** (a) Registrar que la búsqueda entre transcripciones se satisface sin inferencia mediante búsqueda textual sobre segmentos con intervalo (SR-13) y que la semántica es una ampliación opcional (CAP-AI-12); (b) registrar que el resultado de una búsqueda es un **segmento de una revisión** con su intervalo, y que un segmento sin tiempos (IN-16) se encuentra pero no permite navegar al instante; (c) añadir a las preguntas del dominio: ¿un índice de búsqueda es un resultado derivado con procedencia (RC-38) o una representación interna sin identidad del dominio? ¿se busca en la revisión vigente, en todas o en una elegida?; (d) recoger los límites de idioma del §9.2 como condición de la búsqueda por idioma (tokenización por idioma), sin elegir tecnología.
#. **Lista de riesgos, R-42.** Ampliar con: la configuración del codificador y la revisión de la entrada forman parte de la compatibilidad de un vector (SR-10, SR-15); un índice que se vacía al cambiar de codificador degrada la búsqueda hasta reindexar (SR-03); un codificador por lotes puede devolver los vectores en otro orden que la entrada sin error, de modo que la asociación entre vector y fragmento no debe depender de la posición sin una garantía verificada (SR-12, ejecutado en el §7.3).
#. **Inventario de referencias.** Añadir Android-Document-QA y Sentence-Embeddings-Android (adquiridas) y CLIP-Android, Segment-Anything-Android y Depth-Anything-Android (solo identidad); precisar en Off Grid AI que ``@offgrid/rag`` está en el repositorio privado ``off-grid-ai/shared``; ampliar SmolChat con SR-08. Filas exactas en los hallazgos del frente.

13. Limitaciones e investigación pendiente
------------------------------------------

- **Sin ejecución de referencias:** no se compiló ni se ejecutó OGAM, SmolChat, Document-QA ni las aplicaciones de Sentence-Embeddings; ninguna de sus pruebas se ejecutó (las de OGAM necesitan el paquete privado). Excepción: el módulo Rust de Model2Vec se ejecutó aislado en Linux (§7.3), no en Android ni a través de JNI.
- **Motor compartido de OGAM:** fragmentación, ranking híbrido, re-embedding perezoso y comparación de ``embedder`` siguen sin verificar en código (SR-06).
- **Experimentos:** corpus sintético mínimo; no evalúan calidad de búsqueda ni de embeddings; el de SmolVectorDB no se ejecutó en Android.
- **Pendiente, si la búsqueda semántica entra en el alcance:** cualificar codificadores multilingües (paraphrase-multilingual-MiniLM-L12-v2, potion-multilingual-128M, EmbeddingGemma) sobre transcripciones reales en los idiomas objetivo, con métricas de recuperación; medir el coste de reindexar una biblioteca de transcripciones.
- **Pendiente sin condición:** probar tokenizadores con lematización o ICU para ruso y chino frente a la búsqueda textual del §9.2.
- **Experimentos fuera del repositorio:** las evidencias JSON están en ``/tmp/exp142/retrieval/`` y no se incorporan a ``doc/quality/experiments/`` sin autorización de la coordinación. Desde la 1.4.3 se conservan por contenido en ``.agents/workspace/search-and-retrieval-research/`` y ``.agents/workspace/transcript-full-text-search/``; los resultados de Model2Vec (``/tmp/exp142/experiments``), en ``.agents/workspace/model2vec-batch-order/``.
