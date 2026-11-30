.. _project-management-risk-list:

================
Lista de riesgos
================

:Versión: 2.5 (2026-11-30; instrucción ehangor 1.4.3: R-59 a R-62, riesgos del desarrollo mediante agentes que el :ref:`gobierno, §10 <project-management-governance-development-approach>` enumeraba como propuesta, integrados desde las propuestas de ``methodological-reconciliation``). 2.4 (2026-11-29; instrucción ehangor 1.4.2: R-54 a R-58 nuevos y R-33, R-37 a R-39, R-42, R-43, R-45 a R-47, R-49 a R-51 y R-53 ampliados desde las investigaciones de Off Grid AI, SmolChat-Android, residencia, adquisición, ejecución entre dispositivos, recuperación, reproducción, voz y cualificación; las ampliaciones conservan el texto anterior y añaden la evidencia de la 1.4.2 al final). 2.3 (2026-11-29; instrucción ehangor 1.4.1: R-43 a R-53 desde los riesgos candidatos del §119 y las investigaciones de inferencia, reproducción y aplicaciones de IA; los números provisionales del §119 no se usan porque chocan con los vigentes). 2.2 (2026-11-27; ehangor 1.0.0: R-03 y R-12 actualizados y R-08 y R-09 cerrados en ehangor por ADR-0038). 2.1 (instrucción 2.7.0, 2026-11-26: R-42). 2.0 (IA y modelo comercial, instrucción 2.6.0, 2026-11-26: R-37 a R-41). 1.9 (descubrimiento funcional y condiciones de distribución, instrucción 2.5.0, 2026-11-26: R-34 a R-36; R-31 y R-33 distinguen la evidencia documental). 1.8 (cierre de Analysis and Design: arquitectura de ejecución, 2026-11-26). 1.7: Analysis and Design multiplataforma. 1.6: alcance aceptado y resolución de decisiones
:Fecha: 2026-11-26
:Revisión: al cerrar cada iteración

Exposición = probabilidad × impacto (1 bajo, 2 medio, 3 alto). Las iteraciones de Elaboración se ordenan para neutralizar primero los riesgos de mayor exposición.

**Estados:** *Abierto*; *Mitigado (Linux)*: la mitigación está implementada y probada en el entorno de desarrollo, pero el riesgo depende de Windows y **no se cierra** sin la campaña T42; *Mitigado*: neutralizado con evidencia en la plataforma objetivo; *Cerrado*: corregido y sin dependencia de Windows. Ningún riesgo que dependa de Windows se cierra con evidencia de Linux.

**Clasificación** (instrucción 2.2.0; complementa el estado):

- **riesgo identificado**;
- **riesgo con tratamiento propuesto:** hay una alternativa recomendada, sin implementar;
- **mitigado:** implementado y con evidencia;
- **verificado:** con evidencia en Windows;
- **defecto:** un escenario vigente se comporta mal;
- **divergencia:** el comportamiento contradice el reparto documentado o una resolución aprobada;
- **restricción.**

