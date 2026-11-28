.. _architecture-decisions-adr-0040-reference-material-outside-the-documentation:

====================================================================
ADR-0040: Material de referencia fuera de la documentación activa
====================================================================

:Estado: Aceptada
:Fecha: 2026-11-28
:Autoridad: instrucción operativa ehangor 1.4.0, §125 a §131, emitida por el Responsable.
:Ajusta: :doc:`ADR-0025 </architecture/decisions/adr-0025-reference-material-distribution>` (el material se sigue distribuyendo con el proyecto; cambian su ubicación y la forma de presentarlo).

Contexto
--------

ADR-0025 decidió distribuir con el proyecto, sin modificarlas, las guías de clean code y los principios de nombres que :doc:`ADR-0011 </architecture/decisions/adr-0011-code-conventions>` hace obligatorios. En la 1.3.0 eran 58 documentos Markdown en ``doc/knowledge-base/references/``, construidos con MyST y con sus avisos apartados de ``-W``. La instrucción 1.4.0 fija reStructuredText como único formato de la documentación activa: 0 documentos Markdown en ``doc/`` y MyST retirado de la construcción, preservando el material original conforme a su naturaleza.

Hechos comprobados el 2026-11-28:

- El material se añadió al predecesor en ``3af18d5`` y se importó sin cambios en ``fd20093``.
- ``b653aa9`` modificó 7 de los 58 archivos (enlaces absolutos reescritos en seis guías y finales de línea en los principios de nombres): el material ya no era exactamente el entregado.
- Los documentos propios citan 11 veces una guía concreta (``:doc:``) y 5 veces el índice del material (``knowledge-base/references/index``, que se conserva).

Opciones consideradas
---------------------

1. **Convertir el material a RST.** Lo modifica (RF7 del :doc:`estándar de referencias </standards/references-and-external-research>`) y deja de ser el original.
2. **Mantenerlo en Markdown dentro de** ``doc/`` **con MyST.** Contradice el formato único y obliga a conservar MyST y el filtro de avisos de terceros.
3. **Mantenerlo en** ``doc/`` **y excluirlo de la construcción.** Siguen existiendo documentos Markdown en la raíz documental, sin publicar ni comprobar.
4. **Retirarlo del repositorio y citar su origen.** ADR-0011 lo hace obligatorio y su origen anterior al predecesor no está verificado.
5. **Conservarlo tal como se entregó fuera de** ``doc/`` **y presentarlo con una página RST propia** que lo identifique y enlace sus archivos originales.

Decisión
--------

**Opción 5:**

- **Ubicación:** ``reference-material/`` en la raíz del repositorio, con la estructura original (``clean-code-guidelines/``, ``naming-principles/``). Solo se trasladan: los 58 archivos son idénticos byte a byte a los entregados (los 7 modificados por ``b653aa9`` recuperan su contenido).
- **Presentación:** :doc:`material de referencia </knowledge-base/references/index>` (RST, propio) registra su identidad, su procedencia, sus limitaciones y el inventario de los 58 archivos.
- **Enlaces:** los documentos propios enlazan cada archivo con el rol ``:download:``. El sitio publica una copia exacta, la construcción con ``-W`` falla si el archivo falta y ``check_links`` comprueba la misma ruta.
- **Distribución:** no cambia. Sigue sin requerir una entrada propia en ``LICENSE`` (ADR-0025).

Consecuencias
-------------

- ``doc/`` no contiene material de terceros: el filtro de avisos de terceros de ``conf.py`` y la clasificación de terceros de ``check_links`` pierden su objeto y se retiran con MyST.
- El material deja de publicarse como páginas HTML: se publica como archivos originales descargables. Sus enlaces internos absolutos no resuelven, como antes.
- La matriz de disposición documental deja de listar los 58 archivos, porque cubre la raíz documental; su disposición queda en esta decisión y en la página del material.
- Un cambio en ``reference-material/`` es una modificación del material de terceros y está sujeto a RF7.
