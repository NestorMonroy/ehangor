# Reconciliación del catálogo de interesados (1.4.3, §53–§54)

Base examinada: `doc/business/stakeholders-and-needs.rst` en `c882fdf`
(SH-01 a SH-08). Clases de afirmación según `common.md` §2 y §8. «Inferencia»
marca lo que no es hecho comprobado.

## 1. Qué se examinó

| Fuente | Ubicación | Qué aporta |
|---|---|---|
| Catálogo vigente | `doc/business/stakeholders-and-needs.rst`, §2, §3, §7 | SH-01 a SH-08, perfiles P-A a P-E |
| Visión vigente | `doc/product/vision.rst`, §4 | Resumen de interesados (SH-07 hipótesis, SH-08 candidato) |
| Visión 1.7 del predecesor | `git show fd20093:doc/requirements/vision.md`, línea 46 | Fila «Autor y mantenedor» (un único interesado: el autor), origen de SH-03 |
| Gobierno | `doc/project-management/governance.rst`, §2 (roles), §3 (RACI), §4.5, §7.1 | Roles de proyecto; el Evaluador es un rol; no existe rol «Mantenedor» en §2 |
| Análisis estratégico | `doc/business/strategy-analysis.rst`, líneas 290–314 | Supuestos U-01 a U-05 y su forma de validación |
| Resultados T42 | `doc/project-management/t42-results.rst`, fila T42-D5 (línea 236) | Dos entradas retiradas por el sitio «derechos de autor, normas»: efecto observado de titulares u operadores sobre la obtención |
| Modelo de casos de uso | `doc/requirements/use-case-model.rst`, línea 32 | Actor Mantenedor: recibe el informe de diagnóstico (UC-16), cualifica dependencias (UC-27) |
| Instrucción 1.4.1 | §4 (escenario del curso), §33 (siete necesidades expresadas por el Responsable) | Declaraciones con su límite expreso: no son validación externa |
| Instrucción 1.4.3 | §2 (dirección), §52–§56 | Dirección declarada (incluye «adquisición autorizada» e «importación de contenido existente») |
| BABOK v3 | `/tmp/babok/babok.txt`, 2.4 (líneas 964–1050), 10.36 (15580–15690), 10.43 (16567–16770) | Categorías genéricas; «una persona puede cubrir varios roles»; las personas se construyen con investigación, no con opinión |

Búsquedas negativas (comprobadas con `grep -rn` sobre `doc/`):

- Ningún documento registra usuarios de ehangor distintos del Responsable,
  entrevistas, encuestas ni datos de uso.
- Ningún documento identifica un regulador, una norma legal de privacidad o de
  derechos de autor aplicable (búsqueda de «GDPR», «RGPD», «regulador»,
  «legislación», «DMCA», «COPPA»: sin coincidencias pertinentes).
- No hay rol «Mantenedor» en el gobierno, §2; sí actor «Mantenedor» en el
  modelo de casos de uso.

## 2. Reconciliación por interesado

Columnas de §54. «—» significa ausencia comprobada en las autoridades.

