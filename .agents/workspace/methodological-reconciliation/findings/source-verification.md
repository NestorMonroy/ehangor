# Verificación de fuentes metodológicas

Actividad `methodological-reconciliation` (instrucción 1.4.3). Nivel de
evidencia de cada fila: **Inspeccionado** (texto leído en la ruta y línea
indicadas, o página del PDF examinada visualmente). Las paráfrasis de `doc/`
se apoyan solo en estas filas. Lo que no figura aquí no se cita como fuente.

## Fuentes disponibles y no disponibles

| Fuente | Ruta | Estado |
|---|---|---|
| BABOK v3 | `/tmp/babok/babok.txt` (23 915 líneas, extraído de `BABOK_Guide_v3.pdf`) | Disponible; leídos solo los pasajes de la tabla |
| PMBOK 8 | `/tmp/pmbok8/pmbok8.txt` (20 814 líneas, extraído de `pmp-8th.pdf`) | Disponible; leídos solo los pasajes de la tabla |
| *UML en 24 horas* | `/tmp/uml24-src/uml24.txt` (15 363 líneas OCR) y `UMLen24hs--.pdf` (383 páginas, OCR de PDF24) | Disponible; texto de la Hora 15 y 24 páginas del PDF examinadas visualmente |
| RUP | — | **No disponible.** El único pasaje relacionado es `uml24.txt:7850-7853` (GRAPPLE condensa ideas de varios autores; los «Tres Amigos» crearon el Proceso Unificado de Rational). Las fases, disciplinas e iteraciones se toman de la descripción de la instrucción 1.4.3 (§94–§98) como adaptación, no como cita |

## BABOK v3

| Pasaje | Ubicación | Uso |
|---|---|---|
| 3.1.4 .1 *Planning Approach*: continuo entre enfoques predictivos y adaptativos; los predictivos minimizan la incertidumbre inicial y definen la solución antes de implementar; los adaptativos aceptan más incertidumbre a cambio de entregar valor en iteraciones cortas; **se pueden usar enfoques distintos en la misma iniciativa**; la planificación se repite y el enfoque dice cómo se alteran los planes | `babok.txt:1430-1453` | ADR-0041; caso de desarrollo §0 |
| 3.1.4 .2 Formalidad y nivel de detalle según el enfoque | `babok.txt:1455-1475` | Proporcionalidad de la documentación |
| 5.4.4 .1 Formalidad de la evaluación de cambios: en enfoques predictivos el cambio puede obligar a rehacer trabajo previo; los adaptativos minimizan su impacto con implementación iterativa e incremental | `babok.txt:4575-4590` | ADR-0041 (coste del cambio frente a evidencia) |
| Glosario: *adaptive approach* («decisiones tan tarde como sea posible», con ciclos de aprendizaje y realimentación); *predictive approach* (planificación y líneas base tempranas para maximizar el control y minimizar el riesgo) | `babok.txt:21186-21189`, `21595-21597` | ADR-0041 |
| 2.5 *Requirements and Designs*: los requisitos se centran en la necesidad y los diseños en la solución; la distinción no siempre es clara; un requisito lleva a un diseño que puede descubrir más requisitos (recursivo); tabla 2.5.1 | `babok.txt:1075-1115` | Niveles de abstracción (modelo de productos de trabajo) |
| 6.1.1 Propósito de *Analyze Current State* | `babok.txt:5066-5069` | Ingeniería inversa: estado actual |
| 6.3.1 Propósito de *Assess Risks* | `babok.txt:5888-5892` | Investigación temprana de lo riesgoso |
| 7.5.1 Propósito de *Define Design Options* | `babok.txt:7430-7433` | Alternativas antes de aprobar una realización |

## PMBOK 8

