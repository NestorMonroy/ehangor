.. _engineering-development-case:

==================
Caso de desarrollo
==================

:Versión: 1.1 (2026-11-30; instrucción ehangor 1.4.3, §92 a §98). 1.0 (2026-11-23).
:Fecha: 2026-11-23; revalidado el 2026-11-30
:Responsabilidad: adaptación de RUP a ehangor: fases, artefactos, prácticas, descomposición del trabajo y roles.
:Estado: versión 1.0 sin estado de aprobación declarado en el documento. En la instrucción ehangor 1.2.0 su práctica de ramas se corrigió para remitir al :doc:`estándar de ramas, commits y hooks </standards/git-branches-commits-and-hooks>`, que sustituye la estrategia *trunk-based*. En la 1.4.3 se revalidó (§0, §1.1 a §1.3 y §6): el principio de :doc:`ADR-0041 </architecture/decisions/adr-0041-early-investigation-and-evidence-based-approval>` sustituye la regla de equilibrio de ADR-0022, la madurez se evalúa por capacidad y los criterios históricos quedan acotados al alcance heredado. La versión 1.1 es **propuesta** del agente de análisis: el principio es disposición del Responsable (1.4.3, §93); su aplicación aquí está pendiente de su revisión.

Adaptación de RUP a este proyecto: qué fases, artefactos y prácticas se usan, y cómo. El proyecto lo desarrolla un equipo pequeño, así que la adaptación es ligera: cada artefacto existe porque alguien lo va a leer o usar.

----

.. _engineering-development-case-approach:

0. Enfoque del proyecto: híbrido
--------------------------------

**Enfoque de desarrollo:** *Human-directed, agent-executed software development*. El Responsable conserva la dirección estratégica, las decisiones reservadas y la autoridad sobre el producto; los agentes ejecutan las actividades autorizadas de investigación, análisis, diseño, implementación, verificación y gestión. Es la adaptación operativa de ehangor, no una metodología estandarizada (:ref:`gobierno, §10 <project-management-governance-development-approach>`).

El proyecto combina una parte **predictiva** y una parte **ágil** (:doc:`ADR-0022 </architecture/decisions/adr-0022-hybrid-approach-and-task-decomposition>`). PMBOK 8 (Estándar, 4.2.3 y 4.3) y BABOK v3 (3.1.4) admiten usar enfoques distintos en la misma iniciativa y para entregables distintos; en ehangor la mezcla se decide por responsabilidad y por madurez (§1.2), no una sola vez para todo el producto:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Parte predictiva (se planifica y documenta antes)
     - Parte ágil (se adapta durante la ejecución)
   * - Fases de RUP con hitos de cierre definidos, por capacidad (§1.2)
     - Iteraciones que terminan en un resultado verificable (software ejecutable, experimento, modelo o decisión)
   * - Visión, modelo de casos de uso y especificación complementaria, que se refinan con lo que revela el análisis
     - Slices verticales de extremo a extremo dentro de cada iteración
   * - Arquitectura investigada pronto y validada progresivamente; ADR aprobados con evidencia antes de construir sobre ellos (ADR-0041)
     - TDD: prueba primero, código mínimo, refactorización
   * - Lista de riesgos que ordena las iteraciones
     - Ramas temporales por responsabilidad e integración frecuente en ``develop`` (:doc:`estándar de ramas </standards/git-branches-commits-and-hooks>`)
   * - Plan de cada iteración con alcance y criterios de evaluación
     - Evaluación al cerrar cada iteración que ajusta riesgos, plan y decisiones

**Principio de decisión** (:doc:`ADR-0041 </architecture/decisions/adr-0041-early-investigation-and-evidence-based-approval>`; instrucción 1.4.3, §93): *investigar tempranamente aquello que sea costoso, riesgoso o difícil de revertir; aprobarlo cuando exista evidencia suficiente y una justificación proporcional.*

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Práctica anterior
     - Orientación vigente
   * - Fijar tempranamente arquitectura
     - Evaluar y validar progresivamente arquitectura
   * - Fijar plataforma
     - Comprender escenarios y restricciones
   * - Fijar contratos técnicos
     - Comprender responsabilidades y comportamientos
   * - Elegir dependencias
     - Evaluar su aplicabilidad
   * - Congelar decisiones
     - Revalidarlas ante nueva evidencia

Lo barato de cambiar (implementación interna de un componente, orden de las tareas dentro de un slice) se sigue decidiendo durante la iteración.

**Antecedente** (versión 1.0, 2026-11-23, conservado): «Regla de equilibrio: se fija de antemano **lo que es caro cambiar** (alcance, arquitectura, contratos entre componentes, plataforma, licencias) y se decide durante la iteración **lo que es barato cambiar**». La tabla de esta sección decía además «Arquitectura y decisiones registradas (ADR) antes de construir», «Iteraciones cortas que terminan en software ejecutable» y «Ramas cortas, *pull requests* e integración frecuente en ``main``». ADR-0041 ajusta la regla; la integración en ``main`` ya estaba sustituida desde la 1.2.0 (§3, «Ramas»).

----

1. Fases e hitos
----------------

Las dos tablas siguientes son la configuración histórica de fases e hitos del **alcance heredado** (cola de descargas, UC-01 a UC-10, CLI en Windows x64). Se conservan; su validez para otros alcances se revalida en el §6, y la madurez del resto del producto se lee por capacidad (§1.2).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Fase
     - Iteraciones
     - Hito de cierre
     - Criterio
   * - **Inicio**
     - 1 (completada con este conjunto de artefactos)
     - Objetivos del ciclo de vida
     - Visión, casos de uso significativos, riesgos y plan de E1 revisados y aceptados
   * - **Elaboración**
     - E1, E2 (E3 solo si la evaluación de E2 deja riesgos sin neutralizar)
     - Arquitectura del ciclo de vida
     - Los seis casos de uso significativos funcionan de extremo a extremo; los riesgos R-01 a R-06 están neutralizados; las pruebas ``windows`` pasan en Windows
   * - **Construcción**
     - C1… (según el plan de desarrollo)
     - Capacidad operativa inicial
     - UC-07 a UC-10 implementados; procedimiento de actualización de yt-dlp documentado; README de instalación verificado en Windows
   * - **Transición**
     - T1
     - Entrega del producto
     - Instalación desde un clon nuevo por una persona ajena al desarrollo, en Windows

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Iteración
     - Casos de uso
     - Riesgos
   * - E1
     - UC-01, UC-02, UC-03 (flujo básico)
     - R-01, R-02, R-03, R-12
   * - E2
     - UC-04, UC-05, UC-06; flujos alternativos de UC-03; **UC-07 a UC-10** (ajuste, abajo)
     - R-02, R-04, R-05, R-06, R-10, R-14

