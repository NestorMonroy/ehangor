.. _analysis-capabilities:

=====================
Modelo de capacidades
=====================

:Responsabilidad: organizar lo que ehangor necesita poder hacer para contribuir a un resultado, independientemente de cómo se implemente, con su necesidad, su objetivo, su estado y su horizonte. Una capacidad no es un módulo, una clase, un servicio, un caso de uso, un requisito funcional ni una herramienta.
:Estado: consolidado en la instrucción ehangor 1.0.0 (§41): C01 a C13 son las necesidades de la visión 1.x con sus casos de uso; C14 a C18 agrupan las ampliaciones aceptadas en las instrucciones 2.6.0 y 2.7.0 y el candidato comercial. Reconciliado en la instrucción ehangor 1.4.0 (§68–§74) con la visión 2.0: estado de cada capacidad separado en aprobación, implementación y verificación (§2), corregida la contradicción C-7 con el modelo de casos de uso, contrato de cada capacidad (§3), jerarquía (§4), la IA como capacidad habilitadora (§5), el procesamiento local como dimensión conceptual (§6) y la relación con los horizontes (§7). Se añade una sola capacidad, C19, **candidata**, por la dirección de la visión. Ningún identificador ni conjunto de casos de uso de C01 a C18 cambia.

.. _analysis-capabilities-1-catalogo:

1. Catálogo
-----------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Capacidad
     - Casos de uso
     - SUP principales
     - Requisito de negocio
     - Implementación en la línea base
     - Horizonte
   * - C01
     - Obtención multimedia
     - UC-02, UC-03, UC-04, UC-15
     - SUP-R05, SUP-M01
     - BReq-02
     - UC-02, UC-03 y UC-04 implementados con flujos pendientes; UC-15 sin implementar
     - H1
   * - C02
     - Información complementaria
     - UC-24; UC-02 A7, UC-03 A16
     - —
     - BReq-02
     - Sin implementar
     - H1
   * - C03
     - Administración de trabajos
     - UC-05, UC-07, UC-08, UC-09, UC-10
     - SUP-F02
     - BReq-02
     - Implementados, con flujos pendientes
     - H1
   * - C04
     - Administración de resultados
     - UC-25
     - SUP-SEC06
     - BReq-02
     - UC-25 parcial (registro de la ruta del resultado); el resto sin implementar
     - H1
   * - C05
     - Recuperación e integridad
     - UC-06, UC-26, UC-23
     - SUP-R01, SUP-R10, SUP-R12
     - BReq-01
     - UC-06 implementado (A4 con defecto R-25); UC-23 parcial (copia de seguridad de UC-06 A8); UC-26 sin implementar
     - H1
   * - C06
     - Configuración
     - UC-20, UC-18
     - SUP-F03
     - BReq-03
     - UC-20 parcial (configuración por precedencia, SUP-F03; sin comando de configuración); UC-18 sin implementar
     - H1
   * - C07
     - Operación desatendida
     - UC-11, UC-17, UC-14, UC-21, UC-28
     - SUP-R06, SUP-R07, SUP-R09, SUP-U04
     - BReq-01
     - Sin implementar
     - H1
   * - C08
     - Acceso autorizado
     - UC-19
     - SUP-SEC01, SUP-SEC03, SUP-SEC04
     - BReq-07
     - Sin implementar; condicionado a D-1 y D-7
     - H1
   * - C09
     - Administración de recursos
     - —
     - SUP-P01 a SUP-P09
     - BReq-02
     - SUP-P01 a SUP-P03 vigentes; el resto pendiente
     - H1
   * - C10
     - Automatización e interoperabilidad
     - — (canal de los UC del User)
     - SUP-I01 a SUP-I06
     - BReq-04
     - Sin implementar
     - H1
   * - C11
     - Diagnóstico
     - UC-01, UC-16
     - SUP-O02, SUP-O03
     - BReq-03
     - UC-01 implementado; UC-16 sin implementar
     - H1
   * - C12
     - Portabilidad de la información
     - UC-22, UC-23, UC-20 A5
     - SUP-I02, SUP-SEC05
     - BReq-01
     - UC-23 parcial; UC-22 y UC-20 A5 sin implementar
     - H1
   * - C13
     - Dependencias
     - UC-01, UC-27
     - SUP-S01, SUP-C03
     - BReq-03
     - Localización y verificación de ffmpeg implementadas; obtención reproducible (ADR-0038); UC-27 sin implementar
     - H1
   * - C14
     - Modificación y suscripciones
     - UC-29, UC-30, UC-31
     - —
     - BReq-02
     - Sin implementar
     - H1 (U13, U14)
   * - C15
     - Actualización de la aplicación
     - UC-32
     - SUP-C10, SUP-C12
     - BReq-03
     - Sin implementar
     - H1 (U16)
   * - C16
     - Procesamiento
     - UC-33 a UC-39; candidatos UC-42, UC-43
     - SUP-P10 (propuesto)
     - BReq-06
     - Sin implementar
     - H5, H6
   * - C17
     - Organización
     - UC-40
     - —
     - BReq-06
     - Sin implementar
     - H7
   * - C18
     - Acceso comercial
     - UC-41 (candidato)
     - —
     - BReq-05
     - Sin implementar
     - H9
   * - C19
     - Reproducción y consulta integradas (candidata, 1.4.0)
     - — (abrir un resultado con otra aplicación ya está aceptado en C04)
     - —
     - — (sin requisito de negocio; BReq-06 sería el candidato)
     - Sin implementar; sin caso de uso
     - H8 (por cualificar)

