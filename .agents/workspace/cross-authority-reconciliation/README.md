# cross-authority-reconciliation

Integración verificada de las propuestas que los frentes ya integrados de la
1.4.3 dejaron para autoridades fuera de su alcance (`agent-roles-and-skills`,
`thyrox-evaluation`, `stakeholder-reconciliation`,
`domain-and-requirements-independence`, `methodological-reconciliation`,
`knowledge-recovery`). Cada propuesta se comprueba contra la autoridad vigente
y su evidencia antes de aplicarla; lo que no procede se rechaza con motivo.

- Rol: `knowledge-management` con `business-analysis`.
- Rama `ws/cross-authority-reconciliation` desde
  `process/agent-development-reconciliation` (`698bae0`).
- Asignación: [`assignment.md`](assignment.md).
- Hallazgos y tabla de resultados: [`findings/reconciliation.md`](findings/reconciliation.md).
- Propuestas que siguen pendientes para la coordinación o el Responsable:
  [`findings/proposals.md`](findings/proposals.md).

## Cómo se recupera

Leer `assignment.md`, después `findings/reconciliation.md` (sección
«Frontera») y `git log process/agent-development-reconciliation..ws/cross-authority-reconciliation`.
Las comprobaciones de integridad se reproducen con las órdenes de
`findings/reconciliation.md`, §2; el guion de correspondencia de artefactos
conservados es `scripts/origin-map.py`.
