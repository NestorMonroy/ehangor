# Migración de la documentación a RST y diagramas PlantUML

Actividad `documentation-format-migration` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar los hallazgos y las salidas de verificación final de los frentes markdown y plantuml.

## Autoridades de destino

- `doc/standards/rst-representation.rst`
- `doc/engineering/documentation-strategy.rst`
- `doc/knowledge-base/references/index.rst`

## Evidencia publicada

- (ninguno)

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `findings/markdown-agent.md` | finding | `8f7621863714…` | sin hash registrado |
| `findings/plantuml-agent.md` | finding | `4a81663f2ffc…` | sin hash registrado |
| `results/markdown-final-checks.json` | result | `86e175fdec2e…` | sin hash registrado |
| `results/markdown2-final-checks.json` | result | `aa327568ea1f…` | sin hash registrado |


## Cómo reproducir

- No aplica: la actividad conserva hallazgos operativos; su contenido canónico está en las autoridades de destino.

## Limitaciones

- (ninguno)

## No conservado (con disposición)

- (ninguno)

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.

## Segunda pasada de recuperación

Medios y resultados de la investigación de literales técnicos (1.4.0), de la migración a PlantUML y entradas de los controles del gate de diagramas (1.2.1 y 1.3.0).

Procedencia: `/tmp/md140`, `/tmp/plantuml-work`, `/tmp/puml130-exp`, `/tmp/puml121-standards`.

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `scripts/reference_table.py` | script | `2beb3827f9d6…` | `md140/reference_table.py` |
| `scripts/nested_literals.py` | script | `352d2afbd685…` | `md140/nested_literals.py` |
| `scripts/rewrite_links.py` | script | `122fefff3a13…` | `md140/rewrite_links.py` |
| `results/compare-pure.json` | result | `9522d27380c7…` | `md140/compare-pure.json` |
| `results/compare-final.json` | result | `12511684f527…` | `md140/compare-final.json` |
| `scripts/locate_nested.py` | script | `dd36d43f561f…` | `md140/locate_nested.py` |
| `results/accept.json` | result | `ab587bde196a…` | `md140/accept.json` |
| `results/compare-note.json` | result | `5e8ed9a12606…` | `md140/compare-note.json` |
| `results/tl-before.json` | result | `cff0966136ea…` | `md140/tl-before.json` |
| `results/tl-before-src.json` | result | `cbe884f90e4f…` | `md140/tl-before-src.json` |
| `results/items.json` | result | `b8726e790bbd…` | `md140/items.json` |
| `scripts/sq_diff.py` | script | `71e60f9e7e85…` | `md140/sq_diff.py` |
| `results/nested.json` | result | `c89ff2912932…` | `md140/nested.json` |
| `scripts/typo_scan.py` | script | `b597c819c60e…` | `md140/typo_scan.py` |
| `results/typo.txt` | result | `459e6970b144…` | `md140/typo.txt` |
| `scripts/plantuml/dump.py` | script | `43dc6e1f8e5b…` | `plantuml-work/dump.py` |
| `scripts/plantuml/compare.py` | script | `3b856d74c542…` | `plantuml-work/compare.py` |
| `scripts/plantuml/replace.py` | script | `c5bde2abb6c8…` | `plantuml-work/replace.py` |
| `scripts/plantuml/blocks.txt` | script | `45c5929a0762…` | `plantuml-work/blocks.txt` |
| `scripts/plantuml/deps.py` | script | `1d28576212cd…` | `plantuml-work/deps.py` |
| `configuration/plantuml/t/b.puml` | configuration | `024ac807194b…` | `plantuml-work/t/b.puml` |
| `configuration/plantuml/t/a.puml` | configuration | `ecd101676b68…` | `plantuml-work/t/a.puml` |
| `configuration/plantuml/lr/03-target-current-execution-flow.puml` | configuration | `549f85ba9b3c…` | `plantuml-work/lr/03-target-current-execution-flow.puml` |
| `configuration/plantuml-1-2-1-fixtures/model.puml` | configuration | `b238cbcacb90…` | `puml121-standards/model.puml` |
| `configuration/plantuml-1-2-1-fixtures/nodot/sm.puml` | configuration | `847153b36caf…` | `puml121-standards/nodot/sm.puml` |
| `configuration/plantuml-1-2-1-fixtures/nodot/model.puml` | configuration | `b238cbcacb90…` | `puml121-standards/nodot/model.puml` |
| `configuration/plantuml-1-2-1-fixtures/fixture-b/index.md` | configuration | `942d46d2dc9c…` | `puml121-standards/fixture-b/index.md` |
| `configuration/plantuml-1-2-1-fixtures/fixture-b/conf.py` | configuration | `2f90a28399aa…` | `puml121-standards/fixture-b/conf.py` |
| `configuration/plantuml-1-2-1-fixtures/fixture-a-bad/index.md` | configuration | `2bcf04ff8509…` | `puml121-standards/fixture-a-bad/index.md` |
| `configuration/plantuml-1-2-1-fixtures/fixture-a-bad/conf.py` | configuration | `fc37ec528f8a…` | `puml121-standards/fixture-a-bad/conf.py` |
| `configuration/plantuml-1-2-1-fixtures/fixture-a-nojava/index.md` | configuration | `314d9f4391d4…` | `puml121-standards/fixture-a-nojava/index.md` |
| `configuration/plantuml-1-2-1-fixtures/fixture-a-nojava/conf.py` | configuration | `b21e7f1d5a12…` | `puml121-standards/fixture-a-nojava/conf.py` |
| `configuration/plantuml-1-2-1-fixtures/fixture-a/index.md` | configuration | `314d9f4391d4…` | `puml121-standards/fixture-a/index.md` |
| `configuration/plantuml-1-2-1-fixtures/fixture-a/conf.py` | configuration | `fc37ec528f8a…` | `puml121-standards/fixture-a/conf.py` |
| `configuration/plantuml-gate-controls/model.puml` | configuration | `e43d7eb6e23d…` | `puml130-exp/model.puml` |
| `configuration/plantuml-gate-controls/st.txt` | configuration | `92be49c1ea25…` | `puml130-exp/st.txt` |
| `configuration/plantuml-gate-controls/fakedot/model.puml` | configuration | `e43d7eb6e23d…` | `puml130-exp/fakedot/model.puml` |
| `configuration/plantuml-gate-controls/fakedot/dot` | configuration | `912e941d0913…` | `puml130-exp/fakedot/dot` |
| `configuration/plantuml-gate-controls/bad/bad.puml` | configuration | `b8764f983bb2…` | `puml130-exp/bad/bad.puml` |
| `configuration/plantuml-gate-controls/nodot/model.puml` | configuration | `e43d7eb6e23d…` | `puml130-exp/nodot/model.puml` |
| `configuration/plantuml-gate-controls/src/v1.puml` | configuration | `9c73c692b723…` | `puml130-exp/src/v1.puml` |
| `configuration/plantuml-gate-controls/src/v4.puml` | configuration | `8f1a0f38a532…` | `puml130-exp/src/v4.puml` |
| `configuration/plantuml-gate-controls/src/v2.puml` | configuration | `3ae42397a196…` | `puml130-exp/src/v2.puml` |
| `configuration/plantuml-gate-controls/src/v3.puml` | configuration | `47c4d17f9fc5…` | `puml130-exp/src/v3.puml` |
| `configuration/plantuml-gate-controls/t/p4.puml` | configuration | `b3c70f597d0e…` | `puml130-exp/t/p4.puml` |
| `configuration/plantuml-gate-controls/t/p2.puml` | configuration | `8116db846fd5…` | `puml130-exp/t/p2.puml` |
| `configuration/plantuml-gate-controls/t/p3.puml` | configuration | `06d083378acf…` | `puml130-exp/t/p3.puml` |
| `configuration/plantuml-gate-controls/t/p1.puml` | configuration | `92d02ff0ae62…` | `puml130-exp/t/p1.puml` |
| `configuration/plantuml-gate-controls/t/d/p4.puml` | configuration | `b3c70f597d0e…` | `puml130-exp/t/d/p4.puml` |
| `configuration/plantuml-gate-controls/t/d/p2.puml` | configuration | `8116db846fd5…` | `puml130-exp/t/d/p2.puml` |
| `configuration/plantuml-gate-controls/t/d/p3.puml` | configuration | `06d083378acf…` | `puml130-exp/t/d/p3.puml` |
| `configuration/plantuml-gate-controls/t/d/p1.puml` | configuration | `92d02ff0ae62…` | `puml130-exp/t/d/p1.puml` |
| `configuration/plantuml-gate-controls/old/model.puml` | configuration | `e43d7eb6e23d…` | `puml130-exp/old/model.puml` |

Disposición del resto de esos directorios: `recovery-inventory/inventory.tsv`.