**C-7 corregida.** C04, C05, C06 y C12 daban UC-25, UC-23 y UC-20 como «sin implementar», mientras el :ref:`modelo de casos de uso <requirements-use-case-model-4-casos-de-uso>` los registra como **parciales** (UC-25: ruta del resultado; UC-23: copia de UC-06 A8; UC-20: precedencia de la configuración). Prevalece el modelo de casos de uso, que es la autoridad del estado de cada caso de uso.

.. _analysis-capabilities-2-estado-de-cada-capacidad:

2. Estado de cada capacidad
---------------------------

Cuatro estados que no se confunden (1.4.0, §70): **aprobada** (sus casos de uso están aceptados por el Responsable; aceptar no autoriza implementar), **candidata** (sin caso de uso aceptado), **implementada** (existe código en la línea base; total o parcial) y **verificada** (con pruebas que pasan; en Linux, porque no hay evidencia de ehangor en Windows). Evidencia: :ref:`análisis estratégico, §3.1 <business-strategy-analysis-31-producto>` y el estado de cada caso de uso.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capacidad
     - Aprobación
     - Implementación
     - Verificación
     - Estado futuro
     - Autoridad
   * - C01 Obtención multimedia
     - Aprobada
     - Parcial: flujos básicos de UC-02 a UC-04; flujos alternativos y UC-15 sin implementar
     - Linux (pruebas del producto); Windows sin validar
     - Obtención completa y consulta previa (H1)
     - Responsable (UC aceptados, 2026-11-26)
   * - C02 Información complementaria
     - Aprobada
     - No
     - —
     - H1
     - Idem
   * - C03 Administración de trabajos
     - Aprobada
     - Implementada (flujos básicos); alternativos pendientes
     - Linux
     - H1
     - Idem
   * - C04 Administración de resultados
     - Aprobada
     - Parcial (UC-25)
     - Linux (lo implementado)
     - H1
     - Idem; ampliaciones de la 2.6.0
   * - C05 Recuperación e integridad
     - Aprobada
     - Parcial: UC-06 implementado con defecto (R-25); UC-23 parcial
     - Linux
     - H1
     - Idem
   * - C06 Configuración
     - Aprobada
     - Parcial (UC-20)
     - Linux (precedencia)
     - H1
     - Idem
   * - C07 Operación desatendida
     - Aprobada
     - No
     - —
     - H1
     - Idem
   * - C08 Acceso autorizado
     - Aprobada, condicionada (D-1, D-7)
     - No
     - —
     - H1
     - Idem
   * - C09 Administración de recursos
     - Aprobada en parte: SUP-P01 a SUP-P03 vigentes, SUP-P05, SUP-P06 y SUP-P09 aceptados, SUP-P04, SUP-P07 y SUP-P08 pendientes de medición, SUP-P10 propuesto
     - Parcial (SUP-P01 a SUP-P03)
     - Linux (lo vigente)
     - Recursos de la obtención (H1) y del procesamiento (H5)
     - Responsable (SUP aceptados)
   * - C10 Automatización e interoperabilidad
     - Aprobada (SUP-I01 a SUP-I06)
     - No
     - —
     - H1
     - Idem
   * - C11 Diagnóstico
     - Aprobada
     - Parcial: UC-01 implementado; UC-16 no
     - Linux
     - H1
     - Idem
   * - C12 Portabilidad de la información
     - Aprobada
     - Parcial (UC-23)
     - Linux (lo implementado)
     - H1
     - Idem
   * - C13 Dependencias
     - Aprobada
     - Parcial: localización, verificación y obtención reproducible; UC-27 no
     - Linux; la prueba de red de la obtención está deseleccionada
     - H1
     - Idem; ADR-0038
   * - C14 Modificación y suscripciones
     - Aprobada (2.6.0)
     - No
     - —
     - H1 (U13, U14)
     - Responsable (2.6.0)
   * - C15 Actualización de la aplicación
     - Aprobada (2.6.0)
     - No
     - —
     - H1 (U16)
     - Idem
   * - C16 Procesamiento
     - Aprobada en sus objetivos y flujos básicos (2.7.0); flujos alternativos propuestos; UC-42 y UC-43 candidatos
     - No
     - —
     - H5, H6; condiciones comerciales pendientes (D-28)
     - Responsable (2.7.0)
   * - C17 Organización
     - Aprobada en su objetivo (colecciones, 2.7.0); el modelo general de organización no está decidido
     - No
     - —
     - H7
     - Idem
   * - C18 Acceso comercial
     - Candidata (UC-41); el modelo comercial sí está aprobado
     - No
     - —
     - H9
     - Responsable (modelo comercial, 2.7.0)
   * - C19 Reproducción y consulta integradas
     - Candidata (dirección de la visión 2.0, §8)
     - No
     - —
     - H8 (por cualificar)
     - Responsable (visión: dirección autorizada, 1.4.0, §26)

