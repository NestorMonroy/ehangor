.. _analysis-processes:

==================
Modelo de procesos
==================

:Responsabilidad: los procesos de negocio y del usuario que ehangor soporta y el comportamiento observable del producto en ellos: qué transforman, quién responde por su resultado, qué valor persiguen, qué necesidad y qué objetivo atienden y qué casos de uso automatizan cada actividad.
:Estado: nuevo en la instrucción ehangor 1.0.0 (§39), agrupando los casos de uso del :doc:`modelo </requirements/use-case-model>` por el resultado que persiguen, con los objetivos del User del :ref:`análisis, §4.1 <requirements-requirements-analysis-41-lista-de-actores-y-objetivos>`. Reconciliado en la instrucción ehangor 1.4.0 (§63–§67): nivel de análisis de cada proceso (§1), contrato completo por proceso (§2), subprocesos de P5 (§2.3), diagramas de actividades en PlantUML que sustituyen el bloque Mermaid (§3, §4) y escenarios de análisis (§5). Los identificadores P1 a P6 y los casos de uso de cada uno no cambian; no se añade comportamiento ni casos de uso.
:Fundamento: :doc:`proceso, procedimiento y valor </knowledge-base/foundations/process-and-value>`.

.. _analysis-processes-1-catalogo:

1. Catálogo
-----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Proceso
     - Transforma
     - En
     - Dueño del resultado
     - Casos de uso
     - Estado
   * - P1
     - Obtener contenidos
     - Una intención (URL y preferencias)
     - Resultados propios y verificados en el destino
     - User
     - UC-15, UC-02, UC-04, UC-03, UC-24, UC-26, UC-25
     - Núcleo implementado (UC-02 a UC-04); el resto aceptado sin implementar
   * - P2
     - Operar la cola sin vigilarla
     - La cola y el tiempo disponible
     - Trabajo ejecutado cuando y como el User decidió, con avisos
     - User
     - UC-14, UC-21, UC-28, UC-05, UC-07, UC-08, UC-09, UC-10, UC-29, UC-30, UC-31
     - UC-05, UC-07 a UC-10 implementados; el resto aceptado sin implementar
   * - P3
     - Conservar y recuperar el trabajo
     - Un cierre, un fallo o una condición externa
     - El trabajo intacto y retomado
     - User
     - UC-06, UC-11, UC-17, UC-23, UC-22
     - UC-06 implementado; UC-23 parcial; UC-11, UC-17 y UC-22 aceptados sin implementar
   * - P4
     - Preparar y mantener el entorno
     - Un equipo sin el producto, o una versión anterior
     - Un entorno instalado, configurado, verificado y actualizable
     - User; Mantenedor para las dependencias
     - UC-01, UC-20, UC-18, UC-19, UC-16, UC-27, UC-32
     - UC-01 implementado; UC-20 parcial; el resto aceptado sin implementar
   * - P5
     - Procesar y organizar resultados
     - Resultados descargados
     - Transcripciones, traducciones, resúmenes, subtítulos, voz, doblaje y colecciones
     - User
     - UC-33 a UC-40; candidatos UC-42 y UC-43
     - Aceptados con horizonte futuro: H5, H6 y H7 de la hoja de ruta
   * - P6
     - Acceder comercialmente
     - Un periodo inicial vencido o una decisión de compra
     - Acceso según el modelo comercial
     - User
     - UC-41 (candidato)
     - Horizonte H9; pendiente de D-25 a D-27

**Correcciones de la 1.4.0 en la columna de estado:** UC-23 (P3) y UC-20 (P4) figuran como parciales en el :ref:`modelo de casos de uso <requirements-use-case-model-4-casos-de-uso>`; el catálogo los daba como aceptados sin implementar (misma contradicción que C-7 en el modelo de capacidades).

.. _analysis-processes-11-niveles-de-analisis:

1.1 Niveles de análisis
~~~~~~~~~~~~~~~~~~~~~~~

