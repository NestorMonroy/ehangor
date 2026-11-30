# semantic-corrections

Corrección, dentro del alcance, de los hallazgos AS-01 a AS-09 de la
auditoría semántica independiente de `97b50c5`
(`../independent-audit/findings/audit-semantic-97b50c5.md`), conforme a la
instrucción 1.4.3, §200: causa, evidencia preservada, cambio, verificación,
ausencia de regresión y disposición.

- Rol: `requirements` con `architecture`.
- Rama `ws/semantic-corrections` desde `8dd4824`; *worktree*
  `/tmp/w143-semfix`.
- Asignación: [`assignment.md`](assignment.md) (incluye la interpretación del
  alcance de escritura).
- Hallazgos y tabla de disposiciones:
  [`findings/corrections.md`](findings/corrections.md).
- Propuestas para la coordinación y el Responsable:
  [`findings/proposals.md`](findings/proposals.md).
- Verificación ejecutada: [`findings/verification.md`](findings/verification.md).
- Comprobación discriminante de AS-01:
  [`scripts/check-adr-audit-points.py`](scripts/check-adr-audit-points.py).

## Cómo se recupera

Leer `assignment.md`, después `findings/corrections.md` (sección «Frontera»)
y `git log 8dd4824..ws/semantic-corrections`. Para reproducir la comprobación
de AS-01:

```text
python -I .agents/workspace/semantic-corrections/scripts/check-adr-audit-points.py \
  .agents/workspace/architecture-revalidation/findings/adr-audit.md
git show 8dd4824:.agents/workspace/architecture-revalidation/findings/adr-audit.md > /tmp/before.md
python -I .agents/workspace/semantic-corrections/scripts/check-adr-audit-points.py /tmp/before.md
```

El primero termina con código 0 y el segundo con código 1.