**Implementada no es verificada en Windows:** la campaña integral es posterior a E3 (ADR-0021); ninguna capacidad tiene evidencia de ehangor en Windows.

.. _analysis-capabilities-3-contrato-de-cada-capacidad:

3. Contrato de cada capacidad
-----------------------------

Campos de la instrucción 1.4.0, §70 que no están en §1 y §2. El alcance es el conjunto de casos de uso y SUP del catálogo; la evidencia, la de §2.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capacidad
     - Propósito
     - Necesidad
     - Interesado
     - Objetivo
     - Resultado esperado
     - Dependencias
     - Restricciones
     - Valor
   * - C01 Obtención multimedia
     - Obtener el contenido pedido, uno o muchos
     - NEED-01
     - SH-01
     - OBJ-01
     - Contenido pedido obtenido
     - C13; sitios de medios
     - No evadir controles; dependencias fijadas
     - Contenido propio sin trabajo manual
   * - C02 Información complementaria
     - Obtener metadatos, subtítulos, miniaturas y descripciones
     - NEED-01; NEED-05 (subtítulos del sitio)
     - SH-01
     - OBJ-01
     - Información asociada al contenido
     - C01
     - Varios resultados por trabajo (D-15)
     - Contexto del contenido
   * - C03 Administración de trabajos
     - Cancelar, reintentar, listar, ver y purgar trabajos
     - NEED-01
     - SH-01
     - OBJ-01
     - Control sobre la cola
     - C01
     - La cancelación no deja procesos auxiliares
     - Control sin vigilancia
   * - C04 Administración de resultados
     - Saber qué se obtuvo, dónde está y abrirlo
     - NEED-04
     - SH-01
     - OBJ-01, OBJ-05
     - Resultados localizables
     - C01
     - El historial no es propiedad de los archivos (BR-18)
     - Reutilización de lo obtenido
   * - C05 Recuperación e integridad
     - Retomar tras un cierre y comprobar los resultados
     - NEED-02
     - SH-01
     - OBJ-01
     - Nada se pierde ni se repite
     - C01; sistema de archivos
     - Preservación (BR-54)
     - Confianza
   * - C06 Configuración
     - Fijar preferencias y perfiles
     - NEED-03
     - SH-01
     - OBJ-02
     - Comportamiento según el Usuario
     - —
     - Precedencia de fuentes (SUP-F03)
     - Menos decisiones repetidas
   * - C07 Operación desatendida
     - Preservar ante condiciones externas, controlar y programar la ejecución, avisar
     - NEED-01, NEED-02
     - SH-01
     - OBJ-01
     - El trabajo avanza y espera sin intervención
     - C01, C05
     - La condición externa nunca convierte un trabajo en fallido
     - Tiempo del Usuario
   * - C08 Acceso autorizado
     - Usar credenciales que el Usuario aporta
     - NEED-11
     - SH-01; SH-07 (restricción)
     - OBJ-01
     - Contenido con acceso autorizado, credenciales protegidas
     - D-1, D-7
     - No evadir controles; secretos protegidos (SUP-SEC01)
     - Acceso a lo que el Usuario puede ver
   * - C09 Administración de recursos
     - Usar los recursos del equipo dentro de los límites que el Usuario fije
     - NEED-07; NEED-01 (equipos modestos, P-B)
     - SH-01
     - OBJ-01, OBJ-05
     - Recursos controlados y previsibles
     - Mediciones pendientes (SUP-P04, SUP-P07, SUP-P08)
     - Recursos variables por equipo y contexto
     - Control y uso en equipos modestos
   * - C10 Automatización e interoperabilidad
     - Permitir que otros programas usen las operaciones
     - NEED-08 (perfil P-E: hipótesis)
     - SH-01
     - OBJ-03
     - Operaciones usables sin interpretar texto
     - Todas las capacidades del User
     - Contrato versionado (SUP-I01)
     - Integración en otros flujos
   * - C11 Diagnóstico
     - Verificar el entorno e informar de problemas
     - NEED-03
     - SH-01, SH-03
     - OBJ-02
     - Entorno verificado; informe sin datos sensibles
     - C13
     - Limpieza de datos sensibles (SUP-O03)
     - Acceso sin conocimientos técnicos
   * - C12 Portabilidad de la información
     - Respaldar, restaurar, exportar e importar la cola y el historial
     - NEED-02, NEED-07 (permanencia)
     - SH-01
     - OBJ-01
     - Información trasladable y recuperable
     - C05
     - Credenciales fuera de las copias (SUP-SEC05)
     - Permanencia de los datos
   * - C13 Dependencias
     - Disponer de componentes externos cualificados
     - NEED-03, NEED-10
     - SH-01, SH-03, SH-06
     - OBJ-02
     - Dependencias localizadas, verificadas y actualizables
     - Proveedores de componentes
     - Licencias; ubicación de la build multimedia (ADR-0038)
     - Producto listo y mantenible
   * - C14 Modificación y suscripciones
     - Modificar trabajos y obtener contenido nuevo de fuentes seguidas
     - NEED-01
     - SH-01
     - OBJ-01
     - Lo nuevo se obtiene sin pedirlo cada vez
     - C01, C07
     - Identidad de la petición (BR-32)
     - Menos trabajo repetitivo
   * - C15 Actualización de la aplicación
     - Actualizar el producto de forma controlada
     - NEED-10, NEED-03
     - SH-01, SH-03
     - OBJ-02
     - Versión nueva sin pérdida de datos
     - Canales (SH-05)
     - Mecanismo por canal; políticas (SUP-C12)
     - Producto mantenido
   * - C16 Procesamiento
     - Producir información derivada del contenido
     - NEED-05, NEED-07; NEED-06 (hipótesis)
     - SH-01 (P-D)
     - OBJ-05
     - Resultados derivados con procedencia
     - C01, C04, C09; D-28; contratos de identidad y procedencia
     - Licencias de modelos (R-37); clonación de voz fuera del dominio; privacidad
     - Aprovechamiento del contenido (hipótesis U-02)
   * - C17 Organización
     - Agrupar, relacionar y localizar contenido y resultados
     - NEED-04; NEED-06 (hipótesis)
     - SH-01 (P-C)
     - OBJ-05
     - Lo obtenido y lo producido se encuentra y se reutiliza
     - C04; modelo conceptual
     - Ningún modelo de organización impuesto (visión, §9)
     - Reutilización (hipótesis U-01)
   * - C18 Acceso comercial
     - Aplicar el modelo comercial sin tocar el núcleo ni los datos
     - NEED-09
     - SH-02; SH-05, SH-08
     - OBJ-04
     - Acceso conforme al modelo aprobado
     - D-25 a D-27; canales
     - Decisiones comerciales aprobadas; BR-54; ADR-0036
     - Sostenibilidad
   * - C19 Reproducción y consulta integradas
     - Ver o escuchar el contenido y sus resultados sin salir del producto
     - Sin necesidad registrada propia; *propuesta*: valorar si atiende NEED-06 o NEED-04
     - SH-01
     - OBJ-05 (si se aprueba)
     - Consulta del contenido en el producto
     - C04; contexto gráfico (H2 a H4)
     - Sin reproductor ni framework elegido; políticas de segundo plano en móviles
     - Por cualificar

