.. _analysis-capabilities:

=====================
Modelo de capacidades
=====================

:Responsabilidad: organizar lo que ehangor necesita poder hacer para contribuir a un resultado, independientemente de cómo se implemente, con su necesidad, su objetivo, su estado y su horizonte. Una capacidad no es un módulo, una clase, un servicio, un caso de uso, un requisito funcional ni una herramienta.
:Estado: consolidado en la instrucción ehangor 1.0.0 (§41): C01 a C13 son las necesidades de la visión 1.x con sus casos de uso; C14 a C18 agrupan las ampliaciones aceptadas en las instrucciones 2.6.0 y 2.7.0 y el candidato comercial. Reconciliado en la instrucción ehangor 1.4.0 (§68–§74) con la visión 2.0: estado de cada capacidad separado en aprobación, implementación y verificación (§2), corregida la contradicción C-7 con el modelo de casos de uso, contrato de cada capacidad (§3), jerarquía (§4), la IA como capacidad habilitadora (§5), el procesamiento local como dimensión conceptual (§6) y la relación con los horizontes (§7). Se añade una sola capacidad, C19, **candidata**, por la dirección de la visión. Ningún identificador ni conjunto de casos de uso de C01 a C18 cambia. La instrucción ehangor 1.4.1 (§34, §35, §39 a §42 y §118) añade la cobertura de los cinco dominios de investigación (§11), la reconciliación de la reproducción multilingüe con una necesidad propuesta (§12), el contraste de las doce capacidades candidatas de IA (§13) y la relación de los productos de información con las capacidades (§14), **sin añadir ni modificar capacidades**: la población sigue en 19. **Ampliado en la 1.4.2** (§85, §86, §125 y §126): configuraciones reutilizables y escenarios repetibles, glosario y extracción de terminología, y búsqueda entre transcripciones frente a generación (§15); el catálogo no cambia. En la integración de propuestas de la 1.4.3 se añaden a §10 la tensión de la importación de resultados y a §12.1 la evidencia de escenarios de C19; el catálogo no cambia.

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
     - NEED-13 (consumo multilingüe, registrada por la coordinación en la 1.4.1 a partir de la propuesta del §12) y NEED-05 ampliada; el modo de consumo (resultados interoperables con reproductor externo, vista de transcripción enlazada o reproducción integrada) es decisión del Responsable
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
- **C19** se añade como candidata porque la visión 2.0 (§8) incluye la reproducción en su dirección y la hoja de ruta ya tenía H8 sin capacidad. En la 1.4.0 no tenía caso de uso, requisito de negocio ni necesidad propia: su incorporación dependía de una necesidad que la justificara (visión, principio 1). En la 1.4.1 se vincula a NEED-13 (§12).
- **Importación y exportación de resultados** (1.4.0, §69): no hay necesidad registrada que las justifique como capacidades; la portabilidad de la cola y el historial ya está en C12. **Tensión (1.4.3):** el candidato ``B-02`` (importar una transcripción, §11), los flujos propuestos UC-34 A3 y A6, UC-36 A1 y UC-38 A2, y R-48 (modalidades sin inferencia y resultado importado) describen escenarios de importación de resultados sin necesidad que los nombre (:ref:`interesados y necesidades, §4.1 <business-stakeholders-and-needs-41-direcciones-declaradas-y-validacion-externa>`); la identidad de lo importado depende de Q9 (:ref:`modelo conceptual, §12.6 <analysis-domain-model-126-productos-de-informacion-e-importacion>`). Se propone decidir si NEED-05 o NEED-13 cubren la importación o si hace falta una necesidad propia.
- **Aprovechamiento de resultados** (1.4.0, §69) no se añade como capacidad: es el resultado esperado de C04, C16, C17 y C19, no una capacidad propia.
- **Proyectos y voces** (UC-42, UC-43) quedan dentro de C16 como candidatos; la relación entre «proyecto» y el modelo de organización es del :doc:`modelo conceptual </analysis/domain-model>`.

.. _analysis-capabilities-11-cobertura-de-los-dominios-de-investigacion:

11. Cobertura de los dominios funcionales de investigación
----------------------------------------------------------

La instrucción ehangor 1.4.1 (§34) propone cinco dominios como **perspectivas de análisis**: no son paquetes, módulos, *bounded contexts* ni componentes, y no cambian el catálogo del §1. Esta sección dice qué capacidades vigentes cubren cada perspectiva y dónde quedan huecos; los huecos se expresan con los candidatos funcionales ``A-01`` a ``G-08`` de la :doc:`trazabilidad </requirements/traceability>`, §12.

