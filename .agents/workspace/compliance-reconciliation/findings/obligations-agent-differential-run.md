# Hallazgos — agente obligations (ehangor 1.4.2, ola 2)

Worktree /tmp/w142-obligations, rama ws/obligations desde research/model-resources-and-native-integration
(dd03102). Autoridad delegada en exclusiva: doc/project-management/compliance-matrix.rst y sus vistas
generadas por check_compliance --write. No tocar CSV de disposición ni su vista.

## Hito 0 — contexto (hecho)
- Leídos common.md, research.md, instrucción completa §1–§192 + directiva final (4907 líneas; copia sin CRLF
  en /tmp/ctx142-obl-instr.txt), matriz §1, §2, §4 (I141), §4.1 (I141), §4.2, §5.1, §5.3, §6.
- Método I141: una fila por apartado con obligación; apartados que precisan otro = «Reiterada con cambio de
  alcance»; criterios de aceptación = «Sin obligación propia: criterio que reitera obligaciones»; contexto =
  «Sin obligación propia: contexto»; subdivisión a/b para lo comprobable / sin rastro / dependiente del cierre.
- Estado I141 en HEAD (tras 24ef86f de la coordinación): 124 SATISFIED, 9 NOT_VERIFIED, 2 PARTIAL,
  1 NONCOMPLIANT (en 3a96c90: 122/6 PENDING/5 NV/2 PARTIAL/1 NC = tabla del §10 de la instrucción).
- check_compliance sobre dd03102: OK, 982 obligaciones.

## Evidencia verificada en la rama (dd03102)
- git diff 3a96c90..dd03102: solo doc/ (22 rst, 1 csv, 1 json, 1 puml, 1 svg); nada en ehangor/, tools/,
  scripts/, tests/, pyproject.toml, uv.lock, .gitmodules.
- Siete investigaciones nuevas + ampliaciones (secciones con §N de la instrucción en el título): ver
  correspondencia en la matriz.
