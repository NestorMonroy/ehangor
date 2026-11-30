# Cláusula vigente de las App Store Review Guidelines (§171)

## Consulta

| Campo | Valor |
|---|---|
| Fuente | Apple, «App Review Guidelines», `https://developer.apple.com/app-store/review/guidelines/` (página en inglés) |
| Fecha de consulta | 2026-11-30 (UTC) |
| Versión mostrada por la página | «Last Updated: October 16, 2026» (línea literal de la página, enlazada a una noticia de Apple Developer) |
| Medio | Búsqueda web y lectura de la página con la herramienta de obtención del entorno, en dos tramos (la página tiene unos 121 000 caracteres); no se usó navegador |
| Nivel de evidencia | Documental (fuente oficial primaria), citada textualmente. La interpretación de abajo es evaluación del investigador, no de Apple |

## Texto literal

**5.2 Intellectual Property (introducción).** «Make sure your app only
includes content that you created or that you have a license to use. Your app
may be removed if you've stepped over the line and used content without
permission. […] Laws differ in different countries and regions, but at the
very least, make sure to avoid the following common errors:»

**5.2.2 Third-Party Sites/Services.** «If your app uses, accesses, monetizes
access to, or displays content from a third-party service, ensure that you are
specifically permitted to do so under the service's terms of use.
Authorization must be provided upon request.»

**5.2.3 Audio/Video Downloading.** «Apps should not facilitate illegal file
sharing or include the ability to save, convert, or download media from
third-party sources (such as Apple Music, YouTube, SoundCloud, Vimeo, etc.)
without explicit authorization from those sources. Streaming of audio/video
content may also violate Terms of Use, so be sure to check before your app
accesses those services. Authorization must be provided upon request.»

**2.5.2 (relacionada, código descargado).** «Apps should be self-contained in
their bundles, and may not read or write data outside the designated container
area, nor may they download, install, or execute code which introduces or
changes features or functionality of the app, including other apps. […]»

## Comparación con lo ya registrado

- `requirements-analysis.rst` (tabla de fuentes, fila «Apple, App Review
  Guidelines 5.2.3») y `risk-list.rst` (R-34) resumen 5.2.3 con el mismo
  contenido; la fila del análisis anota «La página no muestra fecha de
  versión». La consulta de hoy sí encuentra la línea «Last Updated: October
  16, 2026»: hecho nuevo, sin cambio de contenido de la cláusula respecto al
  resumen registrado.
- `multiplatform-organization-analysis.rst` §9.5 (lectura del 2026-11-29)
  cita 2.5.2, 2.4.2 y 5.2.3; coincide.

## Interpretación por comportamiento, derechos, fuente y canal (evaluación)

| Dimensión | Lo que dice la cláusula | Consecuencia para ehangor (evaluación, no decisión) |
|---|---|---|
| Comportamiento | Restringe la *capacidad* de guardar, convertir o descargar medios de fuentes de terceros, y la de facilitar compartición ilegal | Lo que se evalúa es la función ofrecida por la app, no la biblioteca que la implementa. No nombra yt-dlp; tampoco lo exime |
| Derechos | La condición es la «autorización explícita de esas fuentes», aportable si se pide | Adquirir contenido propio del usuario o de fuentes que lo autorizan explícitamente no es el caso que la cláusula excluye; el caso del dueño del contenido (visión) requiere poder demostrar esa autorización |
| Fuente | Ejemplos: Apple Music, YouTube, SoundCloud, Vimeo | Las fuentes que la visión cita como típicas están entre los ejemplos; sin autorización de la fuente, la capacidad de descarga desde ellas queda fuera de lo admisible en este canal |
| Canal | Es una regla de revisión de la App Store | Restringe la distribución por la App Store (y por tanto el canal habitual de iOS/iPadOS). No es una regla técnica del sistema operativo; otros canales de iOS no se investigaron aquí y no se proponen como vía para evitar la regla |

## Lo que no se concluye

- No se concluye que yt-dlp esté prohibido por nombre ni que lo esté en otras
  plataformas.
- No se propone ningún mecanismo para eludir la revisión (§171).
- No se elimina la capacidad de adquisición del producto: en iOS siguen
  siendo candidatas las capacidades que no guardan medios de terceros sin
  autorización (importar, reproducir, organizar, transcribir, traducir,
  consumir resultados ya generados, adquirir contenido autorizado), §172.
- No se evaluó la aplicación real de la cláusula por Apple (casos de
  rechazo): los hilos de foros encontrados en la búsqueda no se leyeron ni se
  usan como evidencia.
