# Inventario de kaupamex-docs

- **Responsabilidad:** estado de investigación de **cada** elemento de la base cognitiva y de la normativa de `kaupamex-docs`, con su profundidad de examen, su aplicabilidad y su relación con ehangor. Es la **frontera de continuación** persistida de esa investigación: quien la retome parte de aquí, sin depender del contexto de una conversación.
- **Estado:** autoridad persistente, establecida en la instrucción ehangor 1.1.1 el 2026-11-27. Se actualiza cuando cambia el estado de un elemento.
- **Referencia:** `https://github.com/jcg-admin/kaupamex-docs.git`, rama `feature/vm-x2hokp-orm-root`, commit `8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f`. Un `git fetch` de la rama el 2026-11-27 devolvió el mismo commit: sigue siendo la referencia adecuada y no se volvió a descargar la historia.
- **Datos:** [kaupamex-inventory.csv](kaupamex-inventory.csv), una fila por elemento. La tabla del §3 se genera desde ese archivo con `scripts/experiments/reference_inventory.py`, que **falla** si falta o sobra un elemento respecto del commit, o si un estado es desconocido, y **rehúsa** si no puede leer la referencia o la población está vacía. Su ejecución del 2026-11-27: población 278, filas 278, 0 problemas, código 0.
- **Análisis:** las conclusiones están en el [análisis de kaupamex-docs](kaupamex-analysis.md); este documento registra la cobertura.

## 1. Estados y profundidades

| Estado | Significado |
|---|---|
| `NOT_EXAMINED` | Inventariado, sin inspección sustantiva |
| `PARTIALLY_EXAMINED` | Inspección parcial |
| `EXAMINED` | Examinado con la profundidad declarada en su fila |
| `RECONCILED` | Contrastado con las autoridades de ehangor relacionadas |
| `QUALIFIED` | Aplicabilidad evaluada con criterios y evidencia (la columna «Aplicabilidad» da la clasificación) |
| `EXCLUDED` | Excluido con su justificación en la columna «Relación» |
| `BLOCKED` | No se puede continuar su evaluación |

Inventariar no es leer, leer no es comprender, comprender no es evaluar la aplicabilidad y evaluarla no es adoptar.

**Profundidades declaradas:**

| Profundidad | Qué se examinó |
|---|---|
| Leído completo | Todo el texto |
| Estructura completa | **Todos** los encabezados, los metadatos, las definiciones en negrita, los enunciados normativos (`DEBE`, `prohibido`, `prevalece`…) y las referencias `:ref:` y `:doc:`, extraídos sin truncar de cada archivo; más la lectura de las secciones citadas en la fila. No es una lectura completa de la prosa |
| Secciones leídas | Las secciones nombradas, completas |
| Título y estructura | Título y encabezados, suficientes para confirmar la categoría que justifica la exclusión |
| Ninguna | Sin inspección; la fila justifica por qué no hace falta en esta etapa |

La extracción es reproducible: un script lee cada archivo del commit con `git show` y emite su estructura; no examina los PDF.

**Profundidad necesaria por área**, justificada por el uso que ehangor hace de cada una:

| Área | Profundidad necesaria | Motivo |
|---|---|---|
| Fundamentos | Leído completo | Son la base de la jerarquía de requisitos de ehangor |
| Normativa (principios, convenciones, clasificación, plantillas de requisitos, procedimientos relacionados) | Estructura completa y secciones citadas | Su forma de establecer, aplicar y verificar normas alimenta la infraestructura normativa de la 1.2.0 |
| UML | Estructura y correspondencia con la fuente | Es una adaptación de las Horas 1 a 13 de un libro que ehangor consulta directamente |
| PMBOK | Estructura; §5 y §6 de la gestión de requisitos | Es una síntesis de PMBOK 7; ehangor usa PMBOK 8 |
| BPM y modelado de negocios | Estructura de las síntesis | Solo se usa la distinción entre proceso y procedimiento y la noción de repositorio de procesos |
| COSMIC, OAIS | Las piezas citadas; el resto se excluye | El dimensionamiento y la retención están diferidos |
| Herramientas de agentes, ERP, Odoo, OAuth, curso de C++, arquitectura hexagonal | Título y estructura | Ajenas al producto o a la etapa |

## 2. Frontera de continuación