.. _analysis-capabilities-4-jerarquia:

4. Jerarquía y relaciones
-------------------------

Solo se distinguen subcapacidades donde una capacidad reúne resultados distintos (C16); no se crean niveles para aumentar la población (1.4.0, §71).

.. _analysis-capabilities-41-subcapacidades-de-c16:

4.1 Subcapacidades de C16 (Procesamiento)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Subcapacidad
     - Resultado
     - Casos de uso
     - Clase
     - Horizonte
   * - C16.1 Transcripción
     - Texto con tiempos a partir del audio
     - UC-33
     - Base de C16.2 a C16.4
     - H5
   * - C16.2 Traducción
     - Texto en otro idioma
     - UC-34
     - Dependiente de C16.1 o de subtítulos del sitio (C02)
     - H6
   * - C16.3 Resumen
     - Síntesis del contenido
     - UC-35
     - Dependiente de C16.1
     - H6
   * - C16.4 Subtitulado
     - Subtítulos sincronizados
     - UC-36
     - Dependiente de C16.1; alternativa a los subtítulos del sitio (C02)
     - H5
   * - C16.5 Generación de voz
     - Audio sintetizado a partir de texto
     - UC-37; voces UC-43 (candidato)
     - Base de C16.6
     - H6
   * - C16.6 Doblaje
     - Contenido con otra pista de voz
     - UC-38
     - Compuesta: C16.1, C16.2 y C16.5
     - H6
   * - C16.7 Administración de modelos
     - Modelos disponibles, íntegros, compatibles y con licencia
     - UC-39
     - Habilitadora de C16.1 a C16.6 cuando el procesamiento es local
     - H5
   * - C16.8 Proyectos de procesamiento
     - Estado editable de un trabajo de procesamiento
     - UC-42 (candidato)
     - Complementaria; candidata
     - H6

