# Verificación de mecanismos de ingeniería (1.1.0 a 1.2.1)

Actividad `engineering-mechanism-verification` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales en la segunda pasada de recuperación; **no es una
autoridad**. La evidencia canónica y el conocimiento consolidado están en las
autoridades de destino.

## Objetivo

Conservar los controles de anulación, el diferencial del verificador de requisitos, las poblaciones de pruebas y los resultados discriminantes de las instrucciones 1.1.0 a 1.2.1 que no están en el repositorio.

## Autoridades de destino

- `doc/quality/verification-model.rst`
- `doc/engineering/mechanism-inventory.rst`
- `doc/project-management/execution-register.rst`

## Evidencia publicada

- (ninguna)

## Procedencia

- /tmp/ev110
- /tmp/ev111
- /tmp/et
- /tmp/ev121/engineering
- /tmp/eng121-scratch

## Artefactos conservados

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `scripts/show_rst_negative_cases.py` | script | `97a64a7208ac…` | `eng121-scratch/show.py` |
| `results/engineering-tools-1-2-0/clean-clone-hooks.txt` | result | `28526b00a49d…` | `et/clean-clone-hooks.txt` |
| `results/engineering-tools-1-2-0/obl.txt` | result | `fb23718eb5d6…` | `et/obl.txt` |
| `scripts/moved_compliance_tests.py` | script | `26e8269caf31…` | `et/moved_compliance_tests.py` |
| `results/engineering-tools-1-2-0/pop-full.json` | result | `89f6cae391da…` | `et/pop-full.json` |
| `results/engineering-tools-1-2-0/pop.json` | result | `42ad7e796e73…` | `et/pop.json` |
| `results/engineering-tools-1-2-0/baseline-crm.txt` | result | `5de62b31ce42…` | `et/baseline-crm.txt` |
| `results/engineering-tools-1-2-0/baseline-per-file.txt` | result | `7ebd28f2d172…` | `et/baseline-per-file.txt` |
| `scripts/docpaths.py` | script | `1fc26a6f1d96…` | `et/docpaths.py` |
| `results/engineering-tools-1-2-0/annul-hookspath.txt` | result | `b05567987174…` | `et/annul-hookspath.txt` |
| `results/instruction-1-1-0/jbmr1.txt` | result | `07d03e04cb82…` | `ev110/jbmr1.txt` |
| `results/instruction-1-1-0/t.out` | result | `8ede7c330d75…` | `ev110/t.out` |
| `results/instruction-1-1-0/annulment.txt` | result | `d609134e7d59…` | `ev110/annulment.txt` |
| `results/instruction-1-1-0/empty-uc.txt` | result | `f64c39292410…` | `ev110/empty-uc.txt` |
| `results/instruction-1-1-0/thyrox-population.txt` | result | `629537fda9d7…` | `ev110/thyrox-population.txt` |
| `results/instruction-1-1-0/empty-root.txt` | result | `9a3750798a4e…` | `ev110/empty-root.txt` |
| `results/instruction-1-1-0/dup.txt` | result | `d98c17542231…` | `ev110/dup.txt` |
| `results/instruction-1-1-0/thyrox-tests.txt` | result | `ef883d20f45c…` | `ev110/thyrox-tests.txt` |
| `results/instruction-1-1-0/quantities.txt` | result | `64b9a8f4eded…` | `ev110/quantities.txt` |
| `results/instruction-1-1-0/annulment2.txt` | result | `28a78ff4a432…` | `ev110/annulment2.txt` |
| `results/instruction-1-1-0/thyrox-priority-locations.txt` | result | `d3a00df03488…` | `ev110/thyrox-priority-locations.txt` |
| `results/instruction-1-1-0/ffmpeg-state.txt` | result | `2da08bd70839…` | `ev110/ffmpeg-state.txt` |
| `results/instruction-1-2-0/t-comp.txt` | result | `cd6a51c4524d…` | `ev111/t-comp.txt` |
| `results/instruction-1-2-0/fixes.txt` | result | `a456fca12efd…` | `ev111/fixes.txt` |
| `results/instruction-1-2-0/quantities.txt` | result | `6a5f90b53af2…` | `ev111/quantities.txt` |
| `results/instruction-1-2-0/annul-comp.txt` | result | `422921eb1f2f…` | `ev111/annul-comp.txt` |
| `results/instruction-1-2-0/state.txt` | result | `4d9570d3fb47…` | `ev111/state.txt` |
| `scripts/dump_new.py` | script | `dac5479950db…` | `ev121/engineering/dump_new.py` |
| `results/nullify.json` | result | `b0df41a60c64…` | `ev121/engineering/nullify.json` |
| `scripts/dump_old.py` | script | `d4f3964416a3…` | `ev121/engineering/dump_old.py` |
| `results/pop-final.json` | result | `03a4da01dac7…` | `ev121/engineering/pop-final.json` |
| `scripts/nullify.py` | script | `31e10a3651f4…` | `ev121/engineering/nullify.py` |
| `results/new.json` | result | `63b90d042d28…` | `ev121/engineering/new.json` |
| `scripts/nullify2.py` | script | `e2e4246857ba…` | `ev121/engineering/nullify2.py` |
| `results/old.json` | result | `dfff756ad63e…` | `ev121/engineering/old.json` |
| `results/nullify2.json` | result | `29e776b5ef39…` | `ev121/engineering/nullify2.json` |

Los nombres de origen se conservan (identidad por nombre y SHA-256), aunque no
sigan *kebab-case*.

## Cómo reproducir

- scripts/nullify.py y scripts/nullify2.py anulan cada control, ejecutan su suite y restauran; ROOT fijo /tmp/wt121-engineering (rama de ingeniería de la 1.2.1); results/nullify*.json son su salida.
- scripts/dump_old.py y dump_new.py vuelcan la extracción del verificador en 267451a y en la rama; results/old.json y new.json son su salida.
- results/instruction-1-1-0/ y instruction-1-2-0/ son salidas de consola de anulaciones y recuentos; la orden exacta no se registró.

## Limitaciones

- Los guiones tienen rutas absolutas de /tmp y no registran el commit exacto de ejecución.
- Las salidas de gates intermedias se descartaron (precedente de la primera pasada).

## No conservado (con disposición)

- Disposición archivo por archivo, agregada por directorio de origen y regla:
  `recovery-inventory/inventory.tsv` (filas de los directorios de procedencia).

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