Cuatro niveles (1.4.0, §64); este documento trata los tres primeros. Los procesos técnicos (cómo se reparten los trabajos entre procesos del sistema operativo, cómo se guarda la cola) están en el :doc:`diseño </architecture/current-flows-persistence-and-operations>` y no se rediseñan aquí. Un proceso no es una secuencia de operaciones de código.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Proceso
     - Proceso de negocio
     - Proceso del usuario
     - Comportamiento del producto
   * - P1 Obtener contenidos
     - Sí: produce el resultado de valor central (contenido propio)
     - Pedir, consultar antes, decidir qué obtener
     - Expandir, obtener, verificar, publicar, reaccionar a condiciones
   * - P2 Operar la cola sin vigilarla
     - No por sí mismo: sirve a P1
     - Controlar, programar, modificar, suscribirse, revisar
     - Ejecutar en ventanas, avisar, obtener contenido nuevo de las fuentes
   * - P3 Conservar y recuperar el trabajo
     - Sí: protege el valor ya producido
     - Respaldar, restaurar, exportar, importar
     - Recuperar tras un cierre, esperar ante condiciones externas
   * - P4 Preparar y mantener el entorno
     - No: habilita a los demás
     - Instalar, configurar, actualizar
     - Diagnosticar, verificar dependencias, preparar informes
   * - P5 Procesar y organizar resultados
     - Sí (hipótesis de valor, U-01 a U-03)
     - Elegir qué transformar u organizar
     - Producir resultados derivados con procedencia; mantener colecciones
   * - P6 Acceder comercialmente
     - Sí: sostiene el producto (OBJ-04)
     - Consultar el acceso, adquirir, restaurar
     - Iniciar el periodo inicial (automático, D-25); registrar la modalidad

.. _analysis-processes-2-contratos:

2. Contrato de cada proceso
---------------------------

Campos de la instrucción 1.4.0, §65. Los casos de uso se citan como evidencia de las actividades; su estado está en el catálogo (§1).

.. _analysis-processes-21-p1-a-p3:

2.1 P1 a P3
~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - P1 Obtener contenidos
     - P2 Operar la cola sin vigilarla
     - P3 Conservar y recuperar el trabajo
   * - Propósito
     - Convertir una intención en contenido propio y verificado
     - Que el trabajo avance sin que el Usuario lo vigile, cuando y como decidió
     - Que ningún cierre, fallo o condición externa pierda trabajo pedido o realizado
   * - Evento de inicio
     - El Usuario tiene una URL y quiere su contenido
     - Hay trabajo en la cola; se abre una ventana; el Usuario quiere controlar o revisar
     - Interrupción del proceso; condición externa o de almacenamiento; decisión de respaldar o trasladar
   * - Participantes
     - Usuario; ehangor; sitio de medios; servicio de segmentos (opcional)
     - Usuario; ehangor; temporizador; programa cliente
     - Usuario; ehangor; sistema de archivos
   * - Entradas
     - URL, preferencias, perfil, credencial referenciada
     - Cola, ventanas, prioridades, fuentes suscritas
     - Estado de la cola, partes obtenidas, condición observada
   * - Actividades
     - Consultar antes; pedir; expandir; obtener cada contenido; verificar; publicar
     - Pausar, reanudar, detener; programar; cancelar; reintentar; listar; ver; purgar; modificar; obtener contenido nuevo de las fuentes; avisar
     - Recuperar y reanudar; esperar sin gastar intentos; respaldar y restaurar; exportar e importar
   * - Decisiones
     - ¿Consultar antes? ¿Varios contenidos? ¿Condición externa, fallo propio o éxito?
     - ¿Es elegible el trabajo (ventana, pausa, condición, conexión)? ¿Cancelar o reintentar?
     - ¿Existe ya el resultado final? ¿Hay una parte compatible? ¿Ha desaparecido la condición?
   * - Restricciones
     - No evadir controles del sitio; credenciales protegidas; duplicados y variantes (BR-32)
     - La cancelación prevalece; la condición externa nunca convierte un trabajo en fallido
     - Preservación (BR-54); el historial no es propiedad de los archivos (BR-18)
   * - Salidas
     - Resultados en el destino; información complementaria; trabajos fallidos con causa
     - Cola en el estado decidido; avisos
     - Trabajo conservado; copias o formatos de intercambio
   * - Resultados esperados
     - El contenido pedido está disponible o su causa es comprensible
     - El trabajo avanza sin vigilancia
     - Nada se pierde ni se repite
   * - Valor
     - Contenido propio sin trabajo manual (OBJ-01)
     - Tiempo del Usuario (OBJ-01)
     - Confianza y tiempo (OBJ-01)
   * - Terminación
     - Todos los contenidos pedidos están publicados, fallidos con causa, cancelados u omitidos
     - La cola queda vacía, detenida o fuera de ventana
     - El trabajo continúa sin pérdida; la copia o el traslado quedan completos
   * - Excepciones
     - Sitio que restringe; red caída; almacenamiento lleno; contenido no disponible
     - Cola ocupada por otro programa; ventana que se cierra con trabajo en curso
     - Defecto R-25 (vuelve a consultar al sitio aunque el archivo exista); copia de una cola en uso
   * - Dependencias
     - Componentes de extracción y conversión (P4); preservación (P3)
     - P1
     - Sistema de archivos; P1
   * - Evidencia
     - Implementado (UC-02 a UC-04); campaña T42 (parcial)
     - Implementado (cancelar a purgar); resto aceptado
     - UC-06 implementado; T42 (8 trabajos fallidos por red, R-20, R-21)
   * - Necesidades y objetivos
     - NEED-01, NEED-11; OBJ-01
     - NEED-01; OBJ-01
     - NEED-02; OBJ-01
   * - Capacidades
     - C01, C02, C04, C05
     - C03, C07, C14
     - C05, C07, C12

