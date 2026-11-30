# Encargo común de auditoría por lotes (1.3.0, §27, §84–§87, §89, §128)

Rol: **verificación** (Verification Agent). Solo lectura: NO hagas commits ni cambies el repositorio; no
corrijas en silencio lo que auditas. Lee `/tmp/ev130/common-context.md` (aplican sus reglas de solo
lectura, referencias, credenciales y prohibición de deducciones: separa hecho [H], declaración [D] e
hipótesis [I]). Instrucción: lee solo §83–§90 y §128 de
`/mnt/user-data/uploads/a40e4534-INSTRUCCI_N_OPERATIVA___ehangor_1.3.0`.

Contexto: la documentación se trasladó de `docs/source/` a `doc/` (commit `5d4b6f0`… ver `git log`) y se
convirtió a RST por lotes con `tools/documentation/convert_markdown.py`; cada lote pasó la comparación
estructural `tools/documentation/compare_conversion.py` (EQUIVALENT con diferencias aceptadas en
`/tmp/ev130/accepted.json`), `check_links`, `check_requirements_model`, `check_compliance`,
`check_toctree` y `sphinx-build -E -W`. **Eso no prueba preservación semántica**: tu trabajo es buscar
lo que esas comprobaciones no ven.

Worktree propio, desprendido: `git -C /tmp/ehangor worktree add --detach /tmp/wt130-<agente> 2430545`;
venv `/tmp/venv130-<agente>`. Al terminar, retíralo (`git -C /tmp/ehangor worktree remove /tmp/wt130-<agente>`).
Para cada documento de tu población compara la versión Markdown del commit padre del lote
(`git show <lote>^:doc/<ruta>.md`) con la RST (`doc/<ruta>.rst` en `2430545`). Busca, como mínimo:
- Texto perdido, duplicado o reordenado; tablas con filas/celdas perdidas o desplazadas; listas
  renumeradas; bloques de código alterados; citas.
- Identificadores (UC, BR, BReq, FR, SUP, RNF, D, R, H, I1xx, AC, DN, ADR…), estados y marcas
  `[estado: …]` alterados.
- Enlaces: cada enlace interno debe llevar al mismo destino (documento y sección) que antes; enlaces
  externos intactos; referencias históricas `git show <sha>:docs/source/…` sin reescribir.
- Directivas: `toctree` (mismas entradas y orden), `mermaid` (mismo contenido), marcas de secciones
  generadas, `:::` convertidos.
- Cabeceras (campos `Responsabilidad`, `Estado`…) y su contenido.
- Representación HTML: construye (`uv run sphinx-build -E -W -q -b html doc /tmp/build130-<agente>`) y
  revisa visualmente, por muestreo, el HTML de documentos con tablas complejas, negritas con enlaces y
  listas anidadas.
Usa los mecanismos existentes cuando sirvan (los lectores, `compare_conversion --paths`), pero tu
veredicto debe apoyarse en comparación directa del contenido, al menos por muestreo amplio y
exhaustivamente en catálogos estructurados.

Entrega en `/tmp/ev130/audit-<agente>.md` y como respuesta: tabla de hallazgos (id, clase §28
—pérdida de información, defecto semántico, defecto estructural, inconsistencia de referencia,
mejora opcional…—, archivo y línea, evidencia, impacto, resultado esperado), población revisada y método,
y veredicto por lote (sin pérdidas / con pérdidas).