| Grupo | Elementos | Estado | Condición para continuar |
|---|---|---|---|
| `cosmic/cosmicnfr.txt` | 1 | `PARTIALLY_EXAMINED` (antes `NOT_EXAMINED`; definiciones leídas en la 1.1.1) | Capítulos 3 a 7 (selección y clasificación de términos, medición): al cualificar los RNF (1.5.0) |
| Elementos `EXAMINED` sin clasificación de aplicabilidad | 46 (ver la tabla) | `EXAMINED` | Solo se cualifican si una actividad los necesita; ninguno bloquea la 1.2.0 |
| Corpus bibliográfico excluido (BPM, COSMIC, OAIS, PMBOK 7) | 27 | `EXCLUDED` | Reingresa cuando se decida dimensionar (COSMIC), retener (OAIS) o verificar una cita concreta |
| Áreas ajenas al producto | 134 | `EXCLUDED` | No reingresan salvo un cambio de alcance |
| `mapa-skills-a-hogar-documental.rst` | 1 | `EXCLUDED` | Ídem |

**Lo que sigue pendiente de lectura completa** (profundidad mayor que la estructural) se decide por necesidad, no por cobertura: los procedimientos y estándares marcados `EXAMINED` se leerán completos si la 1.2.0 los toma como base de una norma propia.

## 3. Inventario por elemento (generado)

<!-- reference-inventory:start -->
Commit `8fa9ef9bf46bf72ac2ffdb6468123b1a3e86cc4f`. Elementos: **278**.

| Área | Total | `PARTIALLY_EXAMINED` | `EXAMINED` | `QUALIFIED` | `EXCLUDED` |
|---|---|---|---|---|---|
| agentes-claude-code | 3 | 0 | 0 | 0 | 3 |
| bpm | 26 | 0 | 9 | 3 | 14 |
| configuracion-claude-code | 4 | 0 | 0 | 0 | 4 |
| cosmic | 14 | 1 | 1 | 2 | 10 |
| cs106x-abstracciones | 12 | 0 | 0 | 0 | 12 |
| entorno-claude-code | 4 | 0 | 0 | 0 | 4 |
| erp-netsuite | 18 | 0 | 0 | 0 | 18 |
| estandares | 2 | 0 | 2 | 0 | 0 |
| estandares/metodologia | 15 | 0 | 6 | 8 | 1 |
| estandares/plantillas | 17 | 0 | 3 | 14 | 0 |
| fundamentos | 12 | 0 | 0 | 12 | 0 |
| harness-engineering | 21 | 0 | 0 | 0 | 21 |
| herramientas-claude-code | 4 | 0 | 0 | 0 | 4 |
| hexagonal-architecture | 1 | 0 | 0 | 0 | 1 |
| hooks-claude-code | 34 | 0 | 0 | 0 | 34 |
| learning-by-doing | 2 | 0 | 1 | 1 | 0 |
| modelado-negocios | 7 | 0 | 4 | 3 | 0 |
| oais | 3 | 0 | 0 | 1 | 2 |
| oauth-browser-based-apps | 6 | 0 | 0 | 0 | 6 |
| odoo-entorno-desarrollo | 27 | 0 | 0 | 0 | 27 |
| plantuml-guide | 4 | 0 | 2 | 2 | 0 |
| pmbok | 5 | 0 | 1 | 3 | 1 |
| principios | 4 | 0 | 2 | 2 | 0 |
| procedimientos | 13 | 0 | 10 | 3 | 0 |
| raíz | 3 | 0 | 2 | 1 | 0 |
| restricciones | 2 | 0 | 2 | 0 | 0 |
| uml | 15 | 0 | 1 | 14 | 0 |
| **Total** | **278** | 1 | 46 | 69 | 162 |