.. _analysis-processes-22-p4-a-p6:

2.2 P4 a P6
~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Campo
     - P4 Preparar y mantener el entorno
     - P5 Procesar y organizar resultados
     - P6 Acceder comercialmente
   * - Propósito
     - Que el producto quede listo y siga listo sin configurar herramientas a mano
     - Obtener información derivada del contenido y poder localizarlo y reutilizarlo
     - Usar el producto según el modelo comercial aprobado sin alterar los datos
   * - Evento de inicio
     - Equipo sin el producto; versión nueva; dependencia rota; necesidad de informar de un problema
     - El Usuario quiere transformar u organizar contenido obtenido
     - Primer uso (inicio del periodo: evento pendiente, D-25); fin del periodo; decisión de adquirir o restaurar
   * - Participantes
     - Usuario; Mantenedor; canales de distribución
     - Usuario; fuentes de modelos; proveedor elegido por el Usuario (opcional)
     - Usuario; canal de distribución; red de publicidad (candidata)
   * - Entradas
     - Guía de instalación; configuración; perfiles; credenciales; versiones cualificadas
     - Resultados obtenidos; modelos; preferencias de procesamiento
     - Estado del periodo y de la modalidad; mecanismo del canal
   * - Actividades
     - Instalar y verificar; configurar; administrar perfiles; diagnosticar e informar; actualizar dependencias y aplicación
     - Ver §2.3
     - Consultar el acceso; adquirir; continuar con publicidad; restaurar
   * - Decisiones
     - ¿El entorno está listo? ¿Qué versión de cada dependencia?
     - ¿Qué transformar, con qué recursos y dónde? ¿Cómo agrupar?
     - ¿Adquirir o continuar con publicidad? (solo Android e iOS)
   * - Restricciones
     - Cuatro comandos como máximo (SUP-U03); dependencias fijadas
     - Licencias de modelos (R-37); clonación de voz fuera del dominio; privacidad (BR-49)
     - Decisiones comerciales aprobadas; Windows sin publicidad; BR-54
   * - Salidas
     - Entorno verificado; informe de diagnóstico; versión actualizada
     - Resultados derivados con procedencia; colecciones
     - Modalidad registrada
   * - Resultados esperados
     - El producto funciona sin intervención técnica
     - Información útil, localizable y con procedencia
     - Acceso conforme al modelo
   * - Valor
     - Acceso sin conocimientos técnicos (OBJ-02)
     - Aprovechamiento del contenido (OBJ-05; hipótesis)
     - Sostenibilidad (OBJ-04)
   * - Terminación
     - Diagnóstico sin errores; actualización aplicada o revertida
     - Resultado derivado publicado o fallido con causa; colección guardada
     - La modalidad del canal coincide con la registrada
   * - Excepciones
     - Ejecutables bloqueados por el sistema (R-13); dependencia rota por cambios del sitio (R-07)
     - Recursos insuficientes (R-39); modelo incompatible; proveedor inaccesible
     - Adquisición cancelada o pendiente; canal no disponible
   * - Dependencias
     - Canales y dependencias externas
     - P1 (contenido obtenido); contratos de identidad y procedencia (hoja de ruta, §5); D-28
     - D-25 a D-27
   * - Evidencia
     - UC-01 implementado; obtención reproducible de la build multimedia (ADR-0038)
     - Objetivos aceptados; referencias VoiceStudio, VidBee; sin demanda validada
     - Modelo comercial aprobado; ninguna referencia de código lo implementa
   * - Necesidades y objetivos
     - NEED-03, NEED-10; OBJ-02
     - NEED-04 a NEED-07; OBJ-05
     - NEED-09; OBJ-04
   * - Capacidades
     - C06, C08, C11, C13, C15
     - C16, C17, C09
     - C18

.. _analysis-processes-23-subprocesos-de-p5:

