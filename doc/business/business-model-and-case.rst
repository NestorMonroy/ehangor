.. _business-business-model-and-case:

=============================================
Modelo de negocio, caso de negocio y finanzas
=============================================

:Versión: 2.1 (instrucción ehangor 1.4.0, 2026-11-28: propuesta de valor reconciliada con la visión 2.0 (§2.1); qué requiere autoridad expresa (§4.1); diferenciación entre decisión comercial, regla, restricción, capacidad, requisito, mecanismo e implementación (§4.2); análisis de alternativas sin elegir (§4.3). Las decisiones aprobadas de §3 y las identidades D-24 a D-28 no cambian). 2.0 (instrucción 2.7.0, 2026-11-26: modelo ratificado con su matriz por plataforma; UC-41 reconciliado; D-25 a D-28 descompuestas; retiradas las afirmaciones que convertían límites de autorización en restricciones). 1.0 (instrucción 2.6.0).
:Responsabilidad: Gestión del producto (decide el Responsable del proyecto).
:Estado: el modelo comercial de §3 está **aprobado** y se conserva literalmente; las condiciones de §4 están **pendientes** y no se completan por deducción. La 1.4.0 no creó un modelo de negocio nuevo: reconcilió el existente con la visión 2.0 (1.4.0, §48). Nada de este documento autoriza implementar anuncios, pagos, licencias, cuentas ni servicios remotos.

Este espacio pertenece a la gestión del producto (PMBOK 8, §2.3): sobrevive a los proyectos y no es el plan de ninguna iteración. Su hoja de ruta está en :doc:`product-roadmap.md </product/product-roadmap>`; el gobierno del proyecto, en :doc:`governance.md </project-management/governance>`.

.. _business-business-model-and-case-1-separacion-de-responsabilidades-d-24:

1. Separación de responsabilidades (D-24)
-----------------------------------------

D-24 conserva su identificador, pero su contenido se reparte entre cuatro responsabilidades que no se mezclan:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Qué decide
     - Dónde
   * - Estrategia de negocio
     - Para quién es el producto, cómo se sostiene, qué modos comerciales existen
     - §2 y §3 de este documento
   * - Gestión del producto
     - Capacidades por modo, condiciones del periodo inicial y de la adquisición, hoja de ruta
     - §4, :doc:`hoja de ruta </product/product-roadmap>`
   * - Publicación y distribución
     - Canales, paquetes, mecanismo de cada canal, condiciones de cada tienda
     - §6; SUP-C12 y SUP-C13; R-34 a R-36
   * - Arquitectura y diseño técnico
     - Dónde vive el derecho de uso (*entitlement*) y cómo se aísla del motor
     - :ref:`Diseño, Parte 3, §18.7 <architecture-03-target-architecture-and-evolution-187-frontera-comercial>`; BR-54

.. _business-business-model-and-case-2-modelo-de-negocio:

2. Modelo de negocio
--------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido aprobado o declarado
     - Pendiente
   * - Propuesta de valor
     - Obtener, organizar y administrar resultados multimedia de forma persistente y recuperable; en el horizonte futuro, procesar audio, video y texto (transcripción, traducción, resúmenes, subtítulos, voz y doblaje)
     - Qué capacidades de IA entran y con qué inferencia (D-28)
   * - Segmentos
     - Usuarios de Windows (CLI y GUI) primero; Android e iOS después
     - —
   * - Canales
     - Distribución directa en Windows; tiendas cuando corresponda (Google Play, App Store, Microsoft Store)
     - Qué canales y en qué orden (D-27)
   * - Ingresos
     - En Android e iOS: modo con anuncios o modo sin anuncios adquirido
     - Pago único o recurrente, precio, alcance de la compra (D-26)
   * - Costes
     - Firma de código, cuentas de desarrollador de cada tienda, comisión de cada canal, infraestructura de inferencia remota si se elige
     - Importes: no se inventan (§5)
   * - Relación
     - Sin cuentas propias seleccionadas; implementar cuentas obligatorias no está autorizado, lo que no es una restricción del producto
     - Si alguna vez hacen falta cuentas, identificadores de dispositivo o un servidor de licencias (D-25, D-26)

