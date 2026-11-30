# Hito 1 — Dominio (§157–§164, §101–§104, §107, §116–§119, §123)

Revisión de partida: `c882fdf` (`process/agent-development-reconciliation`).
Autoridad actualizada: `doc/analysis/domain-model.rst` §12 (nuevo), fila Q19 en §9,
cabecera; `doc/analysis/domain-dictionary.rst` DV-18, DV-19, cabecera.

## Qué se examinó

- `doc/analysis/domain-model.rst` completo (§2 a §11), `domain-dictionary.rst`
  (§1 a §6), `behavior-models.rst` (§1, §3), `processes.rst` (catálogo),
  `capabilities.rst` (§5, §6, §10), UC-33, UC-34, UC-36, UC-37, UC-38, UC-40
  (flujos alternativos), `continuity-plan.rst` §14.2 y §15.1.

## Qué se comprobó (Inspeccionado)

| Población | Reportado | Verificado | Nota |
|---|---:|---:|---|
| Conceptos con contrato | 28 | 28 | 20 cualificados, 8 candidatos; 3 pendientes sin contrato |
| Relaciones | 39 | 39 | RC-01..RC-40 sin RC-31 (no asignada, D-27/Q8) |
| Cardinalidades pendientes | 10 | 10 | 9 multiplicidades pendientes + RC-30 («pendiente (cómo)», cardinalidad «—»). Con criterio solo de multiplicidad serían 9 |
| Invariantes | 16 | 16 | IN-14..IN-16 candidatas |
| Preguntas | 18 | 18 → 19 | Texto de Q9–Q18 idéntico en §9, §9.1 y §9.2; Q19 nueva |

Método: recuento de filas de las tablas por identificador (script en línea sobre el RST).

## Hallazgos significativos

| Id | Ubicación | Descripción | Evidencia | Disposición | Destino |
|---|---|---|---|---|---|
| T-01 | DC-01, DC-02; diccionario «Identidad del contenido» | Identidad por «extractor» (vocabulario de yt-dlp) | Inspeccionado | `CONFLICT` con §101 (Adquisición ≠ yt-dlp) | Modelo §12.3; DV-18 |
| T-02 | DC-01, DC-10, BR-29 | Contenido «publicado por un sitio», resultado «que un job produce»: excluye lo importado | Inspeccionado | `ALREADY_COVERED` (DV-04, Q5, Q9) | Modelo §12.3 |
| T-03 | IN-04; DC-20; diccionario «Propiedad», «Instalación» | Reclamación, ruta, carpeta de estado (mecanismo ADR-0030) | Inspeccionado | `CONFLICT` con §8 del modelo (reclamación no es concepto) | Modelo §12.3; DV-18 |
| T-04 | DC-09; diccionario «Cancelar/detener/interrumpir» | `run`, `Ctrl+C` (CLI) | Inspeccionado | `EXTENDS_EXISTING` (BRF-02) | DV-18 |
| T-05 | DC-10 ejemplos | `info.json`, `.part` | Inspeccionado | Editorial | Modelo §12.3 |
| DV-19 | UC-38 A1; vocabulario *invalidated result* | «Invalidar» frente a vigencia/existencia (IN-14, §164) | Inspeccionado | `NEW_CANDIDATE` (divergencia) | Diccionario §6 |
| Q19 | §164 | Unir/dividir segmentos de una transcripción sin flujo ni regla | UC-33 A6, UC-36 A3, DC-26 (Inspeccionado) | `NEW_CANDIDATE` (pregunta) | Modelo §9, §12.8 |
| VR | §2.5 *Voice Reference* | El descarte es por exclusión de alcance (visión §9), no por ajenidad al dominio | Inspeccionado | Precisión de motivo, estado sin cambio | Modelo §12.2 |
| IMP | capacidades §10 | «Importación de resultados sin necesidad registrada» frente a flujos propuestos y R-48 | Inspeccionado | `CONFLICT` (tensión) | Propuesta a capacidades (hallazgos 05) |

Conformes con §101 (sin tecnología en la definición): Transcripción/Whisper,
Traducción/Qwen, Contenido/FFmpeg, Proyecto/SQLite, Reproducción/VLC, Modelo/GGUF.

## Qué se descartó

- Añadir conceptos, relaciones o invariantes: ninguna evidencia nueva lo exige (§157, §116).
- Una invariante nueva para la correspondencia entrada–resultado en lotes (SR-12):
  la responsabilidad ya está en IN-05 (nivel de resultado) y RC-36 (nivel de segmento);
  inferencia del análisis.
- Modelo de estados para revisión, modelo, recurso o índice: ninguna regla distingue
  condiciones que cambien lo que se puede hacer (§12.9). `behavior-models.rst` no se toca.

## Qué falta / restricciones

- Q1–Q19 siguen pendientes del Responsable; Q9, Q11 y Q13 quedan restringidas, no respondidas.
- Las correcciones de T-01, T-03, T-04 (definiciones aprobadas) son del Responsable.

## Verificación

- `uv run sphinx-build -E -W -q -b html doc /tmp/w143-domreq-out/html`: sin avisos.