Ajuste de 2026-11-25: UC-07 a UC-10 entran en E2
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El Responsable del proyecto decidió implementar en E2 los casos de uso restantes y validar Windows en una sola campaña final (T42), en lugar de evaluar E2 primero. Consecuencias sobre este caso de desarrollo:

- **Construcción** ya no tiene que implementar UC-07 a UC-10; conserva el procedimiento de actualización de yt-dlp, el README verificado en Windows y lo que deje abierto la evaluación de E2.
- **El hito de Elaboración** (arquitectura del ciclo de vida) y la **capacidad operativa** de UC-07 a UC-10 se deciden con la misma campaña: un defecto en Windows de un caso de uso no significativo no bloquea el hito de arquitectura, pero sí su aceptación (§3, estados del producto).
- **La evaluación de cierre** (§3) se hace una sola vez, sobre un commit identificado, con la campaña de :doc:`windows-validation-campaign.md </project-management/windows-validation-campaign>`; las correcciones que provoque siguen el procedimiento de regresión de esa guía.
- La evidencia de Windows de E1 (2026-11-23) se conserva como evidencia de E1; **no** valida la build actual, que cambió desde entonces, y la campaña la repite.

.. _engineering-development-case-phases-and-disciplines:

1.1 Fases, disciplinas e iteraciones (1.4.3, §94 y §95)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

RUP no tiene texto fuente en el entorno (:ref:`integración de marcos, §4 <knowledge-base-methodology-framework-integration-4-limites-de-las-fuentes>`); este apartado es la adaptación que describe la instrucción 1.4.3, no una cita.

- **Fases** (Inception, Elaboration, Construction, Transition; aquí Inicio, Elaboración, Construcción y Transición) son hitos de madurez con su criterio de cierre. **Disciplinas** (requisitos, análisis y diseño, implementación, pruebas, despliegue, gestión, entorno) son tipos de trabajo. Una **iteración** combina varias disciplinas; su intensidad depende del objetivo, de los riesgos y de la madurez, no de la fase en sí.
- Una iteración puede contener análisis, diseño, experimentación, implementación y pruebas. Las fases no son una cascada: una iteración de Elaboración puede implementar, y una de Construcción puede volver a analizar.
- Agile no significa ausencia de análisis ni de arquitectura; significa adaptar el plan con la realimentación de resultados verificables.
- **Arquitectura durante Elaboración:** se investiga y valida mediante iteraciones orientadas a resolver riesgos. En consecuencia: no se prohíbe la investigación técnica temprana; no se exige cerrar todos los requisitos antes de un experimento; no se aprueba una arquitectura completa solo por haber hecho experimentos; no se elige una tecnología sin declarar qué incertidumbre resuelve. El diseño se introduce cuando tiene un propósito verificable (ADR-0041, punto 4).

.. _engineering-development-case-maturity:

1.2 Madurez diferenciada por capacidad y producto de trabajo (1.4.3, §96)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ehangor **no tiene una fase global**. Que exista una cola de descargas implementada no sitúa al producto en Construcción. El campo ``:Fase RUP:`` de un documento (por ejemplo, Inicio en la :doc:`visión </product/vision>` y Elaboración en el :doc:`modelo de casos de uso </requirements/use-case-model>`) dice en qué fase se produjo o reconcilió ese producto de trabajo, no la madurez del producto entero.

Estado documentado el 2026-11-30 (cada fila remite a su autoridad; la columna «Lectura» es una interpretación de este caso de desarrollo, no una aprobación):

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Estado documentado
     - Autoridad
     - Lectura en fases
   * - Alcance heredado ejecutable
     - Flujos básicos de UC-01 a UC-10 implementados; ``IMPLEMENTATION_COMPLETE`` y ``DEVELOPMENT_VERIFICATION_PASSED``; ``WINDOWS_VALIDATION_PENDING`` y ``FINAL_ACCEPTANCE_PENDING``
     - :doc:`Plan de E2 </project-management/iteration-plan-e2>`, §8; :doc:`auditoría previa a la aceptación </project-management/pre-acceptance-audit>`
     - Elaboración (E2) con implementación hecha; el hito de arquitectura del ciclo de vida depende de la campaña de Windows
   * - Visión ampliada
     - Visión 2.1; las afirmaciones nuevas son propuestas o hipótesis hasta su aprobación
     - :doc:`Visión </product/vision>`, §14
     - Inicio
   * - Necesidades futuras
     - NEED-01 a NEED-13 con fuente y estado; ninguna validada por usuarios distintos del Responsable
     - :doc:`Interesados y necesidades </business/stakeholders-and-needs>`
     - Inicio
   * - Dominio
     - Modelo conceptual reconstruido en la 1.4.0; definiciones nuevas del diccionario propuestas
     - :doc:`Modelo conceptual </analysis/domain-model>`, :doc:`diccionario del dominio </analysis/domain-dictionary>`
     - Elaboración del conocimiento, abierta a revisión (§1.3)
   * - Requisitos
     - Casos de uso aceptados en la línea base; UC-33 a UC-40 aceptados en su objetivo y flujo básico, demás flujos propuestos
     - :doc:`Modelo de casos de uso </requirements/use-case-model>`; :ref:`gobierno, §6 <project-management-governance-6-lineas-base>`
     - Elaboración para el alcance heredado; Inicio o Elaboración temprana para la visión ampliada
   * - Alternativas
     - Investigaciones diferenciales con veredictos candidatos; decisiones D-25 a D-28 pendientes
     - :doc:`Base de conocimiento </knowledge-base/index>`; :ref:`gobierno, §8 <project-management-governance-8-registro-de-decisiones>`
     - Elaboración (investigación de riesgos), sin selección
   * - Viabilidad
     - Experimentos de procesamiento local (por ejemplo, transcripción en CPU) registrados; ningún veredicto ``QUALIFIED`` por falta de criterios aprobados
     - :doc:`Análisis del procesamiento de voz </knowledge-base/research/speech-processing-analysis>`; ``doc/quality/experiments/``
     - Elaboración (evidencia parcial)
   * - Diseño
     - Diseño implementado (Partes 1 y 2) del alcance heredado; diseño objetivo (Parte 3) con contratos propuestos; ADR-0032 aceptada en su orientación, ADR-0033 a ADR-0035 propuestas u orientación aceptada
     - :doc:`Arquitectura </architecture/index>`; :doc:`índice de ADR </architecture/decisions/index>`
     - Elaboración (E2) para el alcance heredado: diseño implementado, con el hito de arquitectura del ciclo de vida pendiente de la campaña de Windows; Elaboración para el objetivo
   * - Implementación
     - Solo el alcance heredado; E3 planificada y no autorizada
     - :doc:`Plan de E3 </project-management/iteration-plan-e3>`
     - Elaboración (E2) con implementación hecha, solo dentro del alcance heredado: incluye UC-07 a UC-10, adelantados de Construcción a E2 (ajuste de 2026-11-25, §1); ninguna iteración se declara de Construcción (los planes de E1 y E2 declaran Elaboración; el de E3 no declara fase y su ejecución no está autorizada)
   * - Cualificación
     - Verificación de desarrollo en Linux superada; validación en Windows pendiente; nada de la visión ampliada cualificado
     - :doc:`Plan de E2 </project-management/iteration-plan-e2>`; investigaciones
     - Pendiente
   * - Distribución
     - Ninguna publicación (versión ``0.1.0`` en ``pyproject.toml``, sin etiquetas); D-27 (distribución en Windows) pendiente; ADR-0026 remite la firma a Transición
     - :ref:`Gobierno, §8 <project-management-governance-8-registro-de-decisiones>`; ADR-0026
     - No iniciada

