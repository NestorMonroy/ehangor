# Progreso por hito

## Hito 1 — Catálogo de interesados examinado

- **Examinado:** ver `stakeholder-catalogue.md`, §1.
- **Comprobado:** SH-03 procede de un único interesado «Autor y mantenedor»
  (visión 1.7 del predecesor); no hay rol «Mantenedor» en el gobierno; no hay
  registro de usuarios, entrevistas, encuestas ni reguladores; T42-D5 registra
  entradas retiradas por el sitio por derechos o normas.
- **Descartado:** crear interesados para hablantes, docentes, instituciones o
  reguladores (sin evidencia de existencia).
- **Falta:** aplicar en `stakeholders-and-needs.rst`; distinciones de §52;
  necesidades; procesos y escenarios; prototipos; gates.
- **Línea base de verificación (c882fdf, árbol limpio):** requisitos OK;
  cumplimiento OK (1086 obligaciones); enlaces 0 rotos; disposición 308/308 sin
  problemas.

## Hito 2 — Interesados y necesidades aplicados (`0c75628`)

- **Aplicado:** `stakeholders-and-needs.rst` §2 (SH-03, SH-04, SH-07), §2.1
  a §2.3 nuevos, §3 (P-C, P-D, P-E), §4.1 nuevo, §7; `business-objectives.rst`
  §1 y §3 (OBJ-05).
- **Comprobado:** enlaces 0 rotos; Sphinx `-E -W` sin avisos.
- **Descartado:** crear NEED para importación e interoperabilidad (los
  identificadores son de la coordinación): propuestas B-1 y B-2.

## Hito 3 — Distinciones de §52 y §106 (`12afac7`)

- **Aplicado:** `actors.rst` §2, §3.1, §5; `system-context.rst` §1, §3, §4, §8.
- **Corregido antes del commit:** borrador que ponía las bibliotecas
  integradas «dentro de la frontera» (contradecía el contexto, §1).

## Hito 4 — Procesos del usuario, escenarios y prototipos (`89e890a`, `d0f032b`)

- **Aplicado:** `processes.rst` §1.2, §5.1, §5.2 (ES-11 a ES-19), §5.3, §7.
- **Prototipos:** cuatro `.puml` con su SVG; `check_diagrams` sobre la carpeta:
  4 fuentes, 0 problemas.
- **Comprobado:** `salt` no funciona dentro de `@startuml` con PlantUML
  1.2026.10 (propuesta G-3).

## Hito 5 — Propuestas

- `proposals.md`: visión (A), necesidades por numerar (B), análisis
  estratégico (C), modelo conceptual (D), capacidades (E), requisitos (F),
  coordinación (G), decisiones del Responsable (H).
- **Pendiente para la coordinación:** regenerar la vista de disposición (G-1);
  fila del índice del workspace (G-2).

## Verificación sobre `1ac9965` (árbol limpio)

| Gate | Resultado |
|---|---|
| format | 230 archivos formateados |
| lint | sin problemas |
| types | sin problemas (217 fuentes) |
| architecture | 14 contratos cumplidos |
| requirements | modelo OK; cumplimiento OK (1086 obligaciones) |
| docs: enlaces | 0 rotos |
| docs: disposición | 308/308 filas sin problemas; **vista desactualizada** por los recuentos de enlaces y dependencias. Con la propuesta G-1 aplicada en el árbol, la comprobación pasa; restaurada antes de cualquier commit |
| docs: identidad de informes | 0 informes por versión |
| docs: diagramas | 34 fuentes, 0 problemas |
| docs: Sphinx `-E -W` | sin avisos |
| tests | 1142 pasadas, 16 deseleccionadas |
