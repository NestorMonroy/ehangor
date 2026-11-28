.. _analysis-processes:

==================
Modelo de procesos
==================

:Responsabilidad: los procesos de negocio que ehangor soporta: qué transforman, quién responde por su resultado y qué casos de uso automatizan cada actividad.
:Estado: nuevo en la instrucción ehangor 1.0.0 (§39). Elaborado agrupando los 43 casos de uso del :doc:`modelo </requirements/use-case-model>` por el resultado que persiguen, con los objetivos del User del :ref:`análisis, §4.1 <requirements-requirements-analysis-41-lista-de-actores-y-objetivos>`. No añade comportamiento: cada actividad remite a un caso de uso existente.
:Fundamento: :doc:`proceso, procedimiento y valor </knowledge-base/foundations/process-and-value>`.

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
     - UC-06 implementado; UC-11 y UC-17 aceptados sin implementar
   * - P4
     - Preparar y mantener el entorno
     - Un equipo sin el producto, o una versión anterior
     - Un entorno instalado, configurado, verificado y actualizable
     - User; Mantenedor para las dependencias
     - UC-01, UC-20, UC-18, UC-19, UC-16, UC-27, UC-32
     - UC-01 implementado; el resto aceptado sin implementar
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

2. Proceso P1: obtener contenidos
---------------------------------

.. mermaid::

   ---
   config:
     theme: base
     darkMode: true
     themeVariables:
       background:         "#0f172a"
       primaryColor:       "#1e293b"
       primaryTextColor:   "#f1f5f9"
       primaryBorderColor: "#94a3b8"
       lineColor:          "#cbd5e1"
       secondaryColor:     "#334155"
       tertiaryColor:      "#1e3a8a"
       noteBkgColor:       "#1e3a8a"
       noteTextColor:      "#f1f5f9"
   ---
   flowchart TD
       Intention(["El User tiene una URL"])
       Inspect["Consultar antes de encolar (UC-15)"]
       Enqueue["Encolar con sus opciones (UC-02)"]
       IsPlaylist{"¿Contiene varios contenidos?"}
       Expand["Expandir en jobs individuales (UC-04)"]
       Download["Descargar cada contenido (UC-03)"]
       External{"¿Condición externa?"}
       Preserve["Preservar y esperar (UC-11, UC-17, proceso P3)"]
       Verify["Verificar el resultado (UC-26)"]
       Result(["Resultado propio y verificado"])

       Intention -. "opcional" .-> Inspect
       Inspect --> Enqueue
       Intention --> Enqueue
       Enqueue --> IsPlaylist
       IsPlaylist -- "sí" --> Expand
       IsPlaylist -- "no" --> Download
       Expand --> Download
       Download --> External
       External -- "sí" --> Preserve
       Preserve --> Download
       External -- "no" --> Verify
       Verify --> Result

       classDef default fill:#1e293b,stroke:#94a3b8,stroke-width:1px,color:#f1f5f9
       classDef happy fill:#0d2d0d,stroke:#4ade80,color:#86efac
       classDef optional fill:#1e293b,stroke:#475569,stroke-dasharray:4 3,color:#94a3b8
       class Result happy
       class Inspect,Preserve,Verify optional

Las actividades con borde discontinuo están aceptadas sin implementar. En la línea base, la verificación de un resultado al publicarlo es la que hace yt-dlp con ffmpeg; la verificación estructural de BR-38 pertenece a UC-26.

3. Procedimientos que ejecutan los procesos
-------------------------------------------

Los procesos de negocio los ejecuta el producto; los **procedimientos** del proyecto (instalación del README, obtención de ffmpeg, actualización de yt-dlp, campaña de validación) sirven a P4 y al proceso de desarrollo. Están en :ref:`proceso, procedimiento y valor, §1 <knowledge-base-foundations-process-and-value-1-proceso-y-procedimiento>`.

4. Brechas
----------

- No hay medidas de desempeño de los procesos (tiempo de ciclo, tasa de éxito). Los criterios de éxito de la visión son cualitativos; si el Responsable aprueba OBJ-01 con una medida, P1 y P3 serán los procesos que la produzcan.
- P5 y P6 no se detallan con actividades: sus casos de uso están aceptados con horizonte futuro o son candidatos.