**Entrega de valor y recursos** (1.4.0, §48): el valor se entrega en los equipos del Usuario, con sus recursos de procesamiento, almacenamiento y conexión; los recursos del producto son el motor único (ADR-0032), las dependencias externas fijadas (:doc:`registro de dependencias </engineering/dependency-register>`) y los canales de distribución. **Plataforma y distribución vigentes:** la línea de comandos, instalada desde el repositorio con la guía de instalación (ADR-0003); es la única parte del producto que existe. **Beneficios:** cualitativos (§8).

.. _business-business-model-and-case-21-propuesta-de-valor:

2.1 Propuesta de valor reconciliada con la visión 2.0
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La fila «Propuesta de valor» de §2 se conserva tal como estaba. Es coherente con la identidad de la :ref:`visión 2.0, §1 <product-vision-1-identidad-y-proposito>` («obtener, conservar, organizar y aprovechar contenido multimedia y la información que se deriva de él»): «persistente y recuperable» corresponde a conservar y «procesar audio, video y texto» a la información derivada. La visión añade la **procedencia** y la **elección de dónde se procesa**; aquí se registran como elementos de la propuesta, no como cambios de la fila.

Una propuesta de valor no es una lista de funciones (1.4.0, §47): cada elemento declara qué necesidad atiende, para quién, qué resultado y beneficio persigue, frente a qué alternativas, con qué evidencia y qué parte es hipótesis.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Obtener y conservar sin vigilancia
     - Organizar y localizar
     - Información derivada con procedencia
     - Varios contextos
   * - Necesidad atendida
     - NEED-01, NEED-02, NEED-03
     - NEED-04 (y NEED-06)
     - NEED-05, NEED-07 (y NEED-06)
     - NEED-08
   * - Interesado
     - SH-01 (P-A, P-B)
     - SH-01 (P-C)
     - SH-01 (P-D)
     - SH-01; SH-02
   * - Resultado esperado
     - Lo pedido termina obtenido o conservado con una causa comprensible
     - Lo obtenido y lo producido se encuentra y se reutiliza sin depender de las carpetas
     - Texto, traducción, resumen, subtítulos o voz a partir del contenido, con su procedencia y donde el Usuario elija
     - Las capacidades esenciales en el contexto que el Usuario tenga
   * - Beneficio
     - Menos seguimiento y reintentos manuales
     - Menos duplicados y pérdida de contexto (hipótesis)
     - Menos herramientas y pasos entre ellas (hipótesis)
     - Uso sin línea de comandos
   * - Alternativas existentes
     - Herramientas de obtención por línea de comandos sin cola persistente ni cancelación por elemento; interfaces que delegan en ejecutables que el Usuario coloca (visión, §5)
     - Carpetas del sistema; listas locales de productos de referencia (NewPipe, vlc-android: :ref:`interesados y necesidades, §8 <business-stakeholders-and-needs-8-organizacion-en-productos-de-referencia>`)
     - Herramientas separadas por transformación; productos de referencia con transcripción o doblaje (VoiceStudio, VidBee: :ref:`análisis, §16 <requirements-requirements-analysis-16-descubrimiento-260-ia-privacidad-y-modelo-comercial>`)
     - Aplicaciones de obtención de Android examinadas como referencia (Seal, YTDLnis, NewPipe)
   * - Diferenciación posible
     - Conservar y retomar el trabajo con un motor y reglas que todas las interfaces reutilizan
     - Organización con procedencia sin imponer un modelo (visión, §9)
     - Reunir obtención y transformación con la procedencia de cada resultado (OPP-01, OPP-04)
     - Mismas reglas en todos los contextos (ADR-0032)
   * - Restricciones
     - No evadir controles de los sitios; credenciales del Usuario (NEED-11)
     - Ningún modelo de organización impuesto por la visión
     - Licencias de modelos (R-37); recursos del equipo (R-39); clonación de voz fuera del dominio; D-28
     - iOS sin procesos; Android con segundo plano limitado; políticas de canal (SH-05)
   * - Evidencia
     - Observada (campaña T42; R-20, R-21, R-25) y declarada (visión 1.0)
     - Objetivos aceptados por el Responsable; referencias (no son evidencia de usuarios)
     - Objetivos de procesamiento aceptados; ejecución local en referencias
     - ADR-0032; viabilidad móvil solo documental (R-31, R-33)
   * - Hipótesis
     - Ninguna sobre la necesidad; su satisfacción en Windows no está verificada
     - U-01
     - U-02, U-03, U-04
     - Que los usuarios móviles valoren el mismo producto (sin evidencia)