| Id | Existencia | Participación efectiva | Interés | Necesidad | Evidencia | Autoridad o restricción | Interacción con el producto |
|---|---|---|---|---|---|---|---|
| SH-01 Usuario | Categoría declarada por el Responsable (visión 1.0 `dfa449d`; 1.4.1, §4 y §33; 1.4.3, §2). Ninguna persona concreta comprobada | — (no consta uso de ehangor por personas distintas del Responsable) | Declarado por el Responsable en su nombre; no expresado por usuarios | Declaradas (NEED-04 a NEED-08, NEED-11, NEED-13); observadas en el predecesor (NEED-01, NEED-02) | Indirecta (declaraciones, observación del predecesor, referencias) | Derechos sobre sus datos, credenciales y recursos (BR-49, BR-54); sin autoridad en el proyecto | Desempeña el actor User y el canal Programa cliente (modelo); sin interacción registrada |
| SH-02 Responsable | Comprobada (fuente de las instrucciones; gobierno, §2) | Efectiva | Declarado | Declaradas (NEED-09, NEED-10) | Directa | Única autoridad de aprobación (gobierno, §2) | No es actor del producto; actúa sobre el proyecto. En T42 del predecesor ejecutó el producto como Evaluador |
| SH-03 Mantenedor | Rol, no persona distinta: la fuente es la fila «Autor y mantenedor» de la visión 1.7 del predecesor (un único interesado). El gobierno no asigna un rol «Mantenedor» | La de quien asume las decisiones técnicas: el Responsable acepta los ADR; el Agente los redacta (RACI) | Declarado en la visión 1.7 | Declaradas (NEED-10, NEED-03) | Directa sobre el texto de la fuente; la identidad de quien lo asume hoy se apoya en el RACI | Acepta ADR y publica (Responsable); operaciones delegables a Agent Roles | Actor Mantenedor (UC-16, UC-27), secundario, sin implementar |
| SH-04 Evaluador | Rol de proyecto; en T42 lo desempeñó el Responsable (`stakeholders-and-needs.rst`, §1) | Efectiva en una campaña del predecesor | Observado | Observada (NEED-12, del proyecto) | Directa (T42: 51 % del tiempo en esperas) | R de la evidencia en Windows; A es el Responsable (RACI) | Actor del sistema de validación (VUC-01 a VUC-08), no del producto |
| SH-05 Canales de distribución | Comprobada: organizaciones con documentación oficial citada (modelo de negocio, §6) | — | Expresado por ellos como políticas publicadas | — (imponen condiciones) | Directa documental (políticas) | Restricción: pueden impedir la publicación (SUP-C12, SUP-C13; R-34 a R-36, R-40) | Ninguna aceptada; UC-41 candidato sin actor |
| SH-06 Proveedores de componentes y capacidades | Comprobada: proyectos con versiones fijadas y licencias leídas (registro de dependencias) | — (sin contacto) | Propio, fuera de ehangor | — (condicionan NEED-10) | Directa documental (licencias, versiones) | Restricción: licencias (R-37) y cambios (R-07) | Componentes, no actores (actores, §3) |
| SH-07 Titulares de contenido y operadores de sitios | Clase con efectos observados: restricciones del sitio en T42 (R-20, R-21) y entradas retiradas «por derechos de autor, normas» (T42-D5). Ningún titular concreto identificado | — | Inferido de sus controles (restricción) | — (su interés se expresa como restricción de NEED-11) | Indirecta (efectos observados; restricción del Responsable, 2026-11-26) | Restricción: pueden restringir el acceso; el Responsable prohíbe evadir sus controles | El actor Media site es el papel técnico del sitio, no este interesado |
| SH-08 Red de publicidad | Candidata: existe solo si se elige (D-26) | — | Potencial | — | Ninguna sobre una red concreta | Restricción de privacidad de su SDK (R-41) si se elige | Ninguna |

### Cambios de lectura propuestos (aplicados en la autoridad)

1. **SH-03** pasa de «Declarado» a «Declarado como rol»: la fuente nombra a un
   solo interesado («Autor y mantenedor»). No se añade ni retira el
   identificador; se registra que no hay evidencia de una persona distinta del
   Responsable y que las operaciones de mantenimiento son delegables a Agent
   Roles, no la aceptación de ADR ni la publicación.
2. **SH-04** se lee como rol de proyecto desempeñado por el Responsable en T42;
   no es interesado del producto.
3. **SH-07** conserva «hipótesis de interesado» en cuanto a su inclusión como
   interesado (falta la confirmación del Responsable, §7), pero su evidencia
   pasa de «inferido de la restricción» a «efectos observados» (T42-D5,
   R-20, R-21). *Inferencia del investigador:* la dirección «adquisición
   autorizada» (1.4.3, §2) presupone a alguien que autoriza; no equivale a la
   confirmación pedida.

## 3. Categorías de §54

| Categoría | Interesado | Estado |
|---|---|---|
| Responsable del producto | SH-02 | Comprobado |
| Usuarios actuales | — | Ninguno registrado distinto del Responsable |
| Usuarios potenciales | SH-01 (perfiles P-A a P-E) | Categoría declarada; ninguna persona comprobada |
| Clientes potenciales | SH-01 en los segmentos con compra (modelo comercial, §3) | Misma persona que el Usuario; no se crea un interesado aparte |
| Titulares de contenido | SH-07 | Clase con efectos observados; inclusión pendiente de confirmación |
| Canales de distribución | SH-05 | Comprobados como organizaciones; canales sin decidir (D-27) |
| Proveedores | SH-06; SH-08 (candidato) | Comprobados (SH-06) |
| Entidades regulatorias | — | Ninguna identificada; normas legales de privacidad o de derechos no analizadas (vacío registrado, no interesado inventado) |