11.1 Dominio frente a capacidades
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dominio (§34)
     - Responsabilidad
     - Capacidades que lo cubren
     - Cobertura
     - Huecos (candidatos)
   * - Media Acquisition
     - Obtener e incorporar contenido multimedia
     - C01 (UC-02 a UC-04, UC-15), C02 (UC-24), C08 (UC-19), C14 (UC-29 a UC-31); habilitada por C13
     - Alta para contenido remoto: flujos básicos de obtención implementados; información complementaria y suscripciones aceptadas sin implementar
     - Incorporar un archivo local como contenido con identidad (``A-01``; modelo conceptual, Q5); obtener varias pistas de audio del mismo contenido como resultados (``A-03``)
   * - Media Consumption
     - Reproducir, navegar y seleccionar contenido, audio y subtítulos
     - C19 (candidata, sin caso de uso); C04 solo para abrir con otra aplicación (UC-25 A7); C02 aporta subtítulos obtenidos y C16.4 subtítulos generados
     - **Baja:** ningún caso de uso aceptado tiene como resultado consumir el contenido en el producto
     - Reproducir (``A-05``), cambiar idioma de audio o de subtítulos al reproducir (``A-06``, ``A-07``), transcripción sincronizada (``A-08``), navegar al segmento (``B-07``), subtítulos bilingües (``D-05``), escuchar el doblaje (``E-08``), ir de una referencia al medio (``F-08``)
   * - Content Understanding
     - Transcribir, traducir, identificar hablantes y comprender información
     - C16.1 (UC-33, con hablantes en A4), C16.2 (UC-34), C16.3 (UC-35, en su parte de comprensión); habilitada por C16.7
     - Alta en especificación (objetivos y flujos básicos aceptados), nula en implementación
     - Criterios de traducción técnica y glosario (``C-04``, ``C-05``, ``F-03``); comprensión multimodal (OCR, fotogramas, diagramas) sin capacidad ni necesidad (§5); importar una transcripción (``B-02``)
   * - Content Transformation
     - Generar subtítulos, voz, doblajes y otros productos derivados
     - C16.3, C16.4 (UC-36), C16.5 (UC-37), C16.6 (UC-38); C16.8 (UC-42, candidato) y voces (UC-43, candidato)
     - Alta en especificación, nula en implementación
     - Una voz por hablante (``E-03``), contenido con varias pistas de audio (``E-10``), capítulos o temas como resultado (``F-02``), notas de estudio y documentos bilingües (``F-04``, ``F-05``)
   * - Knowledge Utilization
     - Organizar, buscar, estudiar y reutilizar información
     - C17 (UC-40), C04 (UC-25), C05 y C12 (recuperar y trasladar), BR-55 (reutilización de resultados derivados)
     - Media: organizar y reutilizar están cubiertos; buscar y consultar la procedencia, no
     - Búsqueda entre transcripciones (``F-06``), relación y procedencia (``F-07``), historial de revisiones (``G-07``), resultados derivados en otros equipos autorizados (escenario de referencia, paso 19; §13, CAP-AI-10)

11.2 Capacidades frente a dominios
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

«P» = la capacidad pertenece principalmente al dominio; «a» = lo apoya o lo habilita; «T» = transversal (restringe o habilita a todos sin resultado propio en ninguno).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Capacidad
     - Acquisition
     - Consumption
     - Understanding
     - Transformation
     - Utilization
   * - C01 Obtención multimedia
     - P
     - —
     - —
     - —
     - —
   * - C02 Información complementaria
     - P
     - a (subtítulos del sitio)
     - a (transcripción publicada, UC-33 A2)
     - —
     - a (metadatos)
   * - C03 Administración de trabajos
     - T
     - —
     - T
     - T
     - —
   * - C04 Administración de resultados
     - —
     - a (abrir, UC-25 A7)
     - —
     - —
     - P
   * - C05 Recuperación e integridad
     - T
     - —
     - T
     - T
     - a
   * - C06 Configuración
     - T
     - T
     - T
     - T
     - T
   * - C07 Operación desatendida
     - a
     - —
     - a
     - a
     - —
   * - C08 Acceso autorizado
     - P
     - —
     - —
     - —
     - —
   * - C09 Administración de recursos
     - T
     - T
     - T
     - T
     - —
   * - C10 Automatización e interoperabilidad
     - T
     - T
     - T
     - T
     - T
   * - C11 Diagnóstico
     - T
     - T
     - T
     - T
     - T
   * - C12 Portabilidad de la información
     - —
     - —
     - —
     - —
     - P
   * - C13 Dependencias
     - a
     - a (componente multimedia)
     - a
     - a
     - —
   * - C14 Modificación y suscripciones
     - P
     - —
     - —
     - —
     - —
   * - C15 Actualización de la aplicación
     - T
     - T
     - T
     - T
     - T
   * - C16.1 Transcripción
     - —
     - a (texto sincronizable)
     - P
     - a (base de C16.4 y C16.6)
     - a
   * - C16.2 Traducción
     - —
     - a
     - P
     - a
     - a
   * - C16.3 Resumen
     - —
     - —
     - P
     - P
     - a
   * - C16.4 Subtitulado
     - —
     - a
     - —
     - P
     - —
   * - C16.5 Generación de voz
     - —
     - —
     - —
     - P
     - —
   * - C16.6 Doblaje
     - —
     - a (pistas en otro idioma)
     - —
     - P
     - —
   * - C16.7 Administración de modelos
     - —
     - —
     - a
     - a
     - —
   * - C16.8 Proyectos de procesamiento (candidata)
     - —
     - —
     - a
     - a
     - P
   * - C17 Organización
     - —
     - —
     - —
     - —
     - P
   * - C18 Acceso comercial
     - T
     - T
     - T
     - T
     - T
   * - C19 Reproducción y consulta integradas (candidata)
     - —
     - P
     - a
     - —
     - a