**Diferenciación en estudio:** que la combinación de los cuatro elementos justifique elegir ehangor frente a herramientas separadas es la hipótesis U-03 del :ref:`análisis estratégico <business-strategy-analysis-7-supuestos-e-incertidumbres>`. El precio y las modalidades no forman parte de la propuesta de valor: son del modelo comercial (§3).

.. _business-business-model-and-case-3-modelo-comercial-aprobado:

3. Modelo comercial aprobado
----------------------------

Decisiones del Responsable, ratificadas en la instrucción 2.7.0. Sus mecanismos técnicos están por cualificar.

1. **Periodo inicial:** 15 días gratuitos en todas las plataformas, sin publicidad. La duración está resuelta.
2. **Android e iOS, después del periodo inicial:** pueden continuar con publicidad o adquirir una modalidad sin publicidad.
3. **Windows GUI y CLI:** no usan publicidad; el periodo de 15 días también se aplica.
4. **Modo privado y modalidad sin publicidad son distintos** (BR-49): uno no cambia al otro.
5. **Preservación** (BR-54): el vencimiento del periodo inicial o de una adquisición no borra ni altera jobs, outputs, parciales, perfiles, configuración ni historial. Su efecto en la elegibilidad de jobs nuevos, pendientes o activos está pendiente (D-25, D-27).
6. **Separación** (ADR-0036, orientación aceptada): los componentes multimedia no dependen de proveedores de pago, publicidad ni tiendas, y todas las interfaces usan el mismo contrato de acceso.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Característica
     - Windows CLI
     - Windows GUI
     - Android
     - iOS
   * - Periodo inicial
     - 15 días
     - 15 días
     - 15 días
     - 15 días
   * - Publicidad durante el periodo
     - No
     - No
     - No
     - No
   * - Publicidad después
     - No
     - No
     - Según modalidad
     - Según modalidad
   * - Adquirir la modalidad sin publicidad
     - No es un objetivo aplicable por sí mismo
     - No es un objetivo aplicable por sí mismo
     - Sí
     - Sí
   * - Continuidad comercial
     - Por definir (D-27)
     - Por definir (D-27)
     - Modalidades establecidas
     - Modalidades establecidas
   * - Precio
     - Pendiente (D-26)
     - Pendiente
     - Pendiente
     - Pendiente
   * - Forma de contratación
     - Pendiente (D-26)
     - Pendiente
     - Pendiente
     - Pendiente
   * - Capacidades de IA incluidas
     - Pendiente (D-28)
     - Pendiente
     - Pendiente
     - Pendiente

**Objetivo comercial del User:** UC-41 «Adquirir acceso a la aplicación» (candidato), con la adquisición sin publicidad como escenario de Android e iOS (:ref:`análisis, §17.8 <requirements-requirements-analysis-178-objetivos-comerciales-y-uc-41>`). El inicio del periodo inicial es un comportamiento automático (D-25).

4. Condiciones pendientes
-------------------------

