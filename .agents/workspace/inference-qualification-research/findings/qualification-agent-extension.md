# Hallazgos — agente qualification (ehangor 1.4.2; Parte XX §106–§112; §100–§101 metodológico; D141-07)

Worktree: /tmp/w142-qualification, rama ws/qualification desde research/model-resources-and-native-integration (3a96c90).
Autoridad exclusiva: doc/knowledge-base/research/inference-qualification-analysis.rst (se amplía; no documento paralelo).

## Hito 0 — recuperación (2026-11-29)
- Leídos: common.md, research.md, instrucción §1–§6, §15–§16, §100–§112, §140, §143–§145, §153, §158, §161–§162.
- Autoridad 1.4.1: inference-qualification-analysis.rst (§1–§14, QF-01..QF-17, P-01..P-06) — leído completo.
- Experimento 1.4.1: doc/quality/experiments/whisper-cpp-cpu-transcription.json — leído (claves: models, date_utc,
  system_info, platform, machine, cpu_count, threads, repetitions_per_model, audio, reference_normalization,
  experiment, provenance{runtime, models, audio, memory_measurement, rtf_definition, command,
  cancellation_command, scripts, not_versioned}, limitations, applicability).
- /tmp/ctx141/findings/qualification.md leído.
- DV-17: doc/analysis/domain-dictionary.rst:897-901 (abierta); A-16 domain-model.rst:1066 («resuelta en el diccionario»).
  Entrada §1.1 del diccionario (línea ~208) ya fija «veredicto de cualificación de inferencia» con nombre completo.
  NOTA: un quinto uso no listado en DV-17: nivel de evidencia «Cualificado» del §16 de la instrucción 1.4.2
  (y research.md). Además PARTIALLY_QUALIFIED del registro de ejecuciones (ya citado en §10 del doc).
- D141-07: continuity-plan.rst:800-804.
- /tmp/ctx142/findings/speech.md: NO existe aún (comprobado al inicio).

## Trabajo restante
§106 Q ampliada + aplicación retroactiva; §107; §108 inventario corpus (verificar fichas); §109; §110; §111; §112 + DV-17;
§100–§101; integración speech; D141-07; gates; commit.

## Hito 1 — inventario de corpus (§108), fichas consultadas 2026-11-29 ~20:55 UTC (sin descargar corpus)
Método: README de fichas HF (raw/main/README.md) y API /api/datasets/<id> (sha de revisión, license, gated);
páginas oficiales con curl. Copias y SHA-256 (16 hex) en /tmp/exp142/qualification/{cards,pages}, hashes.txt.
Nivel: Declarado (licencia declarada por el titular o por quien publica la ficha); «espejo» = ficha de tercero.
- LibriSpeech: openslr.org/12 «License: CC BY 4.0»; HF openslr/librispeech_asr@71cacbfb7e23 cc-by-4.0; ~1000 h lectura en inglés
  (LibriVox), clean/other; dev-clean 337 MB. No técnico. VERIFICADO.
- MLS: openslr.org/94 «License: CC BY 4.0»; ~44,5 kh inglés, ~6 kh resto; español 220 701/2 408/2 385 enunciados
  (train/dev/test, HF facebook/multilingual_librispeech@2e83e61823b4, sin config inglés; inglés en parler-tts/mls_eng@faf6604dcf0b
  cc-by-4.0). Audiolibros leídos. VERIFICADO.
- VoxPopuli: HF facebook/voxpopuli@42f01879c780: CC0 + aviso legal del Parlamento Europeo para los datos en bruto; en 543 h/1313
  hablantes; es 166 h/305; en_accented 29 h, 15 acentos L2 (solo test). Discursos parlamentarios. VERIFICADO (CC0); aviso del PE
  leído en su copia del README de Europarl-ST (reutilización permitida reproduciendo el elemento completo y citando la fuente).
- FLEURS: HF google/fleurs@70bb2e84b976 YAML cc-by-4.0; prosa «Creative Commons license (CC-BY)» SIN versión; 2009 frases
  n-paralelas de FLoRes, 102 idiomas (en_us, es_419), ~1000/400/400 por idioma, ~10 h train por idioma; leído. VERIFICADO (versión
  solo en YAML).
