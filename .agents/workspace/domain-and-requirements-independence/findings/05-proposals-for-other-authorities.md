# Propuestas para otras autoridades (no aplicadas)

Textos exactos para la coordinación o para la autoridad indicada. Ninguno se aplicó
en esta rama.

## P-01 — `doc/analysis/behavior-models.rst` §1.2 (Dimensiones de estado)

Autoridad: Domain Analysis (fuera de la delegación: no se reconcilia ningún estado).
Añadir tras la fila «Estado técnico interno»:

```rst
   * - Vigencia de una revisión (no es estado)
     - Si una revisión de un resultado es la vigente o está superada
     - Relación de sucesión (RC-37); la validez de sus derivados es relación con la revisión (IN-14)
     - :ref:`Modelo conceptual, §12.9 <analysis-domain-model-129-estados-por-perspectiva>`
   * - Grado de evidencia de un modelo (no es estado)
     - Compatible, instalado, verificado, ejecutable, cualificado o recomendado para una combinación identificada
     - Veredictos de la unidad de cualificación; solo «instalado» es condición del dominio (DC-18)
     - :doc:`Plan de continuidad </project-management/continuity-plan>`, §16.1 (D141-07)
   * - Estado de un índice (técnico)
     - Si un índice de búsqueda refleja la revisión vigente
     - No se modela en el dominio: el índice no es un resultado del Usuario
     - Modelo conceptual, §2.13
```

## P-02 — `doc/analysis/processes.rst`, fila P5 del catálogo

Autoridad: Business Analysis. Columna de entrada: sustituir «Resultados descargados»
por «Resultados obtenidos, importados o producidos». Fundamento: §162 de la
instrucción 1.4.3 (no exigir que todos los productos se generen en el sistema;
considerar la importación); modelo conceptual §12.6. Clase de cambio: clarificación
(la entrada ya admite lo importado en UC-34 A3/A6, UC-36 A1, UC-38 A2, propuestos).

## P-03 — `doc/analysis/capabilities.rst` §10 (Hallazgos), viñeta de importación

Autoridad: Business Analysis. Añadir al final de la viñeta «Importación y exportación
de resultados»: «**Tensión (1.4.3):** los flujos propuestos UC-33 (importar
transcripción), UC-34 A3 y A6, UC-36 A1 y UC-38 A2, y R-48 (modalidades sin inferencia
y resultado importado) describen escenarios de importación de resultados sin necesidad
que los nombre; la identidad de lo importado depende de Q9 (modelo conceptual, §12.6).
Se propone decidir si NEED-05 o NEED-13 cubren la importación o si hace falta una
necesidad propia.»

## P-04 — agente `requirements` (1.5.0): reglas o criterios candidatos sin identificador

1. Procedencia del modelo efectivo: «la procedencia de un resultado derivado registra
   el modelo y la revisión que lo produjeron; una sustitución por incompatibilidad o por
   recursos se informa y no rebaja los criterios de la operación sin aviso» (§178; R-38).
2. Verificación de un resultado derivado temporizado: cobertura temporal de la entrada
   y continuidad entre segmentos; un código de salida 0 no la prueba (§180; R-45; IN-12).
3. Integridad por lotes: «cada resultado de un procesamiento por lotes se asocia a su
   entrada por identidad, no por su posición en la salida» (§183; SR-12; IN-05).
4. Transformación con pérdida: se advierte antes y nunca se aplica sobre el original sin
   petición explícita; produce un resultado nuevo (§185; R-51; BR-52, BR-53).
5. DV-19: sustituir «invalida» en UC-38 A1 por «deja de ser vigente (no reutilizable)
   para la nueva revisión».
6. Transiciones del inventario de la clasificación de requisitos, §6 (80 entradas).

## P-05 — Responsable

- DV-18: redacciones propuestas para «Identidad del contenido», «Propiedad de un
  resultado», «Instalación» y «Cancelar / detener / interrumpir» (diccionario §6).
- T-03: redactar IN-04 sin el mecanismo de reclamación (modelo conceptual §12.3).
- Q19 y las restricciones de Q9, Q11 y Q13 (modelo conceptual §12.10).
- D141-05 por categoría (continuity §16.1).

## P-06 — `doc/architecture/00-vocabulary.rst` (vocabulario de diseño)

Autoridad: Architecture. En *invalidated result* (§1.3), añadir la nota: «En el
dominio, un resultado de una revisión superada deja de ser vigente (reutilizable)
para la nueva revisión sin dejar de existir (IN-14; diccionario, DV-19)».

## P-07 — Coordinación: matriz de cumplimiento y registro de ejecuciones

Obligaciones atendidas por esta actividad y su evidencia:

| Obligación | Evidencia |
|---|---|
| §157 población | modelo conceptual §12.1 |
| §158 perspectivas | §12.2 |
| §159 procesos | §12.7 |
| §160, §104 proyecto/colección/biblioteca | §12.4 |
| §161 trabajo/ejecución/intento/workflow | §12.5 |
| §162 productos e importación | §12.6 |
| §163 preguntas | §12.10; Q19 en §9 |
| §164 revisión de segmento | §12.8 |
| §101 conceptos frente a tecnologías | §12.3; diccionario DV-18 |
| §107 estados | §12.9 |
| §165–§168 requisitos condicionados | clasificación §6 |
| §169 frontera 1.5.0 | trazabilidad §14.3 |
| §175–§185 aprovechamiento 1.4.2 | trazabilidad §14.2 |
| §186–§190 D141 | plan de continuidad §16.1 |
| §173 local/servidor | plan de continuidad §16.1 |

Sin filas nuevas para `document-disposition.csv`: no se crea ni se renombra ningún
documento de `doc/`.