2.3 Subprocesos de P5
~~~~~~~~~~~~~~~~~~~~~

P5 reúne dos resultados distintos que comparten la entrada (lo obtenido). Se distinguen como subprocesos y no como procesos nuevos: ninguno tiene todavía actividades implementadas ni evidencia de demanda (1.4.0, §63: no toda actividad es un proceso independiente). La reproducción es una actividad candidata, sin caso de uso.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Subproceso
     - Actividades
     - Casos de uso
     - Necesidad
     - Estado
   * - P5.1 Generar información derivada
     - Transcribir; traducir; resumir; generar subtítulos; generar voz; doblar; administrar modelos; proyectos y voces (candidatos)
     - UC-33 a UC-39; UC-42 y UC-43 candidatos
     - NEED-05, NEED-07
     - Objetivos aceptados; H5, H6
   * - P5.2 Organizar y localizar
     - Agrupar en colecciones; localizar y reutilizar resultados
     - UC-40; resultados en P1 (UC-25)
     - NEED-04
     - Objetivo aceptado; modelo de organización sin decidir; H7
   * - P5.3 Consultar y reproducir
     - Abrir un resultado con otra aplicación (aceptado, UC-25 A7); vista previa y reproducción en el producto (candidatas)
     - UC-25 A7
     - NEED-13 (consumo multilingüe, declarada por el Responsable en la 1.4.1); antes: sin necesidad registrada propia
     - Por cualificar (H8)

.. _analysis-processes-3-obtener-contenidos:

3. Proceso P1: obtener contenidos
---------------------------------

**Pregunta de análisis:** ¿qué actividades llevan de la intención del Usuario a un resultado propio y verificado, quién responde de cada una, qué decisiones las bifurcan y qué ocurre ante una condición externa? Las calles separan responsabilidades; la bifurcación representa concurrencia conceptual: mientras se obtienen los contenidos, el Usuario puede actuar sobre la cola.

.. figure:: diagrams/processes-obtain-content.svg
   :alt: Actividades de P1 en tres calles (Usuario, ehangor, sitio de medios) con sus decisiones y la reacción a condiciones externas

   Proceso P1 (fuente: ``diagrams/processes-obtain-content.puml``). Las actividades marcadas «sin implementar» están aceptadas pero no existen en la línea base.

En la línea base, la verificación de un resultado al publicarlo es la que hace la librería de extracción con el programa de conversión; la verificación estructural de BR-38 pertenece a UC-26. Hoy, ante una condición externa, el trabajo falla en lugar de esperar (T42).

.. _analysis-processes-4-conservar-y-recuperar-el-trabajo:

4. Proceso P3: conservar y recuperar el trabajo
-----------------------------------------------

**Pregunta de análisis:** ¿cómo se conserva y se retoma el trabajo cuando una interrupción lo detiene, y qué parte de esa respuesta existe hoy? La espera ante condiciones externas pertenece también a P3 y se representa en P1, donde ocurre.

.. figure:: diagrams/processes-recover-work.svg
   :alt: Actividades de P3 tras una interrupción, con la decisión sobre el resultado final y la parte obtenida

   Proceso P3 (fuente: ``diagrams/processes-recover-work.puml``).

.. _analysis-processes-5-escenarios-de-analisis:

5. Escenarios de análisis
-------------------------

