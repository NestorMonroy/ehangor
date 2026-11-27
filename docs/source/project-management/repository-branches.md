# Registro de ramas del repositorio

- **Responsabilidad:** inventario vigente de las ramas de `ehangor` con su responsabilidad y su disposición, y registro histórico de las ramas temporales cerradas con la evidencia de que su historia se preservó.
- **Estado:** autoridad persistente desde la instrucción ehangor 1.2.0 (§10 a §16), 2026-11-27. Se actualiza al crear, integrar o cerrar una rama; no se crea un registro por instrucción. La política que lo rige está en la normativa de ramas.
- **Fuente de los datos:** `git fetch --prune`, `git ls-remote --heads origin`, `git merge-base --is-ancestor`, `git rev-list --left-right --count` y la API REST de GitHub (0 solicitudes de integración, abiertas o cerradas) el 2026-11-27.

## 1. Estado inicial de la 1.2.0

`main` = `origin/main` = `2409ffe8a0f4de7f1573e956af9805a41568b820` (la referencia histórica de la 1.1.1). Árbol limpio, índice vacío, sin archivos sin seguimiento, sin *stash*, un solo *worktree*, hooks instalados. No existía `develop`.

| Rama | HEAD (local = remoto) | Último commit | `main...rama` (detrás / delante) | ¿Antecesora de `main`? |
|---|---|---|---|---|
| `main` | `2409ffe` | 2026-11-27 22:06 UTC | 0 / 0 | — |
| `close-qualification-gaps` | `2409ffe8a0f4de7f1573e956af9805a41568b820` | 2026-11-27 22:06 UTC | 0 / 0 | Sí |
| `instruction-1-1-0` | `5e1af48105de00aa3b2b585385cfc37ce2e02691` | 2026-11-27 20:38 UTC | 15 / 0 | Sí |
| `analyze-libvlcsharp-android` | `bb96157a57ec757edf835e857438bc9e47180edd` | 2026-11-27 19:51 UTC | 20 / 0 | Sí (también de `instruction-1-1-0`) |

## 2. Ramas vigentes

| Rama | Responsabilidad | Ciclo de vida | Procedencia |
|---|---|---|---|
| `main` | Línea base estable y cualificada | Permanente | Desde el primer commit |
| `develop` | Integración del trabajo en evolución | Permanente | Creada el 2026-11-27 desde `main` = `2409ffe`; publicada con seguimiento `origin/develop`; HEAD local y remoto iguales al crearla |

Las ramas temporales activas se listan aquí mientras existen y pasan al §3 al cerrarse.

## 3. Ramas temporales cerradas

Ninguna tenía commits exclusivos: las tres son antecesoras de `main` (y por tanto de `develop`), sin trabajo local sin publicar, sin *worktree* propio ni solicitud de integración. Se cerraron las referencias **locales** con `git branch -d` (que rechaza borrar una rama no integrada), sin `-D` ni `--force`.

**Bloqueo registrado:** el borrado de las referencias **remotas** (`git push origin --delete <rama>`) fue rechazado por la política de red del entorno de ejecución (HTTP 403 en `send-pack`), y no se buscó otra vía. Las tres ramas remotas siguen publicadas en `origin` con los SHA de esta tabla; su contenido ya está en `main`, así que no hay trabajo en riesgo. **Acción pendiente:** que el Responsable las borre desde GitHub o desde un entorno con permiso.

| Rama | SHA final | Propósito cumplido | Integrada en | Ascendencia comprobada | Cierre local (remoto pendiente) |
|---|---|---|---|---|---|
| `analyze-libvlcsharp-android` | `bb96157a57ec757edf835e857438bc9e47180edd` | Investigaciones de LibVLCSharp y vlc-android frente a Android 17 | `main` (vía `instruction-1-1-0`) | `git merge-base --is-ancestor bb96157 main` = 0 | 2026-11-27, instrucción 1.2.0 |
| `instruction-1-1-0` | `5e1af48105de00aa3b2b585385cfc37ce2e02691` | Ejecución de la instrucción 1.1.0 | `main` | `git merge-base --is-ancestor 5e1af48 main` = 0 | Ídem |
| `close-qualification-gaps` | `2409ffe8a0f4de7f1573e956af9805a41568b820` | Ejecución de la instrucción 1.1.1 | `main` y `develop` | Mismo commit que `main` | Ídem |

Los SHA finales siguen alcanzables desde `main`; la historia no cambió. No se crearon etiquetas.