- AMI: HF edinburghcstr/ami@46f28f2503e2 cc-by-4.0; 100 h reuniones, micrófonos cercanos y de campo, diapositivas, pizarra,
  mayoría de hablantes no nativos, tres salas; campos begin_time/end_time por segmento. Página oficial: connection reset hoy
  (1.4.1 la leyó: CC BY 4.0).
- Earnings-21: HF Revai/earnings21@33b26fbc8bb1 cc-by-sa-4.0; 39 h, 9 sectores financieros, denso en entidades; archivos nlp con
  ts/endTs por token (repositorio original). Earnings-22: solo espejo anton-l/earnings22@366fae9390a1 cc-by-sa-4.0 → UNVERIFIED.
- People's Speech: MLCommons/peoples_speech@f10597c5d3d3: mezcla CC BY 2.0/2.5/3.0/4.0 y CC BY-SA 3.0/4.0; 30 000+ h inglés.
- ACL 60/60: artículo 2023.iwslt-1.2 (PDF sha 776286e26264d72c): «publicly available through the ACL Anthology», sin licencia
  explícita; 10 charlas ACL 2022 (~11,5 min c/u; dev y eval ~1 h c/u); acentos L1 de todos los continentes; 3:7 F:M; terminología
  etiquetada; 10 destinos SIN español. Espejo ymoslem/acl-6060 declara cc-by-4.0 (468 dev + 416 eval, ~196 MB). Licencia del
  original: UNVERIFIED.
- TED-LIUM: openslr.org/51 «Resource not found»; espejo distil-whisper/tedlium@31aa998c1cbc cc-by-nc-nd-3.0 → UNVERIFIED.
- Common Voice: ficha HF mozilla-foundation/common_voice_17_0: desde oct-2025 solo vía Mozilla Data Collective; la página de MDC no
  muestra términos sin registro → UNVERIFIED (igual que 1.4.1).
- FLORES+: API openlanguagedata/flores_plus@286d1e920e5a cc-by-sa-4.0, gated «auto» con condiciones: no re-alojar donde lo
  indexen rastreadores; asegurar que no esté en datos de entrenamiento. eng_Latn, spa_Latn. FLORES-101 (gsarti/flores_101) CC BY-SA 4.0.
- WMT24++: google/wmt24pp@fd7405c06494 apache-2.0; en-es_MX; dominios canary/news/social/speech/literary; target = post-edición
  (recomendada como referencia); is_bad_source a excluir.
- TED (WIT3): IWSLT/ted_talks_iwslt@39479634113d cc-by-nc-nd-4.0, 2014–2016, es entre los más traducidos (voluntarios).
  IWSLT/iwslt2017: CC BY-NC-ND, sin par en–es → NOT_APPLICABLE.
- MuST-C: página oficial no legible (ict.fbk.eu redirige a página genérica; mt.fbk.eu 404) → UNVERIFIED; espejo text-only
  kudo-research/mustc-en-es-text-only cc-by-nc-nd-4.0.
- Europarl-ST v1.1: README oficial www.mllp.upv.es/europarl-st/README.md: obra de construcción CC BY-NC 4.0; «All rights of the data
  belong to the European Union and respective copyright holders»; segments.lst con <audio> <start> <end>; en→es 81 h train,
  es→en 22 h; dev/test 3–6 h. VERIFICADO.
- CoVoST 2: facebook/covost2@369b47c4c20a cc-by-nc-4.0; tiene es_en (79 015/13 221/13 221), no en_es.
- TTS: LJSpeech keithito/lj_speech@1532a199abd2 «unlicense» (YAML); CML-TTS ylacombe/cml-tts@48aedd7a8ea0 cc-by-4.0, español
  168 524/3 148/3 080 muestras, 24 kHz.
- Búsqueda: MIRACL miracl/miracl@5be20db95097 apache-2.0, es dev 648 consultas/6 443 juicios, en dev 799/8 350; SciFact
  BeIR/scifact@b3b5335604bf cc-by-sa-4.0; MS MARCO microsoft/ms_marco: licencia «More Information Needed» → UNVERIFIED.