.. _analysis-capabilities-42-relaciones-entre-capacidades:

4.2 Relaciones entre capacidades
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Relación
     - Capacidades
     - Significado
   * - Transversal
     - C09 (recursos), C10 (interoperabilidad); privacidad y seguridad (§8)
     - Restringen o habilitan a todas; no tienen un resultado propio para el Usuario salvo el control
   * - Dependiente
     - C16 y C17 de C01 y C04; C07 de C05; C14 de C01; C11 de C13; C18 de D-25 a D-27; C08 de D-1 y D-7
     - No aportan valor sin la capacidad o la decisión de la que dependen
   * - Alternativa
     - C02 (subtítulos del sitio) y C16.4 (subtítulos generados); procesamiento local o remoto dentro de C16 (D-28)
     - Dos vías al mismo resultado; la elección es del Usuario o de una decisión pendiente
   * - Complementaria
     - C19 con C04; C17 con C04; C14 con C01; C12 con C05
     - Amplían el valor de otra sin ser necesarias para ella

.. _analysis-capabilities-5-inteligencia-artificial:

5. La inteligencia artificial como capacidad habilitadora
---------------------------------------------------------

La IA no es una capacidad con finalidad propia: habilita resultados que el Usuario necesita (1.4.0, §72). La tabla separa el **resultado** del **tipo de procesamiento** que lo produce; el mecanismo (motor, modelo, proveedor) no se elige aquí. No todo procesamiento con IA requiere un modelo de lenguaje.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Resultado que el Usuario necesita
     - Tipo de procesamiento
     - Capacidad
     - ¿Requiere un modelo aprendido?
     - Estado
   * - Texto a partir del audio
     - Transcripción (reconocimiento del habla)
     - C16.1
     - Sí, de reconocimiento del habla; no de lenguaje
     - Objetivo aceptado
   * - Texto en otro idioma
     - Traducción
     - C16.2
     - Sí, de traducción, o un proveedor elegido por el Usuario
     - Objetivo aceptado
   * - Síntesis del contenido
     - Comprensión y síntesis
     - C16.3
     - Sí, de lenguaje (UC-35)
     - Objetivo aceptado
   * - Subtítulos sincronizados
     - Transcripción y segmentación temporal
     - C16.4
     - El de C16.1
     - Objetivo aceptado
   * - Audio a partir de texto
     - Generación (síntesis de voz)
     - C16.5
     - Sí, de síntesis de voz
     - Objetivo aceptado
   * - Contenido doblado
     - Composición de transcripción, traducción y síntesis
     - C16.6
     - Los de C16.1, C16.2 y C16.5
     - Objetivo aceptado
   * - Localizar contenido por lo que dice o muestra
     - Extracción y clasificación
     - Ninguna
     - Por investigar
     - Sin necesidad registrada: investigación pendiente (relacionada con NEED-04)
   * - Capítulos o segmentos de un contenido
     - Extracción
     - C01 (capítulos del sitio), C02; servicio de segmentos
     - No: los aporta el sitio o un servicio externo
     - Aceptado (UC-03 A18), sin implementar