Un riesgo no se elimina porque exista una solución documentada; un defecto no se corrige con un cambio documental.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Riesgo
     - Clasificación
     - Escenario
     - Criterio de regresión o de cierre
   * - R-14
     - Mitigado (Linux)
     - UC-03 A7, UC-06 A7 y A8
     - Pruebas ``windows`` del paso 11 de la campaña; con N resultados, R-30
   * - R-24
     - **Divergencia**
     - UC-03 A15
     - Experimento ``retries`` convertido en prueba de contrato: dos 503 seguidos y el job se completa; con más fallos que reintentos, ``NETWORK`` con «Giving up after»
   * - R-25
     - **Defecto**
     - UC-06 A4
     - Con el sitio inaccesible, un job con todos sus resultados publicados y verificados termina ``COMPLETED`` sin peticiones; uno truncado no
   * - R-26
     - Riesgo con tratamiento propuesto (D-10, BR-24)
     - UC-03 E1
     - Un directo programado no ocupa un worker; uno activo respeta la duración máxima
   * - R-27
     - Riesgo identificado; tratamiento propuesto (BR-34, BR-35, SUP-SEC01)
     - UC-19
     - Prueba con valores trampa en todas las salidas
   * - R-28
     - **Defecto**
     - UC-03 A2
     - Los cinco caminos del catálogo de condiciones (§3.2) terminan con la condición de almacenamiento correcta
   * - R-29
     - Riesgo; **abierto** con disposición del Responsable (2.3.0): necesidad funcional conservada, distribución universal de codificadores no aprobada
     - UC-03 A19, UC-02 A14
     - Cualificación técnica y jurídica por plataforma: licencia de FFmpeg y de cada librería, capacidad de codificar y de decodificar, codificadores del sistema, distribución en Windows, Android e iOS
   * - R-30
     - Riesgo con tratamiento propuesto (D-15, BR-31, ADR-0033)
     - UC-03 A16 y A17, UC-24
     - Todo archivo escrito por un job tiene su reclamación
   * - R-31
     - Riesgo identificado
     - UC-03, UC-04, UC-15, UC-21, UC-24, UC-26 en iOS
     - Experimentos de §15 de la :ref:`Parte 3 <architecture-03-target-architecture-and-evolution-15-limitaciones-y-cualificaciones-pendientes>`: un proveedor de retos de JavaScript en proceso y una unión sin ejecutable
   * - R-32
     - Riesgo con tratamiento propuesto (ADR-0032, A-1 a A-3)
     - Todas las interfaces futuras
     - Reglas AR-03 y AR-05 activas; AAC-02 y AAC-03
   * - R-33
     - Riesgo identificado
     - UC-05, UC-06, UC-03 en Android e iOS
     - Suite compartida del contrato de ejecución con el ejecutor móvil; la garantía menor documentada (§16.11 de la Parte 3). 1.4.2: un contexto nativo solo se libera sin operaciones en curso; cancelar un job no termina la operación nativa
   * - R-34
     - Riesgo identificado (instrucción 2.5.0); condición de distribución, no regla del producto
     - Distribución en tiendas de todos los casos de uso que descargan
     - Cualificación por canal: disposición oficial vigente, ficha que describe con transparencia las capacidades y decisión del Responsable sobre los canales
   * - R-35
     - Riesgo identificado (instrucción 2.5.0); condición de distribución
     - UC-27 y UC-32 en Google Play y en la App Store
     - Tabla por canal de cómo se actualizan las dependencias y la aplicación, contrastada con la disposición oficial
   * - R-36
     - Riesgo identificado (instrucción 2.5.0); restricción técnica del canal
     - Paquete Android con bibliotecas nativas (CPython, ffmpeg, runtime de JavaScript)
     - SUP-C13: comprobación de target API y alineación de 16 KB del paquete
   * - R-37
     - Riesgo identificado (instrucción 2.6.0)
     - UC-33 a UC-39
     - Licencia de cada modelo registrada y aceptada antes de instalar (UC-39); motor y modelo con licencias separadas (diseño, §18.5). 1.4.2: licencia por modelo concreto, no por familia ni por redistribuidor
   * - R-38
     - Riesgo identificado (instrucción 2.6.0)
     - UC-33 a UC-38
     - Procedencia de cada resultado derivado (modelo, versión, parámetros); presentarlo como generado, sin afirmar exactitud; revisión y corrección por el User (UC-34 A4, UC-38 A1). 1.4.2: registrar el modelo efectivo cuando hay sustitución; ninguna métrica automática como veredicto único
   * - R-39
     - Riesgo identificado (instrucción 2.6.0)
     - UC-33, UC-37, UC-38
     - Admisión por dimensiones de recursos (diseño, §18.4); medición en el hardware objetivo, no estimación. 1.4.2: comprobar la corrección de la salida en cada acelerador y la ISA efectiva de los *kernels*
   * - R-40
     - Riesgo identificado (instrucción 2.6.0); condición de distribución
     - UC-41; periodo inicial
     - Adaptador por canal fuera del núcleo (BR-54); D-25 a D-27 antes de diseñarlo
   * - R-41
     - Riesgo identificado (instrucción 2.6.0)
     - UC-41 en Android e iOS
     - Documentar el tratamiento de datos del SDK frente a BR-49 antes de elegirlo; aislarlo en el adaptador de la interfaz móvil (diseño, §18.7)
   * - R-42
     - Riesgo identificado (instrucción 2.7.0)
     - UC-33 a UC-38
     - Distinguir especificación, ejecución, integridad y reutilización (BR-55); pruebas con motores simulados deterministas y criterios de compatibilidad, no de igualdad binaria. 1.4.2: registrar el *backend* efectivo y la identidad completa del codificador de cada vector
   * - R-43
     - Riesgo identificado (instrucción 1.4.1)
     - UC-33 a UC-38 en dispositivo
     - Medir rendimiento sostenido en la cualificación (análisis de cualificación); no fijar umbrales sin evidencia
   * - R-44
     - Riesgo identificado (instrucción 1.4.1)
     - UC-33 a UC-38 en móviles
     - Medir consumo en la cualificación; diferir o delegar en un equipo vinculado como alternativa de admisión de recursos
   * - R-45
     - Riesgo identificado (instrucción 1.4.1)
     - UC-33 a UC-35
     - Segmentación semántica con contexto controlado (análisis de inferencia, §13); identidad de segmentos conservada. 1.4.2: segmentación explícita de la transcripción de archivos y control de su cobertura temporal
   * - R-46
     - Riesgo identificado (instrucción 1.4.1)
     - UC-33 a UC-39
     - Contratos de capacidad independientes del runtime (principio candidato «independencia respecto de un runtime específico», :doc:`análisis estratégico </business/strategy-analysis>`, §8); cualificar al menos dos combinaciones cuando exista alternativa
   * - R-47
     - Riesgo identificado (instrucción 1.4.1)
     - UC-37, UC-38
     - Traducción adaptada a duración como resultado distinto de la traducción escrita; métrica de duración en la cualificación del doblaje
   * - R-48
     - Riesgo identificado (instrucción 1.4.1)
     - C16, C19
     - Modalidades sin inferencia y resultado importado (análisis de inferencia, §2.2 y §10.3); perfil de consumo y estudio sin modelos
   * - R-49
     - Riesgo identificado (instrucción 1.4.1)
     - Ejecución en equipo vinculado o proveedor
     - El Usuario conoce dónde se procesa y qué sale del dispositivo (BR-49); vinculación y autorización explícitas; ningún protocolo antes de su decisión
   * - R-50
     - Riesgo identificado (instrucción 1.4.1)
     - UC-39; distribución de runtimes
     - Verificar procedencia, licencia e integridad como para la build multimedia, sin extender ADR-0039 automáticamente
   * - R-51
     - Riesgo identificado (instrucción 1.4.1)
     - UC-36; exportación
     - Elegir contenedor por finalidad; advertir de la conversión; nunca modificar el original (BR-52, BR-53)
   * - R-52
     - Riesgo identificado (instrucción 1.4.1)
     - UC-38; operaciones multimedia
     - Mantener LGPL o decidir expresamente la licencia de distribución (ADR-0007, ADR-0018); alternativas sin GPL por operación
   * - R-53
     - Riesgo identificado (instrucción 1.4.1)
     - UC-39
     - Verificación SHA-256 contra una revisión fijada, como la obtención verificada existente; INSTALLED no equivale a VERIFIED ni a QUALIFIED. 1.4.2: SHA-256 siempre, no solo ante tamaño discrepante; disponibilidad solo con todos los miembros obligatorios verificados
   * - R-54
     - Riesgo identificado (instrucción 1.4.2)
     - Ejecución en equipo vinculado, servicio local de procesamiento o control de un reproductor externo
     - Ningún servicio escuchando por omisión; si existe, enlazado al mínimo de interfaces, solo el tiempo necesario, con autenticación de cada solicitud y sin CORS abierto; el Usuario ve dónde se expone (BR-49, R-49)
   * - R-55
     - Riesgo identificado (instrucción 1.4.2)
     - UC-33 a UC-38 con inferencia local, sobre todo en móviles
     - Toda carga y liberación de un contexto pasa por la misma contabilidad; medir la memoria tras liberar, no solo estimar
   * - R-56
     - Riesgo identificado (instrucción 1.4.2)
     - Cualificación de recursos (SUP-P10); admisión por memoria
     - Definir cada métrica de memoria por plataforma (proceso o sistema, física o disponible) y registrar la definición con el valor
   * - R-57
     - Riesgo identificado (instrucción 1.4.2)
     - C19 (reproducción integrada), NEED-13
     - Evaluar el contrato de reproducción contra la versión estable de cada plataforma, no contra la rama en desarrollo
   * - R-58
     - Riesgo identificado (instrucción 1.4.2)
     - Cualificación de UC-33 a UC-38 (D141-06, D141-07)
     - Registrar licencia y estado de cada corpus; preferir CC BY, CC0 o Apache-2.0 para cualificar; corpus propio con condiciones
   * - R-59
     - Riesgo identificado (instrucción 1.4.3)
     - Desarrollo mediante agentes: afirmaciones de un agente en hallazgos, propuestas o autoridades
     - Niveles de evidencia y prohibición de presentar deducciones como hechos (``.agents/context/common.md``, §2 y §8); verificación independiente de la entrega (:doc:`coordinación de agentes </project-management/agent-coordination>`, §8)
   * - R-60
     - Riesgo identificado (instrucción 1.4.3)
     - Desarrollo mediante agentes: varios frentes paralelos sobre la misma autoridad
     - Propietario único por autoridad y propuestas textuales para lo ajeno (coordinación de agentes, §5); ``write_scope`` sin solape por prefijo de ruta al asignar (``.agents/context/assignment-template.md``)
   * - R-61
     - Riesgo identificado (instrucción 1.4.3)
     - Desarrollo mediante agentes: interrupción, agotamiento de presupuesto o compactación de contexto
     - Persistencia progresiva por hito y frontera recuperable (coordinación de agentes, §7; ``common.md``, §6)
   * - R-62
     - Riesgo identificado (instrucción 1.4.3)
     - Desarrollo mediante agentes: verificadores y comprobaciones del repositorio y de las actividades
     - Evidencia discriminante: un verificador nuevo distingue configuración válida de inválida, no solo la existencia de archivos (``common.md``, §7)

**Tratamiento en el** :doc:`plan de E3 </project-management/iteration-plan-e3>`\ **:**