**Lectura.** Las 19 capacidades cubren los cinco dominios sin necesidad de una capacidad nueva por dominio; ningún dominio coincide con una sola capacidad (Acquisition reúne cuatro; Understanding y Transformation comparten C16). El único dominio sin cobertura aceptada es **Media Consumption**, que solo tiene una capacidad candidata (C19) sin caso de uso ni necesidad propia (§12). C16.3 figura en dos dominios porque un resumen es a la vez comprensión y producto derivado: esa doble pertenencia es una razón más para no convertir los dominios en paquetes.

.. _analysis-capabilities-12-reproduccion-multilingue:

12. Reproducción y consumo multilingüe (C19)
--------------------------------------------

Reconciliación pedida por la instrucción ehangor 1.4.1 (§35). La finalidad no es tener un reproductor porque otros productos lo tienen, sino que el User **consuma y comprenda** el contenido en su idioma original o en otros idiomas disponibles.

12.1 Estado recuperado
~~~~~~~~~~~~~~~~~~~~~~

- **C19** (§1 a §3): candidata desde la 1.4.0, «ver o escuchar el contenido y sus resultados sin salir del producto», sin caso de uso, sin requisito de negocio (BReq-06 sería el candidato), sin necesidad propia en la 1.4.0, en H8 «por cualificar».
- **Relaciones vigentes:** complementaria de C04 (§4.2); UC-25 A7 (abrir con otra aplicación) aceptado; proceso P5.3 «Consultar y reproducir» sin necesidad (:doc:`procesos </analysis/processes>`); la visión (§8 y §13.3) la mantiene en la dirección y deja al Responsable mantenerla con una necesidad que la justifique o retirarla.
- **Lo que ya producen otras capacidades para el consumo:** pistas y subtítulos obtenidos (C01, C02; preferencia de idioma de audio y de subtítulos en UC-18 A9 y SUP-U06), transcripción con marcas de tiempo (C16.1), traducción (C16.2), subtítulos (C16.4), pistas dobladas (C16.6).
- **Dirección declarada por el Responsable** (instrucción 1.4.1, §33, puntos 5 y 6): «consultar, traducir y aprovechar transcripciones completas» y «consumir contenido multimedia utilizando diferentes idiomas». Es una declaración que autoriza investigar y reconciliar; **no** valida la necesidad con usuarios ni aprueba requisitos.
- **Evidencia añadida en la 1.4.3** (``EXTENDS_EXISTING``; no cambia su estado de candidata): escenarios ES-11 y ES-14 (:ref:`procesos, §5.2 <analysis-processes-52-escenarios-de-procesos-del-usuario>`) y análisis de tareas del estudiante (hallazgo H-UX-01 de ``stakeholder-reconciliation``, **inferencia** del investigador): los pasos de estudio que distinguen C19 de reproducir coinciden con los que un reproductor externo no satisface (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, §14.4).

12.2 ¿Está ya representada la necesidad?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Necesidad vigente
     - Lo que cubre del consumo multilingüe
     - Lo que no cubre
   * - NEED-05 (información derivada)
     - **Producir** texto, traducción, subtítulos y voz con procedencia
     - Usarlos junto con el medio: su resultado deseado son «productos de información», no su consumo
   * - NEED-04 (organizar, localizar, recuperar)
     - Encontrar lo obtenido y lo producido
     - Reproducirlo o navegar dentro de él
   * - NEED-06 (no repartir actividades; hipótesis)
     - El argumento de no cambiar de aplicación para consumir lo producido
     - Es una necesidad de integración de cualquier actividad; no dice qué resultado obtiene el User al consumir
   * - NEED-07 (control, sin servicios innecesarios)
     - Consumir sin depender de un servicio externo
     - Condición, no resultado
   * - NEED-08 (cada contexto)
     - Las políticas de segundo plano en móviles condicionan C19
     - Condición de contexto

**Conclusión (inferencia del análisis):** el consumo multilingüe **corresponde parcialmente a varias necesidades** (NEED-04, NEED-05, NEED-06, NEED-07) pero **ninguna expresa su resultado**: que el User entienda el contenido escuchándolo o leyéndolo en el idioma que elija y pase del medio a sus productos textuales y de vuelta. Ampliar NEED-05 mezclaría producir con consumir, dos resultados que el escenario de referencia separa (pasos 4 a 10 frente a 11 a 14) y que el Responsable enumera por separado (§33, puntos 5 y 6). Por eso la propuesta es una **necesidad independiente**, con el punto 5 (transcripciones completas) como ampliación de NEED-05.

12.3 Propuesta para el coordinador (autoridad de necesidades)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

*Propuesta candidata; no se modifica el catálogo de necesidades ni el catálogo del §1.*