- Visual: MMMU/MMMU@876ce5cb130f apache-2.0 (con descargo sobre derechos de las fuentes); ChartQA gpl-3.0 (ficha);
  SlideVQA gated sin campo de licencia → UNVERIFIED.
Brecha (Inferencia): ningún corpus con licencia verificada reúne conferencia técnica en inglés + referencia profesional en español
+ tiempos. Lo más cercano: ACL 60/60 (técnico, sin español, licencia UNVERIFIED) y Europarl-ST/TED (en–es, NC/ND, no técnico).

## Hito 2 — §100–§101 (sin repetir el experimento)
- Artefactos conservados en /tmp/ref141/qual-exp verificados: whisper-cli e0b71515…, tiny.en 921e4cf8…, base.en a03779c8…, 10 wav y
  flujo 052852e6… = SHA del JSON. [Inspeccionado]
- CORRECCIÓN (CONFLICT resuelto, §162): doc §11 decía «enlazado estático»; `file`+`ldd`: ELF x86-64 PIE dinámico con libgomp,
  libstdc++, libm, libgcc_s, libc. BUILD_SHARED_LIBS=OFF solo afecta a whisper/ggml. Anterior: «enlazado estático»; nuevo: dinámico;
  impacto: ninguno en resultados, sí en ABI/reproducibilidad; nueva disposición: texto corregido con nota en §11 y §15.2.
- No registrado en 1.4.1: MemTotal (hoy 8 216 208 kB, Inferencia: misma VM), distro (hoy Ubuntu 24.04.5), versión Python,
  SHA del manifiesto de referencia (hoy 863f0774…a61daae @ edge-llm-bench 76711d45), parámetros efectivos impresos.
- GGML_NATIVE=ON → binario atado a AVX-512/AMX del host (Inferencia).
- Análisis pareado sobre transcripciones conservadas (guion /tmp/exp142/qualification/scripts/wer_paired.py sha 45b48b75…332a5e;
  salida paired.json): 22 vs 21 errores/188; discordantes 5 (solo tiny) vs 4 (solo base), 17 comunes (8 de normalización);
  McNemar exacta p=1,0; Wilson 95 % tiny 0,079–0,171, base 0,074–0,165; bootstrap palabras IC95 diff −0,027..+0,037.
  [Evaluado] Conclusión: no distinguible del azar; base.en 1,82× RTF, 1,45× RSS, 1,9× almacenamiento → la mejora NO justifica
  recursos bajo estas condiciones; no generaliza (1 hablante, 188 palabras, lectura limpia, sin técnica, solo .en).
- ACL 60/60 (artículo): ΔWER entre hablantes peor 62,2 / mejor 8,0; Whisper base multilingüe clasifica 15 % dev / 26 % eval como
  no inglés; prompt inglés −23 % WER, aún 16 % peor que base.en; términos técnicos = mayoría de errores ASR (86 % bien, 8 %
  posedición, 6 % experto); MT: 70–75 % términos bien; 2–5 % palabras quedan en inglés. [Declarado]

## Hito 3 — §106–§112 redactados en inference-qualification-analysis.rst (§15–§24), QF-18..QF-32, P-07..P-11.
- Fuentes nuevas §110: Amrhein & Sennrich arXiv 2202.05148 (COMET poco sensible a números/entidades); Zouhar et al. 2024 arXiv
  2408.15366 (vacías puntúan positivo, idioma erróneo alto, versiones, QINT8 en CPU degrada correlación, sin multi-referencia);
  Kocmi et al. 2024 arXiv 2406.11580 (ESA = DA continuo + tramos MQM; más rápido y barato que MQM al mismo nivel). [Declarado]
- DV-17: quinto uso = nivel de evidencia «Cualificado» (§16 instrucción 1.4.2). A-16 «resuelta» vs DV-17 «abierta»: no contradicción
  (Inferencia) — redacción vs autoridad.
- Integración speech: solo estática (H1–H5 de speech.md); resultados experimentales PENDIENTES.