.. _analysis-capabilities-6-procesamiento-local:

6. Procesamiento local y modelos
--------------------------------

La dirección de procesar localmente cuando resulte adecuado se conserva (visión, principio 5, propuesta). Se analiza conceptualmente; **no** se eligen formatos de modelos, motores de inferencia, arquitecturas de servicio, estrategias de distribución, modelos concretos, planificación de tareas ni implementaciones de GPU (1.4.0, §73).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Qué necesita poder hacer ehangor
     - Capacidad
     - Cuestión abierta
   * - Disponibilidad de recursos
     - Conocer qué recursos tiene el equipo para cada operación
     - C09; SUP-P10 (propuesto)
     - Qué equipos de destino permiten cada operación (U-04, R-39)
   * - Capacidad de procesamiento
     - Admitir trabajo según los recursos y no degradar el resto
     - C09
     - Dimensiones de recursos que importan (diseño, §18.4)
   * - Administración de modelos
     - Obtener, verificar, registrar y retirar modelos con su licencia
     - C16.7
     - Fuentes de modelos admitidas
   * - Selección según necesidades
     - Ofrecer al Usuario la opción que sirve a su resultado y a su equipo
     - C16.7, C09
     - Criterios de selección (calidad, recursos, idioma)
   * - Restricciones
     - Respetar licencias y la exclusión de la clonación de voz
     - C16
     - Licencias de cada modelo (R-37)
   * - Portabilidad
     - Usar la misma capacidad en otros contextos o declarar que no está disponible
     - C16 en H2 a H4
     - Viabilidad en Android e iOS
   * - Privacidad
     - Procesar sin sacar datos del equipo, o avisar cuando salen
     - C16; BR-49
     - Qué operaciones admiten solo procesamiento local
   * - Control
     - Que el Usuario elija dónde se procesa y cuánto recurso se usa
     - C09, C16
     - Alcance del control por contexto
   * - Continuidad
     - Retomar un procesamiento interrumpido sin repetir lo hecho
     - C05, C16 (recuperación por etapa en UC-38)
     - Granularidad de la recuperación
   * - Disponibilidad
     - Trabajar sin conexión cuando el modelo está en el equipo
     - C16.7
     - Qué ocurre cuando no hay modelo local ni conexión