1. **Necesidad nueva** (identificador a asignar por la autoridad de necesidades): «Consumir y comprender el contenido multimedia en su idioma original o en otros idiomas disponibles, eligiendo la pista de audio y los subtítulos y pasando del medio a su transcripción, traducción o subtítulos y de vuelta». Interesado: SH-01. Validación: **declarada** (dirección del Responsable, 1.4.1, §33); demanda de usuarios: hipótesis. Capacidad: C19; contribuyen C02, C16.1, C16.2, C16.4 y C16.6. Objetivo: OBJ-05 (si se aprueba); requisito de negocio: BReq-06 o uno propio (decisión del Responsable).
2. **Ampliación de NEED-05:** precisar que la transcripción completa es un producto de información por sí misma, consultable sin traducirla ni doblarla (escenario de referencia: no obliga a doblar para traducir ni a traducir para consultar).
3. **Contrato de C19 si se aprueba la necesidad:** propósito «consumir el contenido y sus productos en el idioma elegido»; resultados: reproducir con pista original o generada, cambiar de pista conservando la posición, elegir subtítulos (uno o dos idiomas), transcripción sincronizada y navegación entre segmento y medio; dependencias: C02, C16.1, C16.2, C16.4, C16.6, C13 (componente multimedia); restricciones: no modificar el original, no recodificar lo que no cambia, políticas de segundo plano por plataforma. **No se elige reproductor, framework ni biblioteca.**
4. **Sin caso de uso nuevo** en esta instrucción: los 9 candidatos de consumo quedan ``DEFERRED`` o ``EXTENDS_EXISTING`` en la :doc:`trazabilidad </requirements/traceability>`, §12 hasta que el Responsable decida la necesidad.

12.4 Navegación sincronizada: qué exige cada relación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Relación
     - Exige
     - Producto que la hace posible
     - Evidencia en referencias (agente ``playback``, observación de código)
   * - Medio → transcripción (segmento que suena)
     - Marcas de tiempo por segmento y posición de reproducción
     - Transcripción temporizada (C16.1)
     - mpv: propiedades ``sub-text`` y ``sub-start`` sobre la pista de subtítulos
   * - Transcripción → medio (ir al segmento)
     - Marcas de tiempo y posicionamiento
     - Transcripción temporizada; resumen con referencias a segmentos (UC-35 paso 5)
     - mpv: ``sub-seek`` (navegación por sucesos de subtítulo)
   * - Cambiar el idioma del audio sin perder la posición
     - Pistas alternativas asociadas al mismo medio
     - Pistas del contenedor o pistas generadas externas (C16.6)
     - Kodi: cambio de pista con reposicionamiento al tiempo actual; VLC y libVLC: pistas de audio externas como esclavas del medio
   * - Dos idiomas de subtítulos a la vez
     - Dos pistas de texto temporizadas
     - Subtítulos (C02, C16.4) o transcripción y traducción alineadas
     - VLC: selección simultánea de dos subtítulos; mpv: ``--secondary-sid``
   * - Recordar la elección por medio
     - Estado de reproducción por contenido
     - — (C19)
     - vlc-android y vlc-ios: pista guardada por medio por encima del idioma preferido

La procedencia de cada fila de evidencia (repositorio, commit, ruta y línea) está en el documento de investigación multimedia del agente ``playback``; aquí solo se usa para fundamentar que las relaciones son realizables sin decidir el mecanismo.

.. _analysis-capabilities-13-capacidades-candidatas-de-ia:

13. Capacidades candidatas de inteligencia artificial
-----------------------------------------------------

Contraste de las doce capacidades provisionales de la instrucción ehangor 1.4.1 (§118). La IA sigue siendo habilitadora (§5): una capacidad se justifica por el resultado que el User necesita, no por la técnica. **No se incrementa la población de 19 capacidades**: ninguna de las doce tiene un resultado propio para el User que no esté ya en una capacidad vigente.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id provisional
     - Capacidad
     - Naturaleza
     - Capacidad vigente relacionada
     - Fundamento
     - Necesidad
   * - CAP-AI-01
     - On-device Inference
     - Alternativa tecnológica y dimensión de procesamiento
     - C16 (§6, dimensión «privacidad» y «disponibilidad»)
     - Ejecutar en el equipo es un **dónde**, no un **qué**: el resultado (texto, traducción, voz) es el de C16.1 a C16.6; la elección local, remota o híbrida es D-28
     - NEED-07
   * - CAP-AI-02
     - Model Selection
     - Ampliación de una existente
     - C16.7 (UC-39 A6, modelo predeterminado por operación) y C09
     - Elegir modelo por operación ya está en UC-39 A6; elegir según los recursos del equipo es la dimensión «selección según necesidades» del §6
     - NEED-07
   * - CAP-AI-03
     - Model Management
     - Ya cubierta
     - C16.7 (UC-39)
     - Obtener, verificar, actualizar, seleccionar y eliminar modelos con licencia y compatibilidad es el objetivo de UC-39; la descarga bajo demanda es su paso 3 a 6 y el disparador «otra operación necesita un modelo que falta»
     - NEED-05, NEED-07
   * - CAP-AI-04
     - Resource-aware Processing
     - Ampliación de una transversal
     - C09 (con SUP-P10 propuesto)
     - El §10 ya registra que C09 se definió para la obtención y que el procesamiento añade dispositivo y modelos
     - NEED-07
   * - CAP-AI-05
     - Execution Target Selection
     - Ampliación de una transversal, condicionada
     - C09 y C16 (§6, dimensión «control»)
     - NEED-07 pide «elegir dónde se procesa»; equipos vinculados o remotos dependen de D-28 y no tienen caso de uso. Si D-28 admite procesamiento en otro equipo autorizado, revisar si la ampliación basta
     - NEED-07
   * - CAP-AI-06
     - Incremental Processing
     - Responsabilidad interna
     - C16, C05
     - Procesar por segmentos y conservar los terminados es un paso de UC-33 (5) y UC-37 (4); el User no lo pide como resultado: lo nota como continuidad
     - NEED-02
   * - CAP-AI-07
     - Job Recovery
     - Ampliación de una existente
     - C05 (UC-06) con UC-33 A5, UC-37 A3, UC-38 A6
     - La recuperación existe para la obtención; la de procesamiento está en flujos propuestos con BR-55 como condición
     - NEED-02
   * - CAP-AI-08
     - Model Qualification
     - Responsabilidad interna y del proyecto
     - C16.7 (UC-39 A2) y SUP-P10
     - La compatibilidad con el equipo es un dato que ve el User (UC-39 A2); la cualificación de calidad con corpus y métricas es una actividad del proyecto, no del producto
     - NEED-12 (proyecto) para la cualificación; NEED-07 para la compatibilidad
   * - CAP-AI-09
     - Result Reuse
     - Regla del dominio, no capacidad
     - C16, C04 (BR-55, 4)
     - El §10 ya decidió que el aprovechamiento de resultados no es una capacidad propia; la reutilización es una condición de cada operación (paso 2 de UC-33 a UC-38)
     - NEED-02, NEED-05
   * - CAP-AI-10
     - Result Portability
     - Ampliación de una existente
     - C12
     - C12 traslada la cola y el historial; trasladar resultados derivados entre equipos autorizados (escenario de referencia, paso 19) no está en UC-22 ni UC-23. UC-42 A2 (candidato) intercambia proyectos sin credenciales ni pesos
     - NEED-07 (permanencia), NEED-08
   * - CAP-AI-11
     - Multimodal Content Understanding
     - Sin necesidad: diferida
     - Ninguna (§5, «localizar contenido por lo que muestra»)
     - OCR, fotogramas y diagramas no tienen caso de uso ni necesidad; incorporarlos solo porque una referencia los tiene está excluido (1.4.1, §45)
     - Ninguna registrada; NEED-04 podría justificarla si el Responsable la amplía
   * - CAP-AI-12
     - Semantic Media Search
     - Ampliación de una existente; semántica frente a textual es una alternativa tecnológica
     - C17 (su propósito incluye «localizar»)
     - Corresponde al candidato ``F-06``; la trazabilidad (§11.4) ya registra que ningún caso de uso localiza por contenido
     - NEED-04