Conjunto trazable en el :ref:`análisis, §17.9 <requirements-requirements-analysis-179-decisiones-comerciales-y-de-ia-pendientes>`, con alternativas, evidencia, consecuencias, autoridad, trabajo afectado y momento. Resumen por decisión:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Decisión
     - Pendiente
     - Responsabilidad
   * - D-25
     - Evento iniciador, cómputo, persistencia, actualizaciones, reinstalaciones, restauraciones, cambio de dispositivo, sin conexión, transición
     - Gestión del producto; Arquitectura para los mecanismos
   * - D-26
     - Precio, pago único o recurrente, modalidades de contratación, por usuario o dispositivo, restauración, entre plataformas, condiciones de actualización, capacidades incluidas
     - Gestión del producto
   * - D-27
     - Continuidad de Windows (Estrategia de negocio), capacidades tras el periodo (Gestión del producto), comportamiento de las operaciones (Requisitos), verificación de la adquisición (Arquitectura y diseño técnico), canal (Publicación y distribución)
     - Cinco responsabilidades separadas
   * - D-28
     - Capacidades de IA ofrecidas (alcance), incluidas por modalidad (modelo de negocio), costes (finanzas), local, remoto o híbrido (arquitectura), modelos y disponibilidad (cualificación), runtimes (diseño)
     - Seis responsabilidades separadas

Ninguna se completa por deducción. No se deduce que la IA sea solo de pago, que la modalidad sin publicidad incluya inferencia remota ilimitada ni que todas las funciones de IA necesiten servicios externos. Ninguna bloquea E3 salvo el punto de extensión de la elegibilidad (plan de E3, §12.4).

.. _business-business-model-and-case-41-que-requiere-autoridad-expresa:

4.1 Qué requiere autoridad expresa
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ninguna cuestión pendiente puede cerrarse por análisis, por semejanza con otro producto ni por el mecanismo de una tienda (1.4.0, §50). La tabla separa lo que exige una decisión expresa del Responsable de lo que el análisis puede preparar sin decidir.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cuestión (1.4.0, §50)
     - Decisión
     - Requiere decisión expresa del Responsable
     - Lo que el análisis puede preparar sin decidir
   * - Inicio y persistencia del periodo inicial
     - D-25
     - Evento iniciador y regla de cómputo
     - Mecanismos documentados por canal (§6); consecuencias de cada evento sobre la persistencia
   * - Reinstalación, restauración, cambio de dispositivo, actualización
     - D-25, D-26
     - Si el periodo y la adquisición sobreviven a cada caso
     - Qué ofrece cada canal sin cuentas, identificadores persistentes ni servidores de licencias
   * - Funcionamiento sin conexión
     - D-25
     - Qué modalidad rige sin conexión
     - La alternativa «conservar la última modalidad registrada» (análisis, §17.9), sin aprobarla
   * - Transiciones comerciales
     - D-25, D-27
     - Qué ocurre con los jobs pendientes y activos al vencer el periodo
     - La preservación ya aprobada (BR-54); la alternativa «el job iniciado termina» es una recomendación no aprobada
   * - Adquisición
     - D-26
     - Precio, pago único o recurrente, por usuario o por dispositivo, alcance entre plataformas
     - Variables financieras (§5); restricciones de cada canal (§6)
   * - Restauración
     - D-26
     - Si la adquisición se restaura y entre qué plataformas
     - Mecanismo de restauración de cada tienda (§6)
   * - Condiciones posteriores al periodo en Windows
     - D-27
     - Continuidad comercial de la CLI y de la GUI (Estrategia de negocio)
     - Compatibilidad con la distribución como código abierto (U-05, contradicción registrada en la visión, §13.3); no se presupone bloqueo, uso ilimitado ni forma de pago
   * - Condiciones comerciales de la IA
     - D-28
     - Qué capacidades se ofrecen y cuáles incluye cada modalidad
     - Alternativas de coste (§7); qué capacidades admiten ejecución local (cualificación técnica, sin seleccionar motores)

