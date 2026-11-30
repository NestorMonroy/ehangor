# Hallazgos — agente inventory (ehangor 1.4.2, ola 2)

Worktree: /tmp/w142-inventory (rama ws/inventory desde research/model-resources-and-native-integration = f797d18,
integración de la ola 1). Autoridades asignadas en exclusiva: doc/knowledge-base/research/reference-inventory.rst y
doc/project-management/risk-list.rst. NO se tocan CSV, vista de disposición ni índices.

## Hito 0 — contexto (hecho)
- Leídos common.md, research.md, instrucción §1–§16, §139, §144–§146, §153, §158, §161–§162, §174.
- Inventario vigente (1.4.1): 87 referencias en 7 clases; tablas dobles (campos 1–13 / 14–20); métricas §146.
- Propuestas leídas: ogam-platform, ogam-resources, model-acquisition, retrieval, linked-devices, smolchat-native,
  product-platform, qualification, domain (sin inventario/riesgos propios). speech: EN CURSO sin propuestas.

## Trabajo restante
- Verificar identidad de cada fila propuesta contra el clon; licencias §144; modalidades §145; integrar; riesgos; gates; commit.

## Hito 1 — verificación de identidades (2026-11-29, `git rev-parse HEAD`, `HEAD^{tree}`, `remote get-url`, `status --porcelain`)
Todas limpias (0 cambios). Commit ≠ árbol registrado por separado.
- OGAM /tmp/ref141/OGAM: 25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90 / árbol 4a7b299efe5490a8c035403dfba3bc413be1c423; superficial;
  filtro blob:limit=5242880 configurado, pero hay blobs >5 MB en la copia (GGUF 25 MB, QNN 12 MB): obtenidos bajo demanda al
  hacer checkout (inferencia sobre el mecanismo). gitlink pro → 1674d818014776596a83e3427c20fea2d423a277.