**Resumen:** 1 ya cubierta (CAP-AI-03), 6 ampliaciones (CAP-AI-02, CAP-AI-04, CAP-AI-05, CAP-AI-07, CAP-AI-10, CAP-AI-12), 2 responsabilidades internas (CAP-AI-06, CAP-AI-08), 1 regla del dominio (CAP-AI-09), 1 alternativa tecnológica (CAP-AI-01) y 1 diferida por falta de necesidad (CAP-AI-11). **Ninguna se propone como capacidad candidata nueva.** Las ampliaciones son propuestas para el contrato de su capacidad (§3) en la reconciliación de la 1.5.0.

.. _analysis-capabilities-14-productos-de-informacion:

14. Productos de información y capacidades
------------------------------------------

Dimensión funcional de la instrucción ehangor 1.4.1 (§39 a §42). La naturaleza conceptual de cada producto (concepto, especialización, representación, atributo o resultado) es del :doc:`modelo conceptual </analysis/domain-model>`; aquí se propone y se relaciona con capacidades y casos de uso.

14.1 La transcripción como producto independiente
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

UC-33 ya la trata como resultado consultable, corregible, exportable y reutilizable, y UC-34, UC-35 y UC-36 la usan sin exigir un doblaje. Lo que no admite es una transcripción **sin marcas de tiempo**: su objetivo las exige, mientras UC-34 A3 acepta texto sin tiempos. En VoiceBlueprintPro la transcripción sin job admite tiempos nulos cuando el motor no los da (``backend/api/routers/capture.py``, ``_timing``, ``e9a2a63``; comprobado) y su historial de transcripciones independientes no guarda referencia al medio de origen (hallazgo del agente ``vbp``): ese segundo caso es un contraejemplo de la procedencia que ehangor exige (BR-55; visión, principio 4).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Operación o resultado
     - ¿Requiere marcas de tiempo?
     - Motivo
     - Capacidad · caso de uso
   * - Subtítulos
     - Sí
     - Un subtítulo es texto sincronizado
     - C16.4 · UC-36
   * - Doblaje y voz ajustada a duración
     - Sí
     - Cada segmento de voz se ajusta a su intervalo
     - C16.6, C16.5 · UC-38, UC-37 A2
   * - Transcripción sincronizada, navegación, subtítulos bilingües
     - Sí
     - Relacionan texto y posición de reproducción
     - C19 · sin caso de uso
   * - Capítulos navegables
     - Sí
     - Un capítulo útil para navegar tiene inicio en el medio
     - C16.3 · UC-35 A2
   * - Lectura, consulta y búsqueda del texto
     - No
     - Operan sobre el texto
     - C16.1, C17 · UC-33; candidatos ``B-04``, ``F-06``
   * - Traducción escrita
     - No (los conserva si existen)
     - UC-34 A3 ya admite texto sin tiempos
     - C16.2 · UC-34
   * - Resumen, notas, glosario, documento bilingüe
     - No (las referencias a segmentos son opcionales)
     - UC-35 paso 5 cita segmentos «cuando existen»; la alineación bilingüe es por segmento, no por tiempo
     - C16.3, C16.2 · UC-35; candidatos ``C-05``, ``F-04``, ``F-05``
   * - Exportación como texto
     - No
     - UC-33 A8 distingue texto y formato con tiempos
     - C16.1 · UC-33 A8