- R-24 y R-28 → U1;
- R-14 y R-30 → U3;
- R-25 → U5;
- R-26 → U8;
- R-27 → U4 y U6;
- R-29 → U9;
- R-32 → U2 y U4.

R-31 y R-33 son posteriores a E3. Ningún riesgo se mitiga con un cambio documental: su criterio de regresión se cumple en la unidad que lo implementa.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - ID
     - Riesgo
     - Prob.
     - Impacto
     - Exposición
     - Mitigación
     - Iteración
     - Estado
   * - R-01
     - El pool de procesos con *spawn* no funciona como se diseñó (arranque, colas, reciclado, guard de ``__main__``)
     - 2
     - 3
     - **6**
     - Pruebas con ``get_context("spawn")`` en cualquier sistema; colas de salida por worker, para que un worker caído no bloquee a los demás (T20); ejecución real en Windows
     - E1
     - Mitigado (E1: pool y caída de worker probados en Windows)
   * - R-02
     - ffmpeg o deno consumen más memoria de la aceptable en un equipo modesto
     - 2
     - 3
     - **6**
     - Medir RSS máxima en Windows; fijar SUP-P04
     - E2
     - Abierto (medición trasladada desde E1)
   * - R-03
     - Los binarios de la build de ffmpeg no arrancan o no se resuelven bien desde su carpeta (DLL, rutas); en ehangor, la build gestionada de ``<datos del usuario>/ehangor/ffmpeg/<build>/`` (:doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`, :doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`)
     - 2
     - 3
     - **6**
     - Prueba ``windows`` de arranque; verificación de ADR-0006
     - E1
     - Mitigado (E1: pruebas ``windows`` y unión real con la build incluida)
   * - R-04
     - El Job Object no termina todo el árbol de procesos y quedan ffmpeg o deno huérfanos
     - 2
     - 3
     - **6**
     - ``WindowsProcessTreeTerminator`` mínimo con prueba ``windows`` sobre hijos y nietos
     - E2
     - Mitigado (Linux): D1 aceptada e implementada (T34, T35; :doc:`ADR-0029 </architecture/decisions/adr-0029-process-tree-termination-on-windows>`); en Linux, grupos de procesos con prueba de hijos y nietos. El Job Object solo tiene pruebas ``windows`` no ejecutadas: abierto hasta T42, pasos 3, 4, 6 y 8
   * - R-05
     - La reanudación falla porque la plantilla o el formato no coinciden con el primer intento
     - 2
     - 2
     - 4
     - ``selected_format_id`` guardado; plantilla determinista; prueba de interrupción y reanudación
     - E2
     - Mitigado (Linux): reanudación, reintento de formato e interrupción real automatizados (T32, T35, :ref:`plan de E2, §5.1 <project-management-iteration-plan-e2-51-criterio-obligatorio-de-integracion-entre-los-slices-b-y-c>`); falta la interrupción real en Windows (T42, pasos 3 y 8)
   * - R-06
     - ``process=False`` no itera las playlists de forma perezosa y la memoria crece con su tamaño
     - 2
     - 3
     - **6**
     - Prueba con un canal grande (marcador ``network``)
     - E2
     - Abierto: la iteración perezosa está probada con un servidor local; las 3 pruebas ``network`` no se pudieron ejecutar en el entorno de desarrollo (el proxy rechaza YouTube, 2026-11-26) y quedan para T42 (pasos 3 y 13)
   * - R-07
     - Un cambio de YouTube rompe la versión fijada de yt-dlp durante el desarrollo
     - 2
     - 2
     - 4
     - Pruebas sin red (servidor HTTP local); :doc:`procedimiento de actualización </engineering/yt-dlp-update-procedure>` (SUP-S01); prueba ``network`` de retos de JavaScript
     - Continuo
     - Abierto (riesgo continuo): se materializó en T42-D3 (2026-11-25) y se corrigió con la actualización a 2026.11.23, confirmada en Windows el mismo día
   * - R-08
     - La cuota de Git LFS (10 GiB/mes en GitHub Free; ~151 MiB por clon) se agota
     - 1
     - 2
     - 2
     - Sin CI; vigilar el consumo; revisar ADR-0005 si el proyecto crece
     - Transición
     - Cerrado en ehangor: los binarios no se versionan ni usan Git LFS (:doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`); el riesgo sigue en el predecesor
   * - R-09
     - Una versión futura de ffmpeg supera 100 MiB en un archivo (``avcodec`` mide hoy 89,7 MiB)
     - 1
     - 1
     - 1
     - Los binarios no se versionan en ehangor (:doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`); el límite de GitHub ya no aplica
     - Construcción
     - Cerrado en ehangor
   * - R-10
     - El antivirus bloquea archivos ``.part`` o rutas largas superan 260 caracteres
     - 2
     - 2
     - 4
     - ``file_access_retries``, ``trim_file_name``, reglas con ``PureWindowsPath``; reclamaciones de nombre con hash de longitud fija (ADR-0030); verificación manual en Windows
     - E2
     - Abierto (prueba ``windows`` de ruta larga y archivo abierto preparada, no ejecutada; T42, paso 11)
   * - R-11
     - Los errores específicos de Windows se detectan tarde (las pruebas ``windows`` solo se ejecutan al cerrar la iteración)
     - 2
     - 2
     - 4
     - Adaptadores de Windows mínimos; iteraciones cortas
     - Continuo
     - Abierto
   * - R-12
     - Incumplimiento de la LGPL de ffmpeg (el material de referencia, antes ``doc/reference/``, quedó resuelto en :doc:`ADR-0025 </architecture/decisions/adr-0025-reference-material-distribution>`)
     - 1
     - 2
     - 2
     - Manifiesto ``third_party/ffmpeg/SOURCE.md`` con la licencia y el código fuente; ``LICENSE.txt`` en la build obtenida (:doc:`ADR-0038 </architecture/decisions/adr-0038-ffmpeg-outside-the-repository>`)
     - E1
     - Mitigado (E1: ``LICENSE.txt`` y ``SOURCE.md``; en ehangor, manifiesto y licencia verificada por SHA-256). La adecuación comercial de la build no está cualificada
   * - R-13
     - Smart App Control impide ejecutar el proyecto: uv, la build de ffmpeg y otros binarios no están firmados (detectado en T19)
     - 2
     - 3
     - **6**
     - Precondición documentada en UC-01 (:doc:`ADR-0026 </architecture/decisions/adr-0026-smart-app-control-precondition>`); evaluar firma de código o un instalador firmado al planificar la distribución
     - Transición
     - Abierto
   * - R-14
     - Dos jobs distintos comparten nombre de archivo (título largo recortado por ``max_filename_length`` que pierde el ``[id]``, plantilla sin ``%(id)s``, mismo id en dos extractores): la limpieza de uno borraba parciales del otro, y el segundo quedaba ``COMPLETED`` con el archivo final del primero (detectado en T32)
     - 1
     - 2
     - 2
     - T44: carpeta de parciales por job (``paths.temp``, id ``AUTOINCREMENT``) e índice único ``unique_output_path`` (:ref:`ADR-0010, seguimiento de T44 <architecture-decisions-adr-0010-sqlite-persistent-queue-seguimiento-de-t44-propiedad-de-los-archivos-de-cada-job-2026-11-25>`)
     - E2
     - Mitigado (Linux): T44 y, tras la auditoría T49, reclamación del nombre final antes de descargar (:doc:`ADR-0030 </architecture/decisions/adr-0030-final-file-ownership-claims>`): ningún job modifica ni toma como suyo un archivo ajeno; un archivo reclamado por varios jobs de E1 queda sin dueño y se conserva (migración 0004, T50); un id reutilizado tras restaurar una copia de la base de datos no hereda reclamaciones ni parciales (owner token, T50). Restricciones explícitas en ADR-0030. Validación en Windows: T42, paso 11
   * - R-15
     - Las pruebas escriben en el estado, las descargas o la configuración reales del usuario (ocurrió en T45 y T46: jobs y una carpeta de playlist creados en la cola real)
     - 2
     - 3
     - **6**
     - Aislamiento autouse para todas las pruebas y huella antes y después de cada sesión (tamaño, fecha y SHA-256) que hace fallar la sesión si cambia un archivo real; ``config.toml`` en la raíz detiene la sesión
     - E2
     - Cerrado en el entorno de desarrollo (T49). En Windows la misma protección se ejecutará por primera vez en T42; hasta entonces no hay evidencia allí
   * - R-16
     - Una migración fallida deja la base de datos a medio migrar o retenida, o una base de E1 no se puede migrar
     - 1
     - 3
     - 3
     - Rollback y cierre de la conexión; error sin traza; la 0003 puede aplicarse a bases de E1 con archivos reclamados varias veces y la 0004 no declara dueño a ninguno
     - E2
     - Cerrado (T49, T50; pruebas con bases de versión 1, 2 y 3)
   * - R-17
     - Un ``Ctrl+C`` repetido corta el apagado inmediato y deja workers vivos o una traza
     - 2
     - 2
     - 4
     - Tras el segundo ``Ctrl+C``, los siguientes se ignoran hasta que ``run`` sale; el apagado ordenado interrumpido pasa a terminar los árboles
     - E2
     - Mitigado (Linux, ``SIGINT`` real); en Windows ``Ctrl+C`` es un evento de consola: T42, paso 7
   * - R-18
     - Reclamaciones huérfanas bloquean un nombre final (terminación forzada sin soltarla, job purgado)
     - 1
     - 1
     - 1
     - ``retry`` reutiliza la reclamación del mismo job; ``purge`` suelta las de jobs que ya no existen
     - E2
     - Cerrado (T49)
   * - R-20
     - El sitio restringe la sesión de invitado (antibots, captcha, límite de peticiones) y la cola entera queda ``FAILED``; o YouTube exige PO Token a los clientes por defecto de yt-dlp
     - 3
     - 3
     - **9**
     - Ritmo de peticiones y preservación de los jobs (UC-11, ADR-0031); sin PO Tokens ni evasión; vigilar los clientes por defecto al actualizar yt-dlp (SUP-S01; actualización por el User: D-8)
     - E3
     - **Abierto:** ocurrió en la campaña T42 (paso 5.7); UC-11 propuesto
   * - R-21
     - Un corte de conectividad marca ``FAILED`` todos los jobs pendientes en segundos y obliga a reintentar a mano
     - 3
     - 2
     - **6**
     - Preservar los jobs ante la condición (UC-11 A2, ADR-0031)
     - E3
     - **Abierto:** ocurrió en la campaña T42 (paso 5.2); UC-11 propuesto
   * - R-22
     - Un fallo de almacenamiento marca ``FAILED`` todos los jobs pendientes de la unidad; o una comprobación previa de espacio da una falsa seguridad
     - 2
     - 2
     - 4
     - Tratar cada condición por su naturaleza, con prevención y reacción (UC-17)
     - E3
     - **Abierto:** UC-17 propuesto; el espacio necesario por job necesita una medición (SUP-P07)
   * - R-28
     - yt-dlp pierde o esconde el ``OSError`` original (reintentos de acceso agotados, ``UnavailableVideoError``, ffmpeg): el fallo queda ``UNKNOWN`` o ``POSTPROCESSING`` y el User no sabe que el problema es el almacenamiento
     - 3
     - 2
     - **6**
     - Recorrer toda la cadena de causas y los textos con pruebas de contrato (BR-25)
     - E3
     - **Defecto** de UC-03 A2. **Abierto:** divergencia comprobada con yt-dlp 2026.11.23 (:ref:`catálogo, §3.2 <requirements-failure-conditions-32-como-llega-la-informacion-la-cadena-de-causas>`)
   * - R-24
     - La librería de yt-dlp recibe 0 reintentos HTTP y 0 de fragmentos (la línea de comandos usa 10 y 10): un fallo transitorio hace fallar el job a la primera
     - 3
     - 2
     - **6**
     - Pasar los valores de la línea de comandos (BR-07, SUP-R11)
     - E3
     - **Divergencia** (UC-03 A15). **Abierto:** divergencia confirmada en el código de yt-dlp 2026.11.23 y en la campaña T42 (job 11)
   * - R-25
     - La recuperación de un job interrumpido tras escribir su archivo final vuelve a consultar al sitio: con el sitio restringido, el job falla aunque el archivo esté completo
     - 2
     - 2
     - 4
     - Completar con evidencia local (UC-06 A11, BR-23, D-9)
     - E3
     - **Defecto** de UC-06 A4. **Abierto:** ocurrió en la campaña T42 (cola 5.7-r2)
   * - R-26
     - Una transmisión en directo ocupa un worker sin límite
     - 2
     - 2
     - 4
     - Regla para los directos (BR-24, D-10)
     - E3
     - **Abierto:** sin regla
   * - R-27
     - Si se adoptan cookies o un proxy con contraseña (D-1, D-7), una credencial aparece en el log, en ``diagnose`` o en la evidencia
     - 1
     - 3
     - 3
     - Limpieza de datos sensibles con pruebas de valores trampa (SUP-SEC01)
     - E3
     - **Condicionado** a D-1 y D-7
   * - R-29
     - Recodificar a H.264 o HEVC con los codificadores de la build incluida (``libopenh264``, ``libkvazaar``) puede requerir licencias de patentes que el proyecto no tiene; la licencia de patentes de OpenH264 cubre los binarios que distribuye Cisco, no los compilados desde el código
     - 2
     - 3
     - **6**
     - No distribuir codificadores de esos códecs sin cualificación técnica y jurídica; preferir el remux y la conversión de audio; ofrecer recodificar solo si la capacidad está disponible y permitida (diseño, Parte 3, §8.7). La necesidad funcional se conserva y la distribución LGPL vigente no cambia (disposición 2.3.0). No se emiten conclusiones legales
     - E3 (U9)
     - **Abierto**
   * - R-30
     - Implementar los resultados complementarios o múltiples (UC-03 A16 y A17, UC-24) con el contrato actual de un archivo por job deja archivos sin reclamación, que otro job o una purga podrían tocar
     - 2
     - 3
     - **6**
     - Decidir D-15 antes de implementar cualquiera de esos escenarios (BR-31)
     - E3
     - **Abierto:** análisis del §13.1
   * - R-31
     - Según la documentación consultada, en iOS no hay subprocesos (evidencia documental, sin experimento propio): los postprocessors de FFmpeg y los retos de JavaScript de yt-dlp usan ``Popen``, y la ejecución en segundo plano no está garantizada. La viabilidad de descargar y unir en iOS no está demostrada
     - 3
     - 3
     - **9**
     - Contratos que no impidan la ejecución local ni la híbrida (ADR-0032); no prometer capacidades no demostradas; experimentos futuros en dispositivo. Evidencia de código (instrucción 2.5.0): YoutubeDL para iOS llama a yt-dlp dentro del proceso, une con una librería de Swift en lugar del postprocessor y no implementa pausa, reanudación ni cancelación (funciones vacías); no demuestra ejecución prolongada ni recuperación, y su README declara que no es apto para la App Store
     - Posterior a E3
     - Abierto
   * - R-32
     - Al añadir interfaces, el ensamblaje del producto (A-1), el transporte del pool (A-2) o las entidades internas (A-3) se duplican o se filtran en cada interfaz, y las reglas divergen
     - 3
     - 3
     - **9**
     - Separar el ensamblaje, el canal de observación y las vistas en E3 (U3); reglas AR-03 y AR-05
     - E3 (U3)
     - Abierto, con tratamiento propuesto
   * - R-33
     - Un ejecutor en hilos, el oficialmente soportado por el Python embebido en Android y el único que ofrece la documentación consultada para iOS (sin experimento propio; otros mecanismos de integración siguen sin cualificar), no puede detener una operación bloqueada (espera al ``socket_timeout``), no termina descendientes y no aísla los fallos nativos (experimentos de :doc:`ejecución </quality/experiments/execution-alternatives>`)
     - 3
     - 2
     - **6**
     - Mantener el pool de procesos en escritorio (ADR-0034); en móvil, cancelación cooperativa con un timeout acotado, ffmpeg y el runtime de JavaScript como procesos terminables donde existan (Android), y la garantía menor documentada. **Ampliado en la 1.4.2:** con una biblioteca nativa integrada, cancelar un job no termina la operación nativa en curso, y liberar un contexto mientras otra operación lo usa produce uso tras liberar (fallos ``SIGSEGV`` documentados por OGAM, que serializa sesión, transcripción y liberación en un carril por servicio; carreras y fugas al cambiar de modelo y al cerrar en SmolChat-Android, SC-LIFE-01, inferido del código; leer metadatos GGUF con tipos inesperados aborta el proceso antes de cualquier validación, SC-GGUF-01): serializar todas las operaciones nativas por contexto, no solo carga y liberación, y aislar o validar la lectura de catálogos. En ehangor la cancelación cooperativa solo se observa en el siguiente evento publicado (``worker_loop.py``, líneas 70 a 88): una operación nativa que no publica solo se detiene terminando el proceso, y en un proceso que no termina por job cancelar no libera el contexto (investigación de inferencia local, §19.5, INF-30, matriz de cobertura de la 1.4.2) (:doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §11; :doc:`SmolChat-Android </knowledge-base/research/smolchat-android-analysis>`, §14 y §16). Un servicio en primer plano no garantiza continuidad: ``dataSync`` y ``mediaProcessing`` tienen 6 h cada 24 h con *target* 35 o superior; otros tipos evitan ese presupuesto, pero no la terminación por memoria ni la revisión de la tienda; un *wake lock* parcial con tope se libera solo y cuenta para los *wake locks* excesivos de Android vitals (:doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`, LD-06, LD-11 y LD-12)
     - Posterior a E3
     - Abierto
   * - R-34
     - Las condiciones de propiedad intelectual de las tiendas pueden impedir o retirar la publicación de un producto que guarda medios de servicios de terceros. **Oficial:** Google Play prohíbe apps que permiten descargar una copia local de contenido protegido sin autorización o que inducen a infringir (política de Propiedad intelectual); la App Store, en la directriz 5.2.3, apps que guardan, convierten o descargan medios de fuentes de terceros sin autorización explícita de esas fuentes. **Mercado:** el Responsable declara que GreenTuber, con descarga, está publicada en Google Play (declaración, no inspección del APK oficial); el README de YoutubeDL para iOS declara que no es apto para la App Store. La presencia o ausencia de una app en una tienda no se usa como prueba de aceptación ni de rechazo
     - Sin cualificar
     - 3
     - Sin cualificar
     - Describir las capacidades con transparencia; no ocultarlas ni renombrarlas; distribución directa como canal ya vigente en Windows (SUP-C07); decisión del Responsable por canal
     - Antes de cualquier publicación en tienda
     - Abierto
   * - R-35
     - Las políticas de canal limitan cómo se actualizan las dependencias y la propia aplicación. **Oficial:** Google Play prohíbe que la app se actualice fuera de Play y que descargue código ejecutable (dex, JAR, ``.so``) de otra fuente, salvo el que corre en una máquina virtual o un intérprete con acceso indirecto a las APIs de Android; la App Store (2.5.2) no permite descargar, instalar ni ejecutar código que introduzca o cambie funcionalidades. No está cualificado si actualizar el paquete Python de yt-dlp en tiempo de ejecución entra en la excepción del intérprete. **Referencias:** Ghost-Downloader-3 actualiza su app de Android con parches verificados por SHA-256 (ADR-0038) y su ADR-0005 borrado ejecutaba binarios descargados mediante ``linker64``, que elude la restricción de ejecución de Android y no se adopta; VoiceStudio declara por canal quién actualiza y si el código de ejecución puede descargarse (``config/distributions.mjs``: en la Mac App Store, solo incluido)
     - Sin cualificar
     - 3
     - Sin cualificar
     - UC-27 y UC-32 con mecanismos por canal (BR-51, SUP-C12); en esos canales, dependencias incluidas en el paquete y actualización por el canal; consulta de la disposición vigente antes de publicar
     - Antes de cualquier publicación en tienda
     - Abierto
   * - R-36
     - Google Play exige target API vigente y bibliotecas nativas compatibles con páginas de 16 KB; una dependencia nativa no recompilada (CPython embebido, ffmpeg, runtime de JavaScript) impediría publicar actualizaciones. **Oficial:** target API 36 para apps nuevas y actualizaciones desde el 31 de agosto de 2026; 16 KB para apps con target API 35 o más, y sin poder publicar actualizaciones que no lo cumplan desde el 1 de febrero de 2027
     - Sin cualificar
     - 2
     - Sin cualificar
     - SUP-C13; elegir dependencias nativas con builds de 16 KB
     - Posterior a E3
     - Abierto
   * - R-37
     - La licencia de un modelo puede prohibir el uso comercial o la redistribución aunque el motor sea libre. **Hecho:** Edge0 publica el motor con Apache-2.0 y los modelos con una licencia propia con contacto comercial; VoiceStudio declara que sus registros de licencia no implican derecho comercial
     - Sin cualificar
     - 3
     - Sin cualificar
     - Registrar y aceptar la licencia por modelo (UC-39); no distribuir pesos sin cualificar su licencia; revisar la evidencia de licencia en la revisión fijada (1.4.1: la conversión GGUF de OmniVoice declaraba Apache-2.0 en la revisión que fija VoiceBlueprintPro y CC-BY-NC-4.0 en la actual; NLLB, Sortformer y Qwen2.5-VL-3B no son de uso comercial libre: análisis de inferencia, INF-03 e INF-04). **Ampliado en la 1.4.2** (:doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, licencias por componente): la licencia varía dentro de una misma familia y revisión (Moonshine ``d8d8fa2``: modelos MIT salvo los no *streaming* que no son de inglés, incluido el español Base, bajo una licencia comunitaria no comercial salvo registro y por debajo de 1 M USD de ingresos); un redistribuidor puede declarar otra licencia que el titular (SmolChat-Android descarga un modelo mandarín Base de un repositorio que declara MIT); hay licencias con umbral de ingresos (LFM Open License v1.0 del modelo que empaqueta OGAM, 10 M USD); y una aplicación MIT puede depender de paquetes AGPL-3.0-only (OGAM). Las restricciones de NLLB, Sortformer v1, OmniVoice y Qwen2.5-VL-3B se corroboran en sus revisiones actuales, pero la restricción es de la revisión, no de la familia: Sortformer *streaming* v2 (``84edd514``) es CC BY 4.0 y una revisión anterior del GGUF de OmniVoice declaraba Apache-2.0: registrar la licencia del archivo concreto, no la de la familia ni la del redistribuidor
     - Antes de aceptar un candidato de IA
     - Abierto
   * - R-38
     - La calidad de una transcripción, traducción, resumen o voz varía por idioma, modelo y audio, y un resultado erróneo puede parecer correcto. **Hecho:** VoiceStudio exige que cada motor demuestre con números el trabajo que ocupa
     - Sin cualificar
     - 2
     - Sin cualificar
     - Procedencia por resultado; revisión y corrección por el User; medición por idioma antes de aceptar un motor. **Ampliado en la 1.4.2:** la sustitución de un modelo por otro puede ocultarse (SmolChat-Android sirve otro modelo que el pedido sin avisar, :doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`, LD-09; OGAM recurre de Qwen3-ASR al Whisper descargado más pequeño con un aviso, sin conservar el modelo usado en el resultado, :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, RES-05, e investigación de voz, :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, SP-02), así que la procedencia debe registrar el modelo efectivo; y la métrica automática puede dar un veredicto favorable indebido (COMET es poco sensible a números y entidades, puntúa salidas vacías o en otro idioma y cambia con la versión y la cuantización, :doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, QF-28): versión, modelo y precisión registrados, nunca como veredicto único, con revisión humana (MQM o ESA)
     - Antes de aceptar un candidato de IA
     - Abierto
   * - R-39
     - La variabilidad del hardware (memoria, GPU, NPU, controladores) puede hacer que una operación funcione en un equipo y falle o sea inutilizable en otro. **Hecho:** Janas mide la configuración más rápida en cada equipo; Edge0 rechaza al cargar un modelo que no cabe; VoiceStudio aísla motores que fallan al liberar la GPU
     - Sin cualificar
     - 3
     - Sin cualificar
     - Admisión por recursos; motores aislados; medición en Windows x64 primero. **Ampliado en la 1.4.2:** (a) un acelerador puede aceptar el modelo y producir salida incorrecta sin error (OGAM declara arquitecturas ilegibles en Hexagon HTP, «gemma-style» según su lista de pruebas manuales, y salida constante de Wan en Hexagon; detectar la NPU y cargar no prueba corrección, :doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, OGP-11 y OGP-14); (b) elegir una biblioteca por extensiones de CPU no garantiza que los *kernels* las usen (las siete variantes de SmolChat-Android solo recompilan el JNI, SC-VAR-01); (c) un resultado de rendimiento está atado a la ISA y a la compilación (``GGML_NATIVE``, QF-22); (d) un worker persistente que cargue un modelo lo conserva entre jobs sin que la cola lo sepa y, con más de un worker, habría una copia por worker (inferencia sobre ``process_worker_pool.py``, investigación de inferencia local, INF-31; :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`): verificar la corrección contra CPU antes de usar un acelerador, registrar la ISA efectiva y medir con la compilación que se distribuirá
     - Antes de aceptar un candidato de IA
     - Abierto
   * - R-40
     - El mecanismo comercial difiere por canal: la prueba gestionada por Google Play va asociada a una suscripción; App Store admite una compra no consumible de precio cero para pruebas; la distribución directa no tiene mecanismo. Un único diseño podría no cumplir todos
     - Sin cualificar
     - 2
     - Sin cualificar
     - Adaptadores por canal (ADR-0036, orientación aceptada en la 2.7.0); decisiones D-25 a D-27
     - Antes de cualquier publicación móvil
     - Abierto
   * - R-41
     - Un SDK de anuncios puede recoger datos del dispositivo incompatibles con el contrato de privacidad (BR-49) o con las condiciones del canal. **Hecho:** los APK de GreenTuber analizados declaran componentes de anuncios y analítica (Yandex, Google Mobile Ads, AppMetrica), observados solo en el manifiesto de versiones modificadas
     - Sin cualificar
     - 3
     - Sin cualificar
     - Documentar el SDK antes de elegirlo; aislarlo en el adaptador; el modo privado no cambia por él
     - Antes de elegir una red de anuncios
     - Abierto
   * - R-42
     - Los modelos generativos, el muestreo, las versiones de runtime, los backends y la precisión pueden dar resultados distintos para la misma petición: una reutilización o una prueba basada en igualdad binaria fallaría o reutilizaría algo incompatible. **Hecho:** BR-55 y el diseño, §18.2, distinguen peticiones equivalentes, resultados idénticos, compatibles y reutilizables
     - Sin cualificar
     - 2
     - Sin cualificar
     - Condiciones de reutilización por operación; pruebas por compatibilidad. **Ampliado en la 1.4.2:** registrar el tipo de operación y el *backend* efectivo, no el pedido, para que una repetición sea comparable (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, OGP-08 y OGP-15); la compatibilidad de un vector depende también de la configuración del codificador y de la revisión de su entrada, y un índice que se vacía al cambiar de codificador degrada la búsqueda hasta reindexar (:doc:`búsqueda y recuperación </knowledge-base/research/search-and-retrieval-analysis>`, SR-03, SR-10 y SR-15). Un codificador por lotes puede devolver los vectores en otro orden que la entrada sin error: confirmado por ejecución en el Model2Vec de Sentence-Embeddings-Android con dos o más hilos (búsqueda y recuperación, §7.3, SR-12)
     - Antes de implementar UC-33
     - Abierto
   * - R-23
     - La validación en Windows depende de traspasos paso a paso y de YouTube: la mitad de la sesión es espera, y un bloqueo detiene pasos que no prueban YouTube
     - 3
     - 2
     - **6**
     - Bloques con comprobación automática, medios locales y resumen de resultados (:doc:`casos de uso de la validación </engineering/validation-use-case-model>`)
     - E3
     - **Abierto:** medido el 2026-11-25 (51 % de espera); VUC-04 a VUC-08 propuestos
   * - R-19
     - Un worker que muere mientras se asocia a su Job Object detiene ``run`` o deja procesos o jobs inconsistentes
     - 1
     - 2
     - 2
     - Hasta 3 intentos de arranque, cada intento fallido terminado y liberado; si todos fallan, apagado inmediato, error con código 1 y jobs ``RUNNING`` recuperables
     - E2
     - Mitigado (Linux, con dobles); el comportamiento nativo es un criterio explícito de T42
   * - R-43
     - Ejecución sostenida de inferencia en móviles y portátiles con limitación térmica: el rendimiento baja durante trabajos largos (§119 n.º 04)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Medir rendimiento sostenido en la cualificación (análisis de cualificación); no fijar umbrales sin evidencia. 1.4.2: corroborado por la evidencia de dispositivo que declara OGAM (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, OGP-22); sin cambio de tratamiento
     - Antes de cualificar procesamiento en dispositivo
     - Abierto
   * - R-44
     - Consumo de batería del procesamiento local en dispositivos móviles (§119 n.º 05)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Medir consumo en la cualificación; diferir o delegar en un equipo vinculado como alternativa de admisión de recursos
     - Antes de cualificar procesamiento en dispositivo
     - Abierto
   * - R-45
     - Contexto insuficiente para transcripciones o traducciones extensas: la caché KV crece con el contexto y la ventana de los modelos limita la coherencia (§119 n.º 06)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Segmentación semántica con contexto controlado (análisis de inferencia, §13); identidad de segmentos conservada. **Ampliado en la 1.4.2** (investigación de voz, :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §3.3, §11 y §13, y su evidencia ``doc/quality/experiments/asr-cpu-comparison.json``, integrada en la rama de investigación de la 1.4.2): Qwen3-ASR en OGAM tiene 4096 tokens de contexto y 1024 de salida sin troceo (cota teórica de unos 4 min por llamada, inferencia); en la campaña ASR en CPU, los transductores *offline* y Moonshine v1 decodificando el archivo entero dieron salida vacía, en otro idioma o en bucle **con código de salida 0**, y su memoria creció con la duración (Parakeet v3: 4,0 GB en 310 s entero frente a 1,1 GB troceado). Tratamiento añadido: la segmentación es una responsabilidad explícita de la transcripción de archivos, con control de cobertura temporal; un código 0 no prueba una transcripción válida. Qwen3-ASR con el contexto de 4096 tokens de OGAM admite un audio de 310 s y trunca la salida a 56 tokens sin error (HTTP 200, ``truncated``): los 1024 tokens de salida son un máximo, no una reserva (:doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, §11.8, SP-13)
     - Antes de diseñar UC-34 y UC-35
     - Abierto
   * - R-46
     - Dependencia de un único runtime para una capacidad (por ejemplo, la generación de voz con un solo runtime C++; cambios de forma de un runtime en su rama principal) (§119 n.º 07)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Contratos de capacidad independientes del runtime (principio candidato «independencia respecto de un runtime específico», :doc:`análisis estratégico </business/strategy-analysis>`, §8); cualificar al menos dos combinaciones cuando exista alternativa. **Ampliado en la 1.4.2:** poseer la copia del motor (submódulo, copia parcheada dentro del *binding*, bifurcación publicada o parche local) tiene el mismo coste de seguimiento de versiones en todas sus formas (:doc:`organización multiplataforma </knowledge-base/research/multiplatform-organization-analysis>`, MP-23: SmolChat-Android, ``llama.rn``, ``@ogai/llama.rn`` de OGAM, PocketPal AI)
     - Antes de elegir runtimes
     - Abierto
   * - R-47
     - Desincronización audiovisual del audio generado: la duración de la voz difiere de la del segmento original (§119 n.º 14)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Traducción adaptada a duración como resultado distinto de la traducción escrita; métrica de duración en la cualificación del doblaje. **Ampliado en la 1.4.2:** al combinar pistas de distintas generaciones de remultiplexación puede aparecer un desfase de un relleno inicial del códec (≈21 ms con AAC a 48 kHz); su percepción no está verificada (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, PB-30)
     - Antes de diseñar UC-38
     - Abierto
   * - R-48
     - Dependencia obligatoria de IA: actividades que no la necesitan (reproducir, seleccionar pistas, importar subtítulos, consultar transcripciones, búsqueda exacta) quedarían condicionadas a instalar modelos (§119 n.º 15)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Modalidades sin inferencia y resultado importado (análisis de inferencia, §2.2 y §10.3); perfil de consumo y estudio sin modelos
     - Antes de diseñar C16 y C19
     - Abierto
   * - R-49
     - Transferencia no autorizada de contenido o resultados al procesar en un equipo vinculado o un proveedor externo (§119 n.º 17)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - El Usuario conoce dónde se procesa y qué sale del dispositivo (BR-49); vinculación y autorización explícitas; ningún protocolo antes de su decisión. **Ampliado en la 1.4.2:** la sincronización o la inferencia remota no conceden propiedad (BR-36) ni sustituyen el destino en silencio (:doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`, §11); la exposición de servicios se trata en R-54
     - Antes de cualquier ejecución fuera del dispositivo
     - Abierto
   * - R-50
     - Procedencia de binarios nativos de terceros que descargan los runtimes (por ejemplo, ONNX Runtime precompilado que obtiene sherpa-onnx; binarios incluidos en Cactus)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Verificar procedencia, licencia e integridad como para la build multimedia, sin extender ADR-0039 automáticamente. **Ampliado en la 1.4.2:** OGAM distribuye 22 bibliotecas Qualcomm QNN y HTP y cinco ``libggml-htp`` sin licencia, versión ni procedencia en su árbol (:doc:`Off Grid AI </knowledge-base/research/off-grid-ai-analysis>`, OGP-13): no son auditables ni redistribuibles con esa evidencia y acoplan la capacidad a un binario no reproducible. En cambio, su aplicación de escritorio fija los binarios de sus motores con SHA-256 por plataforma (OGP-06), un patrón de procedencia verificable
     - Antes de distribuir un runtime
     - Abierto
   * - R-51
     - Subtítulos de texto en MP4: la copia sin recodificar falla y exige convertir a ``mov_text``, con pérdida de estilos; un MKV conserva SRT y WebVTT (experimento sintético del análisis de reproducción). Precisión de la 1.4.2: se pierden color, posiciones y nombre de hablante; la cursiva y la negrita se conservan (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, PB-31)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Elegir contenedor por finalidad; advertir de la conversión; nunca modificar el original (BR-52, BR-53)
     - Antes de diseñar la exportación con varias pistas
     - Abierto
   * - R-52
     - Obligaciones GPL si se activan componentes GPL de FFmpeg (``x264``, ``x265``, ``rubberband``) para doblaje o mezcla; la build gestionada actual es LGPL y no los incluye
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Mantener LGPL o decidir expresamente la licencia de distribución (ADR-0007, ADR-0018); alternativas sin GPL por operación
     - Antes de ampliar las operaciones multimedia
     - Abierto
   * - R-53
     - Modelos descargados verificados solo por tamaño o firma de formato, sin SHA-256 (observado en los modelos GGUF de PocketPal AI, ``DownloadManager.ts``, líneas 76 a 97; los archivos fijados de Phonon TTS sí se verifican con SHA-256, ``phonon/index.ts``, líneas 330 a 337): un archivo corrupto o sustituido podría cargarse
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Verificación SHA-256 contra una revisión fijada, como la obtención verificada existente; INSTALLED no equivale a VERIFIED ni a QUALIFIED. **Ampliado en la 1.4.2** (:doc:`adquisición de modelos </knowledge-base/research/model-artifact-acquisition-analysis>`, MA-04, MA-07 y MA-10): OGAM recibe y persiste el SHA-256 de LFS, pero en Android solo lo calcula si el tamaño final difiere más de un 0,1 % (``WorkerDownload.kt``, líneas 252 a 278), no lo calcula en iOS y no verifica los modelos Whisper (tamaño redondeado con ``skipSizeValidation``); SmolChat-Android descarta el SHA-256 del árbol de Hugging Face y descarga de ``main``. Además, la completitud de un modelo de varios archivos se decide por existencia o tamaño mínimo: un conjunto parcial o con un miembro dañado puede considerarse disponible. Tratamiento: SHA-256 siempre, no solo ante tamaño discrepante; disponibilidad solo con todos los miembros obligatorios verificados (grupo de artefactos). También (investigación de voz, :doc:`procesamiento de voz </knowledge-base/research/speech-processing-analysis>`, SP-03 y SP-07): OGAM descarga los modelos Whisper de ``resolve/main``, sin revisión ni SHA-256, y SmolChat-Android descarga sus modelos Moonshine como ZIP de ``main`` sin revisión ni SHA-256 y los desempaqueta sin validar las rutas de las entradas (``ManageASRViewModel.kt``, líneas 143 a 163; inferencia: escritura fuera del directorio destino): verificar también las rutas al extraer un archivo comprimido
     - Antes de UC-39
     - Abierto
   * - R-54
     - Servicio local de procesamiento o de control expuesto sin autenticación: un modelo local se vuelve un servicio de red utilizable por cualquier equipo o página web (servidor de SmolChat-Android ``af1ad0a``: ``0.0.0.0`` por omisión en ``OpenAIServerManager.kt``, línea 68, y ``OpenAIServerService.kt``, línea 63; configuración del servidor y CORS ``anyHost()`` en ``OpenAIServerManager.kt``, líneas 161 a 174 y ninguna ruta que lea ``Authorization``, :doc:`ejecución entre dispositivos </knowledge-base/research/linked-device-execution-analysis>`, LD-10); y un reproductor externo controlado por IPC sin autenticación permite ejecutar órdenes (mpv declara su IPC JSON inseguro y expone la orden ``run``, :doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, PB-29)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Ningún servicio escuchando por omisión; si existe, enlazado al mínimo de interfaces, solo el tiempo necesario, con autenticación de cada solicitud y sin CORS abierto; el Usuario ve dónde se expone (BR-49, R-49). El control de un reproductor externo, solo local y nunca expuesto a la red
     - Antes de cualquier ejecución fuera del dispositivo, servicio local o control de un reproductor externo
     - Abierto
   * - R-55
     - La contabilidad de modelos residentes diverge de la memoria real: liberaciones fuera del coordinador, un tiempo límite que deja un modelo cargado sin registrar y descargas nativas por presión no notificadas (OGAM, :doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, RES-02 a RES-05); la admisión decidiría con un presupuesto falso
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Toda carga y liberación de un contexto pasa por la misma contabilidad; medir la memoria tras liberar, no solo estimar (SUP-P10)
     - Antes de diseñar la admisión de recursos de inferencia (diseño, §18.4)
     - Abierto
   * - R-56
     - Métricas de memoria con el mismo nombre y distinto significado entre plataformas: OGAM llama «huella» en Android a ``totalMem − availMem``, memoria usada del sistema, y en iOS a ``phys_footprint`` del proceso (:doc:`residencia y memoria </knowledge-base/research/model-residency-and-memory-analysis>`, §4.3); una cualificación o una admisión que compare esas cifras compara magnitudes distintas
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Definir cada métrica por plataforma (proceso o sistema; física, disponible o asignable) y registrar la definición junto al valor (SUP-P10; dimensiones de la cualificación)
     - Antes de cualificar recursos en dispositivo
     - Abierto
   * - R-57
     - Madurez desigual del contrato de un reproductor usado como biblioteca: libVLC 4 (retrollamadas, ``watch_time``) no es la versión estable en Android (por omisión 3.7.8) ni en iOS, y LibVLCSharp 3.x expone libVLC 3 (:doc:`reproducción multilingüe </knowledge-base/research/multimedia-playback-analysis>`, PB-28); un diseño de C19 sobre la rama en desarrollo no se podría distribuir
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Evaluar el contrato de reproducción contra la versión estable de cada plataforma; no elegir reproductor antes de D141-01
     - Antes de elegir reproductor para C19
     - Abierto
   * - R-58
     - Las licencias de los corpus de evaluación (NC, ND, SA) y sus condiciones de acceso (FLORES+: no realojar, fuera de entrenamiento) pueden impedir cualificar para un producto comercial o conservar y distribuir referencias derivadas; ningún corpus con licencia verificada reúne conferencia técnica en inglés, referencia profesional en español y tiempos (:doc:`cualificación de inferencia </knowledge-base/research/inference-qualification-analysis>`, QF-25 y QF-26; :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, corpus de evaluación)
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Registrar licencia y estado por corpus en el inventario; preferir CC BY, CC0 o Apache-2.0 para cualificar; corpus propio con las condiciones de la cualificación; la interpretación de NC para una cualificación de producto la decide el Responsable (D141-06, D141-07)
     - Antes de cualificar UC-33 a UC-38
     - Abierto
   * - R-59
     - Afirmaciones no sustentadas de un agente: una deducción presentada como hecho o una fuente no examinada citada como consultada (PMBOK 8, Guía, 2.1.6.6: alucinaciones); el Responsable decidiría sobre bases falsas
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Niveles de evidencia y prohibiciones del contexto común (``.agents/context/common.md``, §2 y §8); verificación de la entrega por el coordinador y revisión independiente por un agente distinto del productor (:doc:`coordinación de agentes </project-management/agent-coordination>`, §8)
     - Toda iteración con agentes
     - Abierto
   * - R-60
     - Conflicto de escritura entre frentes paralelos: varias ramas modifican la misma autoridad y producen conflictos de integración o regeneraciones repetidas de autoridades compartidas
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Propietario único por autoridad; lo ajeno se entrega como propuesta textual; integración con ``merge --no-ff --no-commit`` y una sola regeneración de vistas (coordinación de agentes, §5); comprobación de solape de ``write_scope`` por prefijo de ruta antes de asignar (``.agents/context/assignment-template.md``)
     - Toda iteración con agentes
     - Abierto
   * - R-61
     - Pérdida de trabajo o de contexto al interrumpirse un agente (agotamiento de presupuesto, compactación, fin de sesión): trabajo repetido y hallazgos perdidos
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Persistencia progresiva de hallazgos por hito en ``.agents/workspace/<task_id>/`` y frontera recuperable (coordinación de agentes, §7 y §13; ``common.md``, §6)
     - Toda iteración con agentes
     - Abierto
   * - R-62
     - Verificación aparente: un verificador o una comprobación que solo constata la existencia de archivos da una conformidad falsa
     - Sin cualificar
     - Sin cualificar
     - Sin cualificar
     - Evidencia discriminante: todo verificador nuevo distingue configuración válida de inválida (``common.md``, §7); controles de anulación en las pruebas del verificador
     - Toda iteración con agentes
     - Abierto