| Pasaje | Ubicación | Uso |
|---|---|---|
| Estándar, 4.2 *Project Development Approaches*: enfoque de desarrollo distinto de «fase de desarrollo»; espectro predictivo–híbrido–adaptativo | `pmbok8.txt:3339-3353` | ADR-0041; caso de desarrollo §1 |
| 4.2: el enfoque predictivo conviene cuando los requisitos son claros y estables pronto; el adaptativo, cuando son menos claros o hay más incertidumbre | `pmbok8.txt:3379-3391` | ADR-0041 |
| 4.2.3 *Hybrid Approaches*: entregables distintos con enfoques distintos; fases abordadas de forma diferente; cuatro patrones; niveles híbridos 1–3 (Disciplined Agile, citado por PMBOK) | `pmbok8.txt:3606-3660` | Madurez diferenciada |
| 4.3 / 4.3.1: varios enfoques en el mismo proyecto para entregables distintos; variables por entregable: innovación, certeza de requisitos, estabilidad del alcance, **facilidad de cambio** («si el entregable hace difícil o costoso incorporar cambios, un enfoque predictivo puede ser óptimo»), **riesgo** («los enfoques adaptativos pueden ayudar a gestionar riesgo e incertidumbre»), seguridad, realimentación, regulación | `pmbok8.txt:3705-3741` | ADR-0041: la variable «facilidad de cambio» apoya la formulación histórica de ADR-0022; la variable «riesgo» y la de «certeza de requisitos» apoyan la orientación nueva. Ambas están en la misma lista: el principio nuevo no contradice la fuente |
| Guía, 2.1.6.6 *Manage Project Knowledge*: la IA como fuente de conocimiento; riesgos (exposición de información sensible, alucinaciones); políticas de IA responsable | `pmbok8.txt:5573-5580` | Gobierno: adaptación al desarrollo mediante agentes |
| Guía, 2.5.3 *Tailoring Considerations* (dominio de interesados): evaluar el uso de LLM e IA por proyecto mediante un proceso de decisión; medidas de seguridad y ética | `pmbok8.txt:8183-8190` | Gobierno |
| Estándar, 1.1: el impacto de la IA depende de la calidad de las entradas y de la **supervisión humana** | `pmbok8.txt:636-646` | Gobierno |
| Apéndice X3.1.1 *Strategies for AI Adoption*: a mayor complejidad, más intervención humana; automatización, asistencia (el resultado de las primeras iteraciones no se considera completo sin análisis y refinamiento; un profesional lo revisa), aumento | `pmbok8.txt:17502-17530` | Gobierno: verificación independiente y autoridad del Responsable |

## *UML en 24 horas* — texto (Hora 15, GRAPPLE)

| Pasaje | Ubicación | Uso |
|---|---|---|
| Método en cascada y sus problemas: la comprensión evoluciona; sin retroceso las ideas nuevas no se aprovechan; barreras artificiales entre fases | `uml24.txt:7710-7772` | Iteraciones frente a instrucciones; retroalimentación |
| GRAPPLE: directivas adaptables, no metodología férrea; condensa ideas de otros (incluido el Proceso Unificado de Rational) | `uml24.txt:7848-7862` | Marco GRAPPLE |
| Cinco **segmentos** y no «fases», para eliminar la idea de que uno debe completarse antes del otro; cada segmento tiene acciones; cada acción, un producto de trabajo y un jugador responsable; el gerente puede añadir, subdividir o reordenar acciones | `uml24.txt:7877-7920` | GRAPPLE §114 |
| Partes del Análisis empiezan durante Necesidades; la primera acción de Distribución puede empezar antes que Desarrollo | `uml24.txt:8039-8042`, `8165-8168` | Superposición de segmentos |
| Resumen: de lo general a lo específico; más acciones en Análisis y Diseño; configuración y almacenamiento de productos de trabajo fuera del tema del libro | `uml24.txt:8192-8219` | GRAPPLE; Git como control de configuración |

## *UML en 24 horas* — figuras del §124 examinadas (PDF, inspección visual)

Páginas localizadas buscando el pie «FIGURA nn.n» con `pdftotext -f p -l p` en
las páginas 195–360 y renderizadas con `pdftoppm -r 60 -gray`. Las 24 páginas
se examinaron una a una. Ninguna figura del §124 quedó inaccesible.

