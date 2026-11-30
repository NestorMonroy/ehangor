# Hallazgos obligations — ehangor 1.4.1 (matriz de cumplimiento)

Worktree /tmp/w141-obligations, rama ws/obligations desde 1f3500a. Autoridad: doc/project-management/compliance-matrix.rst.

## Commits
- ab88299 Update rule groups and concept counts in matrix (BRF-01..BRF-12; 9 cardinalidades pendientes; poblaciones 1.4.1 del modelo)
- 5c0256e Record the 1.4.1 obligations (136 filas I141, §4.1, población, Lectura, Estado, historia, AC-02/AC-04, identidad, incumplimiento I141-124b)
- 0ca5cc6 Regenerate the document disposition view (enlaces entrantes)
- 7 gates PASSED sobre 0ca5cc6 con árbol limpio (1142 passed, 16 deselected). Generador: /tmp/ctx141/obl141.py.

## Recuento
166 apartados: 126 con fila (8 subdivididos: §1, §8, §15, §16, §120, §124, §144, §162), 28 reiterados (2 en parte: §125, §163),
12 sin obligación (2 contexto, 10 criterios). 136 obligaciones: 106 SATISFIED, 7 PARTIAL, 17 PENDING, 5 NOT_VERIFIED, 1 NONCOMPLIANT.

## Incoherencias para otras autoridades (propuestas, no aplicadas)
1. agent-coordination §5 reserva índices compartidos a un responsable; el contexto 1.4.1 pidió a cada frente editar knowledge-base/index.rst y el CSV → I141-124b. Propuesta: CSV de disposición e índices de knowledge-base como autoridad transversal del coordinador.
2. research/multimedia-and-local-inference tiene 4720ff4/3739f1c (RUN-1.4.1, continuidad §14) no presentes en ws/obligations: al integrar, reevaluar I141-07, I141-08b, I141-162a, I141-163 (y I141-133 parcialmente).
3. ws/inventory no integrado: I141-13, I141-14 PENDING.
4. El §11 de la 1.4.1 dice 145 SATISFIED de 157 en la 1.4.0: coincide con 37c76d4; tras 6c8fa8f son 148.
5. 5c0256e aislado previsiblemente no pasa el gate docs (no comprobado aislado) (vista de disposición desactualizada hasta 0ca5cc6), mismo patrón que 3d15d17.