Escenarios representativos para comprender necesidades (1.4.0, §67). **No son casos de uso nuevos ni requisitos aprobados**: cada uno se recorre con los procesos y casos de uso existentes y registra lo que revela.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario
     - Recorrido con lo existente
     - Qué revela
     - Necesidad
     - Disposición
   * - ES-01 Obtener y organizar un contenido individual
     - P1 (UC-02, UC-03); P5.2 (UC-40); resultados (UC-25)
     - Organizar exige una identidad del contenido independiente del archivo (BR-32) y no imponer carpetas
     - NEED-01, NEED-04
     - Al modelo conceptual (organización); sin caso de uso nuevo
   * - ES-02 Procesar una serie de recursos relacionados
     - P1 con expansión (UC-04); P5.1 aplicado a cada entrada (UC-33)
     - Aplicar una misma operación a un conjunto no tiene caso de uso propio; la composición de operaciones existe en UC-38 y los perfiles de procesamiento son propuesta (UC-18 A10)
     - NEED-05, NEED-06 (hipótesis)
     - Pregunta abierta para requisitos; sin caso de uso nuevo
   * - ES-03 Interrumpir y recuperar una actividad
     - P3 (UC-06); P1 ante condiciones (UC-11, UC-17)
     - La recuperación del procesamiento por etapas (UC-38) debe cumplir lo mismo que la de la obtención
     - NEED-02
     - Cubierto por casos de uso aceptados
   * - ES-04 Obtener información textual desde contenido multimedia
     - P1 (subtítulos del sitio, UC-24); P5.1 (UC-33)
     - Dos vías al mismo resultado: subtítulos del sitio o transcripción propia; la procedencia debe distinguirlas
     - NEED-05
     - Al modelo conceptual (resultado derivado y procedencia)
   * - ES-05 Traducir información
     - P5.1 (UC-34) sobre una transcripción
     - Traducir puede sacar texto del equipo si el Usuario elige un proveedor (UC-34 A5, propuesta)
     - NEED-05, NEED-07
     - Cubierto; la condición comercial pertenece a D-28
   * - ES-06 Generar contenido derivado
     - P5.1 (UC-36, UC-37, UC-38)
     - El resultado derivado depende de varias entradas (BR-55); generar voz no presupone clonación (fuera del dominio)
     - NEED-05
     - Cubierto; la tensión con la clonación está registrada en la visión, §13.3
   * - ES-07 Utilizar recursos locales de procesamiento
     - P5.1 (UC-39); administración de recursos (C09)
     - La disponibilidad depende del equipo (U-04, R-39); el Usuario elige dónde se procesa
     - NEED-07
     - Investigación (cualificación en equipos de destino); sin elegir motores ni modelos
   * - ES-08 Acceder a resultados desde diferentes contextos
     - P3 (UC-22, UC-23); resultados (UC-25)
     - Trasladar la cola no traslada los archivos; acceder desde otro contexto (móvil) no tiene caso de uso ni capacidad aceptada
     - NEED-08
     - Investigación pendiente; sin caso de uso nuevo
   * - ES-09 Curso universitario multilingüe (escenario central de la 1.4.1, §4)
     - P1 (UC-02, UC-04); P5.1 (UC-33, UC-34, UC-36, UC-37, UC-38); P5.3 consumo (C19, sin caso de uso); P3 (UC-06); resultados (UC-25)
     - Los pasos de obtener, transcribir, traducir, subtitular y generar voz se recorren con UC aceptados; consultar a la vez original y traducción, cambiar de audio conservando la posición, navegar desde la transcripción y buscar entre conferencias no tienen caso de uso (:doc:`capacidades </analysis/capabilities>`, §11 y §12; :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §10); reutilizar desde otros dispositivos coincide con ES-08; el escenario no obliga a doblar para traducir ni a instalar modelos si los resultados existen (BR-55)
     - NEED-04, NEED-05, NEED-07, NEED-13
     - Contrastado sin crear casos de uso; la modalidad de consumo es decisión del Responsable (plan de continuidad, §14.2, D141-01)
   * - ES-10 Procesar en un equipo vinculado lo que el dispositivo no admite (1.4.1, §81)
     - P5.1 (UC-33, UC-38); administración de recursos (C09); P3 (UC-22, UC-23)
     - Un teléfono sin memoria para una operación la pide a otro equipo del Usuario; si ese equipo no está disponible, la operación se aplaza o se informa, sin degradar a otra modalidad en silencio (:doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>`, §10.4); trasladar la cola no traslada los archivos (ES-08)
     - NEED-07, NEED-08
     - Investigación; el destino de ejecución es pregunta del modelo conceptual (Q13); sin caso de uso nuevo

6. Procedimientos que ejecutan los procesos
-------------------------------------------

Los procesos de negocio los ejecuta el producto; los **procedimientos** del proyecto (instalación de la guía, obtención de la build multimedia, actualización de la librería de extracción, campaña de validación) sirven a P4 y al proceso de desarrollo. Están en :ref:`proceso, procedimiento y valor, §1 <knowledge-base-foundations-process-and-value-1-proceso-y-procedimiento>`.

7. Brechas
----------

- No hay medidas de desempeño de los procesos (tiempo de ciclo, tasa de éxito). Los criterios de evaluación de los :ref:`objetivos, §5 <business-business-objectives-5-criterios-de-evaluacion>` están sin línea base; si el Responsable aprueba OBJ-01 con una medida, P1 y P3 serán los procesos que la produzcan.
- P5 y P6 no se representan con diagramas de actividades: sus actividades no están implementadas y P5 depende de un modelo de organización sin decidir; dibujarlos fijaría una secuencia sin evidencia.
- **Importación** de contenido obtenido fuera de ehangor y **exportación** de resultados (no de la cola) no tienen necesidad registrada: investigación pendiente.