- Vista de disposición: un único commit la cambia en 3a96c90..dd03102 (f797d18, coordinación); ninguna rama
  ws/* tiene commits propios sobre la vista, el CSV ni el índice (git log por rama). merge.sh comprueba en cada
  fusión los archivos prohibidos: ninguno tocado salvo continuity-plan.rst por ws/decisions (delegación
  exclusiva, b89ecd6).
- speech-processing-analysis.rst (integrado en 4889794) NO tiene fila en el CSV ni entrada de índice en
  dd03102 → la coordinación debe aplicarlas (segunda regeneración necesaria).
- /tmp/ref142: Android-Document-QA, Sentence-Embeddings-Android, cpu_features-4539c9b, llama.cpp-0ec4027,
  moonshine, ogam-desktop (1,3 GB), ogam-history (bare, 3,9 MB).

## Incoherencias en otras autoridades (propuestas, no aplicadas)
1. continuity-plan §15.1, D141-07 (l.1248 y l.1589): «campaña ASR pendiente de integración»; la campaña está
   integrada (speech-processing-analysis.rst y asr-cpu-comparison.json, 4889794, antes de dd03102).
2. inference-qualification-analysis §23 (l.2017, l.2032): cita speech-processing-analysis.rst por ruta literal
   y dice que toda Q de ASR distinta de las del §11 es UNVERIFIED hasta integrar la campaña; ya integrada.
3. linked-device-execution-analysis §2.6 (l.197, última frase): atribuye a OGAM el servidor local
   localApiServer de la 1.4.1; según coverage.md (C2) es de PocketPal (25b1c1c); git grep en OGAM 25ed01f vacío.
4. smolchat-android-analysis l.619: ruta literal al análisis de residencia (convertir a :doc:).
5. continuity-plan :Estado: no menciona la 1.4.2 (propuesta del agente decisions).

## Progreso
- [x] hito 0
- [x] hito 1: filas I142 en §4 (104), §4.1 (100 entradas), §5.1 (población 192, tabla, Lectura), §6 (fila
  «Instrucción 1.4.2»), cabecera :Estado: y última comprobación, AC-02/AC-04 (procedencia 1.4.2), I141-124b
  (§5.3, Verificación: medición parcial 1.4.2; sigue Abierto y NONCOMPLIANT). Generador fuera del repo:
  /tmp/obl142/gen_rows.py y apply.py.
- [x] hito 2: check_compliance --write → OK (1086 obligaciones). Comprobaciones verificadas abriendo las
  secciones citadas (correcciones: SmolChat sí ejecutó experimentos en x86_64 §23; ejecución vinculada sin
  nivel Ejecutado §1.1; Vulkan: GGML_VULKAN OFF; speech §11.6 no habla de hardware móvil).
- [x] hito 3: commit 4467ed4 «Register the 1.4.2 obligations» (solo compliance-matrix.rst).

## Resultado
- I142: 104 obligaciones — 77 SATISFIED, 18 PENDING, 7 NOT_VERIFIED, 2 PARTIAL, 0 NONCOMPLIANT.
  PENDING: 06a, 14, 151b, 156, 163, 165, 166, 167, 169, 170, 171, 172c, 173, 174, 187a, 188, 190, 191.
  NOT_VERIFIED: 06b, 07b, 13b, 21, 78, 148b, 172b. PARTIAL: 08 y 12 (a la espera del inventario).
- Apartados: 192 = 95 con fila (7 subdivididos: §6, §7, §13, §148, §151, §172, §187) + 10 sin obligación
  (contexto §2, §3; criterios §179–§186) + 87 reiterados con cambio de alcance; 3 reiterados en parte con
  fila (§21, §78, §147). Acumulado: 1318 apartados, 1086 obligaciones (53 subdivididos).
- I141 sin cambios de estado (124/9/2/1); I141-124b solo añade texto en la columna Verificación del §5.3.
- Eficacia de la medida preventiva (I142-151b, PENDING): hasta dd03102, 1 regeneración (f797d18,
  coordinación), 0 de frentes; falta la segunda (speech).

## Gates
- Sobre dd03102 (antes de mis cambios): docs FAILED por «missing row» de speech-processing-analysis.rst y
  asr-cpu-comparison.json (preexistente); sphinx -W avisa «document isn't included in any toctree» (speech).
- Árbol de trabajo con las propuestas del frente speech (2 filas CSV + toctree) y la vista regenerada SOLO en
  el árbol: 7/7 PASSED (1158 recogidas, 1142 passed, 16 deselected). Restaurados CSV, vista e índice con
  git checkout antes del commit.
- Sobre 4467ed4 limpio: check_compliance OK; check_requirements_model OK; check_links 0 rotos;
  document_disposition --check-output: los mismos 2 «missing row» preexistentes.

# PROPUESTAS INTEGRABLES
## P1. Vista de disposición (coordinación, una regeneración)
- Al integrar ws/obligations la vista cambia además en 8 recuentos de enlaces por los :doc: nuevos de la
  matriz (diff propio: /tmp/exp142/obligations/view-mine.diff; diff completo con las filas de speech:
  /tmp/exp142/obligations/view-full.diff). Sin documentos nuevos: ninguna fila CSV ni entrada de índice mía.
- Pendiente de la coordinación (no mío): filas CSV y toctree de speech-processing-analysis.rst y
  asr-cpu-comparison.json (texto exacto en speech.md, PROPUESTAS 1 y 2).
## P2. Incoherencias en otras autoridades (ver arriba, 1 a 5).
## P3. Matriz: cuando la coordinación cierre
- Pasar a su veredicto las PENDING de cierre; I142-14, I142-08 e I142-12 con el inventario integrado;
  I142-156 con la tabla de 75 grupos; I142-151b con el recuento final de regeneraciones (necesarias /
  realizadas / quién / duplicadas / conflictos / reincidencias) y, solo si demuestra eficacia, decidir la
  resolución de I141-124b (§5.3) sin cambiar su veredicto histórico.
- El texto «169 obligaciones tienen más de una procedencia» del §5.1 no es reproducible con la matriz actual
  (no se actualizó desde la 1.3.0); no lo cambio sin un criterio de recuento comprobable.

## Limitaciones
- Ninguna autorización del entorno pendiente. Nada en el producto. Evaluado sobre dd03102: lo integrado
  después (inventario, cobertura de grupos, cierre) requiere actualizar las filas citadas.