## PROPUESTAS INTEGRABLES (no aplicadas en commits; para coordinación / agente de decisiones)

### PI-1 Disposición documental
Ningún documento nuevo: se amplía doc/knowledge-base/research/inference-qualification-analysis.rst (fila CSV existente).
Si la vista de disposición registra la instrucción que modificó el documento, añadir «1.4.2 (Parte XX, §100–§101, §106–§112)»
a la fila existente; sin entrada de índice nueva. En doc/knowledge-base/index.rst, la descripción de la fila del análisis de
cualificación puede añadir: «ampliado en la 1.4.2: Q de dieciséis dimensiones, corpus diferenciados con licencias, contenido
técnico, calidad de traducción, rendimiento, veredictos y DV-17».

### PI-2 Inventario de referencias (reference-inventory.rst) — corpus de evaluación (campos del §14)
Formato sugerido: tabla nueva «Corpus de evaluación (1.4.2)» con columnas: Identidad | URL | Revisión de la ficha (commit HF,
no árbol) | Fecha de consulta | Licencia (estado) | Disponibilidad | Investigación | Aplicabilidad | Restricciones | Disposición.
Fecha de consulta para todas: 2026-11-29 (~20:55 UTC). Investigación: inference-qualification-analysis §18.2. Rama: main.
| LibriSpeech | https://www.openslr.org/12/ ; hf openslr/librispeech_asr | 71cacbfb7e23 | CC BY 4.0 (oficial) | pública | ASR en | atribución | EXTENDS_EXISTING |
| MLS | https://www.openslr.org/94/ ; hf facebook/multilingual_librispeech ; parler-tts/mls_eng | 2e83e61823b4 ; faf6604dcf0b | CC BY 4.0 (oficial) | pública | ASR en/es; TTS | atribución | NEW_CANDIDATE |
| VoxPopuli | hf facebook/voxpopuli | 42f01879c780 | CC0 + aviso legal PE (audio) | pública | ASR en/es, acentos L2 | aviso PE: elemento completo y fuente | NEW_CANDIDATE |
| FLEURS | hf google/fleurs | 70bb2e84b976 | CC BY 4.0 (metadatos; texto sin versión) | pública | ASR en/es y traducción paralela | atribución | EXTENDS_EXISTING |
| AMI | hf edinburghcstr/ami | 46f28f2503e2 | CC BY 4.0 | pública (página oficial sin respuesta 2026-11-29) | ASR reuniones, tiempos | atribución | EXTENDS_EXISTING |
| Earnings-21 | hf Revai/earnings21 | 33b26fbc8bb1 | CC BY-SA 4.0 | pública | ASR entidades, tiempos por token | SA en derivados distribuidos | EXTENDS_EXISTING |
| Earnings-22 | hf anton-l/earnings22 (espejo) | 366fae9390a1 | CC BY-SA 4.0 declarada por espejo | UNVERIFIED | ASR acentos/entidades | verificar fuente original | UNVERIFIED |
| People's Speech | hf MLCommons/peoples_speech | f10597c5d3d3 | CC BY 2.0–4.0 y CC BY-SA 3.0/4.0 por elemento | pública | ASR en diverso | licencia por elemento | NEW_CANDIDATE |
| ACL 60/60 | https://aclanthology.org/2023.iwslt-1.2/ ; espejo hf ymoslem/acl-6060 | — | sin licencia explícita; espejo CC BY 4.0 | UNVERIFIED | ASR/MT técnico, sin español | crear ref. es si licencia lo permite | UNVERIFIED |
| TED-LIUM | openslr 51 (no encontrado); espejo distil-whisper/tedlium | 31aa998c1cbc | CC BY-NC-ND 3.0 (espejo) | UNVERIFIED | ASR charlas | NC, ND | UNVERIFIED |
| Common Voice | Mozilla Data Collective | — | términos no legibles sin registro | UNVERIFIED | ASR acentos | — | UNVERIFIED |
| FLORES+ | hf openlanguagedata/flores_plus | 286d1e920e5a | CC BY-SA 4.0 + condiciones de acceso | acceso con aceptación | MT en–es | no re-alojar indexable; fuera de entrenamiento | NEW_CANDIDATE |
| WMT24++ | hf google/wmt24pp | fd7405c06494 | Apache-2.0 | pública | MT en–es_MX | excluir is_bad_source | NEW_CANDIDATE |
| TED (WIT3) | hf IWSLT/ted_talks_iwslt | 39479634113d | CC BY-NC-ND 4.0 | pública | MT en–es | NC, ND | NEW_CANDIDATE (solo investigación) |
| MuST-C en–es | ict.fbk.eu/must-c (no legible); espejo kudo-research/mustc-en-es-text-only | c03311f799a8 | CC BY-NC-ND 4.0 (espejo) | UNVERIFIED | ST en–es | NC, ND | UNVERIFIED |
| Europarl-ST v1.1 | https://www.mllp.upv.es/europarl-st/ (README.md) | v1.1 | CC BY-NC 4.0 (construcción); datos © UE | pública | ST en–es con segmentos | NC | NEW_CANDIDATE (solo investigación) |
| CoVoST 2 | hf facebook/covost2 | 369b47c4c20a | CC BY-NC 4.0 | pública | ST es→en (no en→es) | NC | NOT_APPLICABLE para en→es |
| CML-TTS | hf ylacombe/cml-tts | 48aedd7a8ea0 | CC BY 4.0 | pública | TTS es | atribución | NEW_CANDIDATE |
| LJSpeech | hf keithito/lj_speech | 1532a199abd2 | unlicense (metadatos) | pública | TTS en | — | NEW_CANDIDATE |
| MIRACL | hf miracl/miracl | 5be20db95097 | Apache-2.0 | pública | búsqueda semántica es/en | — | NEW_CANDIDATE |
| SciFact (BEIR) | hf BeIR/scifact | b3b5335604bf | CC BY-SA 4.0 | pública | búsqueda técnica en | SA | NEW_CANDIDATE |
| MS MARCO | hf microsoft/ms_marco | a47ee7aae8d7 | no declarada en ficha | UNVERIFIED | búsqueda | — | UNVERIFIED |
| MMMU | hf MMMU/MMMU | 876ce5cb130f | Apache-2.0 (ficha; descargo de fuentes) | pública | comprensión visual | derechos de fuentes | NEW_CANDIDATE |
| IWSLT 2017 | hf IWSLT/iwslt2017 | — | CC BY-NC-ND | pública | sin par en–es | — | NOT_APPLICABLE |
| SlideVQA | hf NTT-hil-insight/SlideVQA | e780ea258d73 | sin campo de licencia; acceso con aceptación | UNVERIFIED | diapositivas | — | UNVERIFIED |
| ChartQA | hf HuggingFaceM4/ChartQA | b605b6e08b57 | GPL-3.0 (ficha) | pública | gráficos | copyleft | NEW_CANDIDATE (condicionado) |

