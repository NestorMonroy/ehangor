.. _requirements-use-case-model:

======================
Modelo de casos de uso
======================

:Responsabilidad: catálogo de casos de uso del fixture.
:Estado: fixture de pruebas.

Casos de uso
------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - UC
     - Nombre
     - Estado
   * - UC-01
     - Encolar
     - Aceptado
   * - UC-02
     - Proponer una cola compartida
     - Candidato
   * - UC-03
     - Importar desde el predecesor
     - Retirado

Matriz de completitud
---------------------

.. completeness-matrix:start

.. list-table::
   :header-rows: 1
   :widths: auto

   * - UC
     - Definición
     - Alternativos
     - Excepciones
     - Implementado
     - Parcial
     - Defecto
     - Divergente
     - Ausente
     - Sin cualificar
     - Condicionados
     - Propuestos
     - Reglas
     - Suplementarios
     - Criterios
     - Verificación
     - Necesita Windows
   * - UC-01
     - aceptado
     - 3
     - 3
     - 1
     - 1
     - 1
     - 1
     - 1
     - 1
     - 1
     - 1
     - 2
     - 1
     - 2
     - prueba en desarrollo
     - Sí
   * - UC-02
     - candidato
     - 1
     - 0
     - 0
     - 0
     - 0
     - 0
     - 1
     - 0
     - 0
     - 0
     - 0
     - 0
     - 1
     - sin evidencia
     - No
   * - **Total**
     - **2**
     - **4**
     - **3**
     - **1**
     - **1**
     - **1**
     - **1**
     - **2**
     - **1**
     - **1**
     - **1**
     - —
     - —
     - **3**
     - **1 con prueba**
     - **1 de 2**

.. completeness-matrix:end