Categorías consideradas y **no añadidas** por falta de evidencia de existencia:
personas que aparecen o hablan en el contenido (la clonación de voz está fuera
del dominio; ninguna capacidad aceptada trata su voz), docentes o instituciones
del escenario del curso (su relación con el contenido la cubre, como
inferencia, SH-07), comunidad del servicio de segmentos (la propuesta de
tratarla como SH-06 sigue abierta en actores, §4).

## 4. Categorías de BABOK v3 (2.4) adaptadas

BABOK v3, 2.4: «does not mandate that these roles be filled» y «a single
individual may fill more than one role» (líneas 971–979).

| Categoría (BABOK 2.4.x) | La asume en ehangor | Delegable a agentes (solo operación) | No representable por agentes |
|---|---|---|---|
| Business analyst (2.4.1) | Rol «Análisis de negocio»: el Agente propone, el Responsable aprueba (gobierno, §2) | Investigar fuentes, redactar necesidades y propuestas, trazar | Aprobar necesidades u objetivos |
| Customer (2.4.2) | SH-01 en los segmentos con compra; ninguno actual | — | Derechos contractuales o morales, decisión de compra, consentimiento |
| Domain SME (2.4.3) | Responsable (dirección y escenarios declarados); fuentes documentales | Investigación documental del dominio multimedia y lingüístico (evidencia indirecta) | Experiencia real de estudiar, traducir o consumir contenido |
| End user (2.4.4) | SH-01 (actor User) | Escenarios, evaluaciones heurísticas, prototipos de baja fidelidad (§55) | Experiencia, preferencias, aceptación, consentimiento |
| Implementation SME (2.4.5) | Rol de SH-03; Agent Roles de arquitectura, backend, DevOps | Análisis, diseño, implementación y verificación delegados | Aceptar ADR (Responsable) |
| Operational support (2.4.6) | Actor Mantenedor (UC-16); publicación (gobierno, §2) | Preparar informes, paquetes y diagnósticos | Decidir publicar |
| Project manager (2.4.7) | Rol «Dirección del proyecto»: Responsable; coordinación operativa por el coordinador de agentes | Planificar, descomponer, integrar y verificar (coordinación de agentes, §2) | Autorizar iteraciones, cambiar líneas base |
| Regulator (2.4.8) | Ninguno identificado; las políticas de SH-05 imponen normas (inferencia: cumplen parte de la función, no son reguladores) | Investigar normas aplicables | Interpretar con autoridad una obligación legal |
| Sponsor (2.4.9) | Responsable | — | Iniciar, autorizar, controlar alcance y presupuesto |
| Supplier (2.4.10) | SH-06; SH-08 (candidato); SH-05 como proveedor de distribución | Leer licencias y condiciones | Conceder licencias o derechos |
| Tester (2.4.11) | Evaluador (SH-04) en Windows; Agent Role de QA para comprobaciones locales | Ejecutar comprobaciones, preparar campañas | Aceptar una entrega (Responsable) |

## 5. Conteo por clase de evidencia (8 interesados)

| Clase | Interesados | N |
|---|---|---:|
| Existencia comprobada, evidencia directa | SH-02, SH-05, SH-06 | 3 |
| Clase con efectos observados, evidencia indirecta | SH-07 | 1 |
| Rol desempeñado por un interesado ya catalogado (sin persona distinta comprobada) | SH-03, SH-04 | 2 |
| Categoría declarada sin persona comprobada | SH-01 | 1 |
| Candidato condicionado a una decisión | SH-08 | 1 |

Participación efectiva: solo SH-02 (también en sus roles SH-03 y SH-04).
Ausencia de interacción con el producto: SH-05 a SH-08. Interesados nuevos: 0.
Interesados retirados: 0.

## 6. Qué falta

- Confirmación del Responsable sobre SH-07 como interesado (pendiente desde la 1.4.0).
- Análisis de normas legales (privacidad, derechos de autor) por un rol con
  fuentes adecuadas; hoy es un vacío, no un interesado.
- Cualquier evidencia de usuarios externos (U-01 a U-03).
