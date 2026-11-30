# Reconciliación de necesidades (1.4.3, §56)

Base: `doc/business/stakeholders-and-needs.rst`, §3 y §4, y
`doc/business/business-objectives.rst`, §1 y §3, en `c882fdf`. Identificadores
NEED-01 a NEED-13 preservados; ninguno nuevo, ninguno retirado.

## 1. Criterio

Tres afirmaciones que no se confunden:

| Afirmación | Qué la prueba | Fuente en el proyecto |
|---|---|---|
| Declaración del Responsable | Instrucción o decisión registrada | 1.4.1, §33 (siete necesidades); 1.4.3, §2 (dirección) |
| Aprobación de alcance | Caso de uso, regla o requisito aceptado | Modelo de casos de uso, reglas, BReq |
| Demanda externa | Declaración o uso observado de usuarios distintos del Responsable | Ninguna existe |

1.4.1, §33, dice literalmente que la declaración «autoriza su investigación y
reconciliación como dirección del producto» y que no autoriza «declararlas
empíricamente validadas por stakeholders externos».

## 2. Degradaciones encontradas y corregidas

| Ubicación (c882fdf) | Texto anterior | Problema (§56) | Corrección aplicada |
|---|---|---|---|
| `stakeholders-and-needs.rst`, §3, perfil P-C | «Hipótesis: el Responsable aceptó UC-25 y UC-40» | NEED-04, que define P-C, está declarada (1.4.1, §33, n.º 1); el perfil quedó leído como hipótesis | «Declarado por el Responsable como dirección…; no hay evidencia de uso ni de usuarios externos» |
| Idem, perfil P-D | «Hipótesis: objetivos UC-33 a UC-38 aceptados» | NEED-05 y NEED-13 declaradas (n.º 2, n.º 5, n.º 6) | Declarado como dirección; demanda externa no demostrada |
| `business-objectives.rst`, §1, OBJ-05 | «Su necesidad de usuario es hipótesis (U-01 a U-03)» | Confunde necesidad declarada con demanda | «Sus necesidades están declaradas…; la demanda de usuarios externos no está demostrada» |
| Idem, §3, contrato de OBJ-05 | «declaradas como objetivo; demanda: hipótesis … NEED-07 (dirección)» | Lecturas distintas para necesidades con la misma fuente | Las cuatro, declaradas por el Responsable (1.4.1, §33; 1.4.3, §2); demanda no demostrada |

## 3. Elevaciones buscadas

No se encontró ninguna necesidad declarada presentada como demanda demostrada
en las autoridades del alcance. Las filas de NEED-04 a NEED-07 y NEED-13 ya
decían «validación con interesados externos: pendiente». OPP-01 y el valor de
OBJ-05 siguen como hipótesis de **valor**, lo que es correcto: el valor depende
de la demanda.

## 4. Elementos de la dirección sin necesidad

| Elemento (1.4.3, §2) | Necesidad que lo cubre | Disposición |
|---|---|---|
| Adquisición autorizada | NEED-01 con la restricción de NEED-11 | `ALREADY_COVERED` |
| Importación de contenido existente | Ninguna (contexto, §4, y procesos, §7, la daban como «sin necesidad registrada»; 1.4.1, §4, paso 1: «Obtener o incorporar») | `NEW_CANDIDATE`: propuesta de NEED en `proposals.md` |
| Organización, reutilización | NEED-04 | `ALREADY_COVERED` |
| Reproducción, consumo multilingüe | NEED-13 | `ALREADY_COVERED` |
| Transcripción, traducción, subtitulado, voz, doblaje, consulta y aprovechamiento | NEED-05 | `ALREADY_COVERED` |
| Preservación de resultados, continuidad de trabajos | NEED-02; BR-54 | `ALREADY_COVERED` |
| Interoperabilidad | Ninguna (canal Programa cliente, SUP-I01; perfil P-E hipótesis) | `NEW_CANDIDATE`: propuesta en `proposals.md` |
| Procesamiento local cuando resulte apropiado; control de recursos y datos | NEED-07 | `ALREADY_COVERED` |
| Multiplataforma | NEED-08 | `ALREADY_COVERED` |
| Reducir la fragmentación | NEED-06 | `ALREADY_COVERED` |

## 5. Aplicado en las autoridades

- `stakeholders-and-needs.rst`: §3 (P-C, P-D, P-E y nota sobre *personas* de
  BABOK v3, 10.43.3), §4.1 nuevo (tabla de cinco aspectos de §56 y elementos
  sin necesidad), §7 (filas nuevas).
- `business-objectives.rst`: §1 (estado de OBJ-05), §3 (necesidad de OBJ-05),
  campo `:Fecha:`.

## 6. Pendiente

- Identificadores para las dos necesidades candidatas (coordinación).
- Precisar U-01 a U-03 en el análisis estratégico (propuesta en `proposals.md`):
  su columna «Cómo se valida» incluye «decisión explícita del Responsable», que
  la 1.4.1, §33, cumple como dirección pero no como demanda.