### PI-3 Riesgos (risk-list.rst; numeración la asigna la coordinación)
- R-CAND-Q1: Corpus de evaluación con licencias NC/ND/SA o condiciones de acceso (FLORES+) impiden cualificar para un producto
  comercial o conservar/distribuir referencias derivadas. Afecta UC-33 a UC-38; D141-06, D141-07. Tratamiento: registrar licencia y
  estado por corpus (inventario); preferir CC BY/CC0/Apache-2.0 para cualificación; corpus propio con condiciones del §19.
- R-CAND-Q2: Métricas automáticas de traducción sesgadas (COMET: números/entidades, salidas vacías o en otro idioma, versión,
  cuantización QINT8 en CPU) producen veredictos favorables indebidos. Tratamiento: versión, modelo y precisión registrados; nunca
  veredicto único; revisión humana (MQM/ESA).
- R-CAND-Q3 (ampliación de R-39): resultados de rendimiento atados a ISA/compilación (GGML_NATIVE) no trasladables; tratamiento:
  dimensión Build/ISA en la Q.

### PI-4 Diccionario del dominio (DV-17) — texto propuesto
- En DV-17, columna «Divergencia», añadir: «y el nivel de evidencia "Cualificado" de la instrucción 1.4.2 (§16), que no es autoridad
  de ehangor».