**Propuesta para la 1.5.0:** «temporizada» es un atributo de la transcripción, no una condición de su existencia; cada operación declara si lo exige (como hace la tabla). Formas que el modelo conceptual debe distinguir (propuesta, no decisión): original generada (UC-33), importada (aportada por el User, candidato ``B-02``), publicada por el sitio (UC-24, UC-33 A2) y revisada (UC-33 A6), con idioma, hablantes (A4), procedencia y relaciones con traducciones, subtítulos y exportaciones.

14.2 Traducciones según su propósito
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Una misma transcripción puede originar **varias traducciones al mismo idioma con propósitos distintos** (§40 y §41): técnica (fidelidad, terminología, integridad), de estudio, bilingüe, adaptada para voz o a una duración, y externa (UC-34 A6). La traducción para doblaje cambia la naturalidad, la duración y la pronunciación; la técnica no admite perder significado para ajustarse a un tiempo.

- **En las autoridades:** UC-34 traduce sin propósito declarado; UC-38 A1 corrige la traducción usada para doblar e invalida lo posterior; BR-55 (1) identifica una especificación por «los atributos que afectan al resultado», fijados por operación, sin enumerar el propósito.
- **En VoiceBlueprintPro** (hallazgo del agente ``vbp``; el glosario automático se comprobó en ``backend/api/routers/dub_translate.py``): la traducción admite modos de calidad, glosario manual y automático y un plan de duración que sugiere condensar sin aplicarlo; las traducciones viven en el estado del editor por idioma, **una por idioma**, sin identidad ni procedencia propias.
- **Propuesta:** el propósito es un atributo de la especificación de la traducción (BR-55, 1); dos traducciones de la misma transcripción al mismo idioma con propósito distinto son resultados distintos, se conservan las dos y ninguna sustituye a la otra; el guion de doblaje **deriva** de una traducción (adaptación) y corregirlo no modifica la traducción técnica de la que procede. Encaja en la orientación aprobada de BR-55 sin regla nueva (refinamiento: :doc:`reglas </requirements/business-rules>`, §7).

14.3 Inventario de productos derivados (§42)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Producto (§42)
     - Capacidad
     - Caso de uso que lo produce o lo usa
     - Concepto vigente más cercano
     - Propuesta funcional al agente conceptual
   * - Source Media
     - C01, C04
     - UC-03 (resultado), UC-40 (medio local)
     - DC-01 Contenido; DC-10 Resultado
     - Concepto existente; el medio local sin job queda pendiente (Q5)
   * - Source Audio
     - C16.1 (entrada)
     - UC-33 paso 4
     - — (artefacto de preparación)
     - Resultado intermedio (DC-25) o representación del contenido; no producto del User salvo que se exporte
   * - Original Transcript
     - C16.1
     - UC-33 paso 6; UC-24 (publicada)
     - DC-11 Resultado derivado
     - Especialización de resultado derivado, con atributo «temporizada» (§14.1)
   * - Reviewed Transcript
     - C16.1
     - UC-33 A6
     - — (revisión sin concepto)
     - Revisión de un resultado, no producto distinto
   * - Translation
     - C16.2
     - UC-34
     - DC-11
     - Especialización de resultado derivado con propósito (§14.2)
   * - Technical Translation
     - C16.2
     - UC-34 (sin propósito declarado)
     - DC-11
     - Valor del atributo «propósito», no concepto propio
   * - Subtitle Track
     - C02, C16.4
     - UC-24, UC-36
     - DC-10 (complementario) y DC-11 (generado)
     - Representación temporizada de un texto; dos orígenes con la misma forma
   * - Dub Script
     - C16.6
     - UC-38 paso 3 y A1 (implícito)
     - DC-23 Borrador (candidato)
     - Resultado intermedio derivado de una traducción (adaptación)
   * - Generated Speech
     - C16.5
     - UC-37
     - DC-11
     - Resultado derivado
   * - Dubbed Audio Track
     - C16.6
     - UC-38 A7
     - DC-11
     - Resultado derivado (pista de voz o mezcla)
   * - Multilingual Media
     - C16.6, C19
     - UC-38 paso 6 (un idioma); varias pistas sin flujo (``E-10``)
     - DC-11
     - Resultado derivado compuesto; el original no cambia
   * - Summary
     - C16.3
     - UC-35
     - DC-11
     - Resultado derivado con referencias a segmentos
   * - Glossary
     - Ninguna (candidato ``C-05``)
     - — (glosario por proyecto en el origen de UC-42)
     - —
     - Candidato: entrada del User y resultado de una extracción (``F-03``)
   * - Study Notes
     - C16.3
     - UC-35 (tipo de resumen, candidato ``F-04``)
     - DC-11
     - Valor del tipo de resumen, no concepto propio
   * - Semantic Index
     - C17 (candidato ``F-06``)
     - —
     - —
     - Artefacto técnico de la búsqueda; no producto del User (§13, CAP-AI-12)

