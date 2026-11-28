.. _requirements-use-cases-uc-01-enqueue:
.. _uc-01:

==============
UC-01: Encolar
==============

:Objetivo: el User deja un medio en la cola.
:Estado: aceptado (Responsable). Implementación: parcial.
:Verificación: pruebas automáticas en desarrollo.

Flujo básico
------------

1. El User ejecuta ``encolar`` con una URL (ver :ref:`UC-02 <uc-02>`).
2. El sistema valida la URL y la normaliza.
3. Durante la extracción, el worker publica el título.
4. El sistema guarda el job con el estado **pendiente**.

Flujos alternativos
-------------------

- **A1. URL repetida** ``[estado: implementado]``: el sistema informa del job existente (:ref:`BR-01 <br-01>`).
- **A2. Sitio sin extractor** ``[estado: ausente; condicionado]`` (D-1): el sistema rechaza la URL.
- **A3. Prioridad elegida** ``[estado: parcial; propuesto]``: el User indica la prioridad.

Excepciones
-----------

- **E1. Base de datos ocupada** ``[estado: defecto]`` **Defecto (R-01):** falla sin reintentar.
- **E2. Disco lleno** ``[estado: sin cualificar]``: el sistema detiene el encolado.
- **E3. Título ilegible** ``[estado: divergente]``: el sistema usa la URL como título.

Reglas, requisitos y restricciones asociados
--------------------------------------------

- **Reglas:** BR-01, BR-02.
- **Requisitos suplementarios:** SUP-F01.

Criterios de aceptación
-----------------------

1. Un job encolado aparece en la lista con su estado.
2. Una URL repetida no crea un segundo job.

Escenarios de prueba
--------------------

.. include:: uc-01-scenarios.inc
