.. _architecture-decisions-adr-0041-early-investigation-and-evidence-based-approval:

==============================================================================
ADR-0041: Investigación temprana y aprobación proporcional a la evidencia
==============================================================================

:Estado: Orientación aceptada: el principio y la tabla de orientación son disposición del Responsable (instrucción ehangor 1.4.3, §93). Los criterios de aprobación y las consecuencias sobre el caso de desarrollo son redacción propuesta del agente de análisis, pendiente de revisión del Responsable.
:Fecha: 2026-11-30
:Autoridad: instrucción operativa ehangor 1.4.3, §93 (revalidación de ADR-0022), emitida por el Responsable.
:Ajusta: :doc:`ADR-0022 </architecture/decisions/adr-0022-hybrid-approach-and-task-decomposition>`, decisión 1 (regla de equilibrio «se fija de antemano lo que es caro cambiar»). Las decisiones 2 a 4 de ADR-0022 (descomposición en fase, iteración, slice y tarea; término *slice*; sin descomposición por capas) siguen vigentes, con la lectura del primer nivel que da el apartado «Consecuencias».
:Relación: aplicada en el :ref:`caso de desarrollo, §0 <engineering-development-case-approach>`; fundamentos de las fuentes en la :ref:`integración de marcos, §17 <knowledge-base-methodology-framework-integration-methodological-reconciliation>`.

Contexto
--------

ADR-0022 (2026-11-23) declaró el enfoque híbrido con esta regla: «Se fija de antemano lo que es caro cambiar (alcance, arquitectura, contratos entre componentes, plataforma, licencias) y se decide durante la iteración lo que es barato cambiar». La regla se escribió al planificar la iteración E1 de la cola de descargas, con una plataforma objetivo (Windows x64, ADR-0004) y una interfaz (CLI, ADR-0001).

Desde entonces ocurrieron hechos registrados en el :doc:`índice de decisiones </architecture/decisions/index>` que muestran que varias de esas fijaciones tempranas tuvieron que aclararse o revisarse con evidencia posterior:

- ADR-0004 (plataforma Windows x64) fue **aclarada** por ADR-0032: primera plataforma, no restricción permanente.
- ADR-0001 (alcance: cola de descargas sin GUI) fue **aclarada** por ADR-0032: la CLI es la primera interfaz.
- ADR-0008 (pool de workers en procesos) fue **acotada** por ADR-0032 y **revisada** por ADR-0034 como mecanismo de escritorio.
- ADR-0005 (ffmpeg en el repositorio) fue **reemplazada** por ADR-0038.

La visión pasó de una herramienta de descarga a un producto para obtener, conservar, organizar y aprovechar contenido multimedia y la información derivada (:doc:`visión </product/vision>`, §1), y la implementación existente pasó a considerarse una realización histórica de necesidades, restricciones y decisiones concretas (instrucción 1.4.3, §3). Evaluación de esta revalidación (no es un hecho comprobado, sino el motivo de la instrucción 1.4.3, §93): en ese contexto la regla invita a **aprobar** pronto lo costoso aunque la incertidumbre que lo rodea no esté resuelta, y no distingue **investigar** de **aprobar**.

Fuentes examinadas (pasajes en la :ref:`integración de marcos, §17.1 <knowledge-base-methodology-framework-integration-reconciliation-sources>`):

- **BABOK v3, 3.1.4 .1:** los enfoques de planificación forman un continuo entre predictivos y adaptativos, y una misma iniciativa puede usar enfoques distintos; la planificación se repite y el enfoque dice cómo se alteran los planes.
- **PMBOK 8, Estándar, 4.3.1:** entre las variables por entregable están la **facilidad de cambio** (si incorporar cambios es difícil o costoso, un enfoque predictivo puede ser óptimo), la **certeza de los requisitos** y el **riesgo** (los enfoques adaptativos pueden ayudar a gestionar riesgo e incertidumbre). La fuente sostiene la regla histórica y, a la vez, que la incertidumbre de los requisitos y el riesgo pesan en sentido contrario; por eso la combinación no se resuelve con una regla única por coste.
- **RUP:** sin texto fuente en el entorno. Que la Elaboración resuelva riesgos de arquitectura mediante iteraciones se toma de la instrucción 1.4.3 (§95) como adaptación, no como cita.