.. _analysis-capabilities-7-capacidades-y-horizontes:

7. Capacidades y horizontes
---------------------------

La :doc:`hoja de ruta </product/product-roadmap>` conserva la autoridad sobre los horizontes; los horizontes no son restricciones de la visión ni la determinan (1.4.0, §74). E3 no se replanifica.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Horizonte
     - Capacidades
     - Observación
   * - H1 Motor y CLI de Windows
     - C01 a C15
     - C14 y C15 entran por U13 a U16, que la hoja de ruta (§4) propone para la primera entrega
   * - H2 a H4 Escritorio gráfico, Android, iOS
     - Las esenciales de H1 por contexto; C10 como contrato común
     - Qué capacidades son esenciales por contexto no está decidido (OBJ-03, D-27)
   * - H5 Procesamiento, primer grupo
     - C16.1, C16.4, C16.7; C09 para los recursos de procesamiento
     - C09 figura solo en H1; el procesamiento local la necesita también en H5
   * - H6 Procesamiento, segundo grupo
     - C16.2, C16.3, C16.5, C16.6, C16.8
     - Depende de D-28
   * - H7 Organización
     - C17
     - El modelo de organización está sin decidir (NEED-04)
   * - H8 Reproducción integrada
     - C19
     - Hasta la 1.4.0, H8 no tenía capacidad en este modelo
   * - H9 Acceso comercial
     - C18
     - La hoja de ruta (§4) propone el periodo inicial de Windows en la primera entrega, con D-25 y D-27 resueltas antes de publicar, mientras C18 está en H9: tensión de horizonte registrada en la hoja de ruta (§7)

.. _analysis-capabilities-8-capacidades-transversales:

8. Capacidades transversales
----------------------------

Privacidad (BR-49, SUP-D01 a SUP-D03) y seguridad (SUP-SEC01 a SUP-SEC07) no son capacidades con un objetivo propio del User: restringen a todas. Se tratan como requisitos suplementarios (:ref:`clasificación <requirements-requirements-classification-3-requisitos-suplementarios>`) y como BReq-07.

9. Relación con la arquitectura
-------------------------------

Las capacidades no son paquetes de código. La correspondencia entre capacidades y componentes del motor está en la :ref:`realización de los casos de uso <architecture-03-target-architecture-and-evolution-12-realizacion-de-los-26-casos-de-uso>`; la arquitectura futura debe surgir de estas capacidades cualificadas, no de una estructura de carpetas elegida antes.

.. _analysis-capabilities-10-hallazgos:

10. Hallazgos
-------------

- **C-7** (contradicción con el modelo de casos de uso) corregida en §1.
- **C09 y el procesamiento:** la administración de recursos se definió para la obtención (SUP-P01 a SUP-P09); el procesamiento local añade dimensiones (dispositivo, modelos) que solo cubre SUP-P10, propuesto. *Propuesta* para requisitos: decidir si SUP-P10 amplía C09 o pertenece a C16.7.
- **C19** se añade como candidata porque la visión 2.0 (§8) incluye la reproducción en su dirección y la hoja de ruta ya tenía H8 sin capacidad. No tiene caso de uso, requisito de negocio ni necesidad propia: su incorporación depende de una necesidad que la justifique (visión, principio 1).
- **Importación y exportación de resultados** (1.4.0, §69): no hay necesidad registrada que las justifique como capacidades; la portabilidad de la cola y el historial ya está en C12.
- **Aprovechamiento de resultados** (1.4.0, §69) no se añade como capacidad: es el resultado esperado de C04, C16, C17 y C19, no una capacidad propia.
- **Proyectos y voces** (UC-42, UC-43) quedan dentro de C16 como candidatos; la relación entre «proyecto» y el modelo de organización es del :doc:`modelo conceptual </analysis/domain-model>`.
