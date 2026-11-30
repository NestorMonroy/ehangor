# Hito 2 — Requisitos condicionados por tecnología (§165–§169)

Autoridades actualizadas: `doc/requirements/requirements-classification.rst` §6
(inventario, recuento, alcance) y `doc/requirements/traceability.rst` §14.1 y §14.3
(resumen y frontera de la 1.5.0). Datos del inventario:
`technology-conditioned-inventory.tsv` (80 filas, mismas columnas que la tabla RST).

## Poblaciones efectivas (antes = después; nada se modifica)

`uv run python -m tools.requirements.requirements_sources --json …` sobre `c882fdf`:

```
UC 43, specifications 41, basic flows 41, alternative and exception flows 396,
basic steps 213, FR 133, criteria 137, BR 55, SUP 76, D 28, R 58
```

Recuento de filas: NEED 13, SH 8, OBJ 5, BReq 7, StReq 7; capacidades C01–C19 (+ CAP-AI).

## Método

1. Búsqueda de nombres de tecnologías y mecanismos en las filas de cada identificador
   (BR, SUP, FR, NEED/SH/OBJ/BReq/StReq, capacidades) y por sección en las 41
   especificaciones de UC (objetivo, disparador, flujo básico, criterios…).
2. Lectura de cada fila encontrada y asignación de clase y transición
   (inferencia del analista).
3. Contraste con los antecedentes: BRF-01 a BRF-12 (reglas, §7.1) y trazabilidad §11.2.
4. Recuento con un script en línea (no versionado) sobre la tabla de datos.

## Resultado

| Clase | Entradas |
|---|---:|
| Necesidad | 1 |
| Comportamiento | 9 |
| Restricción | 7 |
| Decisión | 5 |
| Implementación | 13 |
| Mixto | 31 |
| Dependiente de tecnología histórica | 14 |
| Sin fundamento | 0 |
| **Total** | **80** (149 identificadores distintos) |

Identificadores por población: BR 28/55, SUP 47/76, FR 35/133, UC 26/43 (con criterios),
D 7/28, D141 1/9, OBJ 2/5, NEED 1/13, BReq 1/7, StReq 1/7, SH 0/8, capacidades 0.

Hallazgos nuevos frente a BRF-01..12 y trazabilidad §11.2: BR-15, BR-23, BR-29, BR-30,
BR-32, todos los SUP, D-1, D-3, D-17, D141-03, OBJ-01, OBJ-02/BReq-03/StReq-03/SUP-U03,
UC-18, UC-19, UC-23, UC-27.

## Comprobaciones negativas (con evidencia)

- «Servidor como condición universal de doblaje»: ninguna autoridad de `doc/` contiene
  «solo en servidor», «servidor para (las) tareas pesadas» ni «local donde sea viable»
  (búsqueda en todo `doc/`). D-28 (análisis §17.9) y el modelo de negocio §4 niegan la
  deducción. Las frases existen solo en conversaciones con el Responsable (no son autoridad).
- UC-33 a UC-43: cero menciones de motores, modelos, runtimes o formatos de pesos.
- Capacidades: separan resultado y tipo de procesamiento (§5, §6); ningún elemento condicionado.

## Descartado

- Auditar ADR: corresponde a la Parte XVII (otra actividad).
- Clasificar como condicionadas las menciones de plataforma legítimas (SUP-I06,
  SUP-C11, SUP-C13, SUP-SEC03, UC-41): se registran como restricción sin transición.

## Restricciones

- Ninguna transición aplicada; UC, FR, BR, SUP e identificadores intactos (1.5.0).
- La clase es inferencia del analista; las agrupaciones de la tabla no implican que
  los elementos agrupados se reconcilien juntos.