- Columna «Propuesta», añadir: «Un hallazgo tiene nivel de evidencia Cualificado si y solo si existe un veredicto de cualificación de
  inferencia QUALIFIED o QUALIFIED_WITH_LIMITATIONS para una unidad de cualificación completa con criterios aprobados
  (cualificación de inferencia, §22). A-16 (redacción) está resuelta; DV-17 (autoridades) sigue abierta hasta que SUP-P10 nombre
  el veredicto.»
- §1.1, entrada «Unidad de cualificación…»: «Q = (Model, Runtime, Hardware, Configuration, Use Case) como forma resumida de
  dieciséis dimensiones de identidad de evidencia (cualificación de inferencia, §15.1); no son entidades ni términos del dominio».

### PI-5 SUP-P10 (especificación suplementaria) — P-07 del documento.
### PI-6 Matriz de cumplimiento — cobertura propuesta
§100 Cubierta (§16.1–16.2, sin repetir); §101 Cubierta (§16.3); §106 Cubierta (§15); §107 Cubierta (§17); §108 Parcialmente
cubierta (inventario y brechas; corpus técnico DEFERRED); §109 Parcialmente cubierta (propuesta de corpus propio; no construido);
§110 Cubierta (§20, sin umbrales); §111 Cubierta (§21; mediciones de energía/térmica no ejecutables en la VM); §112 Cubierta (§22);
§140 Preparada (§24 y PI-7).

### PI-7 D141-07 — formato §143 (para el agente de decisiones)
1. Pregunta exacta: ¿Qué criterios de aceptación, corpus y condiciones convierten una unidad de cualificación
   EXECUTABLE_NOT_QUALIFIED en QUALIFIED o QUALIFIED_WITH_LIMITATIONS, por actividad (transcripción en/es, traducción técnica en→es,
   subtítulos, voz/doblaje, búsqueda)?
2. Contexto: Q de 16 dimensiones (§15); un único experimento (whisper.cpp tiny.en/base.en, 82 s, EXECUTABLE_NOT_QUALIFIED); su
   diferencia de WER no es significativa (§16.3); ningún criterio aprobado.
3. Necesidad: NEED-05 (información derivada con calidad), NEED-07 (recursos propios); UC-33 a UC-39; SUP-P10.
4. Alternativas: (A) criterios por actividad y propósito fijados por el Responsable con línea base medida en corpus propio o
   público verificado; (B) adoptar umbrales de referencias (Device Rules 5–12 tok/s, Pocket AI Lab 20 %): mide chat, no calidad;
   (C) cualificación solo relativa (comparar Q entre sí sin umbral absoluto, aceptar la mejor no dominada); (D) aplazar toda
   cualificación hasta disponer del corpus técnico propio.
5. Evidencia: §11, §15.2, §16.3, §18 (23 corpus; brecha técnica en+es+tiempos), §19 (ACL 60/60), §20 (límites de COMET; MQM/ESA).
6. Restricciones: sin hardware móvil (UNVERIFIED); licencias NC/ND/SA y condiciones de FLORES+; revisión humana costosa;
   no umbrales sin fundamento.
7. Ventajas: (A) criterios trazables a propósito; (C) barato y sin juicio absoluto; (D) evita cualificar con corpus no representativo.
8. Desventajas: (A) exige corpus y revisores; (B) criterio ajeno a la actividad; (C) puede aceptar una Q insuficiente; (D) bloquea UC-33
   a UC-38.
9. Riesgos: R-38, R-39, R-42; PI-3 (licencias de corpus, métricas sesgadas).
10. Consecuencias funcionales: qué resultados derivados puede ofrecer ehangor como «cualificados» y bajo qué limitaciones.
11. Consecuencias conceptuales: DV-17 (nombre del veredicto); relación nivel de evidencia ↔ veredicto.
12. Consecuencias técnicas conocidas: registro de 16 dimensiones en cada experimento; conservación fuera de Git; invalidación al
    cambiar cualquier dimensión.
