.. _architecture-decisions-adr-0001-project-scope:

=====================================================
ADR-0001: Alcance inicial — cola de descargas sin GUI
=====================================================

:Estado: Aceptada
:Fecha: 2026-11-22
:Revalidación (1.4.3): RESTRICT — alcance del descargador heredado y de la CLI como primera interfaz; ver la :ref:`auditoría del índice <architecture-decisions-index-revalidation-audit>`.
:Nota: el proyecto y su paquete se llaman ``queued-media-downloader`` / ``queued_media_downloader`` desde :doc:`ADR-0015 </architecture/decisions/adr-0015-project-and-package-name>`; el producto sucesor se llama ``ehangor`` (:doc:`ADR-0037 </architecture/decisions/adr-0037-product-identity-ehangor>`).
:Nota (2026-11-26): la interfaz gráfica sigue diferida; las necesidades que una GUI satisfaría están en los casos de uso, y el contrato para otros programas es SUP-I01 (D-17). Ver la :ref:`reconciliación de exclusiones <requirements-requirements-analysis-12-reconciliacion-de-exclusiones>`.

Contexto
--------

El proyecto se llama *yt-dlp-gui-clone*, pero en la etapa de análisis se separó el motor de la interfaz. Se evaluaron tres alcances: descarga simple, cola con varias descargas y GUI completa.

Opciones consideradas
---------------------

1. **Descarga simple:** una URL por ejecución. Insuficiente para playlists y para uso continuado.
2. **Cola con varias descargas:** motor reutilizable que gestiona trabajos, progreso, cancelación y reanudación.
3. **GUI completa:** interfaz gráfica además del motor.

Decisión
--------

El alcance inicial es una **cola con varias descargas, sin GUI**. El proyecto usa yt-dlp como librería de Python, no como ejecutable externo.

Consecuencias
-------------

- La interacción inicial es por línea de comandos (CLI).
- El motor debe diseñarse para que una GUI futura lo consuma sin cambios: eventos de progreso, comandos de cancelación y estado persistente expuestos por interfaces, no por salida de consola.
- Las decisiones de concurrencia (:doc:`ADR-0008 </architecture/decisions/adr-0008-process-based-worker-pool>`), playlists (:doc:`ADR-0009 </architecture/decisions/adr-0009-playlist-expansion-into-jobs>`) y persistencia (:doc:`ADR-0010 </architecture/decisions/adr-0010-sqlite-persistent-queue>`) derivan de este alcance.