Una fase se declara para una capacidad o un producto de trabajo cuando sus criterios de cierre se cumplen con evidencia; no se declara una fase global que oculte estas diferencias.

.. _engineering-development-case-iterations-and-instructions:

1.3 Iteraciones frente a instrucciones (1.4.3, §98)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Una **instrucción operativa** es una configuración de trabajo con un objetivo autorizado por el Responsable (una solicitud de cambio ``S-n`` que se ejecuta, :ref:`integración de marcos, §13 <knowledge-base-methodology-framework-integration-13-pmbok-8-configuracion-cambios-conocimiento-y-cierre-111-27>`). No equivale a una fase de RUP ni a una iteración E1, E2, E3.
- Cerrar una instrucción no cierra las disciplinas que tocó: un modelo, un requisito o una decisión pueden revisarse en una instrucción posterior cuando aparece evidencia nueva (retroalimentación).
- Las configuraciones históricas se preservan: el texto de un ADR aceptado, los planes cerrados y las versiones anteriores de este caso de desarrollo no se reescriben; se ajustan con un registro trazable (ADR nuevo, nota, versión).

2. Artefactos
-------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Disciplina
     - Artefacto
     - Ubicación
     - Cuándo se actualiza
   * - Requisitos
     - Visión
     - :doc:`requirements/vision.md </product/vision>`
     - Si cambia el alcance
   * - Requisitos
     - Modelo de casos de uso y especificaciones
     - :doc:`requirements/ </requirements/use-case-model>`
     - Antes de la iteración que implementa cada caso de uso
   * - Requisitos
     - Especificación complementaria
     - :doc:`requirements/supplementary-specification.md </requirements/supplementary-specification>`
     - Si aparece un requisito transversal
   * - Requisitos
     - Glosario
     - :doc:`design/00-vocabulary.md </architecture/design-vocabulary>`
     - Antes de usar un concepto nuevo
   * - Requisitos
     - Reglas de negocio y sus parámetros
     - :doc:`requirements/business-rules.md </requirements/business-rules>`
     - Al decidir o cambiar una regla
   * - Requisitos
     - Catálogo de condiciones de fallo
     - :doc:`requirements/failure-conditions.md </requirements/failure-conditions>`
     - Al encontrar una condición nueva o cambiar su tratamiento
   * - Requisitos
     - Análisis de requisitos (evidencia, referencias, decisiones pendientes)
     - :doc:`requirements/requirements-analysis.md </requirements/requirements-analysis>`
     - Al analizar un cambio de requisitos
   * - Requisitos
     - Modelo de casos de uso de la validación
     - :doc:`process/validation-use-case-model.md </engineering/validation-use-case-model>`
     - Si cambia la campaña de Windows
   * - Análisis y diseño
     - Documento de arquitectura: vigente (Partes 1 y 2) y objetivo (Parte 3: contratos públicos, capacidades por ambiente, realización de los casos de uso, aplicabilidad por plataforma, matriz de evolución)
     - :doc:`design/ </architecture/current-architecture>`, :doc:`Parte 3 </architecture/target-architecture-and-evolution>`
     - Al cambiar la estructura o un flujo; la Parte 3, al cambiar un contrato o la evaluación de una plataforma
   * - Análisis y diseño
     - Decisiones de arquitectura (ADR)
     - :doc:`notes/ </architecture/decisions/index>`
     - En cada decisión; las aceptadas no se editan
   * - Gestión del proyecto
     - Lista de riesgos
     - :doc:`project-management/risk-list.md </project-management/risk-list>`
     - Al cerrar cada iteración
   * - Gestión del proyecto
     - Plan de iteración (slices, tareas y camino crítico)
     - ``project-management/iteration-plan-<id>.md``
     - Al empezar cada iteración; se completa con su evaluación al cerrarla. El plan de la iteración siguiente puede publicarse antes de autorizarla, con su estado («planificada, ejecución no autorizada»)
   * - Entorno
     - Caso de desarrollo
     - Este documento
     - Si cambia el proceso
   * - Implementación y pruebas
     - Código, pruebas y configuración
     - ``ehangor/``, ``tests/``, ``pyproject.toml``
     - Continuo

Dirección del proyecto y del producto: PMBOK 8
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