.. _business-business-model-and-case-42-decision-regla-capacidad-y-mecanismo:

4.2 Decisión comercial, regla, restricción, capacidad, requisito, mecanismo e implementación
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Siete clases que no se mezclan (1.4.0, §51). Comprender las obligaciones precede a diseñar mecanismos de suscripción, publicidad, licencias o autenticación.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Clase
     - Qué es
     - Ejemplo en el modelo comercial
     - Autoridad
   * - Decisión comercial
     - Elección del Responsable sobre cómo se sostiene el producto
     - 15 días iniciales sin publicidad; Windows sin publicidad; modalidad sin publicidad adquirible en Android e iOS (§3)
     - Este documento, §3
   * - Regla de negocio
     - Política que el producto hace cumplir con independencia del mecanismo
     - BR-54 (la transición comercial no borra ni altera datos); BR-49 (modo privado distinto de la modalidad sin publicidad)
     - :doc:`Reglas de negocio </requirements/business-rules>`
   * - Restricción
     - Condición externa o vigente que limita las opciones
     - Políticas de cada tienda (SUP-C12; R-40, R-41); ausencia de cuentas propias seleccionadas no es una restricción, sino un límite de autorización
     - Requisitos suplementarios; lista de riesgos
   * - Capacidad
     - Lo que el producto necesita poder hacer para contribuir a un resultado
     - C18 «Acceso comercial» (candidata)
     - :doc:`Modelo de capacidades </analysis/capabilities>`
   * - Requisito
     - Lo que el producto debe lograr o hacer, analizado y con estado
     - BReq-05 (candidato); UC-41 (candidato)
     - Catálogos de requisitos
   * - Mecanismo de cumplimiento
     - Forma concreta de satisfacer la obligación en un canal
     - Prueba ligada a suscripción (Google Play); compra integrada de precio cero (App Store); prueba de Partner Center (Microsoft Store); ninguno seleccionado
     - §6; Arquitectura y diseño técnico (D-27)
   * - Implementación
     - Código que realiza el mecanismo
     - Ninguna; no autorizada
     - —

.. _business-business-model-and-case-43-alternativas:

4.3 Análisis de alternativas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Las alternativas de cada cuestión están en el :ref:`análisis, §17.9 <requirements-requirements-analysis-179-decisiones-comerciales-y-de-ia-pendientes>` y en §7 de este documento; no se repiten. Esta tabla añade lo que la 1.4.0 (§52) pide y aquel análisis no recoge: la necesidad, el valor potencial y los riesgos. **No se elige ninguna alternativa**: la semejanza con otro producto no es un criterio.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Decisión
     - Necesidad
     - Consecuencias de las opciones
     - Restricciones
     - Valor potencial
     - Riesgos
     - Estado
   * - D-25
     - NEED-09 sin comprometer NEED-02 (preservación)
     - Medir en la aplicación es la única forma documentada con pago único y en la distribución directa (§6), y exige conservar el inicio en el equipo; medir en el canal solo existe asociado a una suscripción (Google Play) o a una compra de precio cero (App Store)
     - BR-54; sin cuentas ni identificadores persistentes seleccionados
     - Periodo inicial coherente entre plataformas
     - R-40; reinstalaciones que reinician o pierden el periodo
     - Pendiente
   * - D-26
     - NEED-09
     - Pago único: adquisición duradera, sin prueba de canal en Google Play; suscripción: prueba de canal disponible, relación recurrente con el Usuario
     - Directriz 3.1.1 de la App Store; políticas de Google Play (§6)
     - Ingresos en los segmentos móviles (OBJ-04)
     - R-34, R-40; tasa de adquisición desconocida (§5)
     - Pendiente
   * - D-27
     - NEED-08, NEED-09
     - Cualquier continuidad de Windows debe ser compatible con la distribución actual como código abierto (U-05); el canal elegido fija el mecanismo disponible
     - Windows nunca muestra publicidad (§3, decisión aprobada)
     - Alcance en Windows sin anuncios
     - R-13 (firma), R-34; condición comercial inaplicable en un canal (U-05)
     - Pendiente
   * - D-28
     - NEED-05, NEED-07
     - Local incluida: sin coste de inferencia para el producto, depende del equipo (U-04); remota: coste por uso (§5) y datos fuera del equipo; proveedor del Usuario: sin coste para el producto, requiere secretos del Usuario
     - Privacidad (BR-49); licencias de modelos (R-37); clonación de voz fuera del dominio
     - Información derivada como diferenciación (OPP-04)
     - R-37 a R-39, R-42; demanda no validada (U-02)
     - Pendiente

