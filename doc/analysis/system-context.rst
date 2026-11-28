.. _analysis-system-context:

====================
Contexto del sistema
====================

:Responsabilidad: delimitar ehangor: qué está dentro, con quién y con qué se relaciona.
:Estado: consolidado en la instrucción ehangor 1.0.0 a partir del :doc:`modelo de casos de uso </requirements/use-case-model>`, la :doc:`visión </product/vision>`, el :doc:`diseño </architecture/01-architecture>` y el :doc:`registro de dependencias </engineering/dependency-register>`. Describe la línea base **implementada** (CLI de Windows); las plataformas futuras se indican aparte.

1. Frontera
-----------

**Dentro del sistema:** el motor (cola persistente, coordinación de la ejecución, workers, extracción con yt-dlp como librería, localización y verificación de ffmpeg, diagnóstico) y su primera interfaz, la línea de comandos.

**Fuera del sistema:** las personas y los programas que lo usan, los sitios de medios, las herramientas externas que el sistema invoca y el sistema operativo con su sistema de archivos.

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
   flowchart LR
       User(["User"])
       ProgramClient(["Programa cliente"])
       Maintainer(["Mantenedor"])
       Timer(["Temporizador"])
       subgraph Ehangor["ehangor"]
           CommandLine["Línea de comandos"]
           Engine["Motor: cola, coordinación, workers"]
           QueueDatabase[("Base de la cola (SQLite)")]
       end
       MediaSite(["Media site"])
       SponsorBlock(["Servicio de SponsorBlock"])
       YtDlp["yt-dlp (librería)"]
       Ffmpeg["ffmpeg y ffprobe"]
       Deno["deno"]
       FileSystem[("Sistema de archivos")]
       OperatingSystem["Sistema operativo: procesos, Job Objects"]

       User --> CommandLine
       ProgramClient -. "contrato estructurado (SUP-I01)" .-> CommandLine
       Timer -. "programación (UC-21)" .-> Engine
       CommandLine --> Engine
       Engine --> QueueDatabase
       Engine --> YtDlp
       YtDlp --> MediaSite
       YtDlp --> Ffmpeg
       YtDlp --> Deno
       Engine -. "segmentos (UC-03 A18)" .-> SponsorBlock
       Engine --> FileSystem
       Engine --> OperatingSystem
       Engine -. "informe de diagnóstico (UC-16)" .-> Maintainer

       classDef default fill:#1e293b,stroke:#94a3b8,stroke-width:1px,color:#f1f5f9
       classDef external fill:#172032,stroke:#475569,color:#94a3b8
       classDef optional fill:#1e293b,stroke:#475569,stroke-dasharray:4 3,color:#94a3b8
       class MediaSite,SponsorBlock,YtDlp,Ffmpeg,Deno,FileSystem,OperatingSystem external
       class ProgramClient,Timer,SponsorBlock optional

Las líneas discontinuas son relaciones aceptadas pero sin implementar (programa cliente, temporizador, SponsorBlock, informe de diagnóstico).

2. Elementos externos
---------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Tipo
     - Relación
     - Estado
     - Fuente
   * - User
     - Actor principal
     - Usa la línea de comandos
     - Implementado
     - :doc:`Actores </analysis/actors>`
   * - Programa cliente
     - Actor principal (canal)
     - Usa las operaciones con un contrato estructurado
     - Aceptado, sin implementar (SUP-I01, D-17)
     - Idem
   * - Mantenedor
     - Actor secundario
     - Recibe el informe de diagnóstico; cualifica dependencias
     - Aceptado, sin implementar (UC-16, UC-27)
     - Idem
   * - Temporizador
     - Actor secundario
     - Abre las ventanas de ejecución
     - Aceptado, sin implementar (UC-21)
     - Idem
   * - Media site
     - Actor secundario
     - Responde a la extracción y la descarga; puede restringirlas
     - Implementado (restricciones: UC-11, sin implementar)
     - Idem
   * - Servicio de SponsorBlock
     - Actor secundario
     - Proporciona segmentos
     - Aceptado, sin implementar
     - Idem
   * - yt-dlp
     - Dependencia (librería)
     - Extracción, selección de formatos, descarga
     - Implementado (versión fijada, ADR-0002)
     - :doc:`Dependencias </engineering/dependency-register>`
   * - ffmpeg y ffprobe
     - Dependencia (programas)
     - Unión de audio y video, extracción de audio; comprobación de resultados
     - Implementado (build gestionada en Windows, ADR-0038)
     - Idem
   * - deno
     - Dependencia (programa)
     - Ejecuta el JavaScript de los sitios que lo exigen (yt-dlp-ejs)
     - Implementado
     - Idem
   * - Sistema de archivos
     - Actor secundario
     - Destino de descargas, parciales, reclamaciones y estado
     - Implementado
     - :doc:`Actores </analysis/actors>`
   * - Sistema operativo
     - Plataforma
     - Procesos de los workers; terminación del árbol (Job Objects en Windows, grupos de procesos en POSIX)
     - Implementado; validación en Windows pendiente
     - ADR-0013, ADR-0029

3. Plataformas futuras
----------------------

La aplicación gráfica de Windows y las aplicaciones de Android e iOS usarían el mismo motor (ADR-0032), con las restricciones de cada plataforma (en iOS no hay procesos; en Android la ejecución en segundo plano está limitada). Su contexto no se modela aquí: no están autorizadas y sus tecnologías no están seleccionadas.