Opciones consideradas
---------------------

1. **Conservar la regla de ADR-0022.** Descartada: lleva a fijar arquitectura, plataforma y contratos antes de conocer los escenarios y restricciones de la visión ampliada; los hechos del contexto muestran que esas fijaciones se revisaron después.
2. **Decidir todo lo más tarde posible** (extremo adaptativo). Descartada: lo costoso, riesgoso o difícil de revertir necesita conocerse pronto; posponer su **investigación** traslada el riesgo al final.
3. **Separar investigación y aprobación** (principio de la instrucción 1.4.3, §93). Elegida.

Decisión
--------

1. **Principio:** *investigar tempranamente aquello que sea costoso, riesgoso o difícil de revertir; aprobarlo cuando exista evidencia suficiente y una justificación proporcional.*

2. **Orientación** (tabla de la instrucción 1.4.3, §93):

   .. list-table::
      :header-rows: 1
      :widths: auto

      * - Práctica anterior (ADR-0022)
        - Orientación requerida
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

3. **Qué hace temprana una investigación** (propuesto): una cuestión se investiga pronto cuando cumple al menos una de estas condiciones, que se declaran al abrirla: su cambio posterior es costoso; su fallo tiene consecuencias graves (riesgo); revertirla es difícil (datos del usuario, licencias, compromisos con canales o terceros, formatos persistidos). Investigar pronto no autoriza implementar ni aprobar.

4. **Qué hace suficiente la evidencia y proporcional la justificación** (propuesto): una aprobación de algo costoso, riesgoso o difícil de revertir declara

   - la incertidumbre que resuelve y la necesidad o el riesgo de los que procede;
   - las alternativas consideradas y el motivo de cada descarte;
   - la evidencia con su nivel (Declarado, Inspeccionado, Cubierto por pruebas, Ejecutado, Evaluado, Cualificado), sin presentar una inferencia como hecho; cuanto más costoso o irreversible, más alto el nivel exigible, y la evidencia que no discrimina entre alternativas no cuenta para elegir entre ellas;
   - qué la haría revisar (condición de revalidación).

   La aprobación sigue siendo del Responsable cuando la decisión le está reservada (:ref:`gobierno, §2 <project-management-governance-2-roles-y-autoridades>`). Un experimento satisfactorio no aprueba por sí mismo una arquitectura completa (instrucción 1.4.3, §95).

5. **Lo barato de cambiar** (implementación interna de un componente, orden de las tareas de un slice) se sigue decidiendo durante la iteración, como en ADR-0022.

Consecuencias
-------------

- El :ref:`caso de desarrollo, §0 <engineering-development-case-approach>` sustituye la regla de equilibrio por este principio y conserva la regla histórica como antecedente.
- **Lectura del primer nivel de la descomposición de ADR-0022 (decisión 2):** la fase no es un estado global del producto. La madurez se evalúa por capacidad y por producto de trabajo (:ref:`caso de desarrollo, §1.2 <engineering-development-case-maturity>`); una iteración del alcance heredado puede estar en Construcción mientras la visión ampliada sigue en Inicio o Elaboración. Slice y tarea no cambian.
- Las decisiones aceptadas no se reabren por este ADR: siguen vigentes hasta que una evidencia nueva motive su revalidación con el mecanismo de este registro. La auditoría individual de los ADR históricos es otra actividad de la instrucción 1.4.3 (Parte XVII).
- ADR-0022 conserva su texto y su estado; recibe una nota que remite aquí.
- Riesgo de la decisión: aprobar con evidencia insuficiente bajo presión de calendario. Mitigación: los cuatro elementos del punto 4 y la verificación independiente de la :doc:`coordinación de agentes </project-management/agent-coordination>`.