.. _business-business-model-and-case-5-variables-financieras:

5. Variables financieras
------------------------

Solo variables, sin importes inventados. Cada una se mide o se fija cuando se decida.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Variable
     - Fuente
     - Depende de
   * - Comisión del canal sobre cada venta
     - Términos de cada tienda
     - D-26, D-27
   * - Cuota de cuenta de desarrollador por canal
     - Términos de cada tienda
     - D-27
   * - Coste de firma de código en Windows
     - Proveedor elegido
     - Distribución directa
   * - Ingreso por anuncio mostrado
     - Red de anuncios elegida (no elegida)
     - D-26
   * - Tasa de adquisición del modo sin anuncios
     - Medición posterior
     - D-26
   * - Coste por minuto de audio o por carácter de inferencia remota
     - Proveedor elegido
     - D-28
   * - Coste de distribución de modelos locales (almacenamiento y transferencia)
     - Alojamiento elegido
     - D-28
   * - Coste de soporte por plataforma
     - Medición posterior
     - D-27

No hay presupuesto aprobado; por eso «Develop Budget» y «Monitor and Control Finances» no aplican todavía (:ref:`gobierno, §4.4 <project-management-governance-44-finanzas>`).

.. _business-business-model-and-case-6-mecanismos-de-cada-canal-documentacion-oficial:

6. Mecanismos de cada canal (documentación oficial)
---------------------------------------------------

Hechos documentales consultados el 2026-11-26; no se probaron. No sustituyen la revisión de cada política al publicar (SUP-C12).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Canal
     - Periodo de prueba
     - Adquisición
     - Consecuencia para el producto
   * - Google Play
     - Las ofertas de suscripción pueden tener una fase de prueba gratuita de 3 días a 3 años; Google Play solo devuelve las ofertas para las que el usuario es elegible
     - Productos de pago único (antes «in-app products») o suscripciones; un beneficio único no puede presentarse como suscripción; la oferta debe indicar la duración de la prueba y cómo cancelarla
     - Un periodo de 15 días medido por la tienda solo existe asociado a una suscripción; con pago único, el periodo lo mide la aplicación (D-25, D-26)
   * - App Store
     - Las suscripciones con renovación automática admiten prueba gratuita; las aplicaciones sin suscripción pueden ofrecer una prueba por tiempo con una compra integrada no consumible de precio cero llamada «XX-day Trial»
     - Desbloquear funciones exige compra integrada (directriz 3.1.1)
     - El modo sin anuncios adquirido en iOS es una compra integrada; el periodo de 15 días tiene dos formas documentadas (D-25, D-26)
   * - Microsoft Store
     - La aplicación puede configurarse como prueba gratuita en Partner Center y limitar funciones o mostrar elementos durante la prueba (``Windows.Services.Store``)
     - Compras integradas con la API de la tienda o una API de terceros segura (política 10.8)
     - Solo aplica si se publica en la tienda; Windows no muestra anuncios en ningún caso
   * - Distribución directa en Windows
     - El canal no ofrece mecanismo
     - El canal no ofrece mecanismo
     - El mecanismo está pendiente (D-25, D-27); servidores de licencias, cuentas o identificadores de dispositivo no se seleccionan sin una decisión sustentada