PMBOK 8 gobierna el proyecto (gobierno, alcance, cronograma, finanzas, interesados y recursos, riesgo) con la adaptación descrita en el :doc:`documento de gobierno </project-management/governance>`; BABOK v3 gobierna los requisitos y RUP la ingeniería. No hay procesos paralelos: cada asunto tiene un artefacto canónico.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Asunto
     - Marco
     - Artefacto
   * - Autoridades, RAM, control de cambios, líneas base, registros y decisiones
     - PMBOK 8
     - :doc:`Gobierno </project-management/governance>`
   * - EDT y paquetes de trabajo
     - PMBOK 8
     - :ref:`Plan de E3, §12 <project-management-iteration-plan-e3-12-edt-y-lineas-base>`
   * - Riesgos
     - PMBOK 8
     - :doc:`Lista de riesgos </project-management/risk-list>`
   * - Modelo y caso de negocio, finanzas, hoja de ruta
     - PMBOK 8, §2.3 (gestión del producto)
     - :doc:`Espacio de producto </business/business-model-and-case>`
   * - Requisitos y su aprobación
     - BABOK v3
     - Modelo de requisitos
   * - Análisis, diseño, implementación y pruebas
     - RUP; Clean Code y principios de nombres
     - Diseño, ADR, código y pruebas

**Aceptación y autorización:** el Responsable acepta requisitos y ADR y autoriza iteraciones; aceptar un caso de uso no autoriza implementarlo. **Evidencia:** dos dimensiones, naturaleza del recurso y grado de demostración funcional (análisis de requisitos, §17.1); hecho, declaración e hipótesis se separan siempre. **Autonomía del Agente:** redacta, analiza, ejecuta las comprobaciones e integra cuando la instrucción lo delega; nunca decide alcance, precio, canales ni modelo comercial.

Requisitos: RUP con técnicas de BABOK v3
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La disciplina de Requisitos de RUP produce los artefactos de la tabla; BABOK v3 aporta las técnicas con las que se elaboran:

- **Elicitación y análisis:** análisis de documentos (10.18), benchmarking de proyectos de referencia (10.4), descomposición funcional (10.22), análisis de interfaces (10.24) y análisis de causa raíz (10.40).
- **Especificación:** casos de uso y escenarios (10.47), con el formato común del :ref:`modelo, §2 <requirements-use-case-model-2-formato-de-los-casos-de-uso>`; reglas de negocio separadas de los flujos y de sus parámetros (10.9); requisitos no funcionales con criterio verificable (10.30); glosario (10.21).
- **Decisión y priorización:** modelado de decisiones (10.16) con alternativas y recomendación, sin aprobarlas en el análisis; priorización (10.33).
- **Verificación:** características de BABOK 7.2 y criterios de aceptación (10.1) en cada caso de uso.

Reglas del modelo:

- la matriz de completitud no se edita a mano: la genera ``tools/requirements/check_requirements_model.py --write``, y ``run_checks`` comprueba que esté al día;
- un solo modelo canónico: los hallazgos de una referencia se integran en sus artefactos, nunca en catálogos paralelos con identificadores propios;
- los identificadores de los casos de uso no se renumeran; un caso de uso retirado conserva su id, que no se reutiliza;
- cada concepto tiene una sola autoridad, y los demás documentos la enlazan;
- **un modelo para todas las interfaces y plataformas** (ADR-0032): una GUI o una aplicación móvil no crean casos de uso propios. Sus diferencias se expresan como escenarios, restricciones, requisitos suplementarios, capacidades y criterios de aceptación, y la aplicabilidad de cada caso de uso por plataforma vive en la Parte 3 del diseño, §13, que el script del modelo comprueba.

Análisis y diseño: arquitectura multiplataforma
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Evidencia con su nivel:** código, inventario reproducible, referencia, documental, inferido o pendiente (:doc:`Parte 3 </architecture/target-architecture-and-evolution>`). Una capacidad inferida no se declara demostrada.

- **Inventario estructural:** se obtiene con ``tools/experiments/architecture_inventory.py``; los documentos citan sus conteos, no los copian a mano en catálogos paralelos.

- **Reglas de dependencia:**

  - una regla de arquitectura entra en ``lint-imports`` cuando el código actual ya la cumple;
  - las reglas objetivo se documentan con su criterio de activación (Parte 3, §9.1);
  - ninguna regla vigente se desactiva.

- **Pruebas compartidas y específicas:**

  - los criterios de aceptación de un caso de uso son los mismos en todas las plataformas;
  - las pruebas de contrato se ejecutan en cualquier sistema;
  - las de cada capacidad, con la marca de su plataforma;
  - cada evidencia identifica plataforma, versión y commit.

No se usan: modelo de negocio, caso de negocio, modelo de análisis separado del diseño, plan de despliegue separado (el despliegue es el README) ni plan de gestión de configuración separado (lo cubre :doc:`ADR-0020 </architecture/decisions/adr-0020-repository-branching-and-lfs>`).

**Revalidación de la frase anterior (1.4.3):** la frase es de la versión 1.0 y ya no describe el repositorio. Desde entonces existen el :doc:`modelo y caso de negocio </business/business-model-and-case>`, los :doc:`modelos de análisis </analysis/index>` separados del diseño y la :doc:`gestión de configuración </standards/configuration-management>`. Sigue sin existir un plan de despliegue separado. Se conserva como antecedente.

3. Prácticas
------------

Implementación
~~~~~~~~~~~~~~

- **TDD:** prueba primero, código mínimo, refactorización (:doc:`ADR-0021 </architecture/decisions/adr-0021-tdd-and-windows-validation-without-ci>`).
- **Convenciones:** vocabulario, identificadores en inglés, docstrings y comentarios en español, :download:`guías de clean code <../../reference-material/clean-code-guidelines/README.md>` y :download:`principios de nombres <../../reference-material/naming-principles/clean-code-naming-principles.md>` (:doc:`ADR-0011 </architecture/decisions/adr-0011-code-conventions>`, :doc:`ADR-0019 </architecture/decisions/adr-0019-code-quality-tools>`).
- **Ramas:** ``main`` como línea base estable, ``develop`` como integración y ramas temporales por responsabilidad derivadas de ``develop``; la promoción a ``main`` sigue criterios explícitos (:doc:`estándar de ramas, commits y hooks </standards/git-branches-commits-and-hooks>`). La estrategia *trunk-based* de :doc:`ADR-0020 </architecture/decisions/adr-0020-repository-branching-and-lfs>` queda sustituida para las ramas; su decisión de alojamiento sigue vigente.

