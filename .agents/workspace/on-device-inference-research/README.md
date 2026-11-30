# Inferencia local y aplicaciones de IA local

Actividad `on-device-inference-research` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar los hallazgos operativos de inference, ai-apps, vbp y coverage y los guiones propios de adquisición y verificación de referencias.

## Autoridades de destino

- `doc/knowledge-base/research/on-device-inference-analysis.rst`
- `doc/knowledge-base/research/local-ai-applications-analysis.rst`
- `doc/knowledge-base/research/voiceblueprintpro-analysis.rst`

## Evidencia publicada

- (ninguno)

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `findings/inference-agent.md` | finding | `e3c68938bdda…` | sin hash registrado |
| `findings/ai-apps-agent.md` | finding | `2aaaaa94c7b4…` | sin hash registrado |
| `findings/voiceblueprintpro-agent.md` | finding | `461d11d869ac…` | sin hash registrado |
| `findings/coverage-agent.md` | finding | `0cd16d854484…` | sin hash registrado |
| `scripts/clone.sh` | script | `7a78d6d2d6eb…` | sin hash registrado |
| `scripts/hfcards.py` | script | `f4ad2c2d43e2…` | sin hash registrado |
| `scripts/hfverify.py` | script | `5d1e4a3ecc24…` | sin hash registrado |

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- `scripts/clone.sh <nombre> <url> <rutas…>` hizo los clones dispersos de /tmp/ref141 (identidades en el inventario de referencias); `hfcards.py` y `hfverify.py` consultan la API de Hugging Face (fichas, licencias, SHA-256 de blobs). Requieren red.

## Limitaciones

- (ninguno)

## No conservado (con disposición)

- `/tmp/scripts141inf (*.log, html, gates.log, sphinx.log)` — DISCARDED: Registros de clonado (identidades en el inventario de referencias) y construcciones
- `/tmp/ref141/qual-sites` — DISCARDED: Copias de páginas web de terceros

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