| Figura | Página PDF | Qué muestra (descripción propia) | Contraste con la aplicación del §124 |
|---|---|---|---|
| 16.1 | 206 | Diagrama de actividades inicial del proceso «Servir a un cliente»: decisiones por abrigo, lista de espera y preferencia de bar | Coincide: procesos iniciales, descubiertos en la entrevista antes que cualquier sistema |
| 17.1 | 225 | Clases candidatas del dominio del restaurante como cajas sin relaciones (sustantivos de la entrevista) | Coincide: identificación conceptual sin estructura |
| 17.3 | 230 | Asociaciones iniciales de la clase Cliente, sin nombre | Coincide: refinamiento de asociaciones, primer paso |
| 17.4 | 230 | Las mismas asociaciones rotuladas (Hace, Es atendido por, Elige del, Deja…) | Coincide: el refinamiento añade significado, no solo líneas |
| 17.12 | 236 | Clase abstracta Empleado con Mesero, MozoDePiso y Chef; multiplicidades 1..* | Coincide: generalización. El texto de la misma página advierte que el diagrama se vuelve denso y que la comprensión debe guiar el modelado |
| 18.1 | 248 | Diagrama de procesos «Servir a un cliente» con carriles por rol (Cliente, Capitán de meseros, Mesero, Chef, Asistente, Mozo de piso) y barras de sincronización | Coincide: responsabilidades y carriles |
| 19.1 | 270 | Casos de uso actualizados del paquete Mesero con relaciones *include*, tras el análisis | Coincide: evolución de casos de uso. Los pasos de «Cambiar una orden» en la misma página nombran la palmtop y RICO (mezcla de necesidad y realización) |
| 20.1 | 285 | Secuencia de «Tomar una orden» con `:GUI`, RICO, `:Orden`, `:UnChef`, `:BDOrdenes` | Coincide: interacciones. El texto de la página dice que preparar las secuencias ayudó a pulir los casos de uso (retroalimentación). Contiene participantes de la solución |
| 20.2 | 287 | Secuencia de «Cambiar una orden» con cambio de estado de la orden | Coincide; mismos participantes de la solución |
| 21.1 y 21.2 | 293 | Ventanas que aplican y que no aplican principios de diseño de GUI | Coincide parcialmente: principios de presentación, no navegación |
| 21.3 | 295 | «Giro» de un diagrama de secuencias para ver la interfaz del usuario en su extremo izquierdo | Coincide: interfaz derivada de los casos de uso |
| 21.4 | 296 | Primera idea de la pantalla principal del Mesero (prototipo) | Coincide: prototipos |
| 21.5 y 21.6 | 297 | Pantallas para los casos de uso de órdenes y de mensajes | Coincide: prototipos por grupo de casos de uso |
| 21.7 | 298 | Diagrama de estados del flujo entre pantallas de alto nivel (Órdenes, Cuentas, Mensajes) | Coincide: navegación |
| 21.8 | 298 | Objeto compuesto que corresponde a la pantalla de la 21.5 | Coincide: composición de una pantalla |
| 21.9 | 301 | Diagrama de distribución de RICO: nodos (servidor, PC, handhelds, impresoras, puntos de acceso, terminador) | Coincide: distribución física. Es una topología concreta de un caso; el §112 pide no declarar una topología universal |
| 22.5 | 312 | Estructura de la Cadena de responsabilidad: Cliente, Controlador abstracto, concretos, asociación reflexiva con el sucesor | Coincide: patrón general |
| 22.6 | 312 | El mismo patrón con nombres del dominio Restaurante (Empleado; Mesero, Chef, Asistente Chef) | Coincide: adaptación al dominio |
| 23.2 | 327 | Estados de un subproceso en un sistema incrustado (Listo, Ejecución, A la espera de un evento, Interrumpido, Suspendido, Inactivo) | Coincide: estados y ejecución computacional |
| 23.3 | 329 | Modificación de dos estados para un núcleo preferencial (cambio de contexto por prioridad) | Coincide |
| 23.4 | 329 | Secuencias del núcleo cooperativo (Interrupción, CPU, Subproceso, ISR) | Coincide |
| 23.13 | 335 | Estado compuesto Trabajo del TecnoApretón (Apagado, Auto-prueba, Reposo, Trabajo con subestados) | Coincide: composición de estados |
| 24.4 | 343 | Ventana con sus componentes conectada a dos casos de uso (diagrama híbrido) | Coincide: trazabilidad interfaz–casos de uso |
| 24.7 | 348 | Reglas de fontanería representadas como objetos (parteIf, parteThen) | Coincide: representación de reglas |
| 24.8 | 348 | Icono de regla dividido en parte if y parte then | Coincide |
| 24.9 | 349 | Identificador de cada regla con prefijo de paquete (`Grifos :: Regla 1`) | Coincide: identidad de las reglas |
| 24.10 | 349 | Conexión entre la parte then de una regla y la parte if de otra | Coincide: relaciones entre reglas |
| 24.11 | 350 | Compartimientos inferiores con los identificadores de reglas relacionadas | Coincide |

Figura **24.9**: el pie del §124 la incluye por el intervalo 24.7–24.11; el
texto OCR la nombra en la línea `uml24.txt:14369` y su pie aparece en la
página 349 del PDF.

Páginas de GRAPPLE (189–190) examinadas en la 1.1.1 según
`framework-integration.rst` §14; no se volvieron a examinar en esta actividad.