Propuestas frente a alcance aceptado
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Un flujo propuesto lleva ``[estado: ...; propuesto]``; un objetivo nuevo, el estado «candidato» en su especificación. En el plan de E3 ambos tienen el alcance «Propuesto» y en el diseño el candidato tiene el estado «Candidato». ``tools/requirements/check_requirements_model.py`` impide mezclar propuestas con requisitos aprobados.
- El descubrimiento funcional con referencias registra su evidencia en el análisis de requisitos (§15), con nivel L0 a L5 y localizador; no crea modelos ni identificadores por referencia.

.. _engineering-development-case-comprobaciones-locales-antes-de-integrar-en-main:

Comprobaciones locales antes de integrar en ``main``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Se ejecutan antes de integrar una rama temporal en ``develop`` y antes de promover ``develop`` a ``main`` (:ref:`estándar de ramas, §3 y §4 <standards-git-branches-commits-and-hooks-3-ciclo-de-vida-de-una-rama-temporal>`).

.. code-block:: text

   uv run python -m tools.verification.run_checks

Ejecuta, en orden, ``ruff format --check .``, ``ruff check .``, ``mypy``, ``lint-imports``, la verificación ``requirements`` (tres verificadores: ``tools/requirements/check_requirements_model.py``, con especificaciones, identificadores, secciones generadas, diseño, plan, registro de decisiones y trazabilidad; ``tools/governance/check_compliance.py``, con la matriz de cumplimiento, y, desde la 1.4.3, ``tools/governance/check_agent_workspace.py --git``, con los manifiestos y la identidad de las carpetas de ``.agents/workspace/``), la verificación ``docs`` (dos verificadores: ``tools/documentation/check_links.py``, con enlaces, anclas, etiquetas y términos, y ``sphinx-build -E -W --keep-going``) y ``pytest``, conserva la salida y el código de salida de cada uno y se detiene en el primero que falla (stop-on-error), con su código. No se usan tuberías ni truncados que oculten el código de salida real. Si alguna falla, no se hace commit, merge ni publicación. ``pytest`` informa al final los conteos por población (producto, verificadores, gobierno, documentación, herramientas e infraestructura de pruebas); el número total de pruebas no es evidencia del producto (:ref:`modelo de verificación, §11 <quality-verification-model-11-infraestructura-de-verificacion-120>`).

Cierre de cada iteración (evaluación)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. El Evaluador en Windows ejecuta ``uv run pytest -m windows`` en el entorno Windows.
2. Ejecutar las verificaciones manuales de Windows que indique el plan de la iteración.
3. Medir la memoria (RSS máxima) indicada en el plan.
4. Comparar el resultado con los criterios de evaluación del plan.
5. Actualizar la lista de riesgos y registrar las decisiones nuevas como ADR.
6. Escribir la evaluación en el plan de la iteración; el Responsable del proyecto decide si la iteración se cierra.

Herramientas del proyecto
~~~~~~~~~~~~~~~~~~~~~~~~~

Todas funcionan desde un clon del repositorio, sin herramientas externas al proyecto. Los nombres describen su responsabilidad, no la tarea que los creó. La ubicación responde a la responsabilidad principal: ``tools/<área>/`` para las herramientas de ingeniería, ``scripts/`` para las órdenes que opera quien instala o valida el producto, y ``.githooks/`` para los puntos de entrada de Git. El contrato, los consumidores y la disposición de cada mecanismo están en el :doc:`inventario de mecanismos </engineering/mechanism-inventory>`. Las que importan otras herramientas se ejecutan como módulo desde la raíz (``uv run python -m tools...``).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Herramienta
     - Responsabilidad
     - Alcance
   * - ``tools/verification/run_checks.py``
     - Las siete comprobaciones (formato, lint, tipos, arquitectura, requisitos, documentación y pruebas) con stop-on-error y el código de salida real de cada verificador; ``--record`` escribe el registro de la ejecución con la población de pytest
     - Reutilizable, cualquier sistema
   * - ``tools/requirements/check_requirements_model.py``
     - Especificaciones de casos de uso, identificadores y matriz de completitud del modelo de requisitos, leídos de Markdown o de reStructuredText (cada artefacto en un solo formato); cobertura y estados de la realización de los casos de uso y de su aplicabilidad por plataforma (Parte 3 del diseño); cobertura del plan de E3 y registro de decisiones (consistencia documental, no evidencia de implementación); ``--write`` regenera las secciones generadas; ``--documentation-root`` elige la raíz documental. Termina con 0 (coherente), 1 (incoherente) o 2 (rehúsa: falta una entrada canónica, un artefacto está en dos formatos o en uno no reconocido, un documento no se puede interpretar o una población esperada está vacía). El plan de E3 y el registro de decisiones están en sus propios módulos (``iteration_plan.py``, ``decision_register.py``), y la extracción de artefactos en ``requirements_sources.py``, que además compara la representación de dos raíces documentales (``python -m tools.requirements.requirements_sources --compare-root …``: 0 equivalentes, 1 diferencias, 2 rehúsa)
     - Reutilizable, cualquier sistema
   * - ``tools/governance/check_compliance.py``
     - Matriz de cumplimiento: identificadores, procedencia, tipos, estados, evidencia, secciones consecutivas y vista por ámbitos (``--write``). 0, 1 o 2 (falta la matriz o no tiene obligaciones)
     - Reutilizable, cualquier sistema
   * - ``tools/governance/check_agent_workspace.py``
     - Manifiestos del espacio de trabajo de agentes (:doc:`coordinación de agentes </project-management/agent-coordination>`, §19.5): campos obligatorios, rutas de reproducción, estado de integración, disposición de cada artefacto, SHA-256 de lo declarado y archivos no declarados; con ``--git``, que el commit de integración exista y que ``sha256_at_integration`` coincida; con ``--baseline``, carpetas o entradas desaparecidas respecto de otra revisión. 0 o 1
     - Propio (1.4.3)
   * - ``tools/documentation/``
     - ``layout.py`` (la raíz documental, una sola constante), ``anchors.py`` (anclas con las reglas de GitHub para ``README.md``; Sphinx no lee Markdown desde la 1.4.0), ``source_documents.py``, ``rst_reader.py`` y ``document_structure.py`` (lectura de documentos RST y su estructura común), ``readme_reader.py`` (enlaces y anclas de ``README.md``), ``generated_sections.py`` (vistas entre marcas, en Markdown o RST según el documento), ``check_links.py`` (enlaces, anclas, etiquetas y términos; ningún ``.md`` en la raíz documental; 0, 1 o 2), ``check_toctree.py`` (navegación) y ``document_disposition.py`` (matriz de disposición documental)
     - Reutilizable, cualquier sistema
   * - ``tools/repository/check_commit_message.py``
     - Convenciones de los mensajes de commit
     - Reutilizable, cualquier sistema
   * - ``tools/repository/git_hooks.py`` y ``.githooks/``
     - Hooks ``commit-msg`` (el validador decide si Git crea el commit) y ``pre-push`` (mensajes de los commits nuevos, HEAD publicado, árbol limpio y las comprobaciones de ``run_checks.py``; sin Git LFS desde ADR-0038); ``install`` (activa ``.githooks/`` con ``core.hooksPath``) y ``check``
     - Reutilizable, cualquier sistema con ``sh`` (Git for Windows lo incluye)
   * - ``scripts/acquire_ffmpeg.py``
     - Obtiene la build gestionada de ffmpeg desde su URL fechada, verifica los hashes del manifiesto y la instala fuera del repositorio, en los datos del usuario (ADR-0038, ADR-0039)
     - Reutilizable, cualquier sistema; la build que obtiene es la de Windows
   * - ``scripts/windows/validation_campaign.ps1``
     - Ejecuciones de la validación en Windows identificadas por commit, colas aisladas y evidencia
     - Reutilizable, Windows
   * - ``tools/research/reference_inventory.py``
     - Correspondencia uno a uno de un inventario de referencia con el árbol de su commit (``python -m tools.research.reference_inventory``)
     - Instrumento de investigación; resultado en ``doc/knowledge-base/research/kaupamex-inventory.md``
   * - ``tools/research/predecessor_disposition.py`` (retirado en la 1.3.0)
     - Matriz de disposición de los archivos del predecesor (instrucción 1.0.0)
     - Su responsabilidad terminó; resultado conservado en ``doc/project-management/succession/predecessor-inventory.rst`` (convertido a RST en la 1.4.0) (recuperable con ``git show 951c7cf:tools/research/predecessor_disposition.py``)
   * - ``tools/research/android_17_absence_searches.sh``
     - Búsquedas de ausencia reproducibles de las investigaciones sobre Android 17
     - Instrumento de investigación; resultados en ``doc/quality/experiments/android-17-absence-searches.md``
   * - ``tools/experiments/process_tree_termination.py``
     - Experimento de terminación de árboles de procesos (T33, ADR-0029), que la validación repite en Windows
     - Experimento; sus resultados históricos están en ``doc/quality/experiments/``
   * - ``tools/experiments/requirements_qualification.py``
     - Experimentos de cualificación de decisiones de requisitos (reintentos de yt-dlp, copia de SQLite, cadena de causas)
     - Experimento; resultados en ``doc/quality/experiments/requirements-qualification.md``
   * - ``tools/experiments/architecture_inventory.py``
     - Inventario estructural (módulos, clases por tipo, API pública, mecanismos variables, pruebas) y grafo de componentes con grimp
     - Experimento; resultados en ``doc/quality/experiments/architecture-inventory-linux.json``
   * - ``tools/experiments/execution_alternatives.py``
     - Comparación de alternativas de ejecución: arranque, concurrencia, cancelación bloqueada, descendientes, aislamiento ante fallos, event loop, coste de eventos, memoria, programa cliente
     - Experimento; resultados en ``doc/quality/experiments/execution-alternatives.md``