- OGAM historial /tmp/ref142/ogam-history: bare, tree:0, 7488 commits, mismo HEAD → MISMA referencia y revisión; +1 repositorio.
- OGAM desktop /tmp/ref142/ogam-desktop: https://github.com/off-grid-ai/desktop.git fe1b086f7cb9855928287dd056614c59d5c9537d /
  6f885c17fd8ebac1ce21403f2d3527b7d6df91f9; gitlink pro → 3abd368077b13064f60942b8794386bec5e337c1. 15 deps @offgrid/* file:
  (14 de shared, incluida automation y use, + clipboard propio) + executorch-speech + operator-ui (git privado).
- SmolChat af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3 / b7d2e3c1db51c22fdcdbe0675530d83228cc2494; gitlinks external/llama.cpp
  0ec4027a2a0183de87c007069adddc06e665f7de, external/cpu_features 4539c9bfc334f65acdf9db346a7411b789bd542a.
- llama.cpp-0ec4027 (/tmp/ref142): 0ec4027… / 98da7d38716c646aa2a0f7bc97ddd00bd9bd137d → misma referencia llama.cpp, revisión nueva.
- cpu_features-4539c9b: 4539c9b… / f2beff59b7b1233dc1f81a2c53a43fa94681d7e2 (nueva referencia).
- moonshine: d8d8fa29d05ca67441a7719e70099f9f48917a93 / 5263a2456cfdf9ffad930a552c5c018c10b9b48f (nueva; agente speech).
- Android-Document-QA e9d340357fae749134fd9443a5921e1a1add305a / fbe2ecb12434093b3c10b8e75879aa15e8259a39.
- Sentence-Embeddings-Android 3945171c033e9369f340bed1b82aa118ac4f0dda / d6cee867e799bbb62bddbbf951f5387e2c6e94f8.
- Existentes (sin deriva local, árboles leídos): mpv 33b4c05/3e50584e…, VLC a75e766/7f3e826d…, vlc-android 17fbcc9/715f9aba…,
  LibVLCSharp dca4f53/768f2154…, Opal eaf4ef1/af8c3dc4…, llama.rn a8b691b/60e853e8…, PocketPal 25b1c1c/7664e630…,
  Gallery e4624eb/67f945b6…, VBP e9a2a63/f0037882…, whisper.cpp 79b1191/850edcd1…, llama.cpp 918fe46/bdbdb259….
- Corpus HF (API datasets, 2026-11-29): 26 revisiones completas en /tmp/exp142/inventory/hf-datasets.tsv; coinciden con los
  prefijos de qualification.md. Europarl-ST v1.1 README leído (CC BY-NC 4.0 construcción; datos © UE); OpenSLR 12 y 94 CC BY 4.0.

## Hito 2 — licencias verificadas de forma independiente (§144)
- OGAM LICENSE: MIT (c) 2026 Mohammed Ali Chherawalla. package-lock.json: los 12 ../shared/packages/* declaran AGPL-3.0-only
  (design, failures, features, i18n, models, notes, notes-editor, rag, speech, sync, ui, writing). La app móvil NO incluye
  automation (eso es del escritorio). llama.rn = @ogai/llama.rn 0.13.0-b12722 MIT (lockfile); whisper.rn 0.7.4 MIT (lockfile);
  react-native-executorch 0.11.1 MIT (lockfile); litertlm-android 0.20.0 (Maven; licencia no leída en artefacto).
  native/video/RUNTIME-LICENSE MIT (leejet, stable-diffusion.cpp). third_party/LFM-Open-License-v1.0.txt (LFM3-VL-2B, umbral
  10 M USD de ingresos anuales para uso comercial; fijado en b36554cf según third_party/README.md; HF HEAD actual 23387bed…).
  qnnlibs/ (22 .so Qualcomm QNN/HTP) y ggml-hexagon/ (5 libggml-htp-v73..v85.so) SIN archivo de licencia ni procedencia en el
  árbol. Modelos en assets: all-MiniLM-L6-v2-Q8_0.gguf (25 008 064 B; base sentence-transformers/all-MiniLM-L6-v2 apache-2.0 en
  HF 1110a243…; conversión GGUF sin procedencia declarada → UNVERIFIED) y nsfw_384_xnnpack_fp32.pte (22 615 432 B; sin
  procedencia ni licencia → UNVERIFIED).
- Desktop: LICENSE AGPL-3.0; package.json AGPL-3.0-only; kokoro-js 1.2.1, onnxruntime-node 1.30.0, @huggingface/transformers 4.3.2.
- SmolChat Apache-2.0. llama.cpp (918fe46 y 0ec4027) MIT «The ggml authors» (GGML dentro de llama.cpp, misma LICENSE raíz;
  ggml-hexagon backend en ggml/src/ggml-hexagon bajo MIT); vendor cpp-httplib, json MIT. whisper.cpp 79b1191 MIT.
  cpu_features Apache-2.0. llama.rn a8b691b MIT (c) 2023 Jhen-Jie Hong. VBP AGPL-3.0 + NOTICE (omnivoice/ Apache-2.0).
- Moonshine d8d8fa2: código MIT salvo core/third-party; modelos MIT por omisión, EXCEPTO modelos no streaming no ingleses
  (incluidos Spanish Base y Mandarin Base/Tiny) bajo Moonshine AI Community License (no comercial salvo registro y < 1 M USD;
  prohíbe usar salidas para entrenar modelos generativos fundacionales); TTS/G2P con licencias propias.
  → DIVERGENCIA: SmolChat descarga base-zh.zip desde shubhxm0204/moonshine-asr-models (HF ab91fbd1…), cuya ficha declara MIT;
  el upstream lista Mandarin Base como Community License. Si el ZIP es el modelo legado no streaming (inferencia por arch BASE),
  la ficha del redistribuidor contradice la licencia del titular.
- ONNX Runtime: LICENSE MIT (c) Microsoft leído en la copia vendorizada de moonshine core/third-party/onnxruntime/LICENSE.txt
  → corrobora parcialmente la licencia que la 1.4.1 dejó sin verificar (código fuente de ONNX Runtime sigue sin clonar).
- HF modelos: Qwen3-ASR-0.6B-GGUF b98bf438… apache-2.0; Qwen/Qwen3-ASR-0.6B 5eb14417… apache-2.0; ggerganov/whisper.cpp
  5359861c… mit; hexgrad/Kokoro-82M f3ff3571… apache-2.0; onnx-community/Kokoro-82M-v1.0-ONNX 1939ad2a… apache-2.0;
  LiquidAI/LFM3-VL-2B 23387bed… other (lfm1.0).

## Hito 3 — deriva y accesibilidad (ls-remote 2026-11-29 22:07 UTC, GIT_TERMINAL_PROMPT=0)
- Sin deriva: OGAM 25ed01f, SmolChat af1ad0a, desktop fe1b086, moonshine d8d8fa2, Document-QA e9d3403, Sentence-Embeddings 3945171,
  CLIP 34f8139, SAM 5efe3b5, Depth f4adf99.
- NUEVO: https://github.com/off-grid-ai/OGAD responde con el MISMO HEAD fe1b086… que off-grid-ai/desktop → la relación desktop/OGAD
  que ogam-platform dejó sin verificar queda corroborada a nivel de identidad (mismo commit); que sea renombrado/redirección es inferencia.
- llama.cpp HEAD remoto f6d944f6d5d3fd08e21414811d592a68d1f2c558 ≠ 918fe46 (deriva; no se actualiza: hallazgos fijados a 918fe46 y 0ec4027).
- cpu_features HEAD remoto 4814778e… ≠ gitlink 4539c9b (no es deriva del inventario: la revisión pertinente es la que fija SmolChat).
- shared y mobile-pro: «could not read Username» → privados/inaccesibles (corrobora ogam-platform).
- CLIP/SAM/Depth-Anything-Android: LICENSE leído por raw en el commit fijado: Apache-2.0 (los tres).
- OGAM package-lock: @offgrid/automation aparece solo como dependencia de sync ("*"), sin entrada propia con licencia.

## Hito 4 — licencias de modelos para D141-06 (HF API 2026-11-29)
- facebook/nllb-200-distilled-600M f8d333a0… cc-by-nc-4.0; nvidia/diar_sortformer_4spk-v1 2617bffb… cc-by-nc-4.0;
  k2-fsa/OmniVoice 3fc979d1… sin campo de licencia; README §License: código Apache-2.0, modelo preentrenado CC-BY-NC (datos Emilia);
  Serveurperso/OmniVoice-GGUF 01709416… cc-by-nc-4.0; Qwen/Qwen2.5-VL-3B-Instruct 66285546… license_name qwen-research;
  minishlab/potion-base-8M bf8b0566… mit.
- Inventario editado (sin commit aún): cabecera, reglas 1.4.2, sección de adquisiciones 1.4.2, filas de multimedia, IA
  aplicaciones (OGAM/Desktop/SmolChat/Document-QA/CLIP/SAM/Depth), runtimes (llama.cpp 2.ª revisión, ONNX Runtime,
  cpu_features, Sentence-Embeddings, Moonshine), 26 corpus en benchmarks y cualificación, inaccesibles, deriva.
- Observación para la coordinación (no es mi autoridad): off-grid-ai-analysis OGP-02 dice «todos con licencia declarada
  AGPL-3.0-only» incluyendo automation; en package-lock.json automation solo aparece como dependencia de sync sin licencia propia.
- Procedencia verificada (recomprobación de model-acquisition): all-MiniLM-L6-v2-Q8_0.gguf SHA-256 263215c3…c2f8ed = archivo de
  second-state/All-MiniLM-L6-v2-Embedding-GGUF@544f204f… (apache-2.0). nsfw .pte SHA 53d0be62…; README de scripts/content-safety
  declara origen Marqo/nsfw-image-detection-384 (HEAD 0c26ec22…, apache-2.0); exportación no reproducida.
- Barrido /tmp (≤5 niveles, sin material de ehangor): 79 repos con HEAD inventariado y limpios + repo vacío sandbox → 80.
- Métricas (§174) escritas en el inventario: 87→121 referencias; 73→80 repos; 76→85 commits de código; HF 1→41; productos 65→72;
  inaccesibles 7→10; profundas 15→19; especializadas 15→18; comparativas 44→68; sin profundidad 13→16; restricciones 38→58;
  pendientes 30→42 (criterio contable; 36 según 1.4.1).

## Hito 5 — lista de riesgos (versión 2.3 → 2.4)
Consolidación (sin duplicar; ampliaciones al final del texto existente, conservando el anterior):
- Nuevos: R-54 servicio/interfaz local sin autenticación (linked-devices P4 «R-54» + product-platform IPC mpv, fusionados);
  R-55 contabilidad de residentes ≠ memoria real (ogam-resources RC-RES-1); R-56 métricas de memoria homónimas entre
  plataformas (RC-RES-4); R-57 madurez desigual de libVLC 4 por plataforma (product-platform, PB-28); R-58 licencias de corpus
  (qualification R-CAND-Q1, QF-25/26).
- Ampliados: R-33 (RC-RES-2 + smolchat SC-LIFE-01 + candidato GGUF SC-GGUF-01 fusionado + FGS de linked-devices);
  R-37 (Moonshine CL, redistribuidor divergente, LFM umbral, OGAM MIT+AGPL; NLLB/Sortformer/OmniVoice/Qwen2.5-VL corroborados);
  R-38 (sustitución silenciosa LD-09 / fallback RES-05 + sesgo COMET QF-28 = R-CAND-Q2 fusionado); R-39 (OGP-11/14 salida
  incorrecta, SC-VAR-01, QF-22 = R-CAND-Q3, RC-RES-3 hipótesis workers); R-42 (OGP-08/15 backend efectivo; SR-03/10/15);
  R-43 (corroboración OGP-22); R-46 (MP-23 copia del motor); R-47 (PB-30); R-49 (LD §11); R-50 (OGP-13 binarios QNN/HTP;
  en lugar de R-37/R-46 que proponía ogam-platform: R-50 es el riesgo de procedencia de binarios); R-51 (PB-31); R-53 (texto MA).
- requirements model: 58 R (antes 53).

## Gates
- 1.ª pasada (sin regenerar vista): 6/7 PASSED hasta docs; docs FAILED solo por «view out of date: document-disposition.rst»
  (los :doc: nuevos cambian recuentos de enlaces). Esperado.
- 2.ª pasada con la vista regenerada SOLO en el árbol de trabajo: (ver abajo). Diff de la vista: /tmp/exp142/inventory/disposition-view.diff.
- 2.ª pasada (vista regenerada solo en el árbol): 7/7 PASSED (format, lint, types, architecture, requirements, docs, tests
  1142 passed / 16 deselected). Vista restaurada con git checkout antes del commit.
- Sobre el commit limpio: check_links 0 rotos; requirements model OK (58 R); document_disposition: 0 problemas de filas, solo
  «view out of date» (esperado: la regenera la coordinación).

## Commits (rama ws/inventory; sin push)
- 0712c41 «Update the reference inventory for 1.4.2» (solo reference-inventory.rst).
- c762eb5 «Consolidate the 1.4.2 research risks» (solo risk-list.rst).
- git show --stat: ningún archivo prohibido (CSV, vista, índices no tocados). Hook commit-msg activo; sin --no-verify.

# PROPUESTAS INTEGRABLES

## P1. Vista de disposición (NO commiteada)
`document_disposition --output` solo cambia recuentos de enlaces en 12 filas (los :doc: nuevos del inventario y de la lista de
riesgos hacia las investigaciones 1.4.2). Diff exacto: /tmp/exp142/inventory/disposition-view.diff. Ninguna fila CSV nueva
(no hay documentos nuevos). La coordinación regenera UNA vez en el punto de integración (combinado con los demás frentes de la ola 2).

## P2. Correcciones a otras autoridades (no aplicadas; autoridad ajena)
- off-grid-ai-analysis.rst OGP-02 / §3: «los doce paquetes (más automation) ... todos con licencia declarada AGPL-3.0-only»:
  en package-lock.json @offgrid/automation solo figura como dependencia de sync ("*"), sin entrada propia ni licencia.
  Propuesta: «doce con licencia AGPL-3.0-only declarada; automation, transitivo, sin licencia declarada en el lockfile».
- off-grid-ai-analysis.rst §4 / pendiente «relación desktop/OGAD»: `git ls-remote https://github.com/off-grid-ai/OGAD` devuelve
  HEAD fe1b086… = off-grid-ai/desktop (2026-11-29 22:07 UTC). Corroboración de identidad; renombrado/redirección = inferencia.
- off-grid-ai-analysis.rst §13/§16 pendiente «licencias de all-MiniLM-L6-v2-Q8_0.gguf y nsfw_384_xnnpack_fp32.pte»: MiniLM
  resuelto por SHA-256 (second-state@544f204f…, apache-2.0; hallazgo de model-acquisition recomprobado); .pte con origen
  declarado Marqo/nsfw-image-detection-384 (apache-2.0), exportación no reproducida.
- on-device-inference-analysis.rst (INF-28, ONNX Runtime): licencia MIT leída en la copia vendorizada de Moonshine
  core/third-party/onnxruntime/LICENSE.txt (d8d8fa2); código fuente sigue sin clonar.
- local-ai-applications-analysis.rst fila SmolChat: SmolChat descarga base-zh.zip de shubhxm0204/moonshine-asr-models (ficha MIT)
  mientras moonshine d8d8fa2 lista Mandarin Base bajo Community License: divergencia de licencia (para speech y D141-06).

## P3. Cuadro de licencias por componente y modalidades — para el agente de decisiones (D141-06)
Autoridad: reference-inventory.rst, secciones «Licencias verificadas por componente (1.4.2, §144)» y «Modalidades de
reutilización por licencia (1.4.2, §145)». Resumen por modelo (modelo exacto | revisión | pesos | código | restricción comercial
| redistribución | divergencias), nivel Declarado salvo indicación:
| NLLB-200 distilled 600M | facebook/... f8d333a0 | CC BY-NC 4.0 | (fairseq MIT, no verificado aquí) | sí, NC | no comercial | — |
| Sortformer 4spk v1 | nvidia/diar_sortformer_4spk-v1 2617bffb | CC BY-NC 4.0 | NeMo (no verificado) | NC | NC | — |
| OmniVoice | k2-fsa/OmniVoice 3fc979d1 | CC BY-NC (README; sin campo de licencia) | Apache-2.0 (README); omnivoice.cpp MIT | NC | NC | GGUF Serveurperso 01709416 cc-by-nc-4.0; la revisión que fija VBP declaraba Apache-2.0 (1.4.1, R-37) |
| Qwen2.5-VL-3B-Instruct | 66285546 | qwen-research | — | sí | condicionada | — |
| Moonshine ASR | moonshine d8d8fa2 LICENSE | MIT por omisión; Community License para no streaming no ingleses (ES Base, ZH Base/Tiny, AR, JA, KO, UK, VI) | MIT (Inspeccionado) | CL: comercial con registro y < 1 M USD | con aviso «Powered by Moonshine AI» | redistribuidor shubhxm0204 declara MIT para base-zh |
| Moonshine tiny-streaming-es (usado por speech) | MIT según LICENSE (streaming) | — | — | — | — | revisión exacta del archivo: ver speech |
| Whisper ggml | ggerganov/whisper.cpp 5359861c | MIT | whisper.cpp MIT (Insp.) | no | sí con aviso | OGAM descarga de resolve/main sin revisión |
| Qwen3-ASR 0.6B GGUF | ggml-org b98bf438; base Qwen 5eb14417 | Apache-2.0 | llama.cpp MIT | no | sí con aviso/NOTICE | — |
| Kokoro-82M | hexgrad f3ff3571; onnx-community 1939ad2a | Apache-2.0 | — | no | sí | revisión usada por OGAM no verificable (pro) |
| all-MiniLM-L6-v2 (GGUF de OGAM) | second-state 544f204f (SHA coincide); base ST 1110a243 | Apache-2.0 | — | no | sí | OGAM no registra procedencia |
| nsfw-image-detection-384 (.pte OGAM) | Marqo 0c26ec22 | Apache-2.0 (origen declarado) | — | no | sí | exportación no reproducida: UNVERIFIED |
| LFM3-VL-2B | OGAM fija b36554cf; HEAD 23387bed | LFM Open License v1.0 (Insp.) | — | umbral 10 M USD | sí bajo licencia | — |
| potion-base-8M | minishlab bf8b0566 | MIT | — | no | sí | — |
Modalidades (investigación / experimentación / cualificación / uso por el producto / distribución comercial): permisivas → todas;
NC (NLLB, Sortformer, OmniVoice, Moonshine CL sin registro) → investigación y experimentación sí; cualificación válida para
investigar; producto y distribución comercial no (o con registro y umbral: Moonshine CL, LFM); alternativas de la misma necesidad
con licencia permisiva: Whisper MIT, Qwen3-ASR Apache-2.0, Moonshine streaming/inglés MIT, Kokoro Apache-2.0. No se descartan
familias por una revisión (§139).

## P4. Riesgos — ya integrados en risk-list.rst (mi autoridad); nada pendiente para la coordinación salvo regenerar la vista.

## Métricas (§174) inicial → final
Referencias 87→121 (+34: 26 corpus, 5 con repositorio, 3 sin copia); repositorios 73→80; revisiones Git de código 76→85;
revisiones HF 1→41 (+ Europarl-ST v1.1 sin Git); productos 65→72; inaccesibles 7→10; profundas 15→19; especializadas 15→18;
comparativas 44→68; sin profundidad 13→16 (19+18+68+16=121); con restricciones 38→58; pendientes 30→42 (criterio contable;
36 en la 1.4.1 con su criterio); referencias tocadas en 1.4.2: 48 (profunda 4, especializada 9, comparativa 30, solo
aplicabilidad 3, registro 2); investigaciones ampliadas 14; componentes con licencia verificada 29.
Hallazgos propios del inventario (nuevos): OGAD = desktop (mismo HEAD); automation sin licencia en lockfile; licencia ONNX Runtime
por copia vendorizada; divergencia Moonshine base-zh; licencias CLIP/SAM/Depth (Apache-2.0); LFM umbral; procedencia del .pte
declarada; corroboración de NLLB/Sortformer/OmniVoice/Qwen2.5-VL en revisión actual. Reutilizados/corroborados de los frentes:
todas las identidades propuestas coincidieron con el clon (0 discrepancias de commit); corrección: filtro blob:limit de OGAM
convive con blobs >5 MB en la copia.

## Pendiente
- speech: referencias y modelos ASR del frente de voz (parakeet v3 int8, zipformer small, moonshine tiny-streaming-es,
  sherpa-onnx 2.0.3 en rueda) — esperando sus PROPUESTAS (ver hito siguiente).

## Hito 6 — incorporación de speech, coverage y decisions (aviso de coordinación)
- speech (terminado; doc y JSON ya integrados en la rama de investigación; en mi rama se citan por ruta literal para no romper
  la construcción antes del merge): Moonshine (SP-08, SP-12; moonshine-voice 0.1.6 verificado en pyproject), OGAM SP-01..05,
  SmolChat SP-07, whisper.cpp SP-10/11 y sherpa-onnx SP-11/12 (ruedas 2.0.3) → profundidad especializada (1.4.2); VBP SP-06.
  Componentes nuevos verificados por API HF: csukuangfj moonshine-tiny-en-int8 bf2b762c (LICENSE MIT Useful Sensors, leído),
  zipformer-small e8add537 apache-2.0, parakeet-tdt-0.6b-v3-int8 ed5d7456 cc-by-4.0 (origen nvidia 541d1f99 cc-by-4.0);
  modelos CDN de Moonshine MIT (directorios quantized_26_11_02 / quantized_26_08_24, sin Git).
  Riesgos: R-53 ampliado (Whisper resolve/main, ZIP sin validar rutas), R-45 ampliado (Qwen3-ASR 4096/1024; degradación
  silenciosa con código 0 y memoria creciente sin troceo: candidato nuevo de speech FUSIONADO en R-45), R-38 (SP-02; candidato de
  sustitución sin registro FUSIONADO en R-38).
- coverage: R-33 (cancelación cooperativa en ehangor solo en el siguiente evento, worker_loop.py:70-88; INF-30) y R-39 (INF-31,
  fusionado con RC-RES-3); sustitución silenciosa → ya en R-38.
- decisions: recomprobado por API: NLLB 1.3B 7be3e246 y 3.3B 1a07f7d1 cc-by-nc-4.0; Sortformer streaming v2 84edd514 cc-by-4.0;
  OmniVoice-GGUF 36160938 apache-2.0 (actual 01709416 cc-by-nc-4.0). Añadidos a la tabla de licencias y a R-37 («la restricción
  es de la revisión, no de la familia»).
- Métricas finales actualizadas: revisiones HF 1→49 (+3 versiones sin Git); componentes con licencia 33 (15 Insp., 13 Decl.,
  1 sin declarar, 4 UNVERIFIED); tocadas 50 (profunda 4, especializada 11, comparativa 30, solo aplicabilidad 3, registro 2);
  ampliadas 16; pendientes 30→41. Referencias 87→121 sin cambio (los modelos son componentes, no referencias).
- Gates 3.ª pasada (vista regenerada solo en el árbol): 7/7 PASSED (1142 passed). Vista restaurada.
- Commits finales: 0712c41, c762eb5, 6a7934f «Add speech and decision evidence to the inventory», 75fde6a «Extend risks with speech
  and coverage evidence». Solo reference-inventory.rst y risk-list.rst. Diff de la vista actualizado en
  /tmp/exp142/inventory/disposition-view.diff (P1: la coordinación regenera tras el merge).
- Tras el merge con la rama de investigación, las citas literales a speech-processing-analysis.rst pueden convertirse en :doc:
  (opcional, coordinación).
## ESTADO: TERMINADO