**Lectura:** de los 15 productos, 1 es contenido existente (Source Media), 7 son resultados derivados o especializaciones suyas (Original Transcript, Translation, Subtitle Track, Generated Speech, Dubbed Audio Track, Multilingual Media, Summary), 2 son resultados intermedios (Source Audio, Dub Script), 2 son valores de un atributo (Technical Translation, Study Notes), 1 es una revisión (Reviewed Transcript), 1 es un artefacto técnico (Semantic Index) y 1 no tiene capacidad ni concepto (Glossary). Esta tabla no es un esquema de almacenamiento.

.. _analysis-capabilities-15-reconciliacion-funcional-1-4-2:

15. Reconciliación funcional de la 1.4.2
----------------------------------------

Faceta funcional de la instrucción ehangor 1.4.2 (§85, §86, §125 y §126). **No se modifica el catálogo del §1 ni se crea ninguna capacidad**; los identificadores ``A-01`` a ``G-08`` son los candidatos de control de la :doc:`trazabilidad </requirements/traceability>`, §12. La naturaleza conceptual de lo que aquí se clasifica es del :doc:`modelo conceptual </analysis/domain-model>` (§2.15 y Q12, Q16).

.. _analysis-capabilities-151-configuraciones-reutilizables:

15.1 Configuraciones reutilizables y actividades repetibles (§85, §86)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La entidad ``Task`` de SmolChat-Android (``af1ad0a``; inspeccionada: ``data/TasksDB.kt``, l. 28 a 37; ``ChatScreenViewModel.kt``, l. 396 a 411) es un **preset con nombre** (instrucción de sistema y modelo) que se copia en una conversación nueva al elegirlo, más un acceso directo del lanzador de Android. En ehangor esa responsabilidad ya pertenece a **C06 Configuración** mediante los perfiles (UC-18; perfil de procesamiento en UC-18 A10, propuesto), que se copian en la petición al encolar (D-19). No es un trabajo (C03) ni una secuencia.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Escenario (§86)
     - Capacidades que lo atienden
     - Lo que ya está especificado
     - Hueco funcional
     - Propuesta
   * - A. Traducir con criterios técnicos ya establecidos
     - C16.2 con C06
     - UC-34 (objetivo y flujo básico aceptados)
     - Propósito y criterios sin regla (``C-04``); glosario (``C-05``)
     - Propósito como atributo de la especificación (§14.2); guardar propósito y glosario en un perfil de procesamiento (UC-18 A10)
   * - B. 40 conferencias con el mismo glosario, idioma y criterios
     - C16.2, C17, C06, C03
     - UC-40 (reunir las conferencias); UC-34 (una traducción); UC-34 A1 (varios idiomas, propuesto)
     - Ningún flujo pide una operación para todos los elementos de una colección
     - Flujo «procesar los elementos de una colección»: una petición por elemento con la misma especificación, reutilizando lo existente (BR-55 (4))
   * - C. Subtítulos de varios videos con preferencias comunes
     - C16.4, C06
     - UC-36; UC-18 A10 menciona el formato de subtítulos
     - Solo la aprobación de UC-18 A10
     - Ninguna adicional
   * - D. Obtener, transcribir y traducir una colección con una secuencia reutilizable
     - C01, C16.1, C16.2, C17
     - UC-40 A2 (obtener pendientes); UC-33; UC-34; UC-35 A1 y UC-38 pasos 2 y 3 crean las entradas que faltan
     - UC-34 exige una entrada textual existente: traducir un contenido sin transcripción no tiene flujo
     - Flujo de UC-34 análogo a UC-35 A1; con el flujo del escenario B, la secuencia se pide sin definir un *workflow*

**Determinación.** Los perfiles, la configuración, los trabajos y las colecciones existentes atienden los cuatro escenarios si se aprueban UC-18 A10 y los dos flujos propuestos; ninguno exige un motor de flujos ni reintroducir *Workflow* (modelo conceptual, §2.15). Las propuestas pasan a la reconciliación de la 1.5.0 (trazabilidad, §13.4).

.. _analysis-capabilities-152-glosario-y-terminologia:

15.2 Glosario y extracción de terminología (§125)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Clasificación de las propuestas relacionadas con los candidatos ``C-04``, ``C-05`` y ``F-03`` (§11.1 y §14.3). Clases del §125: capacidad, caso de uso, requisito, regla de negocio, producto de información, configuración reutilizable. No se asigna ningún identificador nuevo: la naturaleza del glosario es la pregunta Q16 del modelo conceptual.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Propuesta
     - Clase
     - Capacidad
     - Fundamento
   * - Extracción de términos (``F-03``)
     - Producto de información (lista de términos extraídos, resultado derivado) de una operación que sería un flujo de UC-34 o UC-35, no un caso de uso propio
     - C16.2 o C16.3
     - Su resultado alimenta el glosario y la traducción técnica; VoiceBlueprintPro la hace como etapa de la traducción (§14.2)
   * - Glosario (``C-05``)
     - Configuración reutilizable del Usuario (glosario terminológico); su administración sería un caso de uso candidato o un flujo de UC-18 A10 o de UC-42
     - C06 (configuración); C16.8 si se refiere desde un proyecto
     - Fija la terminología entre traducciones (VBP-06; origen de UC-42)
   * - Traducción técnica (``C-04``)
     - Atributo de la especificación (propósito) más requisito suplementario de calidad candidato
     - C16.2
     - BR-55 (1) admite atributos por operación; propuesta del §14.2
   * - Consistencia terminológica
     - Requisito suplementario de calidad candidato (el glosario se respeta en cada segmento)
     - C16.2
     - Escenario B del §15.1; sin regla vigente
   * - Reutilización del glosario
     - Regla: el glosario forma parte de la especificación cuando cambia el resultado (aplicación de BR-55 (1), sin regla nueva)
     - C16.2
     - Un glosario distinto da una traducción distinta que coexiste (IN-15)
   * - Contexto de proyecto
     - Referencia opcional desde un proyecto o un perfil; ninguna agrupación es obligatoria
     - C16.8 (candidata), C06
     - Visión, §9 (ningún modelo de organización obligatorio); IN-07
   * - Importación y exportación del glosario
     - Portabilidad de una configuración del Usuario, como los perfiles; no es la operación «exportar» de BR-52, que es de resultados
     - C12, C06
     - BR-52 se aplica a resultados; la lista de términos extraídos sí es un resultado y se exporta con BR-52