Mensajes de commit
~~~~~~~~~~~~~~~~~~

Estilo de Tim Pope, en inglés: asunto en imperativo de 50 caracteres como máximo, con mayúscula y sin punto final; una línea en blanco; cuerpo que explica qué y por qué, con líneas de 72 caracteres como máximo. El hook ``commit-msg`` lo comprueba en cada commit; también se puede comprobar a mano:

.. code-block:: text

   uv run python tools/repository/check_commit_message.py RUTA_DEL_MENSAJE

.. _engineering-development-case-procedimiento-de-commit-y-publicacion-stop-on-error:

Procedimiento de commit y publicación (stop-on-error)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Una vez por clon:** ``uv run python -m tools.repository.git_hooks install``. Los puntos de entrada están versionados en ``.githooks/``, pero Git no activa hooks al clonar ni versiona su configuración: ``install`` configura ``core.hooksPath = .githooks`` en el repositorio local (vale para todos sus worktrees) y ``uv run python -m tools.repository.git_hooks check`` termina con 1 si no están activados. El instalador retira de ``.git/hooks`` el stub que Git LFS pueda dejar (ADR-0038) y las copias que instalaba la versión anterior; si encuentra allí un hook ajeno u otro ``core.hooksPath``, no activa nada y termina con 1. Un clon donde los hooks se instalaron por copia antes de la 1.2.0 debe ejecutar ``install`` una vez.
2. **Commit:** el hook ``commit-msg`` valida el mensaje tal como Git lo guardará; si no cumple, Git no crea el commit y HEAD no cambia.
3. **Publicación:** ``git push``. El hook ``pre-push`` rechaza la publicación si algún commit nuevo tiene un mensaje inválido (también los creados sin hook), si lo publicado no es el HEAD verificado, si el árbol de trabajo tiene cambios o si ``tools/verification/run_checks.py`` falla. Cada paso termina con su propio código.
4. **Prohibido:** ``--no-verify``, push forzado y reescritura de la historia publicada de cualquier rama (:ref:`estándar de ramas, §7 <standards-git-branches-commits-and-hooks-7-preservacion-de-la-historia>`).
5. **Secuencias manuales:** el comando cuyo código decide si se continúa no puede ir seguido de una tubería, porque una tubería devuelve el código de su **último** comando (``validador | tail -1 && git commit`` continúa aunque el validador falle). Se ejecuta directamente, o con ``set -o pipefail``, o se guarda su salida en un archivo y se comprueba ``$?`` antes de resumirla:

.. code-block:: text

   uv run python -m tools.verification.run_checks > checks.log 2>&1; code=$?; tail -8 checks.log; [ "$code" -eq 0 ] || exit "$code"

**Incumplimiento histórico corregido:** el commit ``46b897e`` se publicó con dos líneas de cuerpo de 73 caracteres. La causa comprobada fue doble: no existía ningún hook ``commit-msg`` (solo los stubs de Git LFS en ``.git/hooks``), y el validador se ejecutó como ``check_commit_message.py ... | tail -1 && git commit``, de modo que ``&&`` evaluó el código de ``tail``. El commit se conserva sin reescribir; las pruebas negativas de ``tests/tools/repository/test_git_hooks.py`` demuestran la corrección.

