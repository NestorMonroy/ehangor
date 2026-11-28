.. _analysis-domain-model:

=============================
Modelo conceptual del dominio
=============================

:Responsabilidad: los conceptos del dominio de ehangor y sus relaciones, sin atributos técnicos, tipos ni tablas.
:Estado: nuevo en la instrucción ehangor 1.0.0 (§42). Elaborado con los términos del :doc:`vocabulario </architecture/00-vocabulary>`, que es el **diccionario canónico** (§43), y con las reglas de tipo hecho de la :doc:`clasificación </requirements/requirements-classification>`: BR-29, BR-32, BR-40, BR-46, BR-50 y BR-52. Las entidades de diseño (:ref:`Parte 1, §4 <architecture-01-architecture-4-entidades-y-contratos>`) y el modelo de datos (:ref:`Parte 2, §2.1 <architecture-02-flows-persistence-and-operations-21-modelo>`) son su realización implementada.

1. Diagrama
-----------

.. mermaid::

   ---
   config:
     theme: base
     darkMode: true
     themeVariables:
       background:         "#0f172a"
       primaryColor:       "#1e293b"
       primaryTextColor:   "#f1f5f9"
       primaryBorderColor: "#f1f5f9"
       lineColor:          "#cbd5e1"
       secondaryColor:     "#334155"
       tertiaryColor:      "#1e3a8a"
       noteBkgColor:       "#1e3a8a"
       noteTextColor:      "#f1f5f9"
   ---
   classDiagram
       class Queue["Cola"]
       class Job["Job"]
       class Playlist["Playlist"]
       class PlaylistEntry["Entrada de playlist"]
       class Media["Contenido (media key)"]
       class RequestIdentity["Identidad de la petición"]
       class DownloadOptions["Download options"]
       class JobOutput["Resultado"]
       class OutputClaim["Reclamación"]
       class Site["Sitio"]
       class ExternalCondition["Condición externa"]
       class DownloadProfile["Perfil de descarga"]
       class AccessProfile["Perfil de acceso"]
       class ExecutionWindow["Ventana de ejecución"]
       class Subscription["Suscripción de contenido"]
       class DerivedResult["Resultado derivado"]

       Queue "1" o-- "*" Job : contiene
       Job "1" --> "1" RequestIdentity : pide
       RequestIdentity "*" --> "1" Media : sobre
       Job "1" *-- "1" DownloadOptions : fija al encolar
       Job "0..1" --> "*" Job : expande en
       Playlist "1" --> "*" PlaylistEntry : descubre
       PlaylistEntry "1" --> "0..1" Job : se convierte en
       Job "1" *-- "*" JobOutput : produce
       JobOutput "1" *-- "1" OutputClaim : se reclama con
       Job "*" --> "1" Site : pertenece a
       Site "1" --> "0..*" ExternalCondition : puede sufrir
       DownloadProfile "1" ..> "*" DownloadOptions : se copia en
       AccessProfile "0..1" <.. "*" RequestIdentity : clase de contexto de acceso
       ExecutionWindow "*" --> "1" Queue : gobierna
       Subscription "1" ..> "*" Job : origina
       DerivedResult "*" --> "1..*" JobOutput : se obtiene de

       classDef default fill:#1e293b,stroke:#94a3b8,color:#f1f5f9

Las relaciones continuas existen en la línea base implementada o en sus contratos aceptados; las discontinuas (``..>``, ``<..``) pertenecen a casos de uso aceptados sin implementar (perfiles, suscripciones).

.. _analysis-domain-model-2-conceptos:

2. Conceptos
------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Concepto
     - Definición (resumen; la autoridad es el vocabulario)
     - Regla o artefacto que lo define
     - Implementación
   * - Cola
     - Conjunto persistente de jobs, con la intención de pausa del User
     - BR-10, BR-42; UC-14
     - Implementada (sin pausa)
   * - Job
     - Unidad de trabajo: expandir una URL o descargar un contenido
     - Vocabulario §1; BR-14
     - Implementado
   * - Playlist y entrada
     - Colección que produce jobs hijos; elemento descubierto antes de ser job
     - Vocabulario §1; ADR-0009
     - Implementadas
   * - Contenido (media key)
     - Identidad del contenido remoto: extractor e identificador
     - Vocabulario §1
     - Implementado
   * - Identidad de la petición
     - Media key más la especificación del resultado pedido
     - BR-32 (hecho)
     - Parcial: hoy media key y tipo de salida (BR-13, D-16)
   * - Download options
     - Opciones fijadas al encolar
     - BR-33
     - Implementadas
   * - Resultado
     - Cada archivo o información que un job produce, con tipo y obligatoriedad
     - BR-29 (hecho)
     - Parcial: un resultado multimedia por job (ADR-0033 propone N)
   * - Reclamación
     - Archivo exclusivo con el owner token que declara la propiedad de un nombre final
     - BR-17, BR-31; ADR-0030
     - Implementada para el resultado principal
   * - Sitio
     - Extractor o host al que pertenece un job
     - Vocabulario §1
     - Sin implementar como concepto persistido
   * - Condición externa
     - Restricción del sitio, corte de conectividad, almacenamiento insuficiente
     - BR-01, BR-05, BR-08 (inferencias)
     - Sin implementar
   * - Perfil de descarga y de acceso
     - Conjuntos con nombre que se copian en el job o se referencian
     - BR-33, BR-34, BR-40
     - Sin implementar
   * - Ventana de ejecución
     - Intervalo en el que ``run`` puede enviar jobs
     - BR-37, BR-45
     - Sin implementar
   * - Suscripción de contenido
     - Seguimiento de una fuente que origina jobs
     - BR-50 (hecho)
     - Sin implementar
   * - Resultado derivado
     - Resultado de procesar otros resultados (transcribir, traducir…)
     - BR-55; ADR-0035
     - Sin implementar (horizonte H5)

.. _analysis-domain-model-3-ambiguedades:

3. Ambigüedades
---------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Término
     - Ambigüedad
     - Estado
   * - A-01
     - resultado / output
     - «Resultado» en requisitos y «output» en el código nombran lo mismo
     - Resuelta en el vocabulario (``output`` solo en el código)
   * - A-02
     - suscripción
     - Suscripción de contenido frente a suscripción comercial
     - Resuelta por BR-50
   * - A-03
     - petición / solicitud
     - En el dominio, «petición» de un job y «solicitud externa» (BR-48); en el proceso del proyecto, «solicitud de cambio»
     - Resuelta en la :ref:`jerarquía, §7 <knowledge-base-foundations-requirements-hierarchy-7-requisito-solicitud-y-requerimiento-de-subsanacion>`
   * - A-04
     - sitio
     - El vocabulario lo define por extractor o host, pero no hay regla sobre cómo se agrupan varios extractores de un mismo servicio
     - Abierta: depende del diseño de la admisión (U7)
   * - A-05
     - identidad de la petición
     - Su forma completa (BR-32) difiere de la implementada (BR-13), con la divergencia de D-16 registrada
     - Abierta: se resuelve en U3