13. Reversibilidad: criterios y corpus revisables (reversible); construir corpus propio con licencias incompatibles (difícil de revertir).
14. Actividades condicionadas: selección de modelos (con D141-06); reconciliación de UC-33 a UC-40 (con D141-01/05/08).
15. Recomendación fundamentada: (A) con elementos de §24 —corpus por actividad, en/es separados, corpus técnico propio para
    traducción técnica, criterios con línea base y especificación MQM por propósito, ≥3 repeticiones en procesos nuevos con orden
    aleatorio y frío/caliente separados, revisión humana obligatoria en traducción técnica, métricas automáticas solo de cribado,
    recursos y configuración como dimensiones de la Q, licencias registradas, seis veredictos con reglas del §22—; mientras falte el
    corpus técnico, QUALIFIED_WITH_LIMITATIONS solo para actividades con corpus verificado (ASR en/es general) y traducción técnica
    se mantiene EXECUTABLE_NOT_QUALIFIED o UNVERIFIED. Sin umbrales numéricos en esta preparación.
16. Autoridad de aprobación: Responsable del producto (Nestor Monroy); nombre normativo del veredicto: responsable de SUP-P10.

## Hito 4 — commit y verificación
- Commit en ws/qualification: «Extend the inference qualification analysis» (1 archivo: inference-qualification-analysis.rst,
  +1108/−6). git show --stat: solo ese archivo (sin autoridades prohibidas).
- run_checks sobre el commit (árbol limpio): format, lint, types, architecture, requirements PASSED; docs FAILED solo por
  «view out of date: doc/engineering/document-disposition.rst» (recuentos de referencias, esperado al añadir enlaces).
- PI-1 (vista de disposición, regenerar en integración): filas cuyo recuento cambia:
  analysis/domain-model.rst 18→19; architecture/00-vocabulary.rst 23→24;
  knowledge-base/research/inference-qualification-analysis.rst 9→12; project-management/continuity-plan.rst 9→10.
  CSV sin cambios (documento existente). Aplicada solo en árbol de trabajo para correr gates y restaurada con git checkout.

## Hito 5 — cierre
- Commits (ws/qualification, sin push): a6e99a2 «Extend the inference qualification analysis»; 7f2d304 «Integrate speech campaign
  methodology». Únicos archivos tocados: doc/knowledge-base/research/inference-qualification-analysis.rst.
- Siete gates PASSED sobre a6e99a2 con la vista de disposición regenerada SOLO en árbol de trabajo (restaurada): pytest 1142 passed,
  16 deselected. Sobre 7f2d304 (cambio de texto sin enlaces nuevos): check_links 0 rotos; sphinx -E -W rc 0; recuentos de la vista
  idénticos a los de a6e99a2 (PI-1 sigue valiendo).
- Integración speech (§23): hallazgos H1–H7 + control tiny.en (WER 0,117 idéntico; RSS 253,9 vs 253,6) + contención + corpus MLS es
  + licencias Moonshine + Qwen3-ASR no descargado → UNVERIFIED. PENDIENTE: resultados completos de la campaña (cuando speech
  publique speech-processing-analysis.rst); la coordinación o una ejecución posterior deberá integrar veredictos con §15/§22.
- Métricas: hallazgos nuevos 11 (QF-18, 20, 22, 23, 24-inventario ampliado, 26, 28-parte nueva, 29, 31, 32, análisis pareado);
  reutilizados 6 (QF-03 Qwen3.5-9B, QF-09, QF-11, QF-12, QF-14, catálogo §7.2); corroborados 3 (QF-15/§11 por análisis pareado,
  reproducibilidad por control de speech, brecha de corpus QF-25); no verificados 8 corpus (Earnings-22, ACL 60/60 original,
  TED-LIUM, Common Voice, MuST-C, MS MARCO, SlideVQA; AMI página oficial hoy); no aplicables 2 (IWSLT 2017; CoVoST 2 para en→es).
- Limitaciones: licencias = declaradas en fichas; interpretación jurídica NC/ND/SA para el Responsable; análisis pareado asume
  independencia por palabra; sin energía/térmica en VM; sin hardware móvil.
- Pendiente: corpus técnico propio; licencia original ACL 60/60; criterios D141-07; resultados de speech.