.. _engineering-development-case-estados-del-producto-cinco-conceptos-distintos:

Estados del producto: cinco conceptos distintos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estado
     - Qué significa
     - Quién lo establece y con qué evidencia
   * - **Implementación completa** (``IMPLEMENTATION_COMPLETE``)
     - Todos los escenarios de los casos de uso del alcance están implementados
     - Agente de implementación; matriz del plan de la iteración
   * - **Verificación de desarrollo** (``DEVELOPMENT_VERIFICATION_PASSED``)
     - Las comprobaciones de ``tools/verification/run_checks.py`` pasan en el entorno de desarrollo (Linux), con las pruebas que no requieren Windows ni red
     - Agente de implementación; salida de ``tools/verification/run_checks.py`` sobre un commit identificado
   * - **Validación en la plataforma** (``WINDOWS_VALIDATION_PENDING`` / ``..._PASSED``)
     - Las pruebas ``windows`` y los pasos manuales pasan en Windows 10/11 x64 sobre el commit evaluado
     - Evaluador en Windows; registro de resultados de la campaña. La evidencia de Linux **nunca** cuenta como validación en Windows
   * - **Evaluación de la iteración**
     - Comparación de los resultados con los criterios del plan, riesgos y decisiones actualizados
     - Agente de implementación redacta; Responsable del proyecto decide el cierre
   * - **Aceptación final** (``FINAL_ACCEPTANCE_PENDING`` / ``..._ACCEPTED``)
     - El Responsable del proyecto acepta el producto de la iteración
     - Responsable del proyecto, solo con los resultados reales de Windows

Una prueba no ejecutada nunca cuenta como satisfactoria; se informa como pendiente o no ejecutable, con su motivo.

.. _engineering-development-case-definicion-de-terminado-por-cambio:

Definición de terminado (por cambio)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- El cambio tiene pruebas escritas antes del código.
- Las comprobaciones locales pasan (``tools/verification/run_checks.py``), y ninguna prueba toca los datos reales del usuario (la sesión de pruebas falla si cambia algún archivo del estado, de las descargas o de ``config.toml`` reales).
- Los nombres nuevos están en el vocabulario.
- Si el cambio toma una decisión de arquitectura, hay un ADR.

----

.. _engineering-development-case-4-descomposicion-del-trabajo:

4. Descomposición del trabajo
-----------------------------

Cada iteración se descompone en cuatro niveles. Los dos primeros son la parte predictiva; los dos últimos, la ágil. Desde la 1.4.3 (ADR-0041): la fase se declara por capacidad o producto de trabajo (§1.2), no para todo el producto, y una iteración de investigación de riesgos puede terminar en un experimento o una decisión con evidencia, no solo en software ejecutable.

.. code-block:: text

   Fase           Inicio, Elaboración, Construcción, Transición
   └─ Iteración   Elegida por riesgo (Elaboración) o por casos de uso pendientes (Construcción)
      └─ Slice    Incremento ejecutable de extremo a extremo que implementa un escenario de un caso de uso
         └─ Tarea Un cambio en un componente con TDD

Reglas:

- **Cada slice termina en algo que se ejecuta**, no en un componente o una capa terminados. Así los riesgos de integración aparecen pronto.
- **Cada tarea** tiene un identificador (``T01``, ``T02``…), un rol responsable, una prueba como criterio de terminado, sus dependencias explícitas, y cabe en un *pull request* que se revise de una sentada (:ref:`§5 <engineering-development-case-5-roles-y-duracion-de-las-iteraciones>`).
- **El primer slice de un proyecto** prepara el entorno (repositorio, ``pyproject.toml``, herramientas); es el único que no implementa un caso de uso.
- **El plan de cada iteración** muestra sus slices, sus tareas y el camino crítico.
- No se descompone por capas técnicas: contradice la estructura por componentes (:doc:`ADR-0016 </architecture/decisions/adr-0016-component-packages-and-flat-layout>`) y retrasa la integración hasta el final.

----

.. _engineering-development-case-5-roles-y-duracion-de-las-iteraciones:

5. Roles y duración de las iteraciones
--------------------------------------

.. _engineering-development-case-roles:

Roles
~~~~~

Los documentos nombran roles, nunca productos ni personas: así siguen siendo válidos si cambia la herramienta o quien la usa (:doc:`ADR-0023 </architecture/decisions/adr-0023-roles-and-scope-boxed-iterations>`).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Rol
     - Lo asume
     - Responsabilidades
     - No hace
   * - **Responsable del proyecto**
     - Una persona
     - Decide alcance y prioridades; acepta o rechaza los ADR; revisa e integra los *pull requests* en ``main``; decide el cierre de cada iteración
     - —
   * - **Agente de implementación**
     - Un asistente de IA
     - Redacta artefactos y propone ADR; escribe pruebas y código con TDD; ejecuta las comprobaciones locales; abre *pull requests*
     - No integra en ``main``, no acepta ADR y no ejecuta las pruebas ``windows`` (trabaja en un entorno Linux)
   * - **Evaluador en Windows**
     - Una persona (puede ser el Responsable del proyecto)
     - Ejecuta ``uv run pytest -m windows``, las verificaciones manuales y las mediciones de memoria al cerrar cada iteración; registra los resultados en el plan
     - —

Correspondencia con los roles de RUP: el Responsable del proyecto cubre jefe de proyecto, interesado y revisor de arquitectura; el Agente de implementación cubre analista, diseñador, implementador y diseñador de pruebas; el Evaluador en Windows cubre el rol de probador.

**Desarrollo mediante agentes (1.4.3):** la tabla anterior es la de un único agente. Cuando el Responsable autoriza varios agentes, el reparto, la propiedad de las autoridades, el aislamiento, la persistencia de hallazgos y la verificación independiente siguen la :doc:`coordinación de agentes </project-management/agent-coordination>`, y los recursos operativos (contexto común, contratos de rol, skills, espacio de trabajo persistente) están en ``.agents/`` del repositorio. Los roles de agente son responsabilidades de desarrollo, no actores del producto. Cuando el trabajo del Agente de implementación se reparte entre agentes, cada asignación nombra un *Agent Role* del catálogo (:ref:`coordinación de agentes, §16 <project-management-agent-coordination-16-catalogo-de-agent-roles>`); los tres roles de la tabla anterior no cambian. La autoridad del Responsable no cambia (:ref:`gobierno, §10 <project-management-governance-development-approach>`).