| Elemento | Área | Categoría | Profundidad | Estado | Aplicabilidad | Relación con ehangor |
|---|---|---|---|---|---|---|
| `base-cognitiva/agentes-claude-code/agente-caps.rst` | agentes-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Configuración interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/agentes-claude-code/agente-definicion.rst` | agentes-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Configuración interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/agentes-claude-code/index.rst` | agentes-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Configuración interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/bpm/bpm-01-introduccion.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-02-gestion-procesos.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-03-modelado-procesos.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-04-analisis-procesos.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-05-medicion-desempeno.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-06-tecnologia-transformacion.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-07-organizacion-cultura.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-08-gestion-empresarial.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-08-tecnologia-transformacion.pdf` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-09-apendices.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-11-12-ac.pdf` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-bravo-definiciones.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-bravo-gestion-procesos.rst` | bpm | Metodológico (síntesis) | Estructura completa | `EXAMINED` | — | Gestión por procesos |
| `base-cognitiva/bpm/bpm-bravo-gestion-procesos.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-cbok-analisis-procesos.rst` | bpm | Metodológico (síntesis) | Estructura completa | `EXAMINED` | — | Gestión por procesos |
| `base-cognitiva/bpm/bpm-cbok-apendices.rst` | bpm | Metodológico (síntesis) | Estructura completa | `EXAMINED` | — | Gestión por procesos |
| `base-cognitiva/bpm/bpm-cbok-gestion-empresarial.rst` | bpm | Metodológico (síntesis) | Estructura completa | `EXAMINED` | — | Gestión por procesos |
| `base-cognitiva/bpm/bpm-cbok-gestion-procesos.rst` | bpm | Metodológico | Estructura completa | `QUALIFIED` | ADAPT | Proceso y dueño de proceso (proceso y valor) |
| `base-cognitiva/bpm/bpm-cbok-introduccion.rst` | bpm | Metodológico (síntesis) | Estructura completa | `EXAMINED` | — | Gestión por procesos |
| `base-cognitiva/bpm/bpm-cbok-medicion-desempeno.rst` | bpm | Metodológico | Estructura completa | `QUALIFIED` | DEFER | Indicadores de los objetivos de negocio, al aprobarse |
| `base-cognitiva/bpm/bpm-cbok-modelado-procesos.rst` | bpm | Metodológico | Estructura completa | `QUALIFIED` | ADAPT | Modelo frente a diagrama; repositorio de procesos (modelo de procesos) |
| `base-cognitiva/bpm/bpm-cbok-organizacion-cultura.rst` | bpm | Metodológico (síntesis) | Estructura completa | `EXAMINED` | — | Gestión por procesos |
| `base-cognitiva/bpm/bpm-cbok-tecnologia-transformacion.rst` | bpm | Metodológico (síntesis) | Estructura completa | `EXAMINED` | — | Gestión por procesos |
| `base-cognitiva/bpm/bpm-guia-general-procesos.txt` | bpm | Bibliográfico (corpus) | Ninguna | `EXCLUDED` | NOT_APPLICABLE | Corpus bruto; su síntesis `.rst` se examinó; se consulta solo para verificar una cita |
| `base-cognitiva/bpm/bpm-metodologia-gestion-por-procesos.rst` | bpm | Metodológico (síntesis) | Estructura completa | `EXAMINED` | — | Gestión por procesos |
| `base-cognitiva/bpm/index.rst` | bpm | Índice | Estructura completa | `EXAMINED` | — | — |
| `base-cognitiva/configuracion-claude-code/configuracion-ambitos.rst` | configuracion-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/configuracion-claude-code/configuracion-esquema.rst` | configuracion-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/configuracion-claude-code/configuracion-permisos.rst` | configuracion-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/configuracion-claude-code/index.rst` | configuracion-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/cosmic/cosmices.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/cosmicllm.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/cosmicnfr.txt` | cosmic | Bibliográfico (primario) | Capítulos 1 y 2 leídos (definiciones); 3 a 7 por títulos | `PARTIALLY_EXAMINED` | ADAPT | Distinción FUR y NFR (calidad; entorno; técnicos) y requisitos de proyecto: modelo de productos de trabajo §8 (C6) |
| `base-cognitiva/cosmic/cosmicp1.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/cosmicp2.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/cosmicp3.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/cosmicreqfmt.txt` | cosmic | Bibliográfico (primario) | Introducción y §2.2–§2.3 leídos | `QUALIFIED` | ADAPT | Identidad de un proceso funcional por su evento desencadenante (identificadores de FR) |
| `base-cognitiva/cosmic/cosmictu1.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/cosmictu2.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/cosmictu3.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/cosmicv402.txt` | cosmic | Bibliográfico (primario) | Definiciones de los conceptos de medición | `QUALIFIED` | DEFER | Dimensionamiento diferido (integración de marcos, §10) |
| `base-cognitiva/cosmic/cosmicwa.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/cosmicwhatis.txt` | cosmic | Bibliográfico (primario) | Encabezado | `EXCLUDED` | DEFER | Dimensionamiento diferido; reingresa con la decisión de medir |
| `base-cognitiva/cosmic/index.rst` | cosmic | Índice | Estructura completa | `EXAMINED` | — | — |
| `base-cognitiva/cs106x-abstracciones/cs106x-dfs-y-bfs.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-dijkstra-y-a-star.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-flujos-y-rejilla.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-funciones-y-cadenas.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-herencia-y-polimorfismo.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-introduccion-y-cpp.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-mapas-y-conjuntos.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-orden-topologico.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-pilas-y-colas.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-tries-y-grafos.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/cs106x-vectores-y-big-o.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/cs106x-abstracciones/index.rst` | cs106x-abstracciones | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Curso de programación en C++; pedagógico, sin relación con el análisis |
| `base-cognitiva/entorno-claude-code/entorno-como-se-lee.rst` | entorno-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/entorno-claude-code/entorno-con-respaldo-declarado.rst` | entorno-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/entorno-claude-code/entorno-y-ajustes.rst` | entorno-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/entorno-claude-code/index.rst` | entorno-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/erp-netsuite/erp-netsuite-accesos-adicionales.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-activos-fijos-fam.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-config-cuenta.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-curso.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-finanzas-contabilidad.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-glosario.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-herramientas-financieras.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-inventario-transacciones.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-item-master-items.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-item-master-precios.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-modelo-datos.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-navegacion.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-order-to-cash.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-procure-to-pay.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-return-to-credit.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-return-to-debit.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/erp-netsuite-roles.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/erp-netsuite/index.rst` | erp-netsuite | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (ERP NetSuite) |
| `base-cognitiva/fundamentos/fnd-00-contexto-y-jerarquia.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | NOT_APPLICABLE | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-01-concepto-requisito.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-02-reglas-de-negocio.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-03-casos-de-uso.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-04-trazabilidad.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-05-jerarquia-4-niveles.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-06-derivacion-vs-transformacion.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-07-requerimientos-funcionales.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-08-solicitud-y-requerimiento-subsanacion.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-09-proceso-vs-procedimiento.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/fnd-10-objetivos-y-entrega-de-valor.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | ADAPT | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/fundamentos/index.rst` | fundamentos | Conceptual | Leído completo | `QUALIFIED` | NOT_APPLICABLE | Análisis de kaupamex-docs, §10 y matriz de reutilización |
| `base-cognitiva/glosario.rst` | raíz | Glosario | Estructura completa | `QUALIFIED` | ADAPT | Práctica de glosario único por dominios (estrategia documental, glosario) |
| `base-cognitiva/harness-engineering/cap16-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap16-sistema-de-permisos.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap17-clasificador-yolo.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap17-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap17b-defensa-inyeccion-prompt.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap17b-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap18-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap18-hooks.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap18b-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap18b-sandbox.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap19-claudemd.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap19-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap20-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap20-orquestacion-de-agentes.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap20b-equipos.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap20b-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap20c-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap20c-ultraplan.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap21-effort-fast-mode-thinking.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/cap21-estado-medido.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/harness-engineering/index.rst` | harness-engineering | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ingeniería interna de una herramienta de agentes; no es conocimiento del producto |
| `base-cognitiva/herramientas-claude-code/herramienta-conjuntos-declarados.rst` | herramientas-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/herramientas-claude-code/herramienta-permisos-por-regla.rst` | herramientas-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/herramientas-claude-code/herramienta-timeout.rst` | herramientas-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/herramientas-claude-code/index.rst` | herramientas-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hexagonal-architecture/index.rst` | hexagonal-architecture | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Estilo de arquitectura; la arquitectura futura está fuera de la etapa de análisis |
| `base-cognitiva/hooks-claude-code/hook-catalogo-de-herramientas.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-config-change.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-cwd-changed.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-directory-added.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-elicitation-result.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-elicitation.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-file-changed.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-instructions-loaded.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-message-display.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-notification.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-payload-comun.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-permission-denied.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-permission-request.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-post-compact.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-post-tool-batch.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-post-tool-use-failure.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-post-tool-use.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-pre-compact.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-pre-tool-use.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-session-end.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-session-start.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-setup.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-stop-failure.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-stop.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-subagent-start.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-subagent-stop.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-task-completed.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-task-created.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-teammate-idle.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-user-prompt-expansion.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-user-prompt-submit.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-worktree-create.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/hook-worktree-remove.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/hooks-claude-code/index.rst` | hooks-claude-code | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/index.rst` | raíz | Índice | Estructura completa | `EXAMINED` | — | Índice de la base |
| `base-cognitiva/learning-by-doing/formas-probadas.rst` | learning-by-doing | Lecciones | Estructura completa y §6 leído | `QUALIFIED` | ADAPT | La prosa no previene; el gate en el flujo sí; todo gate imprime su denominador (modelo de verificación) |
| `base-cognitiva/learning-by-doing/index.rst` | learning-by-doing | Metodológico | Estructura completa | `EXAMINED` | — | — |
| `base-cognitiva/modelado-negocios/bpmn-gateways-tipos.rst` | modelado-negocios | Metodológico | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Ídem |
| `base-cognitiva/modelado-negocios/bpmn-layout-kitzmann-2009.rst` | modelado-negocios | Metodológico | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Disposición automática de BPMN; ehangor no usa BPMN |
| `base-cognitiva/modelado-negocios/index.rst` | modelado-negocios | Índice | Estructura completa | `EXAMINED` | — | — |
| `base-cognitiva/modelado-negocios/mn-u1-principios.rst` | modelado-negocios | Metodológico | Estructura completa | `EXAMINED` | — | Modelo de procesos y relación UML–BPMN |
| `base-cognitiva/modelado-negocios/mn-u2-bpmn.rst` | modelado-negocios | Metodológico | Estructura completa | `EXAMINED` | — | Modelo de procesos y relación UML–BPMN |
| `base-cognitiva/modelado-negocios/mn-u3-uml-bpmn.rst` | modelado-negocios | Metodológico | Estructura completa | `EXAMINED` | — | Modelo de procesos y relación UML–BPMN |
| `base-cognitiva/modelado-negocios/mn-u4-modelo-conceptual.rst` | modelado-negocios | Conceptual | Estructura completa | `QUALIFIED` | ADAPT | Glosario del negocio y modelo conceptual (modelo de dominio, glosario) |
| `base-cognitiva/oais/ccsds-650-0-m-3.pdf` | oais | Bibliográfico (primario) | Ninguna | `EXCLUDED` | DEFER | Corpus de OAIS; su índice se examinó; reingresa con la política de retención |
| `base-cognitiva/oais/ccsds-650-0-m-3.txt` | oais | Bibliográfico (primario) | Ninguna | `EXCLUDED` | DEFER | Corpus de OAIS; su índice se examinó; reingresa con la política de retención |
| `base-cognitiva/oais/index.rst` | oais | Bibliográfico (síntesis) | Lectura del índice completo | `QUALIFIED` | ADAPT | Cadena original → reempaquetado → derivado y autoridad del original (política de evidencia) |
| `base-cognitiva/oauth-browser-based-apps/cap5-amenaza-javascript-malicioso.rst` | oauth-browser-based-apps | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (OAuth en aplicaciones de navegador); ehangor no autentica usuarios |
| `base-cognitiva/oauth-browser-based-apps/cap6-patrones-arquitectura-aplicacion.rst` | oauth-browser-based-apps | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (OAuth en aplicaciones de navegador); ehangor no autentica usuarios |
| `base-cognitiva/oauth-browser-based-apps/cap7-patrones-desaconsejados-obsoletos.rst` | oauth-browser-based-apps | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (OAuth en aplicaciones de navegador); ehangor no autentica usuarios |
| `base-cognitiva/oauth-browser-based-apps/cap8-almacenamiento-tokens-navegador.rst` | oauth-browser-based-apps | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (OAuth en aplicaciones de navegador); ehangor no autentica usuarios |
| `base-cognitiva/oauth-browser-based-apps/cap9-consideraciones-seguridad.rst` | oauth-browser-based-apps | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (OAuth en aplicaciones de navegador); ehangor no autentica usuarios |
| `base-cognitiva/oauth-browser-based-apps/index.rst` | oauth-browser-based-apps | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (OAuth en aplicaciones de navegador); ehangor no autentica usuarios |
| `base-cognitiva/odoo-entorno-desarrollo/cap1-anatomia-de-una-instancia.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap1-instalacion-y-suscripcion.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap1-plataforma-y-constructor-de-sitios.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap1-recetas-de-operacion.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap10-acceso-y-seguridad.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap11-internacionalizacion.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap12-automatizacion-y-reportes.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap13-servidor-web-y-rutas.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap14-cliente-web.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap15-owl.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap16-pruebas-automatizadas.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap17-llamadas-remotas.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap18-rendimiento.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap19-punto-de-venta.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap2-instancias-y-ciclo-de-modulos.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap2-sitio-paginas-y-menus.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap20-correo.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap21-iot-box.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap3-anatomia-de-un-addon.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap3-bloques-de-estructura.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap4-modelos-y-campos.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap5-metodos-y-recordsets.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap6-datos-de-modulo.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap7-depuracion.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap8-tecnicas-avanzadas-de-servidor.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/cap9-vistas-de-backend.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/odoo-entorno-desarrollo/index.rst` | odoo-entorno-desarrollo | Ajeno a la etapa | Título y estructura | `EXCLUDED` | NOT_APPLICABLE | Dominio ajeno (plataforma Odoo) |
| `base-cognitiva/plantuml-guide/color-palette.rst` | plantuml-guide | Estándar de herramienta | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Paleta corporativa de Kaupamex |
| `base-cognitiva/plantuml-guide/diagramas-de-referencia.rst` | plantuml-guide | Catálogo | Estructura completa | `EXAMINED` | — | Catálogo de diagramas de la referencia |
| `base-cognitiva/plantuml-guide/guidelines.rst` | plantuml-guide | Estándar de herramienta | Estructura completa | `QUALIFIED` | ADAPT | Estilo centralizado por inclusión, si se adopta PlantUML |
| `base-cognitiva/plantuml-guide/index.rst` | plantuml-guide | Índice | Estructura completa | `EXAMINED` | — | — |
| `base-cognitiva/pmbok/PMBOK7_AC.pdf` | pmbok | Bibliográfico | Ninguna | `EXCLUDED` | SUPERSEDE | PDF de PMBOK 7; ehangor usa PMBOK 8 |
| `base-cognitiva/pmbok/index.rst` | pmbok | Índice | Estructura completa | `EXAMINED` | — | — |
| `base-cognitiva/pmbok/pmbok-gestion-requisitos.rst` | pmbok | Metodológico | Estructura completa y §5–§6 leídos | `QUALIFIED` | ADAPT | Línea base y control de cambios, contrastados con PMBOK 8 (gestión de configuración) |
| `base-cognitiva/pmbok/pmbok-glosario.rst` | pmbok | Glosario | Estructura completa | `QUALIFIED` | SUPERSEDE | Ídem |
| `base-cognitiva/pmbok/pmbok-marco.rst` | pmbok | Metodológico | Estructura completa | `QUALIFIED` | SUPERSEDE | Síntesis de PMBOK 7; ehangor usa PMBOK 8 (fuente primaria) |
| `base-cognitiva/uml/cuando-usar-cada-diagrama.rst` | uml | Metodológico | Estructura completa | `QUALIFIED` | DEFER | Criterio de elección de diagramas al adoptar PlantUML |
| `base-cognitiva/uml/index.rst` | uml | Índice | Estructura completa | `EXAMINED` | — | Atribución del libro de UML |
| `base-cognitiva/uml/uml-01-introduccion.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-02-orientacion-objetos.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-03-uso-orientacion-objetos.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-04-uso-relaciones.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-05-agregacion-composicion-interfaces.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-06-introduccion-casos-uso.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-07-diagramas-casos-uso.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-08-diagramas-estados.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-09-diagramas-secuencias.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-10-diagramas-colaboraciones.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-11-diagramas-actividades.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-12-diagramas-componentes.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `base-cognitiva/uml/uml-13-diagramas-distribucion.rst` | uml | Metodológico (adaptación de *UML en 24 horas*, Horas 1–13) | Estructura completa y correspondencia con la fuente primaria | `QUALIFIED` | NOT_APPLICABLE | ehangor usa el libro directamente; la adaptación no es autoridad |
| `normativa/estandares/catalogo-de-scripts.rst` | estandares | Estándar | Estructura completa | `EXAMINED` | — | Estándar de la referencia |
| `normativa/estandares/index.rst` | estandares | Índice | Estructura completa | `EXAMINED` | — | Organización de la normativa |
| `normativa/estandares/metodologia/catalogo-de-errores.rst` | estandares/metodologia | Estándar | Estructura completa | `QUALIFIED` | PRESERVE | ehangor tiene su catálogo de condiciones de fallo |
| `normativa/estandares/metodologia/catalogo-de-tipos-documentales.rst` | estandares/metodologia | Estándar | Estructura completa | `EXAMINED` | — | Estándar de la referencia |
| `normativa/estandares/metodologia/censo-estructura-documental.rst` | estandares/metodologia | Estándar | Estructura completa | `EXAMINED` | — | Estándar de la referencia |
| `normativa/estandares/metodologia/censo-vocabulario-tecnico.rst` | estandares/metodologia | Estándar | Estructura completa | `EXAMINED` | — | Estándar de la referencia |
| `normativa/estandares/metodologia/clasificacion-documental-por-tipo.rst` | estandares/metodologia | Estándar | Discriminador y tres reglas leídos | `QUALIFIED` | ADAPT | ¿Sobrevive a la ejecución que lo produjo? (vigente frente a histórico) |
| `normativa/estandares/metodologia/convencion-cita-referencia-odoo.rst` | estandares/metodologia | Convención | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Citas de Odoo |
| `normativa/estandares/metodologia/convencion-desactivacion-de-artefactos.rst` | estandares/metodologia | Convención | Criterio y cuatro elementos leídos | `QUALIFIED` | ADAPT | Cuatro elementos de la retirada; se descarta la «versión nueva al lado» (gestión de configuración) |
| `normativa/estandares/metodologia/convencion-nombres-codigo.rst` | estandares/metodologia | Convención | Estructura completa | `QUALIFIED` | PRESERVE | ehangor ya exige identificadores en inglés |
| `normativa/estandares/metodologia/convencion-nombres-gestion.rst` | estandares/metodologia | Convención | Leída hasta §5 | `QUALIFIED` | ADAPT | El nombre describe contenido, no etapa (estándar de nomenclatura) |
| `normativa/estandares/metodologia/documentacion-interfaz-en-implementacion.rst` | estandares/metodologia | Estándar | Estructura completa | `EXAMINED` | — | Estándar de la referencia |
| `normativa/estandares/metodologia/index.rst` | estandares/metodologia | Índice | Estructura completa | `EXAMINED` | — | Organización de la normativa |
| `normativa/estandares/metodologia/mapa-skills-a-hogar-documental.rst` | estandares/metodologia | Estándar | Estructura completa | `EXCLUDED` | NOT_APPLICABLE | Habilidades de la herramienta de agentes |
| `normativa/estandares/metodologia/metodologia-abstraccion-roles.rst` | estandares/metodologia | Metodológico | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Roles de la plataforma Kaupamex |
| `normativa/estandares/metodologia/metodologia-oop-uc.rst` | estandares/metodologia | Metodológico | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Aplica dimensiones de diseño OO a casos de uso: mezcla análisis y diseño |
| `normativa/estandares/metodologia/procedimiento-nueva-iniciativa-gestion.rst` | estandares/metodologia | Estándar | Estructura completa | `EXAMINED` | — | Estándar de la referencia |
| `normativa/estandares/plantillas/index.rst` | estandares/plantillas | Índice | Estructura completa | `EXAMINED` | — | Organización de la normativa |
| `normativa/estandares/plantillas/tpl-adr.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | PRESERVE | ehangor tiene su formato de ADR |
| `normativa/estandares/plantillas/tpl-br.rst` | estandares/plantillas | Plantilla | Leída completa | `QUALIFIED` | NOT_APPLICABLE | Sin tipo ni modalidad de FND_02 (F-18) |
| `normativa/estandares/plantillas/tpl-fr.rst` | estandares/plantillas | Plantilla | Leída parcialmente | `QUALIFIED` | ADAPT | Campos de FR para la plantilla metodológica futura |
| `normativa/estandares/plantillas/tpl-iniciativa-alcance.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Plantilla de gestión o de proceso propia de la referencia; sin necesidad en la etapa |
| `normativa/estandares/plantillas/tpl-iniciativa-index.rst` | estandares/plantillas | Índice | Estructura completa | `EXAMINED` | — | Organización de la normativa |
| `normativa/estandares/plantillas/tpl-iniciativa-progreso.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Plantilla de gestión o de proceso propia de la referencia; sin necesidad en la etapa |
| `normativa/estandares/plantillas/tpl-iniciativa-simple-alcance.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Plantilla de gestión o de proceso propia de la referencia; sin necesidad en la etapa |
| `normativa/estandares/plantillas/tpl-iniciativa-simple-index.rst` | estandares/plantillas | Índice | Estructura completa | `EXAMINED` | — | Organización de la normativa |
| `normativa/estandares/plantillas/tpl-iniciativa-simple-tareas.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Plantilla de gestión o de proceso propia de la referencia; sin necesidad en la etapa |
| `normativa/estandares/plantillas/tpl-iniciativa-tareas.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Plantilla de gestión o de proceso propia de la referencia; sin necesidad en la etapa |
| `normativa/estandares/plantillas/tpl-proceso-bpmn.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Plantilla de gestión o de proceso propia de la referencia; sin necesidad en la etapa |
| `normativa/estandares/plantillas/tpl-rnf.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | ADAPT | Métrica y criterio de aceptación de un RNF |
| `normativa/estandares/plantillas/tpl-sprint.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Plantilla de gestión o de proceso propia de la referencia; sin necesidad en la etapa |
| `normativa/estandares/plantillas/tpl-uc.rst` | estandares/plantillas | Plantilla | Encabezados | `QUALIFIED` | NOT_APPLICABLE | Contrato HTTP dentro del UC (diseño en el requisito) |
| `normativa/estandares/plantillas/tpl-user-story.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Plantilla de gestión o de proceso propia de la referencia; sin necesidad en la etapa |
| `normativa/estandares/plantillas/tpl-ventana.rst` | estandares/plantillas | Plantilla | Estructura completa | `QUALIFIED` | NOT_APPLICABLE | Plantilla de gestión o de proceso propia de la referencia; sin necesidad en la etapa |
| `normativa/index.rst` | raíz | Índice | Estructura completa | `EXAMINED` | — | Organización de la normativa |
| `normativa/principios/index.rst` | principios | Índice | Estructura completa | `EXAMINED` | — | Organización de la normativa |
| `normativa/principios/principio-aprender-haciendo.rst` | principios | Principio | Estructura completa | `EXAMINED` | — | — |
| `normativa/principios/principio-rector-rup-arquitectura.rst` | principios | Principio | Estructura completa y cláusulas 1–3 leídas | `QUALIFIED` | ADAPT | Análisis antes de ejecución; el estado heredado incorrecto se corrige |
| `normativa/principios/principio-separacion-de-ejes.rst` | principios | Principio | Estructura completa y tests leídos | `QUALIFIED` | ADAPT | Tres tests de separación de ejes para el modelo de dominio |
| `normativa/procedimientos/index.rst` | procedimientos | Índice | Estructura completa | `EXAMINED` | — | Organización de la normativa |
| `normativa/procedimientos/proc-cierre-hallazgo-rup-end-to-end.rst` | procedimientos | Procedimiento | Estructura completa | `EXAMINED` | — | Procedimiento de la referencia |
| `normativa/procedimientos/proc-construccion-guiada-por-referencia.rst` | procedimientos | Procedimiento | Estructura completa | `EXAMINED` | — | Procedimiento de la referencia |
| `normativa/procedimientos/proc-construccion-por-triangulacion.rst` | procedimientos | Procedimiento | Estructura completa | `EXAMINED` | — | Procedimiento de la referencia |
| `normativa/procedimientos/proc-documentar-caso-uso-nuevo.rst` | procedimientos | Procedimiento | Estructura completa | `EXAMINED` | — | Procedimiento de la referencia |
| `normativa/procedimientos/proc-documentar-endpoint-nuevo.rst` | procedimientos | Procedimiento | Estructura completa | `EXAMINED` | — | Procedimiento de la referencia |
| `normativa/procedimientos/proc-ejecutar-pruebas.rst` | procedimientos | Procedimiento | Estructura completa | `EXAMINED` | — | Procedimiento de la referencia |
| `normativa/procedimientos/proc-escribir-migraciones.rst` | procedimientos | Procedimiento | Estructura completa | `EXAMINED` | — | Procedimiento de la referencia |
| `normativa/procedimientos/proc-gestion-backlog.rst` | procedimientos | Procedimiento | Estructura completa | `QUALIFIED` | ADAPT | Entrada, triaje y subsanación de solicitudes (gestión de cambios) |
| `normativa/procedimientos/proc-git-workflow.rst` | procedimientos | Procedimiento | Estructura completa | `EXAMINED` | — | Procedimiento de la referencia |
| `normativa/procedimientos/proc-mantenimiento-de-repositorio.rst` | procedimientos | Procedimiento | Estructura completa | `EXAMINED` | — | Procedimiento de la referencia |
| `normativa/procedimientos/proc-tdd.rst` | procedimientos | Procedimiento | Estructura completa | `QUALIFIED` | ADAPT | Marcar pruebas con el identificador del requisito (PR-04, H-07) |
| `normativa/procedimientos/proc-traducir-capitulo-de-corpus.rst` | procedimientos | Procedimiento | Pasos 2–3 leídos | `QUALIFIED` | ADAPT | Conversión completa, nunca resumida (transición a RST) |
| `normativa/restricciones/cnst-arquitectura.rst` | restricciones | Estándar | Estructura completa | `EXAMINED` | — | Estándar de la referencia |
| `normativa/restricciones/index.rst` | restricciones | Índice | Estructura completa | `EXAMINED` | — | Organización de la normativa |
<!-- reference-inventory:end -->