**Determinación.** Glosario y extracción **siguen siendo un mismo candidato funcional** (``NEW_CANDIDATE``) con dos naturalezas distintas: la configuración del Usuario y el resultado derivado. Ninguna de las dos es una capacidad nueva.

.. _analysis-capabilities-153-busqueda-entre-transcripciones:

15.3 Búsqueda entre transcripciones (§126)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Necesidad: NEED-04 («localizar y recuperar el contenido obtenido y los resultados producidos») y el candidato ``F-06``, dentro de C17. La pregunta del Usuario es **dónde se dice algo** (qué conferencia, qué segmento, en qué instante), no **qué responde un modelo**. La tecnología la investiga el agente ``retrieval`` de la misma ejecución; aquí solo se contrasta con la necesidad.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Forma
     - Qué localiza
     - ¿Necesita inferencia?
     - Relación con la necesidad
     - Evidencia
   * - Búsqueda textual
     - Segmentos que contienen los términos
     - No
     - Satisface la búsqueda por términos, que es el caso base
     - :doc:`Aplicaciones de IA local </knowledge-base/research/local-ai-applications-analysis>` (búsqueda exacta sin inferencia); OGAM: índice de texto completo con ``bm25`` que sigue respondiendo mientras faltan vectores (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 fila «Búsqueda», §5 y SR-03); experimento aislado (mismo documento, §9.2 y SR-13, ejecutado): un término exacto devuelve el segmento con su transcripción y su intervalo, sin modelo ni embeddings
   * - Búsqueda por metadatos
     - Contenidos o resultados por título, sitio, fecha, colección, operación
     - No
     - Localiza el contenido, no el pasaje
     - UC-40, UC-08 A6 (jobs)
   * - Búsqueda por idioma
     - Resultados en un idioma
     - No
     - Filtro sobre el atributo *idioma* (modelo conceptual, §2.5); la segmentación del texto por idioma condiciona lo que se encuentra (diacríticos, flexión, escrituras sin espacios): es una condición de la búsqueda, no una tecnología elegida
     - Atributo existente; experimento aislado de :doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>` (§9.2, SR-13): sin igualar diacríticos no se encuentra la forma sin tilde, una forma flexionada rusa solo aparece con prefijo y una palabra china de dos caracteres no se encuentra
   * - Búsqueda semántica (embeddings)
     - Segmentos con significado parecido aunque cambien las palabras o el idioma
     - Sí (codificador)
     - Complemento cuando la textual no basta; alternativa tecnológica (CAP-AI-12)
     - R-42 (identidad del codificador); OGAM borra todos los vectores al cambiar de codificador (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §5 y SR-03)
   * - Recuperación de fragmentos
     - El segmento de una revisión
     - No por sí misma
     - Es la unidad del resultado de búsqueda (DC-26)
     - Modelo conceptual, §2.12
   * - Referencias temporales
     - El instante del segmento en el medio
     - No
     - Permite ir al medio; solo si la transcripción es temporizada (IN-16)
     - §14.1; navegación: C19 (D141-01)
   * - RAG (recuperación más generación)
     - Una respuesta redactada a partir de los fragmentos
     - Sí (modelo generativo)
     - **Fuera de** ``F-06``: generar una respuesta es otra actividad, sin necesidad ni caso de uso
     - En OGAM los fragmentos solo los consume el modelo de conversación; no se localizó una búsqueda de pasajes para el usuario sin el modelo (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, §3 fila «Generación de respuestas» y SR-04)

**Determinación.** Un fragmento relevante **puede localizarse sin generar una respuesta**: la búsqueda textual sobre los segmentos, con su revisión y su marca temporal, satisface ``F-06``; la semántica es un complemento opcional y la generación (RAG) es otra actividad que necesitaría una necesidad y un caso de uso propios. Buscar devuelve referencias a segmentos existentes; no produce un resultado derivado (inferencia del análisis). El índice es un artefacto técnico que sigue a la revisión vigente (§14.3, *Semantic Index*). ``F-06`` conserva la disposición ``NEW_CANDIDATE`` dentro de C17. **Queda abierto para la 1.5.0** si se busca en la revisión vigente, en todas las conservadas o en una elegida (depende de Q11); un segmento sin marcas de tiempo se encuentra, pero no permite ir al instante (IN-16).