**Referencias de implementación consultadas:** ninguna referencia de código abierto revisada implementa periodo de prueba ni compra (Seal, YTDLnis, NewPipe, Parabolic, VidBee, Electrum, Electron Cash; VoiceStudio declara en ``model_licenses.py`` que no implica derecho comercial). Los dos APK de GreenTuber disponibles están firmados por ``TRUMods``, no por el desarrollador. Contienen una actividad VIP, Google Play Billing y SDK de anuncios, y sus cadenas presentan un modo «VIP» sin anuncios que se obtiene comprando, con código de invitación, invitando a amigos o viendo anuncios. Que esa capa sea del desarrollador o de quien firmó los APK no se puede determinar sin la versión de Google Play (:ref:`análisis, §16.5 <requirements-requirements-analysis-165-mecanismos-comerciales>`). No se documenta cómo eludir la comprobación de pago.

**Fuentes:**

- Google Play Console Help, *Understanding subscriptions* (answer 12154973) y *Subscriptions policy* (answer 9900533); *One-time products* (answer 16431770).
- Apple, *App Review Guidelines*, 3.1.1 *In-App Purchase*.
- Microsoft, *Microsoft Store Policies*, 10.8 *Financial Transactions*; *In-app purchases and trials* (``Windows.Services.Store``).

7. Alternativas de coste de la IA
---------------------------------

Alternativas, no decisiones (D-28). Ninguna es universal: un mismo producto puede ofrecer varias.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Alternativa
     - Quién paga la inferencia
     - Sin conexión
     - Datos fuera del equipo
     - Derecho de uso
     - Evidencia
   * - Local incluida
     - Nadie más (recursos del User)
     - Sí
     - No
     - Ninguno
     - VoiceStudio: motores locales y descarga de modelos con reanudación
   * - Local adquirida
     - El User, por el modelo o la capacidad
     - Sí, tras adquirirla
     - No
     - Sí (frontera comercial)
     - Edge0: licencia de modelo propia distinta de la del motor
   * - Remota por suscripción
     - El User al producto
     - No
     - Sí
     - Sí
     - Sin evidencia en las referencias
   * - Remota por uso
     - El User al producto, por consumo
     - No
     - Sí
     - Sí
     - Sin evidencia en las referencias
   * - Proveedor configurado por el User
     - El User a su proveedor
     - No
     - Sí, al proveedor elegido
     - No
     - VoiceStudio: traducción con DeepL, Microsoft o un servicio compatible con OpenAI y clave del User
   * - Híbrida
     - Según la operación
     - Parcial
     - Parcial
     - Según la operación
     - VoiceStudio: motores locales y en línea en la misma lista

Las claves de proveedor del User son secretos: se guardan y se representan como cualquier credencial (SUP-SEC01, SUP-SEC07, BR-49).

.. _business-business-model-and-case-8-caso-de-negocio:

8. Caso de negocio
------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
   * - Necesidad
     - Administrar obtenciones multimedia de forma persistente y recuperable en Windows primero, con evolución a Android e iOS y al procesamiento con IA
   * - Opciones
     - \(a) Solo distribución directa en Windows sin ingresos; (b) modelo aprobado de §3 con canales de tienda en móviles; (c) además, capacidades de IA adquiridas o remotas
   * - Beneficios esperados
     - Cualitativos: alcance en móviles, sostenibilidad por ingresos en móviles; no hay cifras
   * - Costes
     - Variables de §5; ningún importe
   * - Riesgos
     - R-34 a R-41 (canales, código en tiempo de ejecución, objetivo de API, licencias de modelos, calidad, hardware, mecanismo comercial por canal, privacidad de SDK de anuncios)
   * - Supuestos
     - :ref:`Gobierno, §7.1 <project-management-governance-71-supuestos>`
   * - Recomendación
     - Ninguna todavía: depende de D-25 a D-28. El modelo de §3 ya está aprobado como orientación
