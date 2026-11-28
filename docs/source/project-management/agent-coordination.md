# Coordinación de agentes

- **Responsabilidad:** fijar cuándo y cómo puede el ejecutor VM-a753 repartir trabajo de `ehangor` entre agentes, quién responde de cada resultado y cómo se integra y se verifica.
- **Estado:** procedimiento vigente desde la instrucción ehangor 1.2.1 (§6 a §8 y §26 a §33), 2026-11-27. Las asignaciones concretas de cada ejecución no viven aquí: se registran en el [registro de ejecuciones](execution-register.md).
- **Autoridad:** el Responsable. La autorización es una excepción expresa: no es una política general de uso de agentes.

## 1. Autorización

| Elemento | Contenido |
|---|---|
| Restricción original | «No utilizar subagentes» (instrucciones 1.0.0, §5; 1.1.0; 1.1.1; 1.2.0, §5). Se conserva como antecedente; las instrucciones originales no se modifican |
| Autorización posterior | 1.2.0: orden expresa del Responsable en su mensaje de encargo, que eligió usar agentes cuando se le planteó el conflicto con el §5. 1.2.1, §6: autorización expresa por instrucción |
| A quién | Exclusivamente al ejecutor VM-a753 |
| Para qué | El trabajo autorizado de `ehangor`: investigación, análisis, herramientas de ingeniería, pruebas y auditoría |
| Qué no permite | Ampliar el alcance, iniciar E3, cambiar la arquitectura técnica futura, extender la autorización a otras VM o proyectos, ni cambiar las restricciones sobre Kaupamex o Thyrox |
| Vigencia | Desde la orden de la 1.2.0 para esa ejecución y desde la 1.2.1 en adelante, mientras una instrucción posterior no la retire |

La representación en el cumplimiento está en la [matriz](compliance-matrix.md): la restricción original queda exceptuada en la 1.2.0 (cambio autorizado AC-01) y sustituida desde la 1.2.1 (AC-02); ni la excepción ni la sustitución son un incumplimiento.

## 2. Responsabilidad del coordinador

VM-a753 responde de interpretar la instrucción, planificar, descomponer, asignar, ordenar las dependencias, controlar las modificaciones, resolver conflictos, verificar, integrar, preservar la evidencia, publicar y concluir el cumplimiento. **Que un agente termine no satisface una obligación, y que una rama se integre no es evidencia de cumplimiento**: el coordinador comprueba el significado y la calidad de cada resultado.

## 3. Secuencia

`Recuperación → Auditoría → Dependencias → Asignación → Ejecución → Integración → Verificación independiente → Reconciliación → Publicación`

No se ejecutan en paralelo actividades que modifican la misma autoridad o cuyos resultados dependen unos de otros. Lección de la 1.2.0: cinco frentes paralelos tocaron la matriz de cumplimiento, el modelo de productos de trabajo y otras autoridades compartidas, y su integración exigió resolver conflictos que la 1.2.1 audita.

## 4. Contrato de asignación

Cada agente recibe por escrito: objetivo; obligaciones asignadas; alcance y exclusiones; referencia Git inicial; archivos que puede modificar; autoridades que debe consultar sin modificar; dependencias; resultados esperados; criterios de aceptación; pruebas; evidencia requerida; condición de entrega. Una descripción general del tema no es una asignación.

## 5. Propiedad de las autoridades

| Autoridad transversal | Un único responsable de integración por ejecución |
|---|---|
| Matriz de cumplimiento, modelo de productos de trabajo, matriz de aplicabilidad, plan de continuidad, índices compartidos, inventario de mecanismos, registro de ejecuciones, registro de ramas, registro de hallazgos | El responsable figura en la asignación de la ejecución; los demás agentes entregan **propuestas** (archivo, texto actual, texto nuevo, motivo) y no editan el archivo. **Tampoco** se autoriza en un contrato que otro agente edite líneas de una autoridad transversal, ni siquiera para reapuntar enlaces a un archivo que retira: esos cambios se entregan como propuesta y los aplica quien integra |

**Incidencia de la 1.2.1 y su corrección.** El contrato de `ws/records` autorizó editar «solo las líneas que enlacen a archivos que retires» en otros documentos; con ello editó 20 enlaces de la matriz de cumplimiento (`9f189e0`) mientras `ws/obligations` era su único responsable, y la integración `85ab99e` tuvo conflicto (resuelto sin pérdida: se conservaron las filas del frente y se reapuntaron los 20 enlaces). Fue un defecto de la asignación del coordinador, no de los agentes; la regla anterior lo impide en adelante (obligación `I121-30` de la [matriz de cumplimiento](compliance-matrix.md)).

## 6. Aislamiento

Cada agente trabaja en su propio *worktree* y su rama local `ws/<responsabilidad>`, creada desde la rama de trabajo de la ejecución. Se registran la rama y el SHA iniciales, el entorno virtual propio y los archivos autorizados. Ningún agente modifica *worktrees* ajenos, integra en ramas permanentes, publica, borra trabajo de otros ni modifica los repositorios de referencia.

## 7. Entrega y cierre de un agente

Un agente concluye cuando entrega resultado, evidencia, pruebas, limitaciones, pendientes, archivos modificados, referencia Git y estado de sus obligaciones. Una respuesta narrativa no basta. Lo pendiente y corregible se reasigna.

## 8. Verificación independiente

Después de integrar, un agente de QA distinto de los que produjeron el trabajo audita la configuración integrada contrastando artefactos, código, pruebas, historial y evidencia, no los informes de los agentes. Ciclo: `resultado integrado → auditoría → hallazgo → corrección → verificación dirigida → nueva auditoría → resultado cualificado`; cada vuelta debe reducir pendientes o demostrar un bloqueo real. El coordinador reconcilia el resultado de QA y decide el veredicto con evidencia.

## 9. Cierre de ramas de agentes

Tras integrar y verificar: se comprueba que cada rama de agente es antecesora de la rama de trabajo (`git merge-base --is-ancestor`), se retiran los *worktrees* y se cierran las ramas locales con `git branch -d`. Se registran en el [registro de ramas](repository-branches.md).
