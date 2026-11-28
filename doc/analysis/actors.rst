.. _analysis-actors:

=================
Modelo de actores
=================

:Responsabilidad: quién interactúa con ehangor, con qué objetivo y en qué casos de uso.
:Estado: consolidado en la instrucción ehangor 1.0.0. La lista de actores sigue siendo autoridad del :ref:`modelo de casos de uso, §1 <requirements-use-case-model-1-actores>`; este documento añade su clasificación, sus objetivos y su relación con los procesos.

.. _analysis-actors-1-actores-del-producto:

1. Actores del producto
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actor
     - Clase
     - Inicia
     - Objetivos principales
     - Casos de uso
     - Proceso
   * - User
     - Persona, principal
     - Sí
     - Instalar y verificar; encolar; obtener sin vigilar; administrar jobs y resultados; configurar; trasladar y conservar la cola
     - UC-01 a UC-11, UC-14 a UC-41 (los aceptados y candidatos que lo nombran)
     - P1 a P4
   * - Programa cliente
     - Sistema, principal (canal)
     - Sí
     - Usar las operaciones sin interpretar texto
     - Los del User (no tiene propios)
     - P1, P2
   * - Media site
     - Sistema, secundario
     - No
     - — (responde o restringe)
     - UC-02, UC-03, UC-04, UC-11, UC-15, UC-24
     - P1
   * - Mantenedor
     - Persona, secundario
     - No (recibe)
     - Recibir informes; cualificar dependencias
     - UC-16, UC-27
     - P4
   * - Sistema de archivos
     - Sistema, secundario
     - No
     - —
     - UC-17, UC-25
     - P1, P3
   * - Servicio de SponsorBlock
     - Sistema, secundario
     - No
     - —
     - UC-03 A18
     - P1
   * - Temporizador
     - Tiempo, secundario
     - Sí (sucesos temporales)
     - Abrir y cerrar ventanas
     - UC-21
     - P2

Los procesos P1 a P4 están en el :doc:`modelo de procesos </analysis/processes>`.

.. _analysis-actors-2-actores-del-proceso-de-desarrollo-y-validacion:

2. Actores del proceso de desarrollo y validación
-------------------------------------------------

No son actores del producto: actúan sobre el proyecto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actor
     - Responsabilidad
     - Dónde
   * - Responsable
     - Decide alcance, aprobaciones y modelo comercial
     - :ref:`Gobierno, §2 <project-management-governance-2-roles-y-autoridades>`
   * - Evaluador
     - Valida un commit en Windows (VUC-01 a VUC-08)
     - :doc:`Modelo de casos de uso de la validación </engineering/validation-use-case-model>`
   * - Agente de implementación
     - Analiza, diseña, implementa y verifica según las instrucciones
     - :ref:`Gobierno, §2 <project-management-governance-2-roles-y-autoridades>`

3. Hallazgos
------------

- El actor **Media site** es secundario en todos los casos de uso, pero sus respuestas desencadenan reglas (BR-01, BR-41) que cambian el comportamiento de la cola; su relación se modela como sucesos externos (:ref:`análisis, §4.2 <requirements-requirements-analysis-42-lista-de-sucesos-externos-y-temporales>`).
- El **Temporizador** es el único actor de tipo tiempo. BR-19 (recuperación al arrancar) no lo usa: la inicia el User al ejecutar ``run``.
- No hay un actor para las **tiendas** ni para el **proveedor de pagos o de publicidad**: el modelo comercial aprobado (UC-41 candidato) no los ha seleccionado; se modelarán cuando D-25 a D-27 se resuelvan.