Duración: iteraciones delimitadas por alcance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Una iteración se cierra cuando cumple sus criterios de evaluación,** no al agotar un plazo. La velocidad del Agente de implementación no es una medida útil para planificar; las esperas posibles están en las decisiones del Responsable del proyecto y en la evaluación en Windows.
- **El avance se mide en tareas terminadas** sobre el total de la iteración, no en días.
- **Tamaño de una tarea:** un *pull request* que el Responsable del proyecto pueda revisar de una sentada; normalmente un cambio en un solo componente con sus pruebas.
- **Qué revisa el Responsable:** que las pruebas expresen el criterio de terminado y el escenario del caso de uso, y que se respeten el vocabulario y los ADR. La corrección del código la verifican las pruebas y las herramientas (:doc:`ADR-0024 </architecture/decisions/adr-0024-verification-by-tdd-and-review-focus>`).
- Si una iteración crece más de lo previsto, se divide moviendo slices a la siguiente iteración; no se alarga indefinidamente.

----

.. _engineering-development-case-revalidation:

6. Revalidación del caso de desarrollo (1.4.3, §97)
---------------------------------------------------

Los criterios de las versiones anteriores se escribieron para la cola de descargas del predecesor. No son condiciones universales del producto futuro.

6.1 Criterios históricos
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Criterio histórico
     - Dónde
     - ¿Sigue válido?
     - Alcance para el que vale
   * - Descargador: las fases, los hitos y la descomposición en slices se definieron sobre la cola de descargas
     - §1, §4
     - Sí, como configuración de ese alcance
     - Alcance heredado. Las capacidades nuevas (consumo, transformación, organización, productos de información) definen sus propios criterios de cierre cuando una iteración autorizada las incluya
   * - Casos de uso iniciales: seis significativos (UC-01 a UC-06) para el hito de Elaboración; UC-07 a UC-10 para Construcción (ajustado el 2026-11-25)
     - §1
     - Sí
     - Hito de arquitectura del ciclo de vida del alcance heredado. Los casos de uso significativos de la visión ampliada no están elegidos; elegirlos es una decisión de planificación pendiente
   * - Actualización de yt-dlp: procedimiento documentado como criterio de Construcción
     - §1; :doc:`procedimiento </engineering/yt-dlp-update-procedure>`
     - Sí, como procedimiento de una realización
     - La adquisición mediante yt-dlp (ADR-0002, SUP-S01). No define la adquisición como concepto (:ref:`modelo de productos de trabajo, §28 <knowledge-base-methodology-work-product-model-abstraction-levels>`): otras realizaciones (importación, acceso autorizado, integración con una fuente) tendrán sus propios procedimientos
   * - Pruebas Windows: ``pytest -m windows``, pasos manuales y memoria por el Evaluador en Windows; la evidencia de Linux nunca cuenta como validación en Windows
     - §1, §3 («Cierre de cada iteración», «Estados del producto»)
     - La regla de evidencia por plataforma es general; la campaña concreta es del alcance heredado
     - La regla vale para toda plataforma: cada plataforma se valida con evidencia propia identificada por plataforma, versión y commit (§2, «Pruebas compartidas y específicas»). La campaña T42 y sus pasos valen para la CLI en Windows x64
   * - Instalación del producto heredado: README verificado en Windows; instalación desde un clon nuevo por una persona ajena al desarrollo
     - §1 (Construcción, Transición)
     - Sí, para el alcance heredado
     - CLI instalada desde el repositorio en Windows. La distribución de ehangor por canales y plataformas está pendiente (D-27) y no hereda este criterio

6.2 Reconciliación con la dirección vigente
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Qué ofrece hoy este caso de desarrollo a cada tema de la dirección del producto y de la organización del desarrollo, y qué falta. La columna «Falta» registra condiciones del proceso, no requisitos del producto.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tema
     - Lo que el proceso ya ofrece
     - Falta (en el proceso)
   * - Visión ampliada
     - Principio de ADR-0041; madurez por capacidad (§1.2); un solo modelo de casos de uso para todas las interfaces y plataformas (§2)
     - Criterios de cierre por capacidad cuando una iteración autorizada incluya capacidades nuevas
   * - Consumo multilingüe
     - Casos de uso aceptados en su objetivo (UC-33 a UC-38) y necesidad NEED-13; investigaciones diferenciales de procesamiento de voz
     - Criterios de aceptación aprobados que permitan cualificar (sin ellos ningún veredicto es ``QUALIFIED``)
   * - Productos de información
     - Concepto en el :doc:`modelo conceptual </analysis/domain-model>`; ADR-0035 (orientación aceptada)
     - Representación y recuperación por operación, pendientes de cualificación (gobierno, §9)
   * - Procesamiento
     - Experimentos registrados con su entorno y evidencia; niveles de evidencia (§2, «Análisis y diseño»)
     - Decisiones D-28 (local o remoto, modelos, runtimes) pendientes; ningún mecanismo elegido
   * - Organización
     - UC-40 aceptado en su objetivo; modelo de comportamiento de la colección
     - Flujos propuestos sin aprobar
   * - Diferentes dispositivos
     - ADR-0032 (un motor, varias interfaces, capacidades por plataforma); regla de evidencia por plataforma (§6.1)
     - Evaluadores y entornos para plataformas distintas de Windows; topología no declarada (procesamiento en el mismo dispositivo, en otro autorizado, en servidor o reutilizando resultados siguen siendo alternativas)
   * - Desarrollo mediante agentes
     - :doc:`Coordinación de agentes </project-management/agent-coordination>` y ``.agents/``; gobierno, §10
     - Ninguna en este documento: lo amplía la coordinación
   * - Recuperación
     - En el producto: UC-06 implementado (recuperar y reanudar la cola), UC-23 aceptado sin implementar. En el desarrollo: espacio de trabajo persistente, hallazgos progresivos y recuperación de agentes interrumpidos (coordinación de agentes)
     - Distinguir siempre la recuperación del producto de la del proceso de desarrollo
   * - Verificación independiente
     - Siete comprobaciones con stop-on-error (§3); auditoría QA independiente después de integrar (coordinación de agentes, §8)
     - Ninguna nueva; la evidencia de una plataforma no se extrapola a otra
